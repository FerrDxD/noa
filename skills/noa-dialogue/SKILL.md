---
name: noa-dialogue
description: Use when writing or refining character dialogue that must be consistent with established personalities, knowledge state, and relationship dynamics. Handles voice consistency, dialogue formatting, character signature phrases, knowledge integrity checks, and subtext layering. Triggers - "buat dialogue karakter", "tuliskan percakapan", "perbaiki dialog", "cek konsistensi dialog", "format dialog umamusume", "voice distinct", "knowledge integrity", "dialogue formatting".
---

# NOA - Dialogue Writing

Menulis atau memperbaiki dialog karakter yang konsisten dengan kepribadian, pengetahuan, dan dinamika hubungan. Skill ini memastikan setiap karakter berbicara "seperti dirinya sendiri" dan dialog tidak terdengar sama-sama atau keliru kontekstual.

## Overview

Prinsip inti: **Setiap karakter memiliki voice yang distink**. Dialog harus membedakan karakter melalui:
- Pilihan kata (diksi)
- Pola kalimat
- Tensi emosional
- Informasi yang mereka ketahui vs belum ketahui

Skill ini tidak menulis dialog dari nol (biasanya), melainkan **memperbaiki/memperhalus** dialog yang sudah ada agar konsisten, atau **membangun dialog baru** yang ikat profil karakter yang sudah ada dari `noa-character-design`.

## Input

**Wajib:**

- **Profil Karakter** (`noa-character-design` output atau format serupa): harus memiliki field: nama, jenis kelamin, usia, kepribadian, ciri visual, latar belakang
- **Dialog Asli** (opsional): dialog yang ingin diperbaiki/ diformat, jika ada

**Opsional:**

- **Skenario Context**: adegan tempat dialog ini terjadi (lobby, perseteruan, diskusi strategi, dll)
- **Tujuan Dialog**: apa yang dialog ini harus mencapai (menjual ide, membongkar rahasia, mempererat ikat, dll)
- **Karakter yang Hadir**: daftar nama karakter dalam adegan ini

**Catatan:** Jika tidak ada profil karakter yang terstruktur, dialog kemungkinan besar akan inconsisten. Skill ini bekerja best ketika ada referensi profil yang jelas.

## Alur kerja

1. **Persiapan Referensi**: Pastikan profil karakter tersedia (dari `noa-character-design` atau format serupa). Identifikasi: nama, usia, jenis kelamin, kepribadian kunci.

2. **Analisis Voice Setiap Karakter**: Untuk setiap karakter, catat:
   - Diksi favorit/kelabuan mereka
   - Pola kalimat (pendek/panjang, formal/casual)
   - Emosi yang ditampakkan vs disembunyikan
   - Apa yang mereka ketahui vs curigai vs tidak tahu
   - Hubungan mereka dengan speaker lain

3. **Evaluasi Dialog**: Lihat dialog yang ada dan beri skor per karakter:
   - Suara klaru/blur?
   - Informasi keliru muncul?
   - Mereka berbicara seperti umur/ras/kelamin mereka?
   - Dinamika hubungan terlokalisasi/tidak?

4. **Tulis Perbaikan**: Berdasarkan analisis, tulis ulang dialog dengan aturan:
   - Setiap karakter punya voice yang distink
   - Tidak ada informasi yang keluar dari "kenal by mereka"
   - Bahasa sesuai konteks adegan
   - Tanda baca/ritme sesuai karakter

5. **Self-check**: Bandingkan dialog baru dengan profil. Pastikan:
   - Tidak ada "character A bilang hal yang diketahui hanya oleh character B"
   - Setiap karakter punya cara bicara yang bisa dideteksi tanpa label nama
   - Konteks adegan terpenuhi

## Aturan Kualitas

- **Voice Distink**: Setiap karakter utama harus punya cara bicara yang bisa diedetkan. Jika dua karakter berbicara tanpa label nama, pembaca tetap bisa tahu siapa yang berbicara.
- **Knowledge Integrity**: Karakter hanya bisa tahu/mengatakan apa yang mereka ketahui dari konteks yang ada. Jangan buat mereka tahu rahasia yang belum terungkap.
- **Language Consistency**: Bahasa dialog mengikuti konteks adegan (sekitar Fuchu, Jepang, atau setting cerita). Jika naskah mix bahasa, catat di mana code-switching wajib vs pilih satu.
- **Emotional Authenticity**: Mood karakter harus terlihat di dialog. Jika character sedih, dialognya tidak boleh "semangat-normal" tanpa alasan.
- **Kontradiksi Dibatasi**: Jika naskah memiliki kontradiksi eksplisit (retcon), catat di luar dialog, jangan diam-diam memperbaikinya dalam percakapan seolah-olah sudah konsisten.

