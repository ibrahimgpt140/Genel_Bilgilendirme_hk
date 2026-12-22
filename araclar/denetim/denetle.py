#!/usr/bin/env python3
"""Günlük mevzuat taramasının denetimi (hata ayıklama).

Günlük görevin depoya yazdıklarını kaynakla ve kendi içinde tutarlılık açısından denetler;
hiçbir dosyayı DEĞİŞTİRMEZ, yalnızca rapor üretir.

Kullanım (depo kökünde):
    python3 araclar/denetim/denetle.py [--tarih GG.AA.YYYY] [--gun 1] [--cevrimici 40] [--rapor /tmp/denetim.md]

  --tarih      Denetlenecek gün (varsayılan: bugün, Europe/Istanbul).
  --gun        Kaç günlük commit penceresi (varsayılan 1 = yalnızca o gün).
  --cevrimici  Resmî siteden yeniden indirilerek karşılaştırılacak en çok belge sayısı (0 = çevrimdışı).
  --rapor      Markdown raporun yazılacağı yol.

Depo sığ ve "--filter=blob:none" ile klonlanmış olabilir: gereken dosyalar toplu olarak indirilir.
Son satır JSON özettir: {"kritik":..,"hata":..,"uyari":..,"bilgi":..,"bulgular":[...]}.

Seviyeler:
  KRİTİK  yanlış/uydurma bilgi şüphesi veya kişisel veri; hemen bakılmalı
  HATA    görev bir işi yapmadı ya da bozuk yazdı
  UYARI   tutarsızlık; incelenmeli
  BİLGİ   not
"""
import argparse
import csv
import datetime
import difflib
import hashlib
import io
import json
import os
import random
import re
import subprocess
import sys
import zoneinfo

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOK, "araclar", "mevzuat"))
sys.path.insert(0, os.path.join(KOK, "araclar", "rg"))
TZ = zoneinfo.ZoneInfo("Europe/Istanbul")

# 2429 sayılı Kanun: sabit tarihli resmî tatiller (dinî bayramlar yıla göre --tatil ile verilir;
# 2026 için bilinenler aşağıda). Arife günleri yarım gün olduğu için iş günü sayılır.
SABIT_TATIL = {(1, 1), (4, 23), (5, 1), (5, 19), (7, 15), (8, 30), (10, 29)}
DINI_TATIL = {
    "2026": ["20.03.2026", "21.03.2026", "22.03.2026", "27.05.2026", "28.05.2026", "29.05.2026", "30.05.2026"],
}

ATLA = re.compile(r"(^|/)(README\.md|dizin(?:-[\d-]+)?\.csv|_dizin\.json|_durum\.json|GUNLUK[^/]*\.md|\.gitignore)$|\.jsonl$|"
                  r"^araclar/|^denetim/|\.(pdf|png|jpe?g|zip|docx?|xlsx?|pptx?)$", re.I)
MOJIBAKE = re.compile(r"Ã[\x80-\xbf§¼¶±]|Ä[±°ž]|Å[Ÿž\x9f\x9e]|â€[™œ\x9d“”]")
HATA_SAYFASI = re.compile(r"Dosya Bulunamad[ıi]|404 Not Found|Sayfa bulunamad[ıi]|Access Denied|Request Rejected|"
                          r"The requested URL was rejected|Service Unavailable|Bad Gateway", re.I)
HTML_ARTIK = re.compile(r"<script|<html|<div\b|<table\b|&nbsp;|mso-|\{mso", re.I)
RG_BASLIK = re.compile(r"RESM[ÎI] GAZETE:\s*(\d{2})[./](\d{2})[./](\d{4})\s*/\s*(\d+)")
TR_HARF = "A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû"

bulgular = []


def ekle(seviye, kod, mesaj, dosya="", oneri=""):
    bulgular.append({"seviye": seviye, "kod": kod, "dosya": dosya, "mesaj": mesaj, "oneri": oneri})


def git(*a, girdi=None):
    r = subprocess.run(["git", "-C", KOK, *a], capture_output=True, text=True, input=girdi)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()[:300]}")
    return r.stdout


def oku(yol):
    p = os.path.join(KOK, yol)
    if not os.path.exists(p):
        try:
            return git("show", f"HEAD:{yol}")
        except RuntimeError:
            return None
    with open(p, "rb") as f:
        b = f.read()
    try:
        return b.decode("utf-8")
    except UnicodeDecodeError:
        ekle("HATA", "kodlama", "Dosya UTF-8 değil (karakter kodlaması bozuk).", yol,
             "Kaynaktan yeniden alınmalı; HTML ise charset'e göre (windows-1254) çözülmeli.")
        return b.decode("utf-8", "replace")


