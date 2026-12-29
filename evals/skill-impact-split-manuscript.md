# Skill Impact Log: `noa-split-manuscript`

## Fixture

- **Nama:** `uma-musume` - `Argentine1.0.md` asli yang belum dipecah (arsip: `runs/docs-to-md-uma-musume/source-original/Argentine1.0.md`).
- **Karakteristik:** 1.199 baris, **31.310 kata** (>30.000), tanpa heading, tanpa baris kosong; 4 pemisah scene `***` di baris 235, 630, 917, 1140 (5 scene).
- Sumber yang sama dipakai di dua folder terpisah: `runs/split-manuscript-uma-musume/baseline/` dan `runs/split-manuscript-uma-musume/02-green/`.

## Run

| Run | Folder | Keterangan |
|---|---|---|
| Baseline (tanpa skill) | `runs/split-manuscript-uma-musume/baseline/` | Subagent menulis skrip Python ad-hoc, potong di `***` baris 630, nama `Argentine1.0_part1.md` / `_part2.md`, sumber tetap di folder. |
| Dengan skill (`noa-split-manuscript`) | `runs/split-manuscript-uma-musume/02-green/` | Subagent membaca `SKILL.md`, menjalankan skrip bundel `--archive-dir` (disetujui pengguna di prompt), nama `Argentine1.0-part1.md` / `-part2.md`, sumber pindah ke `arsip/02-green/`. |
| Edge case | `skills/noa-split-manuscript/scripts/test-edge-cases.py` | 32 pemeriksaan sintetis, semua lulus. |

## Hasil per dimensi

| Dimensi | Baseline | Dengan skill |
|---|---|---|
| Titik potong | `***` baris 630 | `***` baris 630 (sama) |
| Hasil bagian | 16.752 / 14.558 kata; 630 / 569 baris | 16.752 / 14.558 kata; 630 / 569 baris; **byte-identik** dengan baseline |
| Total kata & rekonstruksi | 31.310 = sumber; byte-exact | 31.310 = sumber; SHA-256 cocok (pra & pasca tulis) |
| Nama keluaran | `Argentine1.0_part1.md` (dipilih sendiri) | `Argentine1.0-part1.md` (deterministik, `<nama>-partN.md`) |
| Sumber >30k | masih di folder intake | dipindah ke arsip via `--archive-dir` (folder siap untuk intake ulang) |
| Alat | skrip ad-hoc sekali pakai | skrip bundel stdlib yang bisa dipakai ulang |
| Verifikasi | inisiatif agen (hash + assert) | verifikasi internal otomatis + protokol verifikasi wajib di SKILL.md |
| Edge case (tanpa batas aman, heading, baris kosong, >60k jadi 3+, bentrok nama, sudah ada, `--force`, `--limit`) | tidak diuji / tidak ditangani | 32/32 lulus |

## Catatan jujur

- Seperti `noa-docs-to-md`, baseline **lolos di konten** untuk kasus bersih ini: agen cerdas bisa menghitung batas scene, memilih titik seimbang, dan memverifikasi byte-exact sendiri. Skill ini bukan penyelamat konten, melainkan: (1) skrip reusable yang sudah diuji edge case, (2) nama keluaran & pemilihan batas yang deterministik, (3) penanganan kasus berisiko (tidak ada batas aman -> exit 2, tidak memotong paksa; baris kosong opt-in; arsip sumber), (4) disiplin proses lewat SKILL.md.
- Perbedaan nama `_part` (baseline) vs `-part` (skill) hanya kosmetik; keduanya terurut natural dan diterima `noa-manuscript-intake`.
- GREEN tidak menjalankan ulang `noa-manuscript-intake` di `02-green` (memang langkah serah terima berikutnya, di luar tugas subagent).

## Status uji

- [x] Fixture nyata >30k kata (uma-musume, 31.310 kata)
- [x] Dua bagian seimbang, byte-identik dengan baseline
- [x] Multi-part (3 bagian dari 70k kata sintetis)
- [x] Batas heading markdown (potong sebelum heading)
- [x] Baris kosong: ditolak default (exit 2), opt-in `--allow-blank-lines`
- [x] Tanpa batas aman: exit 2, tidak menulis file
- [x] Di bawah limit: SKIP exit 0
- [x] File keluaran sudah ada: exit 1; `--force` menimpa
- [x] `--archive-dir` memindahkan sumber; arsip = sumber asli
- [x] Bentrok nama dari dua file ber-stem sama
- [x] File tidak ditemukan: exit 1
- [ ] `.docx` per bagian: di luar cakupan skill (keputusan terpisah)
