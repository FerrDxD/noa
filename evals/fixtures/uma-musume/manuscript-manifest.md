# Manifest Naskah

- Judul kerja: (tidak ada judul eksplisit di dalam file; folder `uma-musume`, file `Argentine1.0`–`Argentine3.0`)
- Tanggal intake: 28 Desember 2026
- Batas kata per file: 30.000 (default)
- Metode hitung kata: pemisahan pada whitespace (`\S+` / split `\s+`), dihitung dengan skrip; angkanya hasil hitungan, bukan perkiraan.

## Daftar file

| # | File | Kata | Status | Catatan |
|---|---|---|---|---|
| 01 | Argentine1.0.md | 16.752 | OK | Urutan baca 1 (ditentukan pengguna). |
| 02 | Argentine2.0.md | 14.558 | OK | Urutan baca 2 (ditentukan pengguna). |
| 03 | Argentine3.0.md | 27.709 | OK | Urutan baca 3 (ditentukan pengguna). Mendekati batas, masih ≤ 30.000. |
| 04 | Argentine1.0.docx | - | DILEWATI | Biner .docx; sesuai instruksi, sumber .md yang dipakai. |
| 05 | Argentine2.0.docx | - | DILEWATI | Biner .docx; sesuai instruksi, sumber .md yang dipakai. |
| 06 | Argentine3.0.docx | - | DILEWATI | Biner .docx; sesuai instruksi, sumber .md yang dipakai. |

Total: 59.019 kata dalam 3 file naskah (.md). 3 file .docx dilewati (tidak dihitung).

## Urutan baca final

01, 02, 03 — `Argentine1.0.md` → `Argentine2.0.md` → `Argentine3.0.md` (sesuai urutan eksplisit pengguna). Tidak ada file yang perlu dipecah; tidak ada celah nomor urut (1.0 → 2.0 → 3.0).

## Pemeriksaan duplikat, celah, dan keutuhan

- Duplikat: tidak ada. Ketiga .md punya ukuran, isi awal, dan SHA-256 berbeda.
- Celah urutan: tidak ada.
- File kosong: tidak ada.
- File .md tidak diubah: SHA-256 sebelum dan sesudah intake identik.
  - Argentine1.0.md: `F642BBC5DE65A6FBFE827D98BDC53D5AE662FA9801475F553D7860D9E0CA3D9E`
  - Argentine2.0.md: `F28EC71A5D48119FEB86443E0392A28D7D850F854F8D1867E637019B7C6CF040`
  - Argentine3.0.md: `8D77A96BF52AEF880C99C90626F9CBBD4B188AC13F8DC262E38A10C9BD731FAF`

## Keputusan yang dibutuhkan pengguna

- Tidak ada blokir. Semua file .md berstatus OK dan siap diserahkan ke `noa-build-state` dengan urutan 01 → 02 → 03.
- Konfirmasi opsional:
  1. Urutan 1.0 → 2.0 → 3.0 saat ini sesuai instruksi pengguna; jika nanti berubah, manifest ini perlu diperbarui.
  2. `Argentine3.0.md` (27.709 kata) masih di bawah batas 30.000, tetapi paling dekat dengan batas — tidak perlu dipecah menurut aturan saat ini.
  3. Ketiga file .docx dianggap salinan sumber dan tidak diproses; konfirmasi bila salah satunya seharusnya menjadi acuan.
