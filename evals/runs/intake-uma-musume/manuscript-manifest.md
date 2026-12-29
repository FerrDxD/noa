# Manifest Naskah

- Judul kerja: (tidak ada judul eksplisit di dalam file; folder `intake-uma-musume`, file `Argentine1.0`–`Argentine3.0`)
- Tanggal intake: 28 Desember 2026
- Batas kata per file: 30.000 (default)
- Metode hitung kata: pemisahan pada whitespace (`\S+` / split `\s+`), dihitung dengan skrip; angkanya hasil hitungan, bukan perkiraan.

## Daftar file

| # | File | Kata | Status | Catatan |
|---|---|---|---|---|
| 01 | Argentine1.0.md | 16.752 | OK | Tanpa heading; urutan baca 1 (ditentukan pengguna). |
| 02 | Argentine2.0.md | 14.558 | OK | Tanpa heading; urutan baca 2 (ditentukan pengguna). |
| 03 | Argentine3.0.md | 27.709 | OK | Tanpa heading; urutan baca 3 (ditentukan pengguna). |

Total: 59.019 kata dalam 3 file.

## Urutan baca final

01, 02, 03 — `Argentine1.0.md` → `Argentine2.0.md` → `Argentine3.0.md` (sesuai urutan eksplisit pengguna). Tidak ada file yang perlu dipecah; tidak ada celah nomor urut.

## Peta struktur

Catatan: ketiga file tidak memiliki heading → masing-masing satu bab (`tanpa heading`). Scene = blok isi; kata scene mencakup pemisah scene yang mengekornya (pemisah scene tetap berada di akhir bab sebelumnya).

Peta struktur: Argentine1.0.md
  Bab 1 (tanpa heading): 16.752 kata, 2 scene
    Scene 1: 5.291 kata
    Scene 2: 11.461 kata
  Total: 16.752 kata, 2 scene

Peta struktur: Argentine2.0.md
  Bab 1 (tanpa heading): 14.558 kata, 3 scene
    Scene 1: 7.646 kata
    Scene 2: 5.336 kata
    Scene 3: 1.576 kata
  Total: 14.558 kata, 3 scene

Peta struktur: Argentine3.0.md
  Bab 1 (tanpa heading): 27.709 kata, 5 scene
    Scene 1: 4.084 kata
    Scene 2: 16.942 kata
    Scene 3: 925 kata
    Scene 4: 5.280 kata
    Scene 5: 478 kata
  Total: 27.709 kata, 5 scene

## Audit isi

- Argentine1.0.md: OK - SHA-256 `F642BBC5DE65A6FBFE827D98BDC53D5AE662FA9801475F553D7860D9E0CA3D9E`; UTF-8 valid; tanpa karakter pengganti; akhiri dengan newline; tidak ada gap/duplikat nomor; tanda kutip seimbang; tidak ada duplikat isi antar file.
- Argentine2.0.md: OK - SHA-256 `F28EC71A5D48119FEB86443E0392A28D7D850F854F8D1867E637019B7C6CF040`; UTF-8 valid; tanpa karakter pengganti; akhiri dengan newline; tidak ada gap/duplikat nomor; tanda kutip seimbang; tidak ada duplikat isi antar file.
- Argentine3.0.md: OK - SHA-256 `8D77A96BF52AEF880C99C90626F9CBBD4B188AC13F8DC262E38A10C9BD731FAF`; UTF-8 valid; tanpa karakter pengganti; akhiri dengan newline; tidak ada gap/duplikat nomor; tanda kutip seimbang; tidak ada duplikat isi antar file.

## Rencana baca bertahap

Semua file ≤ batas 30.000 kata, jadi tidak perlu pecah. Rencana baca bertahap: satu batch per file — batch 1: `Argentine1.0.md` (16.752 kata); batch 2: `Argentine2.0.md` (14.558 kata); batch 3: `Argentine3.0.md` (27.709 kata). Tidak ada batch yang belum selesai.

## Keputusan yang dibutuhkan pengguna

- Tidak ada keputusan yang dibutuhkan. Semua file .md berstatus OK.
