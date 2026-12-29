---
name: noa-idea-refine
description: Use when a set of plausible next-story events within a specified time span (e.g., "3 hari ke depan") is needed, based on the current session state. Handles next-event recommendation, time-span planning, session-state-based ideation, and story continuation ideas. Triggers - "rekomendasi lanjutan", "ide cerita", "rentang waktu", "next events", "story continuation", "time-span planning".
---

# NOA - Idea Refine

## Overview

Membuat rekomendasi kejadian selanjutnya yang paling masuk akal untuk rentang waktu yang ditentukan, berdasarkan **session state** saja. Output: `idea-refine.md`. Skill ini **bukan** untuk menulis satu bab atau satu novel penuh — hanya untuk rentang waktu yang diminta.

## Input

- Satu file session state (mis. `session-state.md`).
- Rentang waktu ditentukan di prompt/user (mis. "3 hari ke depan", "1 minggu", "2 hari").

## Cara menjalankan

1. Baca file session state.
2. Identifikasi dari state:
   - **CURRENT SCENE** (lokasi, waktu, karakter).
   - **CURRENT STORY PROGRESS** (immediate objective, arah cerita).
   - **UNRESOLVED THREADS** (plot thread yang masih terbuka).
   - **PROMISES & COMMITMENTS** (janji yang belum ditepati).
   - **SECRETS** (rahasia aktif).
   - **KNOWLEDGE STATE** (informasi yang diketahui oleh siapa).
   - **Relationship state**, **Current Situation**, **Ongoing External Events** (kalau ada).
3. Tentukan rentang waktu: kejadian yang bisa terjadi dalam rentang waktu setelah kondisi saat ini.
4. Pilih **1–3 rekomendasi** yang paling masuk akal:
   - masing-masing masuk dalam rentang waktu;
   - didukung oleh state (thread open, promise, secret, external event, dst);
   - tidak melanggar **CANON FACTS**;
   - tidak memanfaatkan informasi yang belum diketahui oleh karakter yang bersangkutan.
5. Tulis output `idea-refine.md` di folder yang sama dengan session state (atau path yang ditentukan).

## Penentuan Rentang Waktu

**Rentang waktu dihitung dari CURRENT SCENE di session state:**
- Baca **Date:** di bagian CURRENT SCENE.
- Tambahkan jumlah hari yang ditentukan di input (mis. "3 hari ke depan" = +3 hari).
- Format output: **Hari - Hari** (contoh: "Senin - Rabu").

**Contoh:**
- CURRENT SCENE: "Senin, awal minggu depan"
- Input: "3 hari ke depan"
- Rentang: Senin - Rabu (Senin + 3 = Rabu)

Jika CURRENT SCENE tidak menyebut tanggal spesifik, sebutkan relatif saja (mis. "3 hari ke depan" = "3 hari ke depan").

## Aturan

- Baca hanya session state; jangan mengubah naskah atau file lain.
- Jangan membuat kejadian yang tidak didukung oleh state.
- Jangan memaksa lebih dari 3 rekomendasi; kalau tidak ada cukup, lebih sedikit.
- Jangan mencampurkan fakta dan kemungkinan (MEMORY RULE). Rekomendasi harus masuk akal, bukan pasti.
- Jangan mengubah canon secara retroaktif.

### Aturan Penulisan yang Harus Dipatuhi

- **Hindari duplikasi**: Jangan-ulang kata yang sama dalam satu frasa (contoh: "strategi 2400m untuk 2400m" → "strategi 2400m").
- **Bahasa standar**: Gunakan bahasa yang sesuai PUEBI/EYD. Hindari bahasa tidak baku seperti "egalis" → "sebanding", "jasa" (jika bukan istilah khusus) → "tim/balapan".
- **Kalimat jelas**: Setiap kalimat harus punya subjek dan predikat yang jelas. Hindari kalimat yang samar atau tidak lengkap.
- **Konsisten istilah**: Jika ada istilah khusus (seperti "jasa" dalam konteks balap kuda), gunakan konsisten dan berikan penjelasan bila perlu.

## Output format

`idea-refine.md` berisi:

```markdown
# Rekomendasi Lanjutan

Rentang waktu: <rentang waktu dari input>

1. **Kejadian:** <deskripsi singkat>
   **Tokoh:** <daftar tokoh yang terlibat>
   **Alasan:** <kenapa ini perlu/direkomendasikan>

2. **Kejadian:** ...
```

## Verifikasi

- [ ] Setiap rekomendasi masuk dalam rentang waktu.
- [ ] Setiap rekomendasi didukung oleh state (thread/promise/secret/external event).
- [ ] Jumlah rekomendasi antara 1 dan 3.
- [ ] Tidak ada rekomendasi yang melanggar canon.

## Self-check

- [ ] Session state terbaca; tidak ada file lain yang dibaca/mengubah.
- [ ] Rentang waktu jelas dari input.
- [ ] Output `idea-refine.md` ada dan berformat sesuai aturan.