def toplu_indir(yollar):
    """Kısmi klonda eksik blob'ları tek seferde indirip çalışma ağacına yazar."""
    yollar = [y for y in yollar if not os.path.exists(os.path.join(KOK, y))]
    for i in range(0, len(yollar), 500):
        parca = yollar[i:i + 500]
        try:
            git("checkout", "HEAD", "--pathspec-from-file=-", girdi="\n".join(parca) + "\n")
        except RuntimeError as e:
            ekle("BİLGİ", "indirme", f"{len(parca)} dosya çalışma ağacına alınamadı: {e}")


def is_gunu(g, ek_tatil):
    if g.weekday() >= 5 or (g.month, g.day) in SABIT_TATIL:
        return False
    return g.strftime("%d.%m.%Y") not in set(DINI_TATIL.get(str(g.year), []) + ek_tatil)


def ayir(metin):
    if "\n\n" in metin:
        b, g = metin.split("\n\n", 1)
    else:
        b, g = metin, ""
    return b.split("\n"), g


def on_bilgi(metin):
    """--- ile çevrili YAML benzeri ön bilgi."""
    m = re.match(r"---\n(.*?)\n---\n", metin, re.S)
    if not m:
        return {}, metin
    d = {}
    for s in m.group(1).split("\n"):
        if ":" in s:
            k, v = s.split(":", 1)
            d[k.strip()] = v.strip().strip('"')
    return d, metin[m.end():]


def norm(s):
    return re.sub(r"\s+", "", s or "")


def maskele(n):
    return n[:3] + "*" * (len(n) - 5) + n[-2:]


