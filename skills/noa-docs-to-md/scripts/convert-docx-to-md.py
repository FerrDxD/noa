#!/usr/bin/env python3
"""Konverter naskah .docx ke Markdown. Hanya standard library Python, tanpa dependensi.

Pemakaian:
    python convert-docx-to-md.py FILE1.docx [FILE2.docx ...] [--out DIR]

Untuk tiap input, menulis <nama-dasar>.md ke DIR (default: folder file sumber)
dan menampilkan laporan per file di stdout. File sumber tidak pernah diubah.

Aturan keluaran (kepatuhan penuh, tanpa mengarang):
  - Paragraf (w:p) jadi satu baris; paragraf kosong jadi baris kosong (scene break).
  - w:tab -> tab, w:br/w:cr -> baris baru di dalam paragraf yang sama.
  - Style heading (Heading 1..9 / Title, via styles.xml) -> "#" .. "######".
  - Tabel -> tabel markdown sederhana + flagged di laporan (perlu dicek manual).
  - Page break: dibuang (layout, bukan konten) + dilaporkan jumlahnya.
  - Footnote/endnote reference: dilewati + dilaporkan jumlahnya.
  - Gambar: dilewati + dilaporkan jumlahnya.
  - Tracked changes: w:ins ikut, w:del dilewati + dilaporkan (dokteri manual).
  - Format lama .doc (binary OLE2): DITOLAK, minta re-save jadi .docx.

Exit code: 0 = semua file dikonversi; 1 = error fatal; 2 = .doc lama terdeteksi.
"""
import argparse
import io
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{%s}" % W_NS
OLE_SIG = b"\xd0\xcf\x11\xe0"
ZIP_SIG = b"PK\x03\x04"


class Report:
    def __init__(self, src: Path):
        self.src = src
        self.paras = 0
        self.blank_paras = 0
        self.words = 0
        self.headings = 0
        self.tables = 0
        self.page_breaks = 0
        self.footnotes = 0
        self.images = 0
        self.tracked_changes = 0
        self.warnings = []


def para_text(p):
    """Gabung semua w:t di paragraf dalam urutan dokumen (termasuk nested).
    w:tab -> '\t', w:br/w:cr -> '\n'. w:delText (tracked deletion) dilewati."""
    parts = []

    def walk(el):
        tag = el.tag
        if tag == W + "t":
            parts.append(el.text or "")
        elif tag == W + "tab":
            parts.append("\t")
        elif tag in (W + "br", W + "cr"):
            parts.append("\n")
        else:
            for c in el:
                walk(c)

    walk(p)
    return "".join(parts)


def heading_map(z):
    """Peta styleId -> level heading dari styles.xml (fallback: nama style)."""
    m = {}
    if "word/styles.xml" in z.namelist():
        sroot = ET.fromstring(z.read("word/styles.xml"))
        for st in sroot.findall(W + "style"):
            sid = st.get(W + "styleId")
            nm_el = st.find(W + "name")
            if sid is None or nm_el is None:
                continue
            nm = (nm_el.get(W + "val") or "").lower()
            hit = re.fullmatch(r"heading\s*([0-9])", nm)
            if hit:
                m[sid] = int(hit.group(1))
            elif nm == "title":
                m[sid] = 1
    # fallback: styleId sendiri yang bernama Heading1/Heading 1
    if not m and "word/styles.xml" in z.namelist():
        for st in ET.fromstring(z.read("word/styles.xml")).findall(W + "style"):
            sid = st.get(W + "styleId") or ""
            hit = re.fullmatch(r"heading\s*([0-9])", sid.lower())
            if hit:
                m[sid] = int(hit.group(1))
    return m


def heading_level(p, hmap):
    ppr = p.find(W + "pPr")
    if ppr is None:
        return 0
    style = ppr.find(W + "pStyle")
    if style is None:
        return 0
    val = style.get(W + "val") or ""
    lvl = hmap.get(val)
    if lvl is None:
        hit = re.fullmatch(r"heading\s*([0-9])", val.lower())
        lvl = int(hit.group(1)) if hit else 0
    return min(lvl, 6) if lvl else 0


def table_to_md(tbl):
    """Tabel -> markdown sederhana. Return (text, n_rows)."""
    rows = []
    for tr in tbl.findall(W + "tr"):
        cells = []
        for tc in tr.findall(W + "tc"):
            cell_paras = [para_text(p) for p in tc.findall(".//" + W + "p")]
            cells.append(" ".join(x for x in (c.strip() for c in cell_paras) if x))
        rows.append(cells)
    if not rows:
        return "", 0
    ncols = max(len(r) for r in rows)
    def esc(c):
        return c.replace("|", "\\|").replace("\n", " ")
    lines = []
    for i, r in enumerate(rows):
        r = r + [""] * (ncols - len(r))
        lines.append("| " + " | ".join(esc(c) for c in r) + " |")
        if i == 0:
            lines.append("|" + " --- |" * ncols)
    return "\n".join(lines), len(rows)


