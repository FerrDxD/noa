---
name: noa-docs-to-md
description: Use when a manuscript arrives as .docx or .doc files that must become clean .md before noa-manuscript-intake reads them. Handles Word-to-markdown conversion, binary .doc rejection, stdlib-only script requirements, and format-only conversion without content editing. Triggers - "ubah docx jadi md", "naskah Word", "konversi docx", "doc ke markdown", "folder berisi .docx", "docx rejection", "format conversion", "stdlib script".
---

# NOA - Docs to Markdown

## Overview

Mengubah naskah `.docx` (format Word) menjadi file `.md` yang bersih, setia isi, dan siap dibaca oleh skill berikutnya (`noa-manuscript-intake`, lalu `noa-build-state`).

Prinsip: **konversi setia - ekstrak apa yang ada, jangan mengarang, jangan "perbaiki" naskah.** Ejaan, tanda baca, dan kata adalah milik pengarang; skill ini hanya memindahkan format.

Tidak butuh instalasi apa pun: satu skrip standard-library Python yang dibundel di folder skill ini.

## Input

- Satu atau banyak file `.docx`, atau satu folder berisi `.docx`.
- `.doc` lama (binary OLE2, bukan zip): ditolak skrip dengan instruksi re-save di Word/LibreOffice sebagai `.docx`. Jangan dipaksakan.
- File non-dokumen (`.png`, `.bin`, dst.): lewati dan catat.

## Cara menjalankan

Jalankan skrip bundel (sumber kebenaran satu-satunya untuk konversi - jangan menulis parser sendiri):

```
python <folder-skill>/scripts/convert-docx-to-md.py FILE1.docx [FILE2.docx ...] [--out DIR]
```

- Default: tiap `<nama>.docx` jadi `<nama>.md` di folder yang sama dengan sumber.
- `--out DIR`: semua keluaran ke satu folder.
- Stdout: laporan per file (paragraf, kata, dan warning). Exit code: 0 = sukses, 1 = error fatal, 2 = `.doc` lama terdeteksi.

## Apa yang dilakukan konverter

| Unsur docx | Hasil di .md |
|---|---|
| Paragraf (`w:p`) | Satu baris, urutan dokumen dipertahankan persis |
| Paragraf kosong | Baris kosong (= scene break) |
| Tab / baris baru dalam paragraf | `\t` / `\n` di paragraf yang sama |
| Style Heading 1..9 / Title | `#` s.d. `######` |
| Tabel | Tabel markdown sederhana + warning "cek manual" |
| Page break | Dibuang (layout, bukan konten) + dilaporkan |
| Footnote/endnote ref | Dilewati + dilaporkan |
| Gambar | Dilewati + dilaporkan |
| Tracked changes | Teks sisipan dipakai, teks coretan dibuang + warning doctori manual |
| `xml:space="preserve"` | Spasi awal/akhir run dipertahankan |

Output: UTF-8, newline `\n`.

## Verifikasi (WAJIB setelah konversi)

1. Baca laporan skrip. Hitung paragraf dan kata per file.
2. Spot-check 3 titik tiap file: paragraf pertama, tengah, terakhir - cocokkan dengan sumber.
3. Tiap baris `WARN` di laporan = keputusan yang dibutuhkan. Laporkan ke pengguna, jangan menuntaskan sendiri.
4. File `.doc` lama yang ditolak: sampaikan instruksi re-save, jangan coba-coba.

## Aturan

- Jangan mengubah file sumber.
- Jangan mengarang: tidak menambah/menghapus/memperbaiki satu kata pun naskah.
- Jangan menulis parser regex atas XML mentah sebagai fallback - jika skrip gagal, laporkan gagalnya apa adanya.
- Jangan memasang pandoc atau python-docx "untuk jaga-jaga".
- Nama keluaran mengikuti nama dasar sumber; jangan beri nama ulang sesuka hati.
- Encoding output selalu UTF-8.

## Red flags

- Konversi "berhasil" tapi hitung kata keluaran berbeda jauh dari yang dilaporkan skrip.
- Menutupi warning (mis. ada 3 gambar) dengan diam saja.
- Naskah tiba-tiba "rapi": ejaan atau tanda baca terubah selama konversi.
- File `.doc` lama dipaksa diproses dengan cara apa pun.

## Self-check

- [ ] Skrip berjalan untuk semua file, exit code 0.
- [ ] Paragraf/kata di laporan sudah dibaca, spot-check pertama-tengah-terakhir lolos.
- [ ] Semua WARN dilaporkan ke pengguna dengan keputusan eksplisit.
- [ ] File sumber tidak tersentuh.
- [ ] Tiap file `.doc` lama dilaporkan sebagai ditolak, bukan dipaksa.

## Selepas konversi

Serahkan hasil ke `noa-manuscript-intake` (urutan, hitung kata per file, penolakan >30k kata, manifest), lalu ke `noa-build-state` atau `noa-continue-story` sesuai kebutuhan.
