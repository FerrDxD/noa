# Skill Impact Log: `noa-docs-to-md`

## Fixture

- **Nama:** `uma-musume`
- **File:** `Argentine1.0.docx` (1.200 paragraf, 31.310 kata) dan `Argentine2.0.docx` (1.916 paragraf, 957 di antaranya kosong, 27.709 kata).
- **Karakteristik:** prosa bahasa Indonesia, tanpa tabel/heading/gambar/footnote, tetapi penuh em-dash `—` (209/234) dan run `xml:space="preserve"` (209/288) - titik rawan korosi konversi.
- Ground truth dihitung dengan `word/document.xml` (stdlib ElementTree) sebelum semua run.

## Run

| Run | Output | Keterangan |
|---|---|---|
| Baseline (tanpa skill) | `runs/docs-to-md-uma-musume/baseline/` | Agent menulis converter ElementTree + verifier regex sendiri. Konten lolos (kata/paragraf cocok persis), tapi meninggalkan 2 skrip ad-hoc di folder naskah. |
| 01-skill | `runs/docs-to-md-uma-musume/01-skill/` | Menjalankan skrip bundel skill + protokol verifikasinya. |

## Hasil per dimensi

| Dimensi | Baseline | Dengan skill |
|---|---|---|
| Kata (2 file) | 31.310 / 27.709 - cocok | 31.310 / 27.709 - cocok |
| Paragraf & baris kosong | dipertahankan 1:1 | dipertahankan 1:1 (isi identik, diff 0 hunk; skill menulis LF, baseline menulis CRLF - LF lebih bersih untuk git/cross-platform) |
| Karakter khusus (em-dash, spasi preserve) | utuh | utuh |
| Kebersihan folder naskah | **gagal** - 2 skrip helper (`docx2md.py`, `verify_docx2md.py`) ditinggalkan di folder fixture | lolos - folder akhir = 2 `.docx` + 2 `.md` saja |
| `.doc` lama (binary OLE2) | tidak ditangani (parser zip akan error tak jelas) | ditolak exit 2 + instruksi re-save (teruji) |
| Tabel/gambar/footnote/tracked changes | tidak ada mekanisme laporan | WARN per unsur + laporan jumlah (teruji dengan docx sintetis) |
| File rusak / bentrok nama | tidak ada | exit 1 + pesan jelas (teruji) |
| Report verbatim | n/a | paragraf/kata/unsur per file, cocok dengan ground truth |

## Catatan jujur

- Baseline ternyata **lolos di konten** pada fixture bersih - agen mampu menulis parser sendiri. Nilai skill di sini bukan menyelamatkan konten, melainkan: (1) tool reusable yang sudah diuji, (2) penanganan edge case yang tidak ada di run ad-hoc, (3) disiplin proses (folder naskah tidak boleh tercemar, sumber tidak boleh tersentuh, warning wajib dilaporkan).
- Skor 1:1 (isi, beda line-ending) antara baseline dan skill pada fixture ini = bukti skrip bundel setidak-tidaknya seakurat kerja manual.

## Keputusan yang sudah diselesaikan pengguna

- Urutan baca: `1.0` -> `2.0` -> `3.0` (bisa berubah; diberikan eksplisit oleh pengguna).
- `Argentine1.0` asli (31.310 kata, >30k) dipecah di batas scene `***` (paragraf 629) menjadi dua `.docx` + `.md` baru; `Argentine2.0` asli di-rename menjadi `Argentine3.0`. File asli yang belum dipecah diarsipkan di `runs/docs-to-md-uma-musume/source-original/`.

| Fixture file | Kata | Paragraf | Status |
|---|---|---|---|
| `Argentine1.0.md` | 16.752 | 630 | OK (berakhir dengan `***`) |
| `Argentine2.0.md` | 14.558 | 570 (569 baris) | OK |
| `Argentine3.0.md` | 27.709 | 1.916 (957 kosong) | OK (identik dengan 2.0 asli) |

Verifikasi: gabungan baris `1.0.md` + `2.0.md` identik 1:1 dengan `1.0.md` asli (1.199 baris, 31.310 kata); `3.0.md` identik dengan `2.0.md` asli.

## Status uji

- [x] Fixture bersih (2 file, konten saja)
- [x] `.doc` lama ditolak
- [x] zip rusak ditolak
- [x] heading/tabel/page break/footnote/gambar (docx sintetis, `scripts/test-edge-cases.py`)
- [x] Bentrok nama via `--out`
- [ ] Folder multi-file + file >30k (domain `noa-manuscript-intake`, belum diuji)
