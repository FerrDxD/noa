"""Tes edge case untuk convert-docx-to-md.py - jalankan: python test-edge-cases.py
Semua file uji dibuat di temp; tidak menyentuh naskah mana pun. Exit 0 = semua lulus."""
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).parent / "convert-docx-to-md.py"
NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{%s}" % NS
FAILS = []


def run(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


with tempfile.TemporaryDirectory() as td:
    TMP = Path(td)

    # 1) .doc lama (signature OLE2) -> exit 2, pesan TOLAK
    doc = TMP / "old.doc"
    doc.write_bytes(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\x00" * 32)
    rc, out = run(str(doc))
    check("legacy .doc ditolak (exit 2)", rc == 2 and "TOLAK" in out)

    # 2) zip rusak (signature PK tapi isi acak) -> exit 1
    bad = TMP / "bad.docx"
    bad.write_bytes(b"PK\x03\x04" + b"\x00" * 20)
    rc, out = run(str(bad))
    check("corrupt ditolak (exit 1)", rc == 1 and "ERROR" in out)

    # 3) docx kaya: heading + tabel + page break + footnote + gambar
    document_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="{NS}">
 <w:body>
  <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Judul Bab Satu</w:t></w:r></w:p>
  <w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr><w:r><w:t>Sub Judul</w:t></w:r></w:p>
  <w:p><w:r><w:t>Paragraf biasa satu.</w:t></w:r></w:p>
  <w:p><w:r><w:footnoteReference w:id="1"/></w:r></w:p>
  <w:p><w:r><w:t>Sebelum tabel.</w:t></w:r><w:br w:type="page"/><w:r><w:t>Sesudah page break.</w:t></w:r></w:p>
  <w:tbl>
   <w:tr><w:tc><w:p><w:r><w:t>A</w:t></w:r></w:p></w:tc><w:tc><w:p><w:r><w:t>B</w:t></w:r></w:p></w:tc></w:tr>
   <w:tr><w:tc><w:p><w:r><w:t>C</w:t></w:r></w:p></w:tc><w:tc><w:p><w:r><w:t>D</w:t></w:r></w:p></w:tc></w:tr>
  </w:tbl>
  <w:p><w:pPr><w:pStyle w:val="Heading3"/></w:pPr><w:r><w:t>Level Tiga</w:t></w:r></w:p>
  <w:p><w:r><w:drawing><wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"/></w:drawing></w:r></w:p>
 </w:body>
</w:document>'''
    styles_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="{NS}">
 <w:style w:styleId="Heading1"><w:name w:val="heading 1"/></w:style>
 <w:style w:styleId="Heading2"><w:name w:val="heading 2"/></w:style>
 <w:style w:styleId="Heading3"><w:name w:val="heading 3"/></w:style>
</w:styles>'''
    ct_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="xml" ContentType="application/xml"/>
</Types>'''
    rich = TMP / "rich.docx"
    with zipfile.ZipFile(rich, "w") as z:
        z.writestr("[Content_Types].xml", ct_xml)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/styles.xml", styles_xml)
    rc, out = run(str(rich), "--out", str(TMP / "richout"))
    md = (TMP / "richout" / "rich.md").read_text(encoding="utf-8")
    check("rich exit 0", rc == 0)
    check("heading #/##/###", md.startswith("# Judul Bab Satu")
          and "## Sub Judul" in md and "### Level Tiga" in md)
    check("tabel jadi markdown", "| A | B |" in md and "| --- | --- |" in md)
    check("teks sebelum/sesudah page break utuh",
          "Sebelum tabel." in md and "Sesudah page break." in md)
    check("tidak mengarang --- dari page break",
          "---" not in md.replace("| --- | --- |", ""))
    for w in ["tabel", "page break", "footnote", "gambar"]:
        check(f"warn: {w}", w in out)

    # 4) bentrok nama keluaran via --out
    a, b = TMP / "a", TMP / "b"
    a.mkdir(); b.mkdir()
    for d in (a, b):
        with zipfile.ZipFile(d / "same.docx", "w") as z:
            z.writestr("[Content_Types].xml", ct_xml)
            z.writestr("word/document.xml", document_xml)
            z.writestr("word/styles.xml", styles_xml)
    rc, out = run(str(a / "same.docx"), str(b / "same.docx"),
                  "--out", str(TMP / "collide"))
    check("bentrok nama ditolak (exit 1)", rc == 1 and "bentrok" in out)

print()
if FAILS:
    print("GAGAL:", FAILS)
    sys.exit(1)
print("Semua tes lulus.")
