#!/usr/bin/env python3
"""Pemecah naskah .md yang melebihi batas kata (default 30.000).

Hanya standard library Python, tanpa dependensi.

Pemakaian:
    python split-manuscript.py FILE1.md [FILE2.md ...] [--limit 30000]
                               [--out-dir DIR] [--archive-dir DIR]
                               [--allow-blank-lines] [--force]

Aturan:
  - Hanya memotong di batas scene/bab:
      * baris pemisah scene: ***, * * *, ---, ___ (tetap di akhir bagian sebelumnya)
      * baris heading markdown (# .. ######) - heading memulai bagian baru
      * baris kosong HANYA jika --allow-blank-lines diberikan
  - Tidak pernah memotong di tengah paragraf/adegan.
  - Memilih kombinasi batas yang seimbang: tiap bagian <= limit, jumlah bagian minimal,
    simpangan kuadrat terhadap panjang ideal sekecil mungkin.
  - Nama keluaran: <nama-dasar>-part1.md, <nama-dasar>-part2.md, dst. (di folder sumber
    atau --out-dir). File sumber tidak diubah kecuali --archive-dir diberikan.
  - Verifikasi internal: gabungan semua bagian harus identik 1:1 dengan teks sumber,
    dan tiap bagian <= limit. Gagal verifikasi = tidak ada file ditulis.

Exit code: 0 = sukses (dipecah atau tidak perlu dipecah); 1 = error input/IO;
2 = tidak ada batas aman / kombinasi batas yang memenuhi limit (butuh keputusan pengguna).
"""
import argparse
import hashlib
import math
import re
import shutil
import sys
from pathlib import Path

SCENE_SEP_RE = re.compile(r"^(?:\*\s*){3,}$|^-{3,}$|^_{3,}$")
HEADING_RE = re.compile(r"^#{1,6}(?:\s+\S|\s*$)")


def raw_line(line):
    return line.rstrip("\r\n")


def detect_boundaries(lines, allow_blank_lines):
    """Peta cut -> (jenis, deskripsi). cut = jumlah baris di bagian sebelumnya."""
    cuts = {}
    n = len(lines)

    # 1) pemisah scene eksplisit: potong SETELAH baris pemisah
    for i, ln in enumerate(lines):
        s = raw_line(ln).strip()
        if SCENE_SEP_RE.match(s) and i + 1 < n:
            cuts[i + 1] = ("scene", s)

    # 2) heading markdown: potong SEBELUM baris heading (heading mulai bagian baru)
    for i, ln in enumerate(lines):
        s = raw_line(ln)
        if i > 0 and HEADING_RE.match(s):
            cuts.setdefault(i, ("heading", s.strip()))

    # 3) baris kosong (opsional): potong SETELAH rentetan baris kosong
    if allow_blank_lines:
        i = 0
        while i < n:
            if raw_line(lines[i]).strip() == "":
                j = i
                while j < n and raw_line(lines[j]).strip() == "":
                    j += 1
                if 0 < j < n and i > 0:
                    cuts.setdefault(j, ("blank", "(baris kosong)"))
                i = j
            else:
                i += 1

    return cuts


def plan_cuts(cum, n_lines, cuts_map, limit):
    """Pilih cut seimbang dengan jumlah bagian minimal. Return list cut atau [] jika mustahil."""
    total = cum[-1]
    k0 = math.ceil(total / limit)
    positions = [0] + sorted(c for c in cuts_map if 0 < c < n_lines) + [n_lines]
    m = len(positions)
    if m <= 2:
        return []
    INF = None
    for k in range(k0, m):
        ideal = total / k
        # dp[i][p] = (biaya, prev_index) untuk posisi positions[i] dengan p bagian
        dp = [[INF] * (k + 1) for _ in range(m)]
        dp[0][0] = (0.0, -1)
        for i in range(1, m):
            wi = cum[positions[i]]
            for parts in range(1, k + 1):
                best = INF
                for j in range(i):
                    prev = dp[j][parts - 1]
                    if prev is None:
                        continue
                    wpart = wi - cum[positions[j]]
                    if wpart > limit:
                        continue
                    cand = prev[0] + (wpart - ideal) ** 2
                    if best is None or cand < best[0]:
                        best = (cand, j)
                dp[i][parts] = best
        if dp[m - 1][k] is not None:
            result = []
            i, parts = m - 1, k
            while parts > 0:
                j = dp[i][parts][1]
                if j > 0:
                    result.append(positions[j])
                i, parts = j, parts - 1
            result.reverse()
            return result
    return []


def describe_cut(cut, cuts_map):
    kind, desc = cuts_map[cut]
    if kind == "scene":
        return "setelah baris %d (pemisah scene: %s)" % (cut, desc)
    if kind == "heading":
        return "sebelum baris %d (heading: %s)" % (cut + 1, desc[:60])
    return "setelah baris kosong ke-%d" % cut


