# Skill Impact Log: `noa-manuscript-intake`

## Fixture

- **Nama:** `uma-musume` (tiga bagian novel bahasa Indonesia, sudah dipecah dari dua `.docx` asli - lihat `skill-impact-docs-to-md.md`).
- **File:** `Argentine1.0.md` (16.752 kata), `Argentine2.0.md` (14.558 kata), `Argentine3.0.md` (27.709 kata), plus tiga `.docx` sumber di folder yang sama.
- **Urutan eksplisit pengguna:** 1.0 -> 2.0 -> 3.0.
- **Batas kata:** default 30.000.

## Run

| Run | Folder | Keterangan |
|---|---|---|
| Trial dengan skill (sesi `ses_d4553901fffeHYtUPaFXf0ZuRZ`) | `fixtures/uma-musume/` | Belum ada baseline RED terpisah - ini run kepatuhan pertama. |

## Hasil

| Aturan skill | Hasil |
|---|---|
| Ikuti urutan eksplisit pengguna | Lolos - 01 -> 02 -> 03 sesuai instruksi. |
| Hitung kata dengan skrip, bukan perkiraan | Lolos - regex `\S+` + silang PowerShell `-split '\s+'`, angka sama persis (16.752 / 14.558 / 27.709; total 59.019). |
| Tabel manifest `# \| File \| Kata \| Status \| Catatan` | Lolos. |
| Status salah satu dari `OK` / `TERLALU BESAR` / `KOSONG` / `DILEWATI` | Lolos - 3 `.md` OK, 3 `.docx` DILEWATI + catatan. |
| Semua file sumber muncul di manifest (termasuk yang dilewati) | Lolos - 6 file tercantum. |
| Duplikat, celah nomor, file kosong diperiksa | Lolos - tidak ada; ukuran/awal/SHA-256 berbeda. |
| Naskah tidak diubah | Lolos - SHA-256 sebelum = sesudah untuk ketiga `.md`. |
| Manifest disimpan di folder file pertama | Lolos - `manuscript-manifest.md`. |
| Peta struktur (bab/scene) + kata per bab | Aturan baru di `SKILL.md`; belum diuji dengan fixture saat ini (fixture `.md` tidak punya heading/pemisah). |
| Audit isi (SHA-256, gap nomor, teks rusak) | Aturan baru di `SKILL.md`; belum diuji. |
| Rencana baca bertahap | Aturan baru di `SKILL.md`; belum diuji. |
| Dua format output (markdown + JSON) | Aturan baru di `SKILL.md`; belum diuji. |
| Serahkan ke skill berikutnya | Lolos - urutan 01 -> 02 -> 03, semua siap ke `noa-build-state`. |

## Verifikasi (fixture `uma-musume`)

- Folder: `runs/intake-uma-musume` (tiga file `.md`).
- Kata per file: 16.752 / 14.558 / 27.709; total 59.019.
- Semua status `OK`; struktur: masing-masing satu bab (tanpa heading); scene: 2 / 3 / 5.
- Audit: bersih (SHA-256, UTF-8 valid, akhir dengan newline, tanpa duplikat isi/gap nomor).
- Rencana baca: satu batch per file, semua lengkap.
- Kedua format output ada: `manuscript-manifest.md` dan `manuscript-manifest.json`.
- Sumber tidak berubah (SHA-256 sama sebelum/sesudah).

## Catatan

- Trial memakai `.docx` di folder yang sama tetapi skill/agen tidak memprosesnya (hanya `.md`) - sesuai harapan.
- Kasus `TERLALU BESAR` (file >30k) belum pernah diuji di skill ini karena naskah sudah dipecah sebelum intake; akan diuji saat skill pemecah (`noa-split-manuscript`) dibuat.
- Aturan `SKILL.md` diperluas setelah run trial: peta struktur (bab/scene), audit isi (SHA-256, gap nomor, teks rusak), rencana baca bertahap, dan dua format output (markdown + JSON). Ini pengikutan dari diskusi: intake jadi preflight + pemetaan struktur, bukan sekadar alat loket.

## Status uji

- [x] Multi-file + urutan eksplisit
- [x] Hitung kata + manifest
- [x] Duplikat/celah/kosong
- [x] Sumber tidak berubah
- [x] Peta struktur (bab/scene) - verifikasi di fixture `uma-musume` (satu bab per file, scene 2/3/5)
- [x] Audit isi (SHA-256, UTF-8, newline, duplikat/gap) - bersih di fixture
- [x] Rencana baca bertahap - satu batch per file, semua lengkap
- [x] Dua format output (markdown + JSON) - `manuscript-manifest.md` dan `.json`
- [ ] Penolakan file >30k (`TERLALU BESAR`) - menunggu uji dengan file mentah 31.310 kata
- [ ] Urutan ambigu (tanpa instruksi eksplisit) - belum diuji
