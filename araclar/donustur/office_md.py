#!/usr/bin/env python3
"""Depodaki Word, Excel ve PowerPoint dosyalarını aranabilir Markdown'a çevirir (yanına <dosya>.md).

- .docx / .pptx : Microsoft MarkItDown (pip install 'markitdown[docx,pptx,xls,xlsx]')
- .doc / .ppt   : önce LibreOffice ile .docx/.pptx'e çevrilir, sonra MarkItDown
- .xls / .xlsx  : her sayfa okunur; sayılar hücre biçimine göre Excel'de görünen şekilde ve Türkçe yazımla
                  (binlik ayırıcı nokta, ondalık virgül) yazılır; tamamen boş satır ve sütunlar atılır.
Çıktının başına kaynak dosya ve dönüştürme notu yazılır. Danıştay kararları (kararlar/danistay) dışarıda bırakılır.

Kullanım: python3 araclar/donustur/office_md.py [--yeniden] [--yol tebligler]
Son satır JSON özet.
"""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile, time

KOK = pathlib.Path(__file__).resolve().parents[2]
UZANTI = {".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx"}


def soffice_cevir(yol, hedef_uzanti, d):
    subprocess.run(["soffice", "--headless", "--convert-to", hedef_uzanti, "--outdir", d, str(yol)],
                   capture_output=True, timeout=180)
    out = pathlib.Path(d) / (yol.stem + "." + hedef_uzanti)
    if not out.exists():
        raise RuntimeError("LibreOffice dönüştüremedi")
    return out


def markitdown_metin(yol):
    from markitdown import MarkItDown
    return MarkItDown(enable_plugins=False).convert(str(yol)).text_content


def bicimle(v, fmt):
    """Hücre değerini Excel'deki görünen biçimine yakın, Türkçe yazımla döndürür."""
    if v is None:
        return ""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return str(v).replace("\n", " ").replace("|", "/").strip()
    f = (fmt or "General").split(";")[0]
    yuzde = "%" in f
    if yuzde:
        v = v * 100
    if f == "General" and not yuzde:
        t = repr(float(v)) if isinstance(v, float) else str(v)
        if t.endswith(".0"):
            t = t[:-2]
        return t.replace(".", ",")
    # Excel biçim kodunda "." ondalık, "," binlik ayırıcıdır
    kod = re.sub(r'"[^"]*"|\\.|\[[^\]]*\]', "", f)
    m = re.search(r"\.([0#]+)", kod)
    ondalik = len(m.group(1)) if m else 0
    binlik = "," in kod
    t = f"{v:,.{ondalik}f}" if binlik else f"{v:.{ondalik}f}"
    t = t.replace(",", "X").replace(".", ",").replace("X", ".")
    return ("%" + t) if yuzde else t


def tablo_md(ad, satirlar):
    satirlar = [r for r in satirlar if any(x for x in r)]
    if not satirlar:
        return ""
    dolu = [i for i in range(max(len(r) for r in satirlar)) if any(i < len(r) and r[i] for r in satirlar)]
    satirlar = [[(r[i] if i < len(r) else "") for i in dolu] for r in satirlar]
    n = len(dolu)
    t = ["| " + " | ".join(f"S{i + 1}" for i in range(n)) + " |", "|" + "---|" * n]
    t += ["| " + " | ".join(r) + " |" for r in satirlar]
    return f"## Sayfa: {ad}\n\n" + "\n".join(t)


def excel_metin(yol):
    parcalar = []
    if yol.suffix.lower() == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(yol, data_only=True, read_only=False)
        for ws in wb.worksheets:
            parcalar.append(tablo_md(ws.title, [[bicimle(c.value, c.number_format) for c in row] for row in ws.iter_rows()]))
    else:
        import xlrd
        try:
            wb = xlrd.open_workbook(str(yol), formatting_info=True)
            fmt = lambda sh, r, c: wb.format_map[wb.xf_list[sh.cell_xf_index(r, c)].format_key].format_str
        except Exception:
            wb = xlrd.open_workbook(str(yol)); fmt = lambda sh, r, c: "General"
        for sh in wb.sheets():
            rows = []
            for r in range(sh.nrows):
                row = []
                for c in range(sh.ncols):
                    cell = sh.cell(r, c)
                    v = cell.value if cell.ctype not in (0, 6) else None
                    if cell.ctype == 3:  # tarih
                        try:
                            v = xlrd.xldate.xldate_as_datetime(cell.value, wb.datemode).strftime("%d.%m.%Y")
                        except Exception:
                            pass
                    row.append(bicimle(v, fmt(sh, r, c) if cell.ctype == 2 else "General"))
                rows.append(row)
            parcalar.append(tablo_md(sh.name, rows))
    return "\n\n".join(x for x in parcalar if x)


def cevir(yol):
    uz = yol.suffix.lower()
    if uz in (".xls", ".xlsx"):
        return excel_metin(yol), "openpyxl/xlrd (hücre biçimine göre, boş satır/sütunlar atıldı)"
    with tempfile.TemporaryDirectory() as d:
        kaynak = yol
        if uz == ".doc":
            kaynak = soffice_cevir(yol, "docx", d)
        elif uz == ".ppt":
            kaynak = soffice_cevir(yol, "pptx", d)
        try:
            return markitdown_metin(kaynak), "MarkItDown" + (" (LibreOffice ile ön dönüştürme)" if kaynak != yol else "")
        except Exception:
            if uz not in (".doc", ".ppt"):
                raise
            html = soffice_cevir(yol, "html", d)  # yedek yol: LibreOffice HTML çıktısı
            return markitdown_metin(html), "MarkItDown (LibreOffice HTML ön dönüştürme)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yeniden", action="store_true"); ap.add_argument("--yol", action="append")
    a = ap.parse_args()
    kokler = [KOK / y for y in a.yol] if a.yol else [KOK]
    dosyalar = sorted(p for k in kokler for p in k.rglob("*") if p.suffix.lower() in UZANTI and p.is_file()
                      and not p.relative_to(KOK).as_posix().startswith(("kararlar/danistay", ".git", "araclar")))
    ok, atla, hata, t0 = 0, 0, [], time.time()
    for p in dosyalar:
        hedef = p.with_name(p.name + ".md")
        if hedef.exists() and not a.yeniden and hedef.stat().st_mtime >= p.stat().st_mtime:
            atla += 1; continue
        try:
            metin, arac = cevir(p)
            if len(metin.strip()) < 20:
                raise RuntimeError("boş çıktı")
            r = p.relative_to(KOK).as_posix()
            hedef.write_text(f"KAYNAK DOSYA: {r}\nDÖNÜŞTÜRME: {arac}, {time.strftime('%d.%m.%Y')}. "
                             f"Biçim ve sayılar için kaynak dosyaya bakınız.\n\n{metin.strip()}\n", encoding="utf-8")
            ok += 1
        except Exception as e:
            hata.append({"dosya": p.relative_to(KOK).as_posix(), "hata": str(e)[:150]})
    print(json.dumps({"dosya": len(dosyalar), "cevrilen": ok, "atlanan": atla, "hata": hata, "sure_sn": int(time.time() - t0)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
