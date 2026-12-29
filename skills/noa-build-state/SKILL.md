---
name: noa-build-state
description: Use when a manuscript exists but no session-state file does, when rebuilding or refreshing a novel's Session State from the full text, or when the manuscript is split across several files that must be read in order. Handles multi-file canon accumulation, missing session-state.md, part-coverage bugs where state only reflects the final part, and per-file ledger merge requirements. Triggers - "buat session state", "build state", "state dari naskah", "rebuild state", "novel baru", "session state missing", "canon accumulation", "multi-file merge".
---

# NOA - Build Session State

## Overview

Membangun `session-state.md` dari naskah novel. Naskah adalah satu-satunya sumber kebenaran.

**Prinsip inti: ekstrak, jangan karang.** Setiap isi state harus bisa dilacak ke naskah. Kalau naskah tidak menyebutkannya, tulis "belum diketahui" - jangan diisi dengan tebakan yang terdengar masuk akal.

Skill ini **sudah menyertakan script eksekusi** (`scripts/build-state.py`) yang mengikuti alur: Pass 1 (ledger per file) → Pass 2 (merge) → Coverage check → Output.

## Eksekusi Script

Skill ini sekarang **bisa dieksekusi** melalui script Python yang ada di `scripts/build-state.py`.

### Cara Menggunakan Script

**1. Jalankan script:**
```bash
cd skills/noa-build-state/scripts
python build-state.py <file-naskah-1.md> <file-naskah-2.md> ... -o <output-path.md>
```

**2. Contoh:**
```bash
# Satu file
python build-state.py ../fixtures/uma-musume/Argentine1.0.md

# Banyak file (urutan penting)
python build-state.py ../fixtures/uma-musume/Argentine1.0.md ../fixtures/uma-musume/Argentine2.0.md ../fixtures/uma-musume/Argentine3.0.md -o session-state.md
```

### Cara Manual (tanpa script)

Jika ingin membangun state secara manual (misalnya untuk debugging atau mempelajari prosesnya):

1. **Inventaris** - Daftar file yang dibaca, urut, beserta jumlah kata.
2. **Pass 1 - ledger per file** - Baca berurutan, satu per satu. Untuk setiap file, tulis ledger ringkas (maks. ~40 baris) berisi: identitas/nama baru, kejadian berdampak + konsekuensi, perubahan karakter/relasi/pengetahuan, item, lokasi, thread yang dibuka/ditutup, janji, kontradiksi. Simpan SEMUA ledger sampai akhir - jangan menimpa ledger file sebelumnya.
3. **Pass 2 - merge** - Gabungkan semua ledger (bagian akumulatif) dan isi bagian dinamis dari file terakhir.
4. **Coverage check** - Pastikan setiap file sumber punya jejak di state.
5. **Audit** - Bandingkan tiap klaim state dengan naskah.
6. **Tulis output** - Simpan ke `session-state.md` yang mengikuti template.

## Input

Wajib:

- **Naskah**: satu file, beberapa file, atau satu folder berisi banyak file.

Opsional:

- Session State lama (untuk diperbarui, bukan dibuat dari nol).
- Preferensi bahasa isi state (default: bahasa naskah).
- Path output.

Jika tidak ada naskah: berhenti. Jangan membangun state dari judul, sinopsis, atau template kosong.

## Multi-file dan batas ukuran

- Untuk banyak file, folder, atau file besar: siapkan dulu dengan skill `noa-manuscript-intake` (urutan, hitung kata, batas 30.000 kata per file, manifest).
- Jika menerima beberapa file langsung: baca berurutan sesuai urutan yang diberikan, jangan ditempel sekaligus.
- Jika ada file yang jelas melebihi batas dan belum dipecah: berhenti untuk file itu dan minta dipecah - jangan memotong naskah diam-diam.

## Alur kerja

1. **Inventaris.** Daftar file yang dibaca, urut, beserta jumlah kata masing-masing.
2. **Pass 1 - ledger per file.** Baca berurutan, satu per satu. Untuk setiap file, tulis ledger ringkas (maks. ~40 baris) berisi: identitas/nama baru, kejadian berdampak + konsekuensi, perubahan karakter/relasi/pengetahuan, item, lokasi, thread yang dibuka/ditutup, janji, kontradiksi. Simpan SEMUA ledger sampai akhir - jangan menimpa ledger file sebelumnya. Setelah ledger satu file selesai, lepaskan detail mentah naskahnya - jangan menumpuk seluruh naskah sebagai kutipan.
3. **Pass 2 - merge dari semua ledger, urut 1..N.** Bagian akumulatif digabung, bukan diganti; bagian dinamis diambil dari akhir naskah. Lihat "Aturan merge" di bawah.
4. **Coverage check.** Pastikan setiap file sumber punya jejak di state (minimal satu fakta/perkembangan/kejadian dari file itu).
5. **Audit.** Bandingkan tiap klaim state dengan naskah. Hapus yang tidak bisa dilacak.
6. **Tulis output.**

