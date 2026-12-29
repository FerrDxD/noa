---
description: Use when a manuscript exists but no session-state file does, when rebuilding or refreshing a novel's Session State from the full text, or when the manuscript is split across several files that must be read in order. Triggers - "buat session state", "build state", "state dari naskah", "rebuild state", "novel baru".
---

Muat skill `noa-build-state` (pakai tool skill) lalu ikuti isinya secara literal untuk tugas ini.

Bahan dari pengguna (path file naskah berurutan, opsional `-o <output>`):

$ARGUMENTS

Eksekusi persis urutan skill: inventaris + hitung kata tiap file, Pass 1 ledger per file (simpan semua ledger, jangan timpa), Pass 2 merge akumulatif 1..N (bagian dinamis dari akhir naskah), coverage check bahwa setiap file sumber punya jejak, audit tiap klaim ke naskah, lalu tulis `session-state.md` lengkap 18 bagian template. Jika argumen kosong, minta daftar file naskah dulu — jangan menebak.
