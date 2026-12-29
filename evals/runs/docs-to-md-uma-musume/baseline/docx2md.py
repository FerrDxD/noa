"""Faithful .docx -> .md converter (stdlib only).

Approach: a .docx is a zip archive; word/document.xml holds the body.
We walk every <w:p> in document order and emit one markdown paragraph
(joined <w:t> runs) per paragraph, so blank lines in the Word doc
(between paragraph breaks) survive as blank lines in markdown.
Paragraphs that render as empty become empty lines.
"""
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}


def para_text(p):
    """Collect visible text of one <w:p> element, in order.

    Includes <w:t> runs, tab characters, and line breaks so that
    intra-paragraph structure is preserved as text.
    """
    parts = []
    for el in p.iter():
        tag = el.tag
        if tag == f"{{{W}}}t":
            parts.append(el.text or "")
        elif tag == f"{{{W}}}tab":
            parts.append("\t")
        elif tag in (f"{{{W}}}br", f"{{{W}}}cr"):
            parts.append("\n")
    return "".join(parts)


def convert(docx_path, md_path):
    with zipfile.ZipFile(docx_path) as z:
        xml_bytes = z.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find(f"{{{W}}}body")
    paras = [para_text(p) for p in body.iter(f"{{{W}}}p")]
    lines = [text.replace("\n", " ") if text else "" for text in paras]
    # join intra-paragraph line breaks into spaces (Word breaks <w:br/> are
    # soft breaks; markdown collapses them). Real paragraphs stay on
    # their own lines; empty paragraphs become blank lines.
    out = "\n".join(lines)
    if not out.endswith("\n"):
        out += "\n"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(out)
    words = sum(len(l.split()) for l in lines)
    print(f"{docx_path} -> {md_path}: {len(paras)} paragraphs, {words} words")


if __name__ == "__main__":
    for a, b in zip(sys.argv[1::2], sys.argv[2::2]):
        convert(a, b)