## Aturan merge (multi-file)

State akhir harus mewakili SELURUH naskah 1.0..N, bukan hanya bagian akhir.

- **Akumulatif - gabung, jangan timpa:** CANON FACTS, CHARACTER DEVELOPMENT LOG, UNRESOLVED THREADS, PROMISES, IMPORTANT ITEMS, KNOWLEDGE STATE, SECRETS. Fakta dari file pertama tetap ada kecuali naskah eksplisit menyatakan retcon.
- **Dinamis - menang dari akhir:** CURRENT SCENE, RECENT EVENTS (dibatasi kejadian terakhir), SESSION CHECKPOINT. Hanya bagian ini yang boleh sepenuhnya mengikuti bagian akhir naskah.
- **Update, bukan replace:** file yang lebih baru hanya boleh MENGUBAH nilai lama (mis. thread Open -> Resolved, trust Medium -> High) dengan menyebut kejadian pemicunya. Nilai lama tidak dihapus diam-diam.
- **Kejadian besar awal** tidak hilang saat RECENT EVENTS dipangkas: ringkas di STORY PROGRESS dan catat di CANON FACTS.

## Apa yang diekstrak

Ikuti bagian-bagian di `templates/session-state.md`:

- **CURRENT SCENE** - dari akhir naskah: waktu, tempat, karakter yang hadir, situasi, atmosfer.
- **STORY PROGRESS** - arc, fase, ringkasan, tujuan langsung, arah jangka panjang.
- **RECENT EVENTS** - hanya kejadian berdampak; sertakan konsekuensi.
- **CHARACTER STATES** - mood, tujuan, kekhawatiran, kondisi emosi, sikap ke MC, perkembangan terbaru.
- **RELATIONSHIP STATE** - status, trust, kedekatan, dinamika, pengalaman bersama, isu belum selesai.
- **KNOWLEDGE STATE** - siapa tahu apa. Pisahkan per karakter; jangan meratakan.
- **SECRETS** - rahasia aktif, siapa tahu, siapa belum, status (Hidden/Suspected/Revealed), konsekuensi bila terungkap.
- **UNRESOLVED THREADS** - subplot yang masih terbuka.
- **PROMISES & COMMITMENTS** - janji antar karakter dan statusnya.
- **IMPORTANT ITEMS** - benda yang punya relevansi.
- **LOCATIONS & MOVEMENT** - posisi sekarang dan tempat yang penting.
- **SOCIAL STATE**, **DEVELOPMENT LOG**, **CANON FACTS**, **RECENT DIALOGUE CONTEXT**, **EMOTIONAL TENSION**, **NEXT POSSIBILITIES**, **SESSION CHECKPOINT**.

## Aturan kualitas

- **FACT vs dugaan:** hanya tulis yang benar-benar terjadi di naskah. Rumor, dugaan karakter, dan janji yang belum ditepati masuk sebagai RUMOR/ASSUMPTION/PROMISE - jangan dinaikkan jadi fakta.
- **Rahasia:** jangan anggap satu informasi diketahui semua karakter. Isi KNOWLEDGE STATE dari apa yang benar-benar ditunjukkan per karakter; jika tidak jelas, tulis "tidak diketahui" atau "ambigu".
- **Kontradiksi naskah:** jika naskah tidak konsisten (nama, usia, benda, status), jangan diam-diam memilih. Catat keduanya beserta lokasi (file/bab) dan tandai perlu keputusan pengarang.
- **Jangan menambah canon** yang tidak ada di naskah, sekalipun terdengar wajar untuk genre-nya.
- **Kutipan:** dialog penting disalin pendek dan persis; jangan parafrase lalu diberi tanda kutip.
- **Provenance:** untuk fakta besar atau meragukan, catat asalnya (file + bab/adegan).
- **Rujukan baris:** jangan mengarang nomor baris. Untuk provenance, gunakan nama bab/adegan atau kutipan pendek persis; jika posisi tidak pasti, tulis "sekitar adegan X" - bukan "ms. 887-ish".
- **"Known by Everyone":** hanya untuk informasi yang benar-benar publik di dunia cerita. Informasi dari surat pribadi, rahasia istana, atau dialog privat masuk ke karakter/kelompok spesifik, bukan "everyone".
- **Penilaian relasi:** jangan menurunkan trust atau kedekatan tanpa bukti eksplisit di naskah; sebutkan buktinya jika penilaian berbeda dari kesan umum.
- **Nama:** semua nama, gelar, dan ejaan mengikuti naskah; jangan dinormalkan sendiri.
- **Bahasa:** heading template dipertahankan; isi mengikuti bahasa yang diminta, default bahasa naskah.
- **Semua bagian naskah:** jangan bangun state hanya dari bagian akhir. Bagian akhir hanya menentukan CURRENT SCENE, RECENT EVENTS, dan CHECKPOINT; canon, perkembangan karakter, dan thread berasal dari seluruh naskah.

