"""Tes edge case untuk split-manuscript.py - jalankan: python test-edge-cases.py
Semua file uji dibuat di temp; tidak menyentuh naskah mana pun. Exit 0 = semua lulus.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).parent / "split-manuscript.py"
FAILS = []


def run(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


def scene(words, tag="kata"):
    """Satu paragraf berisi `words` kata unik-tag berulang."""
    return " ".join("%s%d" % (tag, i % 7) for i in range(words))


def write(path, text):
    path.write_bytes(text.encode("utf-8"))


def wc(text):
    return len(text.split())


with tempfile.TemporaryDirectory() as td:
    TMP = Path(td)

    # 1) normal: 3 scene x 12.000 kata, pemisah *** -> 2 bagian seimbang
    s = "\n***\n"
    src = TMP / "novel.md"
    text = scene(12000, "a") + s + scene(12000, "b") + s + scene(12000, "c") + "\n"
    write(src, text)
    rc, out = run(str(src))
    p1 = TMP / "novel-part1.md"
    p2 = TMP / "novel-part2.md"
    check("normal exit 0", rc == 0)
    check("normal 2 bagian dibuat", p1.exists() and p2.exists() and not (TMP / "novel-part3.md").exists())
    if p1.exists() and p2.exists():
        t1, t2 = p1.read_text(encoding="utf-8"), p2.read_text(encoding="utf-8")
        check("normal rekonstruksi 1:1", t1 + t2 == text)
        check("normal semua <= 30000", wc(t1) <= 30000 and wc(t2) <= 30000)
        check("normal jumlah kata utuh", wc(t1) + wc(t2) == wc(text))
        check("normal *** di akhir bagian 1", t1.rstrip().endswith("***"))
        check("normal sumber tetap ada", src.exists())

    # 2) multi-part: 5 scene x 14.000 kata -> 3 bagian
    d2 = TMP / "multi"
    d2.mkdir()
    src2 = d2 / "panjang.md"
    text2 = ("\n***\n".join(scene(14000, "t%d" % i) for i in range(5))) + "\n"
    write(src2, text2)
    rc, out = run(str(src2))
    parts = sorted(d2.glob("panjang-part*.md"))
    check("multi exit 0", rc == 0)
    check("multi 3 bagian", len(parts) == 3)
    if parts:
        ts = [p.read_text(encoding="utf-8") for p in parts]
        check("multi rekonstruksi 1:1", "".join(ts) == text2)
        check("multi semua <= 30000", all(wc(t) <= 30000 for t in ts))
        check("multi total kata utuh", sum(wc(t) for t in ts) == wc(text2))

    # 3) heading: potong SEBELUM heading, heading memulai bagian 2
    d3 = TMP / "heading"
    d3.mkdir()
    src3 = d3 / "bab.md"
    text3 = "# Bab 1\n" + scene(18000, "x") + "\n\n# Bab 2\n" + scene(18000, "y") + "\n"
    write(src3, text3)
    rc, out = run(str(src3))
    hp1, hp2 = d3 / "bab-part1.md", d3 / "bab-part2.md"
    check("heading exit 0 + 2 bagian", rc == 0 and hp1.exists() and hp2.exists())
    if hp1.exists() and hp2.exists():
        h1, h2 = hp1.read_text(encoding="utf-8"), hp2.read_text(encoding="utf-8")
        check("heading: bagian 2 mulai dengan '# Bab 2'", h2.startswith("# Bab 2"))
        check("heading rekonstruksi 1:1", h1 + h2 == text3)

    # 4) hanya baris kosong: tanpa flag ditolak (exit 2), dengan flag dipecah
    d4 = TMP / "blank"
    d4.mkdir()
    src4 = d4 / "kosong.md"
    text4 = scene(20000, "p") + "\n\n" + scene(20000, "q") + "\n"
    write(src4, text4)
    rc, out = run(str(src4))
    check("blank tanpa flag exit 2", rc == 2)
    check("blank tanpa flag tidak menulis apa pun", not list(d4.glob("kosong-part*.md")))
    rc, out = run(str(src4), "--allow-blank-lines")
    bp = sorted(d4.glob("kosong-part*.md"))
    check("blank dengan flag exit 0 + 2 bagian", rc == 0 and len(bp) == 2)
    if len(bp) == 2:
        bt = [p.read_text(encoding="utf-8") for p in bp]
        check("blank rekonstruksi 1:1", "".join(bt) == text4)
        check("blank semua <= 30000", all(wc(t) <= 30000 for t in bt))

    # 5) tanpa batas sama sekali -> exit 2, tidak ada keluaran
    d5 = TMP / "nobound"
    d5.mkdir()
    src5 = d5 / "satuadegan.md"
    write(src5, scene(35000, "z") + "\n")
    rc, out = run(str(src5))
    check("tanpa batas exit 2 + pesan", rc == 2 and "tidak ada batas" in out)
    check("tanpa batas tanpa keluaran", not list(d5.glob("satuadegan-part*.md")))

    # 6) di bawah limit -> SKIP exit 0, tanpa file bagian
    d6 = TMP / "kecil"
    d6.mkdir()
    src6 = d6 / "kecil.md"
    write(src6, scene(100, "k") + "\n")
    rc, out = run(str(src6))
    check("di bawah limit exit 0 SKIP", rc == 0 and "SKIP" in out)
    check("di bawah limit tanpa file bagian", not list(d6.glob("kecil-part*.md")))

    # 7) file keluaran sudah ada -> exit 1; --force menimpa
    d7 = TMP / "exists"
    d7.mkdir()
    src7 = d7 / "ada.md"
    text7 = scene(20000, "m") + "\n***\n" + scene(20000, "n") + "\n"
    write(src7, text7)
    run(str(src7))
    before = (d7 / "ada-part1.md").read_bytes()
    rc, out = run(str(src7))
    check("keluaran sudah ada -> exit 1", rc == 1 and "sudah ada" in out)
    check("keluaran lama tidak tertimpa", (d7 / "ada-part1.md").read_bytes() == before)
    rc, out = run(str(src7), "--force")
    check("--force menimpa -> exit 0", rc == 0)

    # 8) --archive-dir memindahkan sumber
    d8 = TMP / "arsip"
    d8.mkdir()
    src8 = d8 / "pindah.md"
    text8 = scene(20000, "r") + "\n***\n" + scene(20000, "s") + "\n"
    write(src8, text8)
    arc = d8 / "arsip-src"
    rc, out = run(str(src8), "--archive-dir", str(arc))
    check("arsip exit 0 + sumber pindah", rc == 0 and not src8.exists() and (arc / "pindah.md").exists())
    check("arsip: isi arsip = sumber asli", (arc / "pindah.md").read_text(encoding="utf-8") == text8)
    parts8 = sorted(d8.glob("pindah-part*.md"))
    check("arsip: bagian tetap utuh 1:1", "".join(p.read_text(encoding="utf-8") for p in parts8) == text8)

    # 9) bentrok nama dari dua file ber-stem sama ke --out-dir yang sama
    d9 = TMP / "collide"
    (d9 / "a").mkdir(parents=True)
    (d9 / "b").mkdir(parents=True)
    for sub in ("a", "b"):
        write(d9 / sub / "sama.md", scene(20000, "h") + "\n***\n" + scene(20000, "i") + "\n")
    rc, out = run(str(d9 / "a" / "sama.md"), str(d9 / "b" / "sama.md"),
                  "--out-dir", str(d9 / "out"))
    check("bentrok nama -> exit 1", rc == 1 and "bentrok" in out)

    # 10) file tidak ada -> exit 1
    rc, out = run(str(TMP / "hilang.md"))
    check("file tidak ada -> exit 1", rc == 1 and "tidak ditemukan" in out)

print()
if FAILS:
    print("GAGAL:", FAILS)
    sys.exit(1)
print("Semua tes lulus.")
