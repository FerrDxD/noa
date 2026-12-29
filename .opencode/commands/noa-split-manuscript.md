---
description: Use when a manuscript .md file exceeds the 30.000-word limit (rejected as TERLALU BESAR by noa-manuscript-intake) or must be split into ordered parts. Triggers - "pecah naskah", "file kebesaran", "split manuskrip", "lebih dari 30k kata", "pecah jadi beberapa bagian".
---

Muat skill `noa-split-manuscript` (pakai tool skill) lalu ikuti isinya secara literal untuk tugas ini.

Bahan dari pengguna (path file .md yang perlu dipecah):

$ARGUMENTS

Pecah memakai script bundel skill hanya di batas scene/bab (tidak pernah tengah adegan), tiap bagian ≤ batas, lalu verifikasi gabungan bagian sama persis 1:1 dengan sumber. Jangan mengubah isi.