def tckn_gecerli(n):
    if len(n) != 11 or n[0] == "0":
        return False
    d = [int(c) for c in n]
    return ((sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10 == d[9]) and (sum(d[:10]) % 10 == d[10])


# ------------------------------------------------------------------ 1. commit'ler
def commitler(bas, bit):
    out = git("log", f"--since={bas.isoformat()}", f"--until={bit.isoformat()}", "--format=%H\t%aI\t%s")
    liste = []
    for s in out.strip().split("\n"):
        if not s:
            continue
        h, t, m = s.split("\t", 2)
        dosyalar = []
        for x in git("show", "--name-status", "--no-renames", "--format=", h).strip().split("\n"):
            if x:
                st, yol = x.split("\t", 1)
                dosyalar.append((st, yol))
        liste.append({"hash": h, "zaman": t, "mesaj": m, "dosyalar": dosyalar})
    return liste


def commit_kontrol(cs, gun, isgunu):
    gunluk = [c for c in cs if c["mesaj"].startswith("Günlük mevzuat güncellemesi")]
    if not gunluk:
        ekle("HATA", "gorev_calismadi",
             f"{gun:%d.%m.%Y} için 'Günlük mevzuat güncellemesi' commit'i yok: görev çalışmadı, yarıda kaldı ya da push edemedi.",
             oneri="Zamanlanmış görevin son çalışmasını (list_triggers → last_run) ve oturum özetini kontrol edin.")
    if len(gunluk) > 1:
        ekle("BİLGİ", "cift_calisma", f"Aynı gün {len(gunluk)} günlük güncelleme commit'i var (görev birden çok kez çalışmış).")
    for c in cs:
        m, d = c["mesaj"], c["dosyalar"]
        kisa = c["hash"][:7]
        icerik = [y for s, y in d if not ATLA.search(y)]
        if m.startswith("Günlük mevzuat") and not icerik:
            ekle("BİLGİ", "bos_commit", f"{kisa}: commit yalnızca durum/dizin dosyalarını değiştirmiş (yeni içerik yok).")
        r = re.search(r"RG (\d+) gün", m)
        if r:
            n = sum(1 for s, y in d if s == "A" and re.match(r"resmi-gazete/\d{4}/\d{2}/\d{8}\.md$", y))
            if n != int(r.group(1)):
                ekle("UYARI", "mesaj_tutarsiz", f"{kisa}: mesaj 'RG {r.group(1)} gün' diyor, eklenen RG gün dosyası {n}.")
        r = re.search(r"KAYSİS (\d+) yeni", m) or re.search(r"KAYSİS [\d.]+: (\d+) yeni", m)
        if r:
            n = sum(1 for s, y in d if s == "A" and re.match(r"sgk/kaysis/[^/]+/[^/]+\.txt$", y))
            if n != int(r.group(1)):
                ekle("UYARI", "mesaj_tutarsiz", f"{kisa}: mesaj KAYSİS {r.group(1)} yeni diyor, eklenen KAYSİS dosyası {n}.")
        r = re.search(r"GİB (\d+) kayıt", m)
        if r:
            n = sum(1 for s, y in d if re.match(r"gib/.+\.md$", y) and not ATLA.search(y))
            if n != int(r.group(1)):
                ekle("UYARI", "mesaj_tutarsiz", f"{kisa}: mesaj 'GİB {r.group(1)} kayıt' diyor, değişen GİB belge dosyası {n}.")
    return gunluk


def durum_kontrol(gun, isgunu):
    for yol in ("araclar/mevzuat/_durum.json", "gib/_durum.json"):
        t = oku(yol)
        if not t:
            continue
        try:
            d = json.loads(t)
        except ValueError:
            ekle("HATA", "durum_bozuk", "Durum dosyası JSON olarak okunamadı.", yol)
            continue
        if d.get("hata"):
            ekle("HATA", "betik_hatasi", f"Betik son çalışmasında {d['hata']} kayıtta hata bildirdi (kip: {d.get('kip', '-')}).", yol,
                 "Hata ayrıntısı betiğin çıktı JSON'undaki \"hata\" listesindedir; görev oturumundan veya betiği --kuru ile yeniden çalıştırarak bakın.")
        st = (d.get("son_tarama") or "")[:10]
        if isgunu and st and st != gun.isoformat():
            ekle("HATA", "tarama_yapilmadi", f"İş günü olduğu halde son tarama tarihi {st}.", yol)


# ------------------------------------------------------------------ 2. dosya denetimi
RG_DIZIN_ESKI = "resmi-gazete/dizin-2000-2021.csv"


def rg_eski_mi(yol):
    m = re.match(r"resmi-gazete/(\d{4})/", yol)
    return bool(m) and m.group(1) < "2022"


def rg_dizin(eski=False):
    """eski=True: 2000-2021 dizini de okunur (yalnızca o yılların dosyası denetlenecekse gerekir)."""
    sayi, basliklar = {}, {}
    for yol in ["resmi-gazete/dizin.csv"] + ([RG_DIZIN_ESKI] if eski else []):
        t = oku(yol) or ""
        for r in csv.DictReader(io.StringIO(t.lstrip("﻿"))):
            sayi.setdefault(r["tarih"], set()).add(r["sayi"])
            basliklar.setdefault(r["tarih"], []).append(r["madde"])
    return sayi, basliklar


def kelimeler(s):
    return {w for w in re.findall(rf"[{TR_HARF}0-9]{{4,}}", s.upper().replace("İ", "I").replace("I", "I"))}


def rg_capraz(yol, tarih, sayi, ad, yeni, rgs, rgb):
    if not tarih or not sayi:
        return
    try:
        g = datetime.datetime.strptime(tarih, "%d.%m.%Y").date()
    except ValueError:
        ekle("UYARI", "tarih_bicimi", f"Resmî Gazete tarihi okunamadı: {tarih}", yol)
        return
    if g < datetime.date(2022, 1, 1) or tarih not in rgs:
        return
    if sayi not in rgs[tarih]:
        ekle("KRİTİK", "rg_sayi_yanlis",
             f"Başlıkta RG {tarih} / {sayi} yazıyor; depodaki Resmî Gazete fihristine göre o günün sayısı {', '.join(sorted(rgs[tarih]))}.",
             yol, "Belgenin RG künyesi resmigazete.gov.tr'den kontrol edilip düzeltilmeli.")
    if yeni and ad:
        k = kelimeler(ad)
        en_iyi = max((len(k & kelimeler(b)) / max(1, len(k)) for b in rgb.get(tarih, [])), default=0)
        if k and en_iyi < 0.5:
            ekle("UYARI", "rg_baslik_yok", f"'{ad[:90]}' başlığı {tarih} tarihli RG fihristinde bulunamadı.", yol,
                 "RG tarihi veya başlık yanlış olabilir; resmî sayfadan kontrol edin.")


def ocr_kalite(govde):
    tok = govde.split()
    if len(tok) < 30:
        return 1.0
    iyi = sum(1 for t in tok if re.fullmatch(rf"[(\"'“]?[{TR_HARF}]+[.,;:)\"'”]?|[\d.,/%()-]+", t))
    return iyi / len(tok)


RESMI_YAYIN = re.compile(r"^(resmi-gazete|cumhurbaskanligi|kanunlar|tebligler|yonetmelikler|tuzukler|sgk|gib|kararlar)/")
resmi_kimlik = set()


def kisisel_veri(yol, metin):
    for m in re.finditer(r"(?<![\d.\-/])(\d{11})(?![\d.\-/])", metin):
        n = m.group(1)
        on = metin[max(0, m.start() - 40):m.start()]
        if tckn_gecerli(n) and not re.search(r"(?i)say[ıi]|no\b|e-|karar|esas|ilan|ihale|dosya|tel|faks|iban", on):
            if RESMI_YAYIN.match(yol):
                resmi_kimlik.add(yol)
                continue
            ekle("KRİTİK", "kisisel_veri", f"T.C. kimlik numarası olabilecek 11 haneli sayı ({maskele(n)}).", yol,
                 "Kişiye ait ise depodan çıkarılmalı (CLAUDE.md §6).")
    for m in re.finditer(r"(?i)(vergi kimlik|vkn|v\.k\.n)\D{0,15}(\d{10})(?!\d)", metin):
        if RESMI_YAYIN.match(yol):
            resmi_kimlik.add(yol)
            continue
        ekle("KRİTİK", "kisisel_veri", f"VKN olabilecek numara ({maskele(m.group(2))}).", yol,
             "Mükellefe ait ise depodan çıkarılmalı (CLAUDE.md §6).")


def dosya_denetle(yol, durum, rgs, rgb, cevrim):
    metin = oku(yol)
    if metin is None:
        ekle("HATA", "dosya_yok", "Commit'te geçen dosya depoda okunamadı.", yol)
        return
    if MOJIBAKE.search(metin):
        ekle("HATA", "kodlama", "Türkçe karakterler bozuk (ör. 'Ä±', 'Ã¼').", yol,
             "Kaynak yanlış karakter kodlamasıyla çözülmüş; doğru charset ile yeniden alınmalı.")
    if metin.count("�") > 3:
        ekle("UYARI", "kodlama", f"{metin.count(chr(0xfffd))} adet okunamayan karakter (�).", yol)
    if HATA_SAYFASI.search(metin[:3000]):
        ekle("HATA", "hata_sayfasi", "Belge yerine sitenin hata sayfası kaydedilmiş görünüyor.", yol,
             "Kaynaktan yeniden indirilmeli; KAYSİS'te 'Dosya Bulunamadı' ise kayıt dosyasız olarak işaretlenmeli.")
    kisisel_veri(yol, metin)
    ocr = "OCR İLE ÇEVRİLDİ" in metin
    on, govde_md = on_bilgi(metin)

    if yol.startswith("resmi-gazete/"):
        m = re.search(r"# Resmî Gazete — (\d{2}\.\d{2}\.\d{4}), Sayı (\d+)", metin)
        ad = os.path.basename(yol)[:8]
        if not m:
            ekle("HATA", "baslik_eksik", "RG dosyasında '# Resmî Gazete — GG.AA.YYYY, Sayı N' başlığı yok.", yol)
            return
        if m.group(1) != f"{ad[6:8]}.{ad[4:6]}.{ad[:4]}":
            ekle("KRİTİK", "rg_tarih", f"Dosya adı {ad} ama başlıktaki tarih {m.group(1)}.", yol)
        if m.group(1) in rgs and m.group(2) not in rgs[m.group(1)]:
            ekle("KRİTİK", "rg_sayi_yanlis", f"Başlıktaki sayı {m.group(2)}, dizin.csv'de {', '.join(rgs[m.group(1)])}.", yol)
        satir = len(re.findall(r"^\| (Asıl|[\d. ]*Mükerrer[^|]*) \|", metin, re.M))
        dz = len(rgb.get(m.group(1), []))
        if dz and satir and satir != dz:
            ekle("UYARI", "rg_fihrist", f"Fihristte {satir} satır var, dizin.csv'de o gün {dz} madde.", yol)
        if durum == "A" and cevrim is not None:
            cevrim.append(("rg", yol, m.group(1)))
        return

    if yol.startswith("gib/") and yol.endswith(".md"):
        if not on:
            return  # kanun maddesi gibi düz dosyalar
        for alan in ("tur", "baslik", "kaynak", "alindi"):
            if not on.get(alan):
                ekle("HATA", "baslik_eksik", f"Ön bilgide '{alan}' alanı yok/boş.", yol)
        if len(norm(govde_md)) < 150 and "Ekler" not in govde_md:
            ekle("UYARI", "metin_kisa", "Belge metni çok kısa (ek dosyada olabilir veya eksik çekilmiş).", yol)
        t, s = on.get("tarih", ""), on.get("sayi", "")
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t) and re.fullmatch(r"\d{5}", s) and on.get("tur") in ("Tebliğ", "Kanun", "Yönetmelik"):
            rg_capraz(yol, f"{t[8:]}.{t[5:7]}.{t[:4]}", s, on.get("baslik", ""), durum == "A", rgs, rgb)
        return

    if yol.startswith("kararlar/anayasa-mahkemesi/") and on:
        m = re.search(r"E(\d{4})-(\d+)_K(\d{4})-(\d+)", yol)
        if m and (on.get("esas_no") != f"{m.group(1)}/{m.group(2)}" or on.get("karar_no") != f"{m.group(3)}/{m.group(4)}"):
            ekle("KRİTİK", "aym_kunye", f"Dosya adı E.{m.group(1)}/{m.group(2)} K.{m.group(3)}/{m.group(4)}, ön bilgi "
                 f"E.{on.get('esas_no')} K.{on.get('karar_no')}.", yol)
        if len(norm(govde_md)) < 300:
            ekle("UYARI", "metin_kisa", "Karar metni çok kısa.", yol)
        return

    if not yol.endswith(".txt"):
        return
    bas, govde = ayir(metin)
    alan = {s.split(":", 1)[0].strip(): s.split(":", 1)[1].strip() for s in bas if ":" in s}
    if yol.startswith("sgk/kaysis/"):
        gerek = ("KAYNAK", "KURUM", "TÜR", "SAYI", "ADI", "ALINMA", "KONTROL")
    elif "KAYNAK" in alan:
        gerek = ("KAYNAK", "ADI", "TÜR", "ALINMA")
    else:
        return  # bölünmüş kanun maddeleri vb.
    for a in gerek:
        if not alan.get(a):
            ekle("HATA", "baslik_eksik", f"Başlıkta '{a}' satırı yok/boş.", yol)
    g = govde
    if ocr:
        g = govde.split("\n\n", 1)[-1]
        k = ocr_kalite(g)
        if k < 0.6:
            ekle("UYARI", "ocr_kalite", f"OCR metni düşük kaliteli (okunur kelime oranı %{k*100:.0f}).", yol,
                 "Rakam ve tarihler kaynak PDF görüntüsünden teyit edilmeden kullanılmamalı.")
    if len(norm(g)) < 200:
        ekle("HATA" if durum == "A" else "UYARI", "metin_kisa", f"Belge metni çok kısa ({len(norm(g))} karakter).", yol,
             "Metin çekilememiş veya taranmış PDF OCR'lanmamış olabilir.")
    if HTML_ARTIK.search(g):
        ekle("UYARI", "html_artigi", "Metinde HTML/Word biçim artıkları var.", yol)
    if yol.startswith("sgk/kaysis/"):
        if "tutmad" in alan.get("KONTROL", "").lower():
            ekle("UYARI", "kaysis_kontrol", f"Çift kontrol tutmadı: {alan.get('KONTROL')}", yol)
        m = re.search(r"(\d{2})/(\d{2})/(\d{4})", alan.get("ADI", ""))
        if m and not re.search(rf"{m.group(1)}[./]{m.group(2)}[./]{m.group(3)}", g):
            ekle("UYARI", "kaysis_tarih", f"Başlıktaki tarih ({m.group(0)}) belge metninde geçmiyor.", yol,
                 "Yanlış dosya eşleşmiş olabilir; KAYSİS'teki kayıtla karşılaştırın.")
    else:
        m = RG_BASLIK.search("\n".join(bas))
        if m:
            rg_capraz(yol, f"{m.group(1)}.{m.group(2)}.{m.group(3)}", m.group(4), alan.get("ADI", ""), durum == "A", rgs, rgb)
    if cevrim is not None and "mevzuat.gov.tr" in alan.get("KAYNAK", ""):
        cevrim.append(("mevzuat", yol, alan.get("KAYNAK"), alan.get("PDF SHA-256", ""), ocr, govde))


