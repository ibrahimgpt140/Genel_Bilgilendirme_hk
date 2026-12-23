#!/usr/bin/env python3
"""Günlük mevzuat raporunu Word (.docx) olarak üretir (Times New Roman 12, A4).

Girdi JSON (örnek: araclar/rapor/ornek.json):
{
  "tarih": "02.12.2026",
  "taranan": "RG 30.11.2026/33446 – 02.12.2026/33448; GİB; mevzuat.gov.tr",
  "one_cikanlar": [
    {"baslik": "...", "ozet": "Ne değişti (kaynak metinden, kendi cümlelerimizle)",
     "etkilenen": ["İşveren", "İşçi", "Mükellef/Müşteri"], "yururluk": "01.01.2027",
     "yapilacak": "Müşteriye/işverene düşen iş (varsa)", "dayanak": "RG 01.12.2026/33447 – Karar Sayısı 12050",
     "baglanti": "https://www.resmigazete.gov.tr/eskiler/..."}
  ],
  "diger": [{"baslik": "...", "dayanak": "...", "baglanti": "..."}],
  "depo": ["GİB: 12 yeni özelge", "mevzuat.gov.tr: 3 değişen tebliğ"],
  "uyarilar": ["Tamamlanamayan iş (kırmızı yazılır; yoksa alan boş bırakılır)"],
  "notlar": ["OCR ile okunan metinlerde rakamlar kaynak PDF'ten teyit edilmiştir."]
}
Kullanım: python3 araclar/rapor/gunluk_rapor.py girdi.json cikti.docx
"""
import json, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
LACIVERT = RGBColor(0x0B, 0x3A, 0x63)
KIRMIZI = RGBColor(0xC0, 0x00, 0x00)


def yazi_tipi(run, boyut=12, kalin=False, renk=None, italik=False):
    run.font.name = FONT; run.font.size = Pt(boyut); run.bold = kalin; run.italic = italik
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    if renk:
        run.font.color.rgb = renk


def paragraf(doc, metin="", boyut=12, kalin=False, hizala=None, renk=None, once=0, sonra=6, italik=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(once); p.paragraph_format.space_after = Pt(sonra)
    if hizala:
        p.alignment = hizala
    if metin:
        yazi_tipi(p.add_run(metin), boyut, kalin, renk, italik)
    return p


def etiketli(doc, etiket, metin):
    p = paragraf(doc, sonra=2)
    p.paragraph_format.left_indent = Cm(0.6)
    yazi_tipi(p.add_run(etiket + ": "), kalin=True)
    yazi_tipi(p.add_run(metin))


def baglanti(paragraf_, url, metin):
    r_id = paragraf_.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), r_id)
    r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    f = OxmlElement("w:rFonts"); f.set(qn("w:ascii"), FONT); f.set(qn("w:hAnsi"), FONT); rpr.append(f)
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1F4E99"); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "22"); rpr.append(sz)
    r.append(rpr); t = OxmlElement("w:t"); t.text = metin; r.append(t); h.append(r)
    paragraf_._p.append(h)


def hucre(c, metin, kalin=False, boyut=10):
    c.text = ""
    yazi_tipi(c.paragraphs[0].add_run(metin), boyut, kalin)


def main(girdi, cikti):
    v = json.load(open(girdi, encoding="utf-8"))
    doc = Document()
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0)
        s.top_margin = s.bottom_margin = Cm(2.0); s.left_margin = s.right_margin = Cm(2.2)
    st = doc.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    paragraf(doc, "HALİÇ GLOBAL YEMİNLİ MALİ MÜŞAVİRLİK A.Ş.", 12, True, WD_ALIGN_PARAGRAPH.CENTER, LACIVERT, sonra=0)
    paragraf(doc, "GÜNLÜK MEVZUAT RAPORU", 14, True, WD_ALIGN_PARAGRAPH.CENTER, LACIVERT, sonra=0)
    paragraf(doc, v["tarih"], 12, False, WD_ALIGN_PARAGRAPH.CENTER, sonra=4)
    if v.get("taranan"):
        paragraf(doc, "Taranan: " + v["taranan"], 10, False, WD_ALIGN_PARAGRAPH.CENTER, italik=True, sonra=12)

    for u in v.get("uyarilar") or []:
        paragraf(doc, "DİKKAT: " + u, 12, True, renk=KIRMIZI)

    paragraf(doc, "1. Öne Çıkan Gelişmeler", 13, True, renk=LACIVERT, once=6)
    oc = v.get("one_cikanlar") or []
    if not oc:
        paragraf(doc, "Bugün işçi, işveren veya mükellefleri doğrudan etkileyen yeni bir düzenleme tespit edilmemiştir.")
    for i, m in enumerate(oc, 1):
        paragraf(doc, f"1.{i}. {m['baslik']}", 12, True, once=6, sonra=3)
        etiketli(doc, "Özü", m["ozet"])
        if m.get("etkilenen"):
            etiketli(doc, "Kimi etkiler", ", ".join(m["etkilenen"]))
        if m.get("yururluk"):
            etiketli(doc, "Yürürlük", m["yururluk"])
        if m.get("yapilacak"):
            etiketli(doc, "Yapılması gereken", m["yapilacak"])
        p = paragraf(doc, sonra=4); p.paragraph_format.left_indent = Cm(0.6)
        yazi_tipi(p.add_run("Dayanak: "), kalin=True); yazi_tipi(p.add_run(m.get("dayanak", "") + " "))
        if m.get("baglanti"):
            baglanti(p, m["baglanti"], "(resmî metin)")

    if v.get("diger"):
        paragraf(doc, "2. Diğer Düzenlemeler", 13, True, renk=LACIVERT, once=10)
        for m in v["diger"]:
            p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2)
            yazi_tipi(p.add_run(m["baslik"] + (f" — {m['dayanak']} " if m.get("dayanak") else " ")))
            if m.get("baglanti"):
                baglanti(p, m["baglanti"], "(metin)")

    if v.get("depo"):
        paragraf(doc, "3. Mevzuat Bankası Güncellemeleri", 13, True, renk=LACIVERT, once=10)
        for x in v["depo"]:
            p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2); yazi_tipi(p.add_run(x))

    kaynaklar = [m for m in oc + (v.get("diger") or []) if m.get("dayanak")]
    if kaynaklar:
        paragraf(doc, "4. Dayanaklar", 13, True, renk=LACIVERT, once=10)
        t = doc.add_table(rows=1, cols=3); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for c, b in zip(t.rows[0].cells, ["Düzenleme", "Dayanak", "Kaynak"]):
            hucre(c, b, True)
        for m in kaynaklar:
            r = t.add_row().cells
            hucre(r[0], m["baslik"]); hucre(r[1], m.get("dayanak", "")); hucre(r[2], m.get("baglanti", ""))
        for row in t.rows:
            for c, w in zip(row.cells, (Cm(6.5), Cm(4.5), Cm(5.6))):
                c.width = w

    paragraf(doc, "", sonra=6)
    for n in (v.get("notlar") or []) + [
            "Bu rapor yalnızca resmî kaynaklardan (resmigazete.gov.tr, gib.gov.tr, mevzuat.gov.tr) derlenmiştir; "
            "uygulama öncesinde ilgili resmî metin esas alınmalıdır."]:
        paragraf(doc, n, 10, italik=True, sonra=2)
    doc.save(cikti)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
