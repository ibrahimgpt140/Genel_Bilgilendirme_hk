#!/usr/bin/env python3
"""Gün sonu çalışma raporu: o gün yapılan araştırma ve işleri 1 sayfalık Word (.docx) olarak yazar.

Girdi JSON:
{
  "tarih": "01.12.2026",
  "ozet": "2-3 cümlelik genel özet",
  "isler": [{"konu": "...", "yapilan": "...", "sonuc": "..."}],      # en çok 8 satır
  "bulgular": ["Doğrulanan önemli bilgi (dayanağıyla)", "..."],       # en çok 4 madde
  "acik": ["Bekleyen iş / ertesi gün", "..."]                          # en çok 3 madde
}
Kurallar: mükellef adı/unvanı, VKN/TCKN, adres, kişi adları yazılmaz ("Mükellef A", "ofis çalışanı" gibi).
Kullanım: python3 araclar/rapor/gun_sonu_rapor.py girdi.json cikti.docx
Çıktıdan sonra sayfa sayısını kontrol edin (soffice ile PDF'e çevirip pdfinfo); 1 sayfayı aşarsa metni kısaltın,
yazı boyutunu küçültmeyin.
"""
import json, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
LACIVERT = RGBColor(0x0B, 0x3A, 0x63)


def run(p, metin, boyut=11, kalin=False, renk=None, italik=False):
    r = p.add_run(metin); r.font.name = FONT; r.font.size = Pt(boyut); r.bold = kalin; r.italic = italik
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    if renk:
        r.font.color.rgb = renk
    return r


def par(doc, metin="", boyut=11, kalin=False, hiza=None, renk=None, once=0, sonra=3, italik=False, stil=None):
    p = doc.add_paragraph(style=stil) if stil else doc.add_paragraph()
    p.paragraph_format.space_before = Pt(once); p.paragraph_format.space_after = Pt(sonra)
    p.paragraph_format.line_spacing = 1.0
    if hiza is not None:
        p.alignment = hiza
    if metin:
        run(p, metin, boyut, kalin, renk, italik)
    return p


def hucre(c, metin, kalin=False):
    c.text = ""
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
    run(p, metin, 11, kalin)


def main(girdi, cikti):
    v = json.load(open(girdi, encoding="utf-8"))
    doc = Document()
    s = doc.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21.0)
    s.top_margin = s.bottom_margin = Cm(1.8); s.left_margin = s.right_margin = Cm(2.0)
    st = doc.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    par(doc, "HALİÇ GLOBAL YEMİNLİ MALİ MÜŞAVİRLİK A.Ş.", 11, True, WD_ALIGN_PARAGRAPH.CENTER, LACIVERT, sonra=0)
    par(doc, "GÜNLÜK ÇALIŞMA RAPORU", 13, True, WD_ALIGN_PARAGRAPH.CENTER, LACIVERT, sonra=0)
    par(doc, f"{v['tarih']} · Mevzuat, araştırma ve kayıt çalışmaları", 11, False, WD_ALIGN_PARAGRAPH.CENTER, italik=True, sonra=8)

    par(doc, "Özet", 12, True, renk=LACIVERT, sonra=2)
    p = par(doc, v["ozet"], 11, sonra=6); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    if v.get("isler"):
        par(doc, "Yapılan İşler", 12, True, renk=LACIVERT, sonra=2)
        t = doc.add_table(rows=1, cols=3); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for c, b in zip(t.rows[0].cells, ["Konu", "Yapılan", "Sonuç / Çıktı"]):
            hucre(c, b, True)
        for i in v["isler"][:8]:
            r = t.add_row().cells
            hucre(r[0], i["konu"]); hucre(r[1], i["yapilan"]); hucre(r[2], i["sonuc"])
        t.autofit = False
        genislik = (Cm(3.4), Cm(8.4), Cm(5.2))
        for col, w in zip(t.columns, genislik):
            col.width = w
        for row in t.rows:
            for c, w in zip(row.cells, genislik):
                c.width = w
        par(doc, "", sonra=2)

    if v.get("bulgular"):
        par(doc, "Doğrulanan Önemli Bilgiler", 12, True, renk=LACIVERT, sonra=2)
        for b in v["bulgular"][:4]:
            p = par(doc, stil="List Bullet", sonra=1); run(p, b)

    if v.get("acik"):
        par(doc, "Bekleyen İşler", 12, True, renk=LACIVERT, once=4, sonra=2)
        for b in v["acik"][:3]:
            p = par(doc, stil="List Bullet", sonra=1); run(p, b)

    par(doc, "Mükellef ve kişi bilgileri anonimleştirilmiştir. Mevzuat bilgileri resmî kaynaklardan (gov.tr) doğrulanmıştır.",
        9, italik=True, once=6, sonra=0)
    doc.save(cikti)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