# ------------------------------------------------------------------ 3. dizin tutarlılığı
def dizin_kontrol(yeni_dosyalar, gun_metinleri):
    agac = set(git("ls-tree", "-r", "--name-only", "HEAD").split("\n"))
    t = oku("sgk/kaysis/dizin.csv") or ""
    satirlar = list(csv.DictReader(io.StringIO(t.lstrip("﻿"))))
    gorulen, listelenen = {}, set()
    for r in satirlar:
        y = "sgk/kaysis/" + r["dosya"]
        listelenen.add(y)
        if r["dosya"] and y not in agac:
            ekle("HATA", "dizin_dosya_yok", f"dizin.csv'deki dosya depoda yok: {r['dosya']}", "sgk/kaysis/dizin.csv")
        k = (r["kategori"], r["sayi"], r["kaynak"])
        if k in gorulen:
            ekle("UYARI", "dizin_mukerrer", f"Aynı kayıt iki kez: {r['kategori']} {r['sayi']}", "sgk/kaysis/dizin.csv")
        gorulen[k] = 1
    for y in agac:
        if re.match(r"sgk/kaysis/[^/]+/[^/]+\.txt$", y) and y not in listelenen:
            ekle("UYARI", "dizinde_yok", "KAYSİS dosyası dizin.csv'de yok.", y)
    # GUNLUK-mevzuat.md'de bugün anılan dosyalar
    for metin in gun_metinleri:
        for y in re.findall(r"`([^`]+\.(?:txt|md))`|`(kanunlar/[^`]+)`", metin):
            y = y[0] or y[1]
            if y not in agac and not any(a.startswith(y.rstrip("/") + "/") for a in agac if a.startswith(y.split("/")[0])):
                ekle("HATA", "gunluk_dosya_yok", f"GUNLUK-mevzuat.md'de anılan dosya depoda yok: {y}", "GUNLUK-mevzuat.md")
    # "(N kayıt)" yazan README'ler
    for y in sorted({os.path.dirname(x) for x in yeni_dosyalar}):
        r = oku(f"{y}/README.md") if y else None
        m = re.search(r"\(([\d.]+) kayıt\)", r or "")
        if not m:
            continue
        n = int(m.group(1).replace(".", ""))
        dogrudan = sum(1 for a in agac if os.path.dirname(a) == y and not ATLA.search(a))
        alt = sum(1 for a in agac if a.startswith(y + "/") and not ATLA.search(a))
        if n not in (dogrudan, alt):
            ekle("UYARI", "readme_sayi", f"README '{n} kayıt' diyor; klasörde {dogrudan} dosya var.", f"{y}/README.md")


