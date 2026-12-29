---
name: noa-manuscript-intake
description: Use when a manuscript arrives as several files or a folder, when files must be read in the right order, or when a file may exceed the 30.000-word limit and must be split before another skill reads it. Handles multi-file ordering, word count enforcement, 30.000-word limit, manifest generation, and file-too-large rejection. Triggers - "pecah naskah", "banyak file", "gabung naskah", "urutkan bab", "manifest naskah", "file kebesaran", "peta struktur", "peta bab", "multi-file ordering", "word count enforcement".
---

# NOA - Manuscript Intake

## Overview

Menyiapkan naskah agar bisa dibaca berurutan oleh skill lain (mis. `noa-build-state`). Tugasnya: menemukan file, mengurutkan, menghitung kata, menegakkan batas 30.000 kata per file, dan menghasilkan manifest.

Skill ini **tidak menulis cerita dan tidak meringkas isi**. Ia hanya memeriksa dan mengurutkan.

## Input

- Satu atau banyak file teks/markdown, atau satu folder.
- Urutan eksplisit dari pengguna (jika ada, itu yang menang).
- Batas kata per file: default **30.000** (boleh diubah pengguna).

## Urutan

- Ikuti urutan eksplisit pengguna jika diberikan.
- Folder: urutkan natural berdasarkan nama (`part-1`, `part-2`, `part-10` - bukan urutan abjad mentah), case-insensitive.
- Jika nama file tidak menunjukkan urutan (acak, campur bab, judul bebas), **tanyakan**. Jangan menebak.
- Jangan mengurutkan ulang tanpa memberi tahu.

## Hitung kata dan batas

- Hitung kata per file (pisahkan pada whitespace). Laporkan angka hasil hitungan, bukan perkiraan; jika hanya perkiraan, sebut "perkiraan".
- **≤ 30.000:** OK.
- **> 30.000:** TOLAK file itu. Laporkan path, jumlah kata, dan saran pemecahan (per bab, atau ±25.000 kata per file). Jangan memotong sendiri.
- **0 kata:** laporkan sebagai kosong; jangan dimasukkan.
- File yang tidak bisa dibaca sebagai teks (gambar, biner): lewati dengan catatan.

## Peta struktur naskah

- Bab = blok dimulai heading markdown (`#` .. `######`). Heading memulai bab baru; heading di tengah bab tidak memecah.
- Scene = blok berada di antara pemisah scene: `***`, `* * *`, `---`, `___` (baris persis polanya). Pemisah scene tetap berada di akhir bab sebelumnya.
- Kata per bab = total kata seluruh isi dalam bab (heading, paragraf, pemisah scene; dihitung dengan cara yang sama dengan aturan kata di atas).
- Urutan bab mengikuti urutan heading/pemisah yang muncul dalam file, bukan nama file.
- Jika file tidak punya heading, maka seluruh isi dianggap satu bab (catatan: "tanpa heading").
- Jika file tidak punya pemisah scene, maka tidak ada scene terpecah.
- Jumlah scene = jumlah blok isi non-kosong (blok kosong setelah pemisah terakhir tidak dihitung). Kata scene = total kata seluruh isi dalam blok itu (termasuk pemisah scene yang mengekornya).

## Audit isi

- Hitung SHA-256 tiap file teks yang berhasil dibaca; tandai duplikat isi (hash sama).
- Cek kelengkapan nomor urut (ada gap, ada duplikat nomor).
- Deteksi teks yang tidak valid UTF-8, karakter pengganti `�`, baris tanpa newline di akhir, dan paragraf yang terpotong tanpa tanda kutip pembukaan.
- Jangan mengubah isi; hanya memeriksa dan melaporkan.

## Duplikat dan celah

- Tandai file duplikat (isi sama atau nama sama di folder berbeda); jangan diproses dua kali.
- Jika nomor urut bolong (`part-1`, `part-3` tanpa `part-2`), laporkan.

## Output: manifest

Simpan `manuscript-manifest.md` di folder file pertama (atau path yang diminta); format kedua disimpan sebagai `manuscript-manifest.json` di folder yang sama. Isi:

- Judul kerja (jika ada) dan tanggal.
- Tabel bernomor: `# | File | Kata | Status | Catatan`, dengan Status salah satu: `OK`, `TERLALU BESAR`, `KOSONG`, `DILEWATI`.
- Total kata dan jumlah file.
- Urutan baca final.
- Daftar keputusan yang dibutuhkan pengguna (file kebesaran, urutan ambigu, duplikat, celah).
- Peta struktur: per file, daftar bab (heading) dan scene (pemisah scene) beserta kata per bab dan total kata file. Contoh:

```markdown
Peta struktur: Argentine1.0.md
  Bab 1 (Judul Bab Satu): 5.290 kata, 1 scene
  Bab 2 (Judul Bab Dua): 11.460 kata, 2 scene
  Total: 16.752 kata, 3 scene
```
- Audit isi: daftar file dengan masalah terdeteksi (duplikat isi, gap nomor, teks rusak).
- Format kedua: JSON berisi data yang sama (file, kata, status, struktur bab/scene, audit, rencana baca).

## Dua format output

- Format utama: `manuscript-manifest.md` (markdown, untuk dibaca manusia).
- Format kedua: JSON berisi data yang sama, untuk dipakai skill lain secara konsisten. Disimpan sebagai `manuscript-manifest.json`.

Contoh struktur JSON:

```json
{
  "files": [
    {
      "file": "part-01.md",
      "words": 24310,
      "status": "OK",
      "structure": {"bab": [{"title": "Judul", "words": 24310, "scenes": 0}]}
    }
  ]
}
```

Contoh:

```markdown
| # | File | Kata | Status |
|---|---|---|---|
| 01 | part-01.md | 24.310 | OK |
| 02 | part-02.md | 34.120 | TERLALU BESAR |
| 03 | part-03.md | 19.870 | OK |

Total: 78.300 kata dalam 3 file.
Urutan baca: 01, 03 (setelah 02 dipecah).
Perlu keputusan: part-02.md 34.120 kata - pecah dulu.
```

Jika pengguna hanya ingin cek cepat, tampilkan tabel di chat tanpa menyimpan file.

## Aturan

- Jangan mengubah isi naskah: tidak menggabung, memotong, memformat ulang, atau merangkum.
- Jangan menebak urutan diam-diam.
- Jangan memproses file >30k hanya karena "sayang".
- Jangan menghapus atau memindahkan file sumber.

## Jika input tidak lengkap

- Tidak ada file: berhenti dan minta naskah.
- Folder kosong: laporkan dan berhenti.

## Setelah manifest siap

- Bila ada file `TERLALU BESAR`: serahkan file itu ke `noa-split-manuscript` (setelah pengguna setuju), lalu jalankan intake ulang untuk memperbarui manifest.
- Bila semua file `OK`/`DILEWATI`: serahkan manifest (urutan + status) ke skill berikutnya, mis. `noa-build-state`.
- Sertakan rencana baca bertahap: kelompokkan file/bab menjadi batch kecil (mis. satu batch per bab, atau satu batch per file >30k), dan tandai batch yang belum selesai.

## Red flags

- Menggabungkan semua file jadi satu file besar.
- Memotong file yang kebesaran tanpa izin.
- Menebak urutan dari nama yang acak.
- Menghitung kata dengan perkiraan lalu menuliskannya seolah angka pasti.
- Memasukkan file kosong atau duplikat ke daftar baca.
- Menyebut "sekitar 30 ribu" tanpa hitungan.
- Mengabaikan file yang gagal dibaca.

## Self-check

- [ ] Semua file sumber muncul di manifest (termasuk yang dilewati).
- [ ] Urutan jelas dan disetujui, atau ditandai perlu keputusan.
- [ ] Jumlah kata per file dihitung, bukan ditebak.
- [ ] Peta struktur (bab/scene) sudah tercantum, termasuk jika file tidak punya heading/pemisah.
- [ ] File >30k ditolak dan dilaporkan, bukan dipotong.
- [ ] Duplikat dan celah ditandai.
- [ ] Audit isi (duplikat isi, gap nomor, teks rusak) dilaporkan.
- [ ] Kedua format (markdown dan JSON) konsisten.
- [ ] Isi naskah tidak diubah.

## Common mistakes

| Kesalahan | Perbaikan |
|---|---|
| Langsung membaca semua file tanpa manifest | Periksa dan urutkan dulu. |
| Memecah file sendiri di tengah adegan | Tandai `TERLALU BESAR`, lalu serahkan ke `noa-split-manuscript`; jangan potong sendiri. |
| Menyebut "sekitar 30 ribu" tanpa hitungan | Hitung, atau katakan jelas itu perkiraan. |
| Mengabaikan file yang gagal dibaca | Laporkan sebagai `DILEWATI` dengan alasannya. |
| Tidak memeriksa duplikat isi | Hitung SHA-256 tiap file teks dan tandai duplikat isi. |
| Menyebut struktur tanpa peta bab/scene | Buat peta struktur (bab/scene) dan kata per bab. |