## Output

- Satu dokumen `session-state.md` terisi (semua bagian template; bagian yang belum ada datanya ditulis "Belum ada di naskah", jangan dihapus).
- Header ringkas: judul kerja, sumber (daftar file + jumlah kata), bahasa.
- Jika environment mendukung tulis file: simpan `session-state.md` di folder naskah pertama (atau path yang diminta), lalu tampilkan ringkasan singkat - bukan seluruh dokumen.
- Jika tidak: keluarkan dokumen penuh.
- Opsional, hanya jika diminta: catatan audit (kontradiksi, info ambigu, bagian yang tipis).

## Jika input tidak lengkap

- **Tanpa naskah:** berhenti dan minta naskah.
- **File >30k kata:** minta dipecah; jangan paksa.
- **Naskah berakhir di tengah adegan:** bangun state sampai titik terakhir dan tandai bahwa naskah terpotong.
- **Ada State lama tetapi naskah tidak lengkap:** perbarui hanya bagian yang tercakup naskah; jangan hapus fakta lama yang tidak bisa dibandingkan.

## Red flags

- Mengisi state dengan tebakan "biasanya" atau konvensi genre.
- Menyalin seluruh paragraf naskah ke state.
- Menulis rahasia sebagai "diketahui semua orang".
- Menggabungkan beberapa file jadi satu blok besar sebelum membacanya.
- Melewati file >30k kata tanpa laporan.
- Memilih diam-diam saat naskah kontradiktif.
- Mengubah ejaan nama.

## Self-check

- [ ] Semua file sumber terdaftar, berurutan, dengan jumlah kata.
- [ ] Setiap file sumber punya jejak di state (kejadian/fakta/perkembangan dari file itu), bukan hanya bagian akhir.
- [ ] CANON FACTS dan DEVELOPMENT LOG tidak hanya berisi isi bagian akhir.
- [ ] Tidak ada file >30k kata yang diproses tanpa persetujuan.
- [ ] Setiap bagian template terisi atau ditandai "belum ada".
- [ ] Tidak ada fakta yang tidak bisa dilacak ke naskah.
- [ ] Knowledge state dan secrets konsisten per karakter.
- [ ] Kontradiksi naskah dicatat, bukan dirapikan diam-diam.
- [ ] Kutipan dialog persis.
- [ ] Nama dan istilah sesuai naskah.
- [ ] Nomor baris tidak dikarang, "everyone" hanya untuk info publik, dan penilaian relasi punya bukti.

## Common mistakes

| Kesalahan | Perbaikan |
|---|---|
| Mengisi CURRENT SCENE dengan situasi awal naskah | Ambil dari bagian **akhir** naskah. |
| Menulis semua rahasia sebagai "Unknown / Hidden" | Cek siapa yang benar-benar tahu di adegan itu. |
| Menyalin ringkasan panjang per bab | Simpan hanya kejadian yang mengubah karakter, relasi, dunia, atau plot. |
| Menggabungkan file lalu membaca sekali | Baca satu per satu, tulis ledger per file, merge setelah semua dibaca. |
| State hanya mencerminkan bagian akhir naskah | Bagian akumulatif (canon, development, thread) digabung dari semua ledger; hanya CURRENT SCENE/RECENT EVENTS/CHECKPOINT yang mengikuti akhir. |
| Menganggap naskah konsisten | Catat kontradiksi dengan lokasinya. |
| Menormalkan nama panggilan | Pertahankan ejaan naskah; catat alias di identitas ganda. |
