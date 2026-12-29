"""Independent fidelity check: regex-extract text per w:p from raw XML
and confirm every paragraph's text appears verbatim in the markdown."""
import re
import zipfile
import xml.sax.saxutils

ENT = {"&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&apos;": "'"}


def un(x):
    for k, v in ENT.items():
        x = x.replace(k, v)
    return x


def check(docx, md):
    doc = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8")
    paras = re.findall(r"<w:p\b[^>]*>.*?</w:p>", doc, re.S)
    texts = [un("".join(re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", p, re.S))) for p in paras]
    md_text = open(md, encoding="utf-8").read()
    total_words = sum(len(t.split()) for t in texts)
    missing = []
    for i, t in enumerate(texts):
        t2 = re.sub(r"\s+", " ", t.replace("\t", " ")).strip()
        if t2 and t2 not in md_text:
            missing.append((i, t2))
    print(docx)
    print("  raw-xml paragraphs:", len(paras), "| raw-xml total words:", total_words)
    print("  md word count:", sum(len(l.split()) for l in md_text.splitlines()))
    print("  paragraphs not found verbatim in md:", len(missing))
    for i, t in missing[:5]:
        print(f"    #{i}:", repr(t[:120]))
    print("  w:br:", doc.count("<w:br"), "| w:tab:", doc.count("<w:tab"),
          "| sectPr:", doc.count("<w:sectPr"), "| lastParaEmpty:",
          md_text.endswith("\n\n"))


check("Argentine1.0.docx", "Argentine1.0.md")
check("Argentine2.0.docx", "Argentine2.0.md")