# ------------------------------------------------------------------ 4. resmî siteyle karşılaştırma
def cevrimici_kontrol(isler, sinir, gun):
    import importlib
    importlib.invalidate_caches()
    for k in list(sys.path_importer_cache):
        if k.startswith(KOK):
            del sys.path_importer_cache[k]
    try:
        import mevzuat_tara as mt
        import rg_cek as rg
    except Exception as e:  # bağımlılık eksik
        ekle("BİLGİ", "cevrimici_yok", f"Çevrimiçi kontrol yapılamadı (modül yüklenemedi: {e}).")
        return 0
    random.seed(gun.isoformat())
    rgler = [i for i in isler if i[0] == "rg"]
    mv = [i for i in isler if i[0] == "mevzuat"]
    if len(mv) > sinir:
        mv = random.sample(mv, sinir)
    yapilan = 0
    for _, yol, tarih in rgler[:7]:
        g = datetime.datetime.strptime(tarih, "%d.%m.%Y").date()
        url = f"{rg.SITE}/{g:%Y/%m/%Y%m%d}.htm"
        try:
            st, b = rg.getir(url)
        except Exception as e:
            ekle("BİLGİ", "dogrulanamadi", f"Resmî Gazete sayfası açılamadı: {e}", yol)
            continue
        if st != 200:
            continue
        sayi, maddeler, _ = rg.fihrist_coz(rg.coz(b), f"{rg.SITE}/{g:%Y/%m}", f"{g:%Y%m%d}")
        depo = oku(yol) or ""
        eksik = [m["ad"] for m in maddeler if rg.tek(m["ad"])[:60] not in rg.tek(depo)]
        if eksik:
            ekle("HATA", "rg_eksik_madde", f"Resmî sitede olup depodaki RG dosyasında olmayan {len(eksik)} madde: "
                 + "; ".join(e[:70] for e in eksik[:5]), yol, "rg_cek.py ile o gün yeniden çekilmeli.")
        if sayi and f"Sayı {sayi}" not in depo:
            ekle("KRİTİK", "rg_sayi_yanlis", f"Resmî sitede sayı {sayi}; depodaki dosyada farklı.", yol)
        yapilan += 1
    for _, yol, kaynak, sha, ocr, govde in mv:
        try:
            if kaynak.lower().endswith(".pdf"):
                veri = mt.getir(kaynak, ikili=True)
                if sha and hashlib.sha256(veri).hexdigest() != sha:
                    ekle("UYARI", "kaynak_degisti", "Resmî sitedeki PDF depodakiyle aynı değil (yeni sürüm yayımlanmış olabilir).", yol,
                         "mevzuat_tara.py bir sonraki taramada güncellemeli; güncellemiyorsa betik hatası.")
            else:
                m = re.search(r"MevzuatNo=(\d+)&MevzuatTur=(\d+)&MevzuatTertip=(\d+)", kaynak)
                if not m or ocr:
                    continue
                site = mt.html_metin(mt.getir(mt.iframe_url(m.group(2), m.group(1), m.group(3))))
                a, b = norm(site), norm(govde)
                if a != b:
                    oran = difflib.SequenceMatcher(None, site.split("\n"), govde.split("\n"), autojunk=False).ratio()
                    sev = "KRİTİK" if oran < 0.9 else "UYARI"
                    ekle(sev, "metin_farkli", f"Depodaki metin resmî siteden farklı (satır benzerliği %{oran*100:.1f}, "
                         f"karakter farkı {len(a) - len(b):+d}).", yol,
                         "Site güncellenmiş olabilir (sonraki taramada düzelmeli) ya da metin hatalı/eksik çekilmiş.")
            yapilan += 1
        except Exception as e:
            ekle("BİLGİ", "dogrulanamadi", f"Resmî siteden alınamadı: {str(e)[:120]}", yol)
    return yapilan


