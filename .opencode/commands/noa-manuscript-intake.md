---
description: Use when a manuscript arrives as several files or a folder, when files must be read in the right order, or when a file may exceed the 30.000-word limit and must be split before another skill reads it. Triggers - "pecah naskah", "banyak file", "gabung naskah", "urutkan bab", "manifest naskah", "file kebesaran", "peta struktur", "peta bab".
---

Muat skill `noa-manuscript-intake` (pakai tool skill) lalu ikuti isinya secara literal untuk tugas ini.

Bahan dari pengguna (path file/folder naskah):

$ARGUMENTS

Siapkan manifest: urutan baca yang benar, jumlah kata per file, penegakan batas 30.000 kata per file (file lebih besar ditandai TERLALU BESAR, jangan dipotong diam-diam). Jangan membaca isi untuk skill lain — tugas skill ini hanya intake dan manifest.
