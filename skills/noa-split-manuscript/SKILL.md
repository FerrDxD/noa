---
name: noa-split-manuscript
description: Use when a manuscript .md file exceeds the 30.000-word limit (rejected as TERLALU BESAR by noa-manuscript-intake) or must be split into ordered parts. Handles file splitting at scene/chapter boundaries, reassembly verification, 1:1 source integrity, and stdlib-only script execution. Triggers - "pecah naskah", "file kebesaran", "split manuskrip", "lebih dari 30k kata", "pecah jadi beberapa bagian", "scene boundary split", "reassembly verification", "stdlib script".
---

# NOA - Split Manuscript

## Overview

Memecah naskah `.md` yang melebihi batas kata (default 30.000) menjadi beberapa bagian berurutan yang masing-masing <= batas, hanya di batas scene/bab. Biasanya dipicu oleh laporan `noa-manuscript-intake` berstatus `TERLALU BESAR`.

Prinsip: naskah milik pengarang - tidak boleh ada satu kata pun berubah, hilang, atau bertambah; pemotongan hanya di batas alami.

## Input

- Satu atau banyak file `.md` berisi naskah, dengan jumlah kata di atas limit (default 30.000).
- Nama bagian mengikuti nama sumber: `<nama>-part1.md`, `<nama>-part2.md`, dst.
- Bukan `.docx`/`.doc` - konversi dulu dengan `noa-docs-to-md`.
- Limit bisa diubah: `--limit N`.

## Cara menjalankan

```
python <folder-skill>/scripts/split-manuscript.py FILE.md [FILE2.md ...] [--limit 30000] [--out-dir DIR] [--archive-dir DIR] [--allow-blank-lines] [--force]
```

- Default: bagian ditulis di folder sumber; file sumber tetap ada.
- `--archive-dir DIR`: setelah sukses dan terverifikasi, file sumber dipindah ke DIR (agar tidak ikut dinilai intake lagi sebagai file kebesaran).
- `--allow-blank-lines`: hanya bila pengguna mengonfirmasi baris kosong adalah penanda scene/bab (mis. naskah tanpa `***`/heading). Jangan aktifkan sendiri.
- `--force`: izinkan menimpa file keluaran/arsip yang sudah ada.
- Exit code: 0 = sukses (dipecah atau tidak perlu), 1 = error input/IO, 2 = tidak ada batas aman (butuh keputusan pengguna).

## Aturan batas

- Prioritas batas: baris pemisah scene (`***`, `* * *`, `---`, `___` - tetap di akhir bagian sebelumnya) dan heading markdown (`#`..`######` - heading memulai bagian baru).
- Baris kosong bukan batas default (bisa jadi hanya spasi antarparagraf).
- Kombinasi batas dipilih seimbang: jumlah bagian minimal, tiap bagian <= limit, paling dekat ke panjang ideal.
- Tidak pernah memotong di tengah paragraf/adegan.
- Tidak ada batas aman -> exit 2. Sampaikan ke pengguna dan minta titik potong; jangan memotong paksa.
- Verifikasi otomatis oleh skrip: gabungan semua bagian identik 1:1 dengan sumber (SHA-256), jumlah kata cocok, tiap bagian <= limit. Verifikasi gagal = tidak ada file ditulis.

## Verifikasi (WAJIB setelah menjalankan skrip)

1. Baca laporan: jumlah bagian, kata per bagian, baris, total, SHA-256, dan batas yang dipilih.
2. Cek ujung bagian: akhir bagian 1 dan awal bagian berikutnya harus jatuh di batas scene/bab, bukan tengah kalimat.
3. Pastikan semua bagian <= limit dan jumlah kata semua bagian = jumlah kata sumber.
4. Bila memakai `--archive-dir`, laporkan lokasi arsip sumber.
5. Bila exit 2: jangan memotong manual; laporkan dan tanyakan ke pengguna (atau minta izin `--allow-blank-lines`).

## Setelah pemecahan

- Serahkan kembali ke `noa-manuscript-intake` untuk menghitung ulang kata dan memperbarui `manuscript-manifest.md` (status file baru + urutan baca final).
- File `.docx` sumber tidak disentuh skill ini; kebutuhan versi docx per bagian adalah keputusan terpisah.
- Jangan mengubah daftar/urutan file lain (mis. menggeser nomor file setelahnya) tanpa persetujuan pengguna.

## Aturan

- Jangan mengubah file sumber (kecuali `--archive-dir` yang dipilih eksplisit).
- Jangan menulis pemecah sendiri; pakai skrip bundel.
- Jangan mengarang, merapikan, atau mengubah satu kata pun.
- Jangan memecah file yang sudah <= limit.
- Jangan mengabaikan exit code 2.
- File sumber > limit harus keluar dari folder intake (lewat `--archive-dir` atas persetujuan pengguna) supaya intake berikutnya tidak menandainya lagi.

## Red flags

- Jumlah kata gabungan bagian berbeda dari sumber.
- Batas potong jatuh di tengah kalimat/dialog.
- Masih ada bagian yang > limit.
- File sumber > limit masih tertinggal di folder intake.
- Nama bagian tidak urut secara natural.

## Self-check

- [ ] Skrip dijalankan untuk file > limit, exit code 0.
- [ ] Laporan dibaca: tiap bagian <= limit, total kata = sumber.
- [ ] Batas dicek manual (akhir bagian N / awal N+1).
- [ ] Semua bagian bernama `<nama>-partN.md` dan urut.
- [ ] Sumber > limit sudah diarsipkan (disetujui pengguna).
- [ ] `noa-manuscript-intake` dijalankan ulang untuk manifest baru.

## Common mistakes

| Kesalahan | Perbaikan |
|---|---|
| Memotong di tengah adegan karena mengejar target ±15k | Potong hanya di `***`/heading; kalau tidak ada, tanya pengguna. |
| Mengaktifkan `--allow-blank-lines` tanpa konfirmasi | Baris kosong bisa hanya spasi antarparagraf. |
| Membiarkan file >30k asli di folder intake | Arsipkan dengan `--archive-dir` setelah disetujui. |
| Mengubah nama bagian sesuka hati | Ikuti `<nama>-partN.md`; penamaan khusus diserahkan ke pengguna. |

## Selepas pemecahan

Serahkan bagian-bagian ke `noa-manuscript-intake` (manifest baru), lalu ke `noa-build-state` / `noa-continue-story`.