def rg_bosluk(gun, rgs):
    """Son 7 günde depoda olmayan RG günleri (sitede yayım varsa HATA)."""
    try:
        import rg_cek as rg
    except Exception:
        return
    for i in range(7):
        g = gun - datetime.timedelta(days=i)
        yol = f"resmi-gazete/{g:%Y/%m/%Y%m%d}.md"
        if g.strftime("%d.%m.%Y") in rgs:
            continue
        try:
            st, _ = rg.getir(f"{rg.SITE}/{g:%Y/%m/%Y%m%d}.htm", deneme=2)
        except Exception:
            continue
        if st == 200:
            ekle("HATA", "rg_gun_eksik", f"{g:%d.%m.%Y} Resmî Gazetesi yayımlanmış ama depoda yok.", yol,
                 "rg_cek.py --eksik 7 bu günü almalıydı; bir sonraki çalıştırmada alınmazsa betik hatası.")


# ------------------------------------------------------------------ ana akış
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tarih")
    ap.add_argument("--gun", type=int, default=1)
    ap.add_argument("--cevrimici", type=int, default=40)
    ap.add_argument("--tatil", action="append", default=[], help="Ek resmî tatil günü (GG.AA.YYYY)")
    ap.add_argument("--rapor")
    ap.add_argument("--ornek-ocr", type=int, default=300, help="OCR commit'lerinden denetlenecek en çok dosya")
    a = ap.parse_args()
    gun = (datetime.datetime.strptime(a.tarih, "%d.%m.%Y").date() if a.tarih else datetime.datetime.now(TZ).date())
    bas = datetime.datetime.combine(gun - datetime.timedelta(days=a.gun - 1), datetime.time(0), TZ)
    bit = datetime.datetime.combine(gun + datetime.timedelta(days=1), datetime.time(0), TZ)
    isgunu = is_gunu(gun, a.tatil)

    cs = commitler(bas, bit)
    commit_kontrol(cs, gun, isgunu)

    # denetlenecek dosyalar: OCR ve toplu arşiv commit'lerinden örneklem, diğerlerinin tamamı
    random.seed(gun.isoformat())
    hedef, ocr_toplam = {}, 0
    for c in cs:
        dd = [(s, y) for s, y in c["dosyalar"] if s in ("A", "M") and not ATLA.search(y)]
        if c["mesaj"].startswith(("OCR", "Resmî Gazete arşivi")):
            ocr_toplam += len(dd)
            dd = random.sample(dd, min(len(dd), a.ornek_ocr))
        for s, y in dd:
            hedef[y] = "A" if s == "A" or hedef.get(y) == "A" else "M"
    rg_eski = any(rg_eski_mi(y) for y in hedef)
    toplu_indir(list(hedef) + ([RG_DIZIN_ESKI] if rg_eski else []) + ["resmi-gazete/dizin.csv", "sgk/kaysis/dizin.csv", "GUNLUK-mevzuat.md",
                               "araclar/mevzuat/_durum.json", "gib/_durum.json",
                               "araclar/mevzuat/mevzuat_tara.py", "araclar/rg/rg_cek.py"])
    durum_kontrol(gun, isgunu)
    rgs, rgb = rg_dizin(rg_eski)
    cevrim = [] if a.cevrimici else None
    for y, s in sorted(hedef.items()):
        dosya_denetle(y, s, rgs, rgb, cevrim)

    gm = oku("GUNLUK-mevzuat.md") or ""
    gun_metinleri = [m.group(0) for m in re.finditer(rf"^## {gun:%d\.%m\.%Y}.*?(?=^## |\Z)", gm, re.M | re.S)]
    dizin_kontrol(list(hedef), gun_metinleri)

    if resmi_kimlik:
        ekle("BİLGİ", "resmi_kimlik_no", f"{len(resmi_kimlik)} resmî yayında (RG, CB kararı vb.) kimlik/vergi numarası geçiyor "
             "(ör. malvarlığı dondurma kararları). Bunlar resmî yayının kendisidir, müşteri verisi değildir.")
    yapilan = 0
    if a.cevrimici:
        yapilan = cevrimici_kontrol(cevrim, a.cevrimici, gun)
        rg_bosluk(gun, rgs)

    sira = {"KRİTİK": 0, "HATA": 1, "UYARI": 2, "BİLGİ": 3}
    bulgular.sort(key=lambda b: (sira[b["seviye"]], b["kod"], b["dosya"]))
    say = {k: sum(1 for b in bulgular if b["seviye"] == k) for k in sira}
    ozet = {"tarih": gun.strftime("%d.%m.%Y"), "is_gunu": isgunu, "commit": len(cs),
            "commitler": [f"{c['hash'][:7]} {c['zaman'][11:16]} {c['mesaj'][:100]}" for c in cs],
            "denetlenen_dosya": len(hedef), "ocr_degisen": ocr_toplam, "cevrimici_karsilastirilan": yapilan,
            "kritik": say["KRİTİK"], "hata": say["HATA"], "uyari": say["UYARI"], "bilgi": say["BİLGİ"],
            "bulgular": bulgular}
    if a.rapor:
        with open(a.rapor, "w", encoding="utf-8") as f:
            f.write(f"# Mevzuat taraması denetimi — {ozet['tarih']}\n\n")
            f.write(f"İş günü: {'evet' if isgunu else 'hayır'} · commit: {len(cs)} · denetlenen dosya: {len(hedef)} "
                    f"(OCR commit'lerinde değişen {ocr_toplam} dosyadan en çok {a.ornek_ocr} örnek) · "
                    f"resmî siteyle karşılaştırılan: {yapilan}\n\n")
            f.write(f"**KRİTİK {say['KRİTİK']} · HATA {say['HATA']} · UYARI {say['UYARI']} · BİLGİ {say['BİLGİ']}**\n\n")
            f.write("## Commit'ler\n\n" + "".join(f"- {x}\n" for x in ozet["commitler"]) + "\n")
            for sev in sira:
                bb = [b for b in bulgular if b["seviye"] == sev]
                if not bb:
                    continue
                f.write(f"## {sev} ({len(bb)})\n\n| Kod | Dosya | Bulgu | Öneri |\n|---|---|---|---|\n")
                for b in bb[:200]:
                    f.write(f"| {b['kod']} | `{b['dosya']}` | {b['mesaj'].replace('|', '/')} | {b['oneri'].replace('|', '/')} |\n")
                if len(bb) > 200:
                    f.write(f"\n… ve {len(bb) - 200} bulgu daha.\n")
                f.write("\n")
    print(json.dumps(ozet, ensure_ascii=False))


if __name__ == "__main__":
    main()
