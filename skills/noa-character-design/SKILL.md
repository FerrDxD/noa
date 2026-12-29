---
name: noa-character-design
description: Use when designing or refining character profiles with structured metadata. Handles character sheet creation, missing visual detail format, inconsistent character data across chapters, and umamusume metadata structure. Triggers - "buat desain karakter", "desain profil karakter", "buat sheet karakter", "format profil", "buat karakter umamusume", "karakter konsisten", "metadata karakter", "character sheet".
---

# NOA - Character Design

Membuat profil karakter terstruktur dengan metadata yang jelas. Skill ini fokus pada **struktur data karakter**, bukan ilustrasi atau gambar. Output adalah profil teks yang bisa disimpan, diedit, atau dijadikan referensi untuk penulis, desainer, atau developer.

## Overview

Prinsip inti: setiap karakter harus memiliki profil standar yang bisa dilacak dan dikonsistensikan di seluruh cerita. Skill ini tidak menggambar - hanya membangun **rentang informasi** yang bisa digunakan untuk:
- Referensi penulisan (writer's bible)
- Data pemain (game character sheet)
- Desain 3D (three.js, Blender references)
- Tracking kontinuitas (tidak lupa detail karakter)

## Input

**Wajib:**

- **Jenis Kelamin:** `Laki-laki` | `Perempuan`
- **Umur:** `Tahun` (integer, minimal 1)
- **Ras:** `Umamusume` (atau spesies lain jika applicable)
- **Nama:** string
- **Profesi:** string (seperti: pelari, trener, staf, dll)
- **Status:** string (seperti: aktif, istirahat, pensiun, traumabagi, dll)

**Opsional (isi jika relevan):**

- **Kepribadian:** deskripsi ringkas kepribadian karakter (max 2-3 kalimat)
- **Ciri Visual:** lihat struktur di bawah
- **Latar Belakang:** singkat (max 3-5 kalimat)

## Struktur Ciri Visual

Formulir ini dipisah berdasarkan jenis kelamin, namun kolom dasar sama.

### Untuk Semua Jenis Kelamin:

| Field | Format | Contoh |
|-------|--------|--------|
| **Tinggi** | `cm` (integer) | `165` |
| **Berat** | `kg` (integer) | `52` |
| **Rambut** | warna + gaya | `Cokelat pendek, api di sisi kiri` |
| **Ciri Khas** | deskripsi visual unik | `Bibir merah tua`, `Tatapan kacamata tepat` |

### Perempuan:

| Field | Format | Contoh |
|-------|--------|--------|
| **Dada** | `cm` (integer) | `85` |
| **Pinggang** | `cm` (integer) | `58` |
| **Bokong** | circumference atau ukuran | `S/M/L` atau `75 cm` |

### Laki-laki:

| Field | Format | Contoh |
|-------|--------|--------|
| **Bahu** | `cm` (integer) | `48` |
| **Dada** | `cm` (integer) | `95` |
| **Pinggang** | `cm` (integer) | `78` |

## Alur kerja

1. **Persiapan:** Siapkan info dasar karakter (nama, usia, jenis kelamin, ras, profesi, status).
2. **Isi Kepribadian:** Tulis 1-2 kalimat deskripsi kepribadian (contoh: "Rahasiawan tapi penuh kasih sayang pada rekan tim" atau "Kompetitif, egocentris, butuh validasi terus").
3. **Isi Ciri Visual:** Isi kolom sesuai jenis kelamin di bawah. Gunakan format `nilai + satuan` untuk ukuran badan.
4. **Latar Belakang:** Tulis 1-2 kalimat tentang asal-usul atau peran karakter di cerita.
5. **Verifikasi:** Pastikan semua field terisi atau ditandai "belum ditentukan". Jangan biarkan field kosong sembarangan.

## Output

Setelah dijalankan, skill menghasilkan satu berkas teks (bisa `.md`, `.txt`, atau dibatasi dalam chat) berisi:

- Header: **PROFIL KARAKTER** + nama karakter
- Blok informasi dasar: Jenis Kelamin, Umur, Ras, Nama, Profesi, Status
- Kepribadian: [isi]
- Ciri Visual: [struktur sesuai jenis kelamin]
- Latar Belakang: [isi]
- Catatan: field mana saja masih "belum ditentukan"

## Contoh Output

```
# PROFIL KARAKTER: King Argentine

### Informasi Dasar
- **Jenis Kelamin:** Perempuan
- **Umur:** 2 tahun
- **Ras:** Umamusume
- **Nama:** King Argentine
- **Profesi:** Pelari profesional
- **Status:** Aktif (latihan & balapan)

### Kepribadian
Rahasiawan tapi penuh kasih sayang pada rekan tim Team Regulus. Memiliki dedikasi tinggi pada latihan meski sulit menghadapi tekanan.

### Ciri Visual

**Tinggi:** 165 cm
**Berat:** 52 kg
**Ramput:** Cokelat gelap, panjang hingga bahu, gelombang loose
**Wajah:** Kulit menggelembung dingin, bibir merah muda, mata cokelat besar

**(Perempuan) Dada:** 85 cm
**(Perempuan) Pinggang:** 58 cm
**(Perempuan) Bokong:** 75 cm (S)

### Latar Belakang
Angkatan terbaik Akademi Tracen, dikenal karena kemampuan taktis di lembah Fuchu dan ketertarikan pada mencari junior untuk Team Regulus.

### Catatan
- Semua ukuran dalam cm
- Warna rambut sesuai palet dunia umamusume
- Ciri khas bisa berubah dengan kondisi harian (rambut terbang saat lari, dll)
```

## Aturan kualitas

- **Wajib:** Setidaknya field informasi dasar (jenis kelamin, usia, ras, nama, profesi, status) harus terisi.
- **Jika tidak tahu:** Tulis "Belum ditentukan" - jangan mengisai dengan tebakan.
- **Konsekistensi:** Jika karakter ini akan muncul di beberapa bagian cerita, catat di SOP (Standard Operating Procedure) lain agar format ini selalu digunakan.
- **Tidak ada gambar:** Output hanyalah teks/metadata. Jangan sertakan link gambar, URL, atau deskripsi visual yang terlalu artistis.
- **Rata-rata:** Jika karakter sudah ada dari naskah sebelumnya, cek konsistensi dengan profil sebelumnya sebelum mengubah.

## Common mistakes

| Kesalahan | Perbaikan |
|---|---|
| Mengisi hanya sebagian field | Isi yang bisa, sisanya tulis "Belum ditentukan". |
| Menggunakan satuan campuran (cm + inci) | Gunakan satuan yang konsisten (preferensi: cm). |
| Ciri visual terlalu artistis/poetis | Gunakan factual description: "rambut cokelat gelap" bukan "rambut yang menghayati matahari". |
| Lupa validasi konsistensi dengan profil lama | Cek apakah nama, usia, ras sesuai dengan yang sudah ada. |
| Menambahkan field yang tidak ada di format | Hanya gunakan field yang tercantum di dokumentasi ini. |

## Self-check

- [ ] Semua field informasi dasar terisi (atau ditandai "Belum ditentukan")
- [ ] Kepribadian diisi 1-2 kalimat, bukan novel pendek
- [ ] Ciri visual sesuai format (nilai + satuan untuk ukuran, warna + gaya untuk rambut)
- [ ] Catatan "belum ditentukan" ada jika field masih kosong
- [ ] Tidak ada gambar/link gambar di output
- [ ] Format sesuai jenis kelamin (perempuan: dada/pinggang/bokong; laki-laki: bahu/dada/pinggang)