def convert(src: Path, out_dir: Path):
    raw = src.read_bytes()
    if raw[:4] == OLE_SIG:
        print("TOLAK %s: format .doc lama (binary OLE2) terdeteksi." % src.name)
        print("  Buka di Word/LibreOffice lalu simpan ulang sebagai .docx,")
        print("  atau pasang pandoc lalu: pandoc -f docx -t gfm -- gfm -o OUT.md")
        sys.exit(2)
    if raw[:4] != ZIP_SIG:
        print("ERROR %s: bukan file .docx valid (signature tidak dikenal)." % src.name)
        sys.exit(1)
    try:
        z = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        print("ERROR %s: file rusak / zip tidak valid." % src.name)
        sys.exit(1)
    if "word/document.xml" not in z.namelist():
        print("ERROR %s: word/document.xml tidak ada (bukan .docx Word)." % src.name)
        sys.exit(1)

    root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body")
    hmap = heading_map(z)
    rep = Report(src)

    out_chunks = []
    for el in body:
        if el.tag == W + "p":
            rep.paras += 1
            txt = para_text(el)
            rep.page_breaks += sum(
                1 for b in el.iter(W + "br") if b.get(W + "type") == "page")
            rep.footnotes += len(list(el.iter(W + "footnoteReference")))
            rep.images += len(list(el.iter(W + "drawing"))) + len(
                list(el.iter(W + "pict")))
            if not txt.strip():
                rep.blank_paras += 1
                out_chunks.append("")
                continue
            lvl = heading_level(el, hmap)
            if lvl:
                rep.headings += 1
                out_chunks.append("#" * lvl + " " + txt)
            else:
                out_chunks.append(txt)
            rep.words += len(" ".join(txt.split()).split())
        elif el.tag == W + "tbl":
            rep.tables += 1
            tmd, n = table_to_md(el)
            if tmd:
                out_chunks.append(tmd)
            rep.words += len(tmd.split())
    rep.tracked_changes = len(list(root.iter(W + "del"))) + len(
        list(root.iter(W + "ins")))

    text = "\n".join(out_chunks).rstrip("\n") + "\n"
    out_path = out_dir / (src.stem + ".md")
    out_path.write_text(text, encoding="utf-8", newline="\n")

    if rep.tables:
        rep.warnings.append("%d tabel dikonversi ke markdown - cek format manual." % rep.tables)
    if rep.page_breaks:
        rep.warnings.append("%d page break dibuang (layout, bukan konten)." % rep.page_breaks)
    if rep.footnotes:
        rep.warnings.append("%d footnote/endnote reference dilewati." % rep.footnotes)
    if rep.images:
        rep.warnings.append("%d gambar dilewati (tidak bisa jadi teks)." % rep.images)
    if rep.tracked_changes:
        rep.warnings.append(
            "tracked changes ada: teks w:ins dipakai, w:del dibuang - doctori manual.")
    for w in rep.warnings:
        print("  WARN  " + w)
    print("OK   %s" % out_path.name)
    print("  source: %s" % src.name)
    print("  paragraphs: %d (kosong: %d)  words: %d" % (rep.paras, rep.blank_paras, rep.words))
    print("  headings: %d  tables: %d  page-breaks dropped: %d  "
          "footnotes skipped: %d  images skipped: %d  tracked changes: %d" %
          (rep.headings, rep.tables, rep.page_breaks, rep.footnotes, rep.images, rep.tracked_changes))


def main():
    ap = argparse.ArgumentParser(description="docx -> Markdown (stdlib only)")
    ap.add_argument("files", nargs="+", help="file .docx (bisa banyak)")
    ap.add_argument("--out", help="folder tujuan (default: folder tiap file sumber)")
    args = ap.parse_args()

    seen = set()
    for f in args.files:
        src = Path(f)
        if not src.exists():
            print("ERROR: file tidak ditemukan: %s" % f)
            sys.exit(1)
        out_dir = Path(args.out) if args.out else src.parent
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / (src.stem + ".md")
        if target.name in seen:
            print("ERROR: nama keluaran bentrok: %s (pakai --out terpisah atau ganti nama)." % target.name)
            sys.exit(1)
        seen.add(target.name)
        convert(src, out_dir)
        print()


if __name__ == "__main__":
    main()