def split_one(src: Path, args, seen_targets):
    if not src.exists():
        print("ERROR: file tidak ditemukan: %s" % src)
        return 1
    if not src.is_file():
        print("ERROR: bukan file: %s" % src)
        return 1
    try:
        text = src.read_bytes().decode("utf-8")
    except UnicodeDecodeError as e:
        print("ERROR %s: bukan teks UTF-8 valid (%s)." % (src.name, e))
        return 1
    except OSError as e:
        print("ERROR %s: gagal dibaca (%s)." % (src.name, e))
        return 1

    lines = text.splitlines(keepends=True)
    cum = [0]
    for ln in lines:
        cum.append(cum[-1] + len(ln.split()))
    total = cum[-1]
    # pastikan metode per-baris sama dengan hitungan kata intake (whitespace split)
    if total != len(text.split()):
        print("ERROR %s: hitungan kata internal tidak konsisten." % src.name)
        return 1

    if total <= args.limit:
        print("SKIP %s: %d kata <= %d, tidak perlu dipecah." % (src.name, total, args.limit))
        return 0

    if not lines:
        print("ERROR %s: file kosong." % src.name)
        return 1

    cuts_map = detect_boundaries(lines, args.allow_blank_lines)
    chosen = plan_cuts(cum, len(lines), cuts_map, args.limit)
    if not chosen:
        if not cuts_map:
            print("ERROR %s: %d kata > %d, tapi tidak ada batas scene/bab (*** / --- / heading)."
                  % (src.name, total, args.limit))
            print("  Jangan potong di tengah adegan. Minta pengguna menentukan titik potong,")
            print("  atau pakai --allow-blank-lines bila baris kosong memang batas scene.")
        else:
            print("ERROR %s: %d kata > %d, tapi tidak ada kombinasi batas aman yang membuat"
                  % (src.name, total, args.limit))
            print("  semua bagian <= %d (ditemukan %d batas). Butuh keputusan pengguna."
                  % (args.limit, len(cuts_map)))
        return 2

    part_bounds = [0] + chosen + [len(lines)]
    part_texts = ["".join(lines[part_bounds[i]:part_bounds[i + 1]])
                  for i in range(len(part_bounds) - 1)]
    k = len(part_texts)

    out_dir = Path(args.out_dir) if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    targets = [out_dir / ("%s-part%d.md" % (src.stem, i + 1)) for i in range(k)]

    # cek bentrok sebelum menulis apa pun
    for t in targets:
        key = str(t.resolve()).lower()
        if key in seen_targets:
            print("ERROR: nama keluaran bentrok: %s (pakai --out-dir terpisah)." % t.name)
            return 1
        if t.exists() and not args.force:
            print("ERROR: file keluaran sudah ada: %s (pakai --force untuk menimpa)." % t)
            return 1
    archive_dest = None
    if args.archive_dir:
        ad = Path(args.archive_dir)
        archive_dest = ad / src.name
        if archive_dest.exists() and not args.force:
            print("ERROR: arsip sudah ada: %s (pakai --force untuk menimpa)." % archive_dest)
            return 1

    # verifikasi SEBELUM menulis: rekonstruksi 1:1 + tiap bagian <= limit
    if "".join(part_texts) != text:
        print("ERROR %s: verifikasi rekonstruksi gagal (internal) - tidak ada file ditulis."
              % src.name)
        return 1
    words = [len(p.split()) for p in part_texts]
    if sum(words) != total or any(w > args.limit for w in words):
        print("ERROR %s: verifikasi batas kata gagal (internal) - tidak ada file ditulis."
              % src.name)
        return 1

    # tulis
    for t, pt in zip(targets, part_texts):
        t.write_bytes(pt.encode("utf-8"))
    for t in targets:
        seen_targets.add(str(t.resolve()).lower())

    # verifikasi ulang dari file yang ditulis di disk
    disk_parts = [t.read_bytes().decode("utf-8") for t in targets]
    sha_src = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sha_recon = hashlib.sha256("".join(disk_parts).encode("utf-8")).hexdigest()
    if sha_src != sha_recon:
        for t in targets:
            t.unlink(missing_ok=True)
        print("ERROR %s: verifikasi pasca-tulis gagal - file keluaran dihapus." % src.name)
        return 1

    print("OK   %s -> %d bagian (limit %d)" % (src.name, k, args.limit))
    for i, (t, pt) in enumerate(zip(targets, part_texts), 1):
        print("  part %d: %s  words: %d  lines: %d"
              % (i, t.name, len(pt.split()), len(pt.splitlines())))
        if i > 1:
            print("    batas sebelum bagian ini: %s" % describe_cut(chosen[i - 2], cuts_map))
    print("  total: %d kata -> %d kata (jumlah cocok), rekonstruksi 1:1 cocok" % (total, sum(words)))
    print("  sha256: %s" % sha_src)

    if archive_dest is not None:
        archive_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(archive_dest))
        print("  sumber dipindah ke arsip: %s" % archive_dest)
    return 0


def main():
    ap = argparse.ArgumentParser(description="Pecah naskah .md > limit di batas scene/bab (stdlib only)")
    ap.add_argument("files", nargs="+", help="file .md yang akan dipecah")
    ap.add_argument("--limit", type=int, default=30000, help="batas kata per bagian (default 30000)")
    ap.add_argument("--out-dir", help="folder tujuan (default: folder tiap file sumber)")
    ap.add_argument("--archive-dir", help="setelah sukses, pindahkan file sumber ke folder ini")
    ap.add_argument("--allow-blank-lines", action="store_true",
                    help="izinkan baris kosong sebagai batas (hanya jika memang penanda scene)")
    ap.add_argument("--force", action="store_true", help="timpa file keluaran/arsip yang sudah ada")
    args = ap.parse_args()
    if args.limit <= 0:
        print("ERROR: --limit harus > 0.")
        sys.exit(1)

    seen_targets = set()
    worst = 0
    for f in args.files:
        rc = split_one(Path(f), args, seen_targets)
        print()
        if rc == 1:
            sys.exit(1)
        worst = max(worst, rc)
    sys.exit(worst)


if __name__ == "__main__":
    main()