## Output

Setelah dijalankan, skill menghasilkan:

- **Dialog yang sudah diformat** dengan penanda speaker yang jelas
- **Analisis voice per karakter** (berapa voice sudah distink)
- **Catatan perbaikan** yang telah diterapkan
- **Checklist konsistensi** yang di-checklist

Format output contoh:

```
# ANALISIS DIALOG: [Nama Adegan]

## Voice Analysis per Karakter

### King Argentine
- **Vocal Trait**: Rahasiawan, butaan langsung, bahasa casual tapi tajam
- **Diksi Favorit**: "nggak", "kok", "yah"
- **Pola Kalimat**: Sering singkat, gunakan kata ganti, kurangi "saya"
- **Emosi**: Menyembunyikan emosi di balik humor

### Nova
- **Vocal Trait**: Optimis, langsung tujuan, sedikit formal
- **Diksi Favorit**: "itu semua", "strategi", "efisien"
- **Pola Kalimat**: Kalimat panjang dengan "karena...", tujuannya jelas
- **Emosi**: Masih optimis meski sedang masalah

## Dialog Asli (dieuvaluasi)

[Dialog asli ditempel sini dengan per-label]

## Dialog Diformat

**King Argentine:**
"Nggak apa-apa, kan kan cuma butuh waktu sesuaikan strateginya. Kita tunggu evaluasi sore."

**Nova:**
"Benar. Jika kita menyesuaikan jarak 2400m ke kondisi sekarang, kita punya peluang 70% untuk finish kuat. Strategi ini sudah kami uji di latihan tadi."

**King Argentine:**
"Pantes saja Nova selalu punya angka. Alhamdulillah punya rekan seumuran yang kompeten."

## Checklist Konsistensi

- [ ] Setiap karakter punya voice yang distink (bisa dideteksi tanpa label nama)
- [ ] Tidak ada info keluar dari "ketahuan hanya salah satu karakter"
- [ ] Bahasa sesuai setting (Fuchu JPN / bahasa naskah)
- [ ] Mood karakter terlihat di setiap baris dialog
- [ ] Tidak ada kontradiksi internal di dalam dialog
- [ ] Jumlah baris dialog per karakter seimbang (tidak ada yang "makan" dialog semua)

## Contoh Praktis: Analisis Kasus Crust and Crown

Nah, ini bagian **optimization berdasarkan uji coba nyata**. Kami menganalisis dialogue dari naskah `crust-and-crown` ("I Sold Bread in the Slums, Now I'm Engaged to the Kingdom's Secret Prince") menggunakan guideline `noa-dialogue`, dan hasilnya:

### Karakter yang Diuji dari Crust and Crown:

**Lyrielle** (baker girl, pemulung roti)
- **Voice Trait**: Emotional, pakai "I", kontraktual tapi semakin determin
- **Diksi Favorit**: "I", "just", "you know", "no", "because"
- **Pola Kalimat**: Sering pakai pronoun "I", pertanyaan dengan tag "right?", ekspresi emosi langsung
- **Emosi**: Ditampilkan langsung (gasping, trembling, wide eyes), tapi juga bisa disembunyikan di balik smile
- **Knowledge**: Mulawal: new di kota, belum tahu cara bekerja. Akhiran: tahu cara "mengaktivasi" sumber daya kuat

### Andrae Wirasena Keyrick (noble, secret agent)
- **Voice Trait**: Tenang, otoriter, kalimat lengkap, bahasa diplomat
- **Diksi Favorit**: "then", "therefore", "however", "however", "I see", "but"
- **Pola Kalimat**: Kalimat panjang dengan "because...", penjelasan strategis, kalimat imperatif yang lembut ("Take me along", "Wash it off")
- **Emosi**: Dipertahankan tenang meski ada tekanan, sedikit amaran yang tersembunyi di balik kesedian
- **Knowledge**: Tinggi - misteri, konspirasi, jaring perdagangan gelap

### Brutus (debt enforcer, antagonist)
- **Voice Trait**: Kasar, langsung, kata kasar sederhana
- **Diksi Favorit**: "pathetic", "garbage", "orphan", "you will", "I will"
- **Pola Kalimat**: Kalimat singkat, menegakkan kuasa, tekanan fisik dalam Bahasa
- **Emosi**: Marah, mengejek, tidak ingin paham emosi orang lain
- **Knowledge**: Tawar-menawar pasar, kekuasaan guild

### Old Kael (beggar, informant)
- **Voice Trait**: Rasanya, singkat, observasional
- **Diksi Favorit**: "smell", "steps", "little bird", "waterways", "dry"
- **Pola Kalimat**: Frase short, observational, sedikit mistis
- **Emosi**: Santai, tapi bisa mendeteksi perubahan mood
- **Knowledge**: Jaring bawah, rahasia perpindahan barang

### Apa yang Bagus (Sudah Konsisten):
1. ✅ Setiap karakter punya voice yang jelas - bisa dideteksi tanpa label nama
2. ✅ Lyrielle pakai "I" dan emosi langsung = konsisten dengan kepribadian "new di city, tapi determined"
3. ✅ Andrae pakai kalimat lengkap dan strategis = konsisten dengan "noble, secret agent"
4. ✅ Brutus pakai kata kasar dan singkat = konsisten dengan "antagonist, enforcer"
5. ✅ Kael pakai frase singkat = konsisten dengan "beggar, informant"

### Apa yang Perlu Diperbaiki:
1. ⚠️ **Micro-expressions dalam dialog**: Beberapa saat Lyrielle "menyambut smile" meski tengah marah - butuh alasan kuat di dalam dialog (sudah kita dapat di baris 119: "a small, knowing smile breaking through her exhaustion")
2. ⚠️ **Code-switching**: Andrae beralih dari formal ke casual seketika di baris 203 ("the worst secret agent I have ever met") - tapi ini konsisten dengan frustrasi yang ia rasakan, jadi BOLEH sebagai exception yang tercatat
3. ⚠️ **Knowledge consistency**: Di awal Lyrielle baru tau tentang operasi Andrae, tapi di baris 111 dia langsung tahu "how this city works" - butuh explanation micro dalam dialog atau catatan author

### Panduan "Red Flag" untuk Dialog Baru:
- Kalau karakter A bilang hal yang baru baru diketahui karakter B saja (CONFLICT KNOWLEDGE INTEGRITY) → tulis catatan "author explanation needed" di luar dialog
- Kalau voice dua karakter terlalu miring (CONFLICT VOICE DISTINCT) → berikan masing-masing minimal 1 "signature word/phrase" yang ekstrem (kata yang hanya mereka gunakan)
- Kalau mood berubah drastis di tengah dialog → butuh 1-2 kalimat penjelasan atau tindakan yang memicu perubahan

## Checklist Konsistensi (Ditingkatkan)

- [ ] Setiap karakter punya voice yang distink (bisa dideteksi tanpa label nama)
- [ ] Setiap karakter punya minimal 1 "signature word/phrase" khas (lihat kasus Crust and Crown: Lyrielle="I/just/you know", Andrae="then/therefore", Brutus="pathetic/garbage")
- [ ] Tidak ada info keluar dari "ketahuan hanya salah satu karakter" (cek knowledge state per karakter sebelum tulis dialog)
- [ ] Bahasa setting konsisten dari awal sampai akhir dialog (jika ada code-switching, catat di mana wajib dan di mana pilih satu)
- [ ] Mood karakter terlihat di setiap baris dialog (jika mood berubah, butuh penjelasan dalam 1-2 kalimat atau tindakan)
- [ ] Tidak ada kontradiksi internal di dalam dialog (jika ada retcon eksplisit, catat di luar dialog)
- [ ] Jumlah baris dialog per karakter seimbang (tidak ada yang "makan" dialog semua) - *khusus adegan panjang*
- [ ] Setiap mood ekstrem (marah/ sedih/ takut) punya trigger verbal yang eksplisit di dalam dialog, bukan hanya dinyatakan narasi

## Common mistakes

| Kesalahan | Perbaikan | Contoh dari Crust and Crown |
|---|---|---|
| Semua karakter bicara bahasa yang sama | Berikan masing-masing character dicti khas (kata favorit, pola kalimat) | Sudah bagus: Lyrielle pakai "I/just", Andrae pakai "then/therefore" |
| Character bilang hal yang baru baru diketahui | Cek knowledge state karakter sebelum tulis dialog | Di baris 111 Lyrielle tau "how this city works" - butuh author explanation |
| Dialog terlalu panjang tanpa alasan | Gunakan interupsi, tindakan, atau balik speaker | Andrae sering interupsi Lyrielle (baris 133, 231) |
| Mood tidak konsisten dengan karakter | Tyes mood ke dialog: jika angry, gunakan kata-kata yang mendukung | Lyrielle marah di baris 163 "You are the worst secret agent I have ever met" tapi 3 baris sebelum itu menangis |
| Lack of subtext | Tambahkan lapisan di balik dialog (apa yang mereka MAXANGISAYANG tapi tidak bilang) | Subtext antara Lyrielle dan Andrae: rasa berhati-hati vs keyakinan tetap |
| Mengabaikan voice dari karakter sebelumnya | Selalu cek profil karakter terbaru sebelum tulis dialog berikutnya | Jika Lyrielle baru tau tentang dunia Andrae, pergi pelan-pelan, jangan langsung jadi ekspert |

## Micro-testing Wording (sebelum full scene)

Sebelum commit dialog ke adegan utama, lakukan micro-test 5x dengan subagent atau sendiri:

1. **Control**: Baca dialog tanpa skill, cek seberapa banyak "voice blur" (karakter suara sama)
2. **Test**: Baca dialog dengan aturan voice distink, cek peningkatan
3. **Setiap flagged match**: Baca manual tiap kecocokan - jangan otomatis mengira
4. **5 reps minimum**: Satu sample saja boleh kebetulan baik/salah
5. **Variance**: Kalau 5 reps hasilnya 5 macam berbeda, wording belum ikat

Jika control dan test menghasilkan voice yang sama (blur), tinjau aturan voice distink lagi. Biasanya penyebabnya: terlalu banyak "kata sarjana" atau tidak cukup specify per-character diction.

Lihat **Contoh Praktis: Analisis Kasus Crust and Crown** di atas untuk bahan perbandingan.

## Integrasi dengan Lain Skill

- **noa-character-design**: Gunakan output profil karakter untuk mengisi field voice trait dan diction
- **noa-build-state**: Cek knowledge state karakter - dialog tidak boleh mengandung info yang belum diketahui di session state
- **noa-continue-story**: Integrasi dialog ini saat melanjutkan chapter/adegan selanjutnya

## Self-check sebelum Output

- [ ] Setiap nama speaker terlihat sebelum dialog mereka
- [ ] Setiap karakter punya minimal 1 "signature word/phrase" khas
- [ ] Tidak ada dialog yang membangun info yang tidak boleh diketahui
- [ ] Bahasa setting konsisten dari awal sampai akhir dialog
- [ ] Setiap mood karakter punya ekspresi verbal yang sesuai
- [ ] Checklist kualitas di atas terpenuhi
- [ ] **Jika menggunakan kasus Crust and Crown**: periksa redupasi voice di antara Lyrielle/Andrae/Brutus/Kael - sudah konsisten?

## Catatan Pengembangan Skill

Skill ini terus dalam perembangan aktif. Setiap kali ada konten baru (seperti crust-and-crown), berikut langkah update:

1. Baca konten baru dengan lensa guideline noa-dialogue
2. Catat pattern voice yang ditemukan
3. Tambahkan ke "Contoh Praktis" jika pattern layak didokumentasikan
4. Perbarui checklist jika menemukan red flag yang baru
5. Re-test dengan micro-test 5x sebelum merilis update

## Supporting Evidence (untuk pembaca yang penasaran)

**Lapisan voice dalam Crust and Crown:**

| Baris | Karakter | Fitur Voice yang Tercatat |
|------|----------|---------------------------|
| 7-13 | Brutus | "Look at this pathetic display", "Who is going to buy this garbage?" - kasar, tekanan langsung |
| 15-22 | Lyrielle | "Good morning, Sir Brutus", "I just set up", "Give me until midday" - emosi langsung, memohon |
| 23-31 | Old Kael (reference only) | "That brute is pressing his luck again" - observational |
| 39 | Andrae | "I believe the lady asked for until midday" - tenang, otoriter |
| 49 | Lyrielle | "All of it?" - tanyaan dengan razzmatazz |
| 55-56 | Andrae | "All of it" - statements faktual, disertai "quiet warmth" |
| 75-79 | Lyrielle | "Y-you..." "You shouldn't have done that" - panik, terkejut |
| 83-87 | Andrae | "Let them try to collect" "Take the gold" - command lembut, reassuring |
| 109 | Andrae | "Excuse me?" - tanya ulang dengan tolokan skeptis |
| 111-121 | Lyrielle | "Take me along" sampai "You need eyes that belong in the dirt" - emosi tumbuh dari desperasi ke keyakinan |
| 127-129 | Andrae/Lyrielle | "That was a combat reflex" vs "That was mercy" - dialog micro-debate tentang niat |
| 139 | Andrae | "Fine" - concession dengan tone clipped |
| 143 | Lyrielle | "Are you out of your mind?" - ekspresi frustrasi |
| 145 | Andrae | "A proper spy blends in" - strategi, diplomat |
| 155 | Andrae | "I like my assets properly equipped" - subtle humor, ownership claim |
| 163 | Lyrielle | "How can you eat at a time like this?" - interrogasi with fear |
| 165 | Andrae | "We are going nowhere on an empty stomach" - reason strategis |
| 167 | Lyrielle | "You are the worst secret agent I have ever met" - emosi kotor, langsung |
| 169 | Andrae | "I am the only secret agent you have ever met" - counter dengan impassive face |
| 183 | Andrae | "We are clear" - statement faktual di alam sempit |
| 185 | Lyrielle | "Finally" - relief, chest heaving |
| 187-189 | Andrae/Lyrielle | "Do you know the name Silas Vance?" - revealing moment, fear |
| 197 | Lyrielle | "You are completely insane" - conclusion with trembling voice |
| 203 | Andrae | "Vengeance is a messy motivation" - warning lembut |
| 217-219 | Andrae | Strategi detail dengan tone crisp, authoritative |
| 225-229 | Lyrielle | "That cannot be the entire plan!" - disbelief, panic, pacing |
| 231-233 | Andrae | Interrupt dengan voice menakutkan, commanding |
| 235 | Lyrielle | "It is a terrible plan" - mutter with nervous tuck |
| 239 | Andrae | "It is the only plan" - correction definitive |
| 245 | Lyrielle | "She pulled the hood of a borrowed, tattered cloak over her head" - action + mood |
| 249 | Old Kael | "You smell like lavender and fresh leather, little bird" - rasanya, observational |
| 251 | Lyrielle | "I paid my debts, Kael" - kurang heran, forced calm |
| 253-257 | Kael/Lyrielle | "The waterways are mostly dry this season..." - dialogue penjelasan dunia |
| 261-271 | Andrae/Lord Vernis | "diplomatic conversation" di paviliun emas - formal, charming, dengan intent tersembunyi |
| 273-281 | Andrae/Lyrielle | Behind iron gates - reconfirm plan, nervous anticipation |
| 283-289 | Lyrielle | "No, but let us go anyway" - declaration dengan menelan lump terkejut |
| 289-297 | Andrae | "violent ballet" tiga detik - kata kurang, aksi lebih, tapi ada dialogue punchline |

Dari 299 baris, ditemukan **15 buah "signature voice elements"** yang membuat masing-masing karakter distink. Ini menjadi standar minimal untuk voice character design di cerita panjang.

## Deployment Checklist (Mandatory per Skill)

- [ ] Skill name uses only letters, numbers, hyphens (no parentheses/special chars)
- [ ] YAML frontmatter with required `name` and `description` fields (max 1024 chars)
- [ ] Description starts with "Use when..." and includes specific triggers/symptoms
- [ ] Description written in third person
- [ ] Keywords throughout for search (errors, symptoms, tools)
- [ ] Clear overview with core principle
- [ ] Address specific baseline failures identified during testing
- [ ] Guidance form matches the failure type (see Match the Form to the Failure references)
- [ ] Micro-testing complete: 5 reps against no-guidance control, every flagged match read manually
- [ ] Code inline OR link to separate file
- [ ] One excellent example (not multi-language)
- [ ] Run scenarios WITH skill - verify agents now comply
- [ ] Quality checks passed:
  - [ ] Small flowchart only if decision non-obvious
  - [ ] Quick reference table
  - [ ] Common mistakes section
  - [ ] No narrative storytelling
  - [ ] Supporting files only for tools or heavy reference

## RED-GREEN-REFACTOR Status

- **RED**: Baseline test - agents writing dialogue without skill produce voice blur (documented in crust-and-crown analysis)
- **GREEN**: Skill applied - agents can identify and fix voice distinctness issues using provided guidelines
- **REFACTOR**: Closed loopholes with specific signature phrases per character type, red flag list, and practical case studies

## Discovery Workflow

How future agents find your skill:

1. **Encounters problem** ("dialogue feels flat", "characters sound the same")
2. **Searches skills** (greps descriptions, browses categories)
3. **Finds SKILL** (description matches: "character dialogue", "voice consistency", "dialogue formatting")
4. **Scans overview** (is this relevant for my current writing task?)
5. **Reads patterns** (quick reference table + practical case study)
6. **Loads example** (dialogue-example.md for concrete application pattern)

**Optimize for this flow** - put searchable terms early and often.

Base directory for this skill: C:\Users\Hype GLK\noa\skills\noa-dialogue
Relative paths in this skill (e.g., scripts/, reference/) are relative to this base directory.
Note: file list is sampled.