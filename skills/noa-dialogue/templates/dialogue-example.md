# EXAMPLE: DIALOG ANALISIS & DIFORMAT

## Karakter yang Diuji

### King Argentine (Perempuan, 2 tahun, Pelari Professional)
- **Voice Trait**: Rahasiawan, langsung, casual tapi tajam
- **Signature Phrase**: "Nggak apa-apa", "Kan kan..."
- **Diksi Favorit**: "kok", "yah", "itu semua"
- **Emosi**: Menyembunyikan di balik humor, cepat marah tapi pulih cepat

### Nova (Perempuan, 2 tahun, Pelari Professional)
- **Voice Trait**: Optimis, langsung tujuan, sedikit formal
- **Signature Phrase**: "itu semua", "strategi ini"
- **Diksi Favorit**: "efisien", "peluang", "70%"
- **Emosi**: Masih optimis meski sedang masalah

### Thalassa (Perempuan, kelas dua, Peneliti)
- **Voice Trait**: Analitis, diam-diam, observational
- **Signature Phrase**: "Menurut data...", "Terdapat..."
- **Diksi Favorit**: "data", "koefisien", "menunjukkan"
- **Emosi**: Tenang, sedikit skeptis

---

## Dialog Asli (dieuvaluasi)

King Argentine: "Nggak apa-apa, kan kan cuma butuh waktu sesuaikan strateginya. Kita tunggu evaluasi sore."

Nova: "Benar. Jika kita menyesuaikan jarak 2400m ke kondisi sekarang, kita punya peluang 70% untuk finish kuat. Strategi ini sudah kami uji di latihan tadi."

King Argentine: "Pantes saja Nova selalu punya angka. Alhamdulillah punya rekan seumuran yang kompeten."

Thalassa: "Data dari latihan tadi menunjukkan konsistensi fisik Nova class-first class, namun recover rate perlu diuji lebih lanjut."

---

## Dialog Diformat (Setelah Diproses)

**King Argentine:**
"Nggak apa-apa, kan kan cuma butuh waktu sesuaikan strateginya. Kita tunggu evaluasi sore."

**Nova:**
"Benar. Jika kita menyesuaikan jarak 2400m ke kondisi sekarang, kita punya peluang 70% untuk finish kuat. Strategi ini sudah kami uji di latihan tadi."

**King Argentine:**
"Pantes saja Nova selalu punya angka. Alhamdulillah punya rekan seumuran yang kompeten."

**Thalassa:**
"Data dari latihan tadi menunjukkan konsistensi fisik Nova class-first class, namun recover rate perlu diuji lebih lanjut."

---

## Voice Distinctness Check

### After Format:

**King Argentine**: Bisa dideteksi dari "Nggak apa-apa", "kan kan", "Alhamdulillah" + struktur kalimat casual tapi tajam

**Nova**: Bisa dideteksi dari "Benar.", "itu semua", "70%", "Strategi ini" + struktur kalimat panjang dengan alasan

**Thalassa**: Bisa dideteksi dari "Data dari...", "menunjukkan", "Terdapat..." + bahasa yang lebih analitis/formal

### Before Format (Contoh Blur):
Jika semua karakter bicara "Kalau begitu ya..." tanpa perbedaan kata pilihan, maka voice blur.

---

## Checklist Konsistensi

- [ ] King Argentine: ada "Nggak apa-apa", "kan kan", "Alhamdulillah" → voice khas terjaga
- [ ] Nova: ada "itu semua", "70%", "Strategi ini" → voice khas terjaga
- [ ] Thalassa: ada "Data dari...", "menunjukkan" → voice khas terjaga
- [ ] Tidak ada info keluar dari knowledge state karakter (cek profil masing-masing)
- [ ] Bahasa setting Fuchu JPN konsisten dari awal sampai akhir
- [ ] Mood (rahasiawan/optimis/analitis) terlihat di setiap baris dialog
- [ ] Setiap karakter punya minimal 1 signature phrase yang bisa dideteksi tanpa label nama

---

## Catatan Pembelajaran

**Dulu ( sebelum skill )**: Kalau nggak ada aturan, semua karakter bicara "Kalau begitu ya aku pikir..." dan tidak bisa dideteksi siapa yang berbicara.

**Setelah skill**: Setiap karakter punya "signature elements" yang membuat suara mereka distink:
- King Argentine: kata kasual + pujian Alhamdulillah
- Nova: angka/percentage + kata "strategi"
- Thalassa: kata "data" + struktur analitis

Ini yang membuat pembaca (bahkan tanpa label nama) bisa tahu siapa yang lagi berbicara.