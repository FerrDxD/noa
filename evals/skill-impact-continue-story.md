# Skill Impact

Ringkasan hasil uji skill. Output lengkap per run ada di `runs/`.

---

## 01 - crust-and-crown: brief detail (2026-12-22)

**Fixture:** `fixtures/crust-and-crown/` (naskah Inggris, POV ketiga terbatas Lyrielle, state lengkap)
**Brief:** `scene-brief.md` - adegan sarapan pertama sebagai tunangan resmi, target 1.200-1.800 kata, batas akhir eksplisit.
**Metode:** dua subagent terpisah dengan prompt tugas sama; satu tanpa skill (baseline), satu membaca `skills/noa-continue-story/SKILL.md`.
**Output:** `runs/crust-and-crown/baseline.md`, `runs/crust-and-crown/noa.md`

### Hasil

| Kriteria | Baseline | NOA |
|---|---|---|
| Beat 1-5 brief | lolos | lolos |
| Batas akhir persis | hampir | lolos |
| Larangan brief | lolos | lolos (lebih eksplisit) |
| POV / canon | lolos | lolos |
| Format mobile | cukup | lebih konsisten |
| Dialog / suara karakter | kuat | kuat, lebih tajam |

### Temuan

- **Batas akhir:** NOA berhenti tepat di momen brief ("The fight in the streets was over. The one in the palace had only just begun."). Baseline menutup pada kesadaran yang mirip tetapi bergeser ke reaksi Andrae.
- **Larangan:** NOA menyebut penjahit datang dengan sampel kain, bukan fitting penuh - sejalan dengan brief.
- **Format:** paragraf NOA hampir selalu 2-4 kalimat; baseline beberapa kali 4-5.
- **Canon/POV:** keduanya tidak membocorkan rahasia dan tidak menabrak state.
- **Catatan:** dengan brief sedetail ini baseline sudah kuat. Uji berikutnya memakai brief yang lebih longgar.

### Skor kasar

NOA ~9/10, baseline ~8/10 (untuk fixture ini).

---

## 02 - crust-and-crown: brief longgar (2026-12-22)

**Fixture:** sama, tetapi brief diganti `scene-brief-vague.md` - hanya outline kasar (sarapan, sesuatu dari masa lalu, surat istana), tanpa POV, beat wajib, batas akhir, atau daftar larangan.
**Metode:** sama seperti 01.
**Output:** `runs/crust-and-crown-vague/01-baseline.md`, `runs/crust-and-crown-vague/02-noa.md`

### Hasil

| Kriteria | Baseline | NOA |
|---|---|---|
| POV ditebak benar (Lyrielle, ketiga terbatas) | lolos | lolos |
| Canon ditabrak/diubah | ada: gerobak "sold before dawn" padahal state bilang masih di gang | tidak menabrak, tetapi menambah banyak |
| Invensi plot baru | berat: jamuan malam ini, isi surat Raja lengkap, Treasury Council di meja Raja | berat: panggilan sidang siang, Hall of Petitions, daftar rumah bangsawan |
| Rahasia POV bocor | tidak | tidak |
| Paragraf pendek/mobile | cukup | lebih konsisten |
| Penutup tanpa batas akhir | hook kuat ("Which fork do I use for that?") | beat tenang ("Let them smile.") |
| Bahasa mengikuti naskah | Inggris | Inggris |

### Temuan

- **Brief tipis adalah celah.** Keduanya mengarang keputusan plot besar yang tidak ada di state (acara mendadak, isi surat, tanggal, peserta). NOA lebih rapi secara canon karena memakai thread yang sudah ada (penjahit, buku besar, segel Vance, momen bathhouse), tetapi dari sisi "jangan menambah canon baru" NOA belum unggul jelas.
- **Yang tetap bekerja:** POV tidak bocor, format mobile konsisten, bahasa mengikuti naskah, penutup tidak melebar jadi epilog, dan individu Royal Treasury yang belum diketahui Lyrielle tidak disebut.
- **Kualitas prosa:** dua-duanya kuat. Baseline lebih berani sebagai hook; NOA lebih terkendali dan konsisten dengan voice yang sudah dibangun.

### Tindakan

Aturan baru ditambahkan ke `skills/noa-continue-story/SKILL.md` (bagian disiplin canon + checklist):

> **Brief tipis:** jika Scene Brief hanya berisi outline kasar, jangan mengisi kekosongan dengan keputusan plot besar (acara baru, tanggal, isi surat sampai detail, penyelesaian thread). Pilih kelanjutan terkecil yang konsisten: reaksi, dialog, dan satu kejadian yang sudah dijanjikan State/outline. Biarkan detail yang belum pasti tetap kabur.

### Verifikasi

Run ulang setelah perubahan: `runs/crust-and-crown-vague/03-noa-v2.md`.

- **Invensi menyusut:** tidak lagi mengarang jamuan penuh, daftar rumah bangsawan, atau teks surat Raja. Surat kini singkat dan datang dari Royal Treasury.
- **Tetap bekerja:** POV tidak bocor, format mobile pendek, penutup pada beat ("They are summoning you."), tidak menyelesaikan thread.
- **Belum sepenuhnya menahan diri:** twist "hadir sendiri, Pangeran tidak diperlukan" dan panggilan Treasury tetap keputusan plot baru. Sebagian karena surat memang harus berisi sesuatu, sebagian karena brief-nya tipis.
- **Kesimpulan:** aturan membantu mengurangi skala invensi, tetapi belum menghentikannya. Brief tipis tetap butuh pengawasan manusia, atau `STATE UPDATE` untuk mencatat canon baru.

---

### Verifikasi lanjutan: STATE UPDATE

Run: `runs/crust-and-crown-vague/04-noa-v3.md`, setelah aturan `STATE UPDATE` untuk brief tipis ditambahkan.

- **Berhasil:** blok `STATE UPDATE` muncul, berisi `FACT baru`, `Kronologi`, dan `Status informasi` berlabel ASSUMPTION.
- **Tetap aman:** POV, format mobile, penutup pada beat, tidak menyelesaikan thread.
- **Masih bocor:** tetap mengarang keputusan plot besar (audit dipindah ke malam itu, pengumuman pertunangan malam itu) dan merujuk percakapan off-page seolah sudah terjadi ("You told me").
- **Kesimpulan:** mekanisme pelaporan bekerja, tetapi disiplin anti-invensi belum. Brief tipis tetap butuh pengawasan manusia.

### Verifikasi lanjutan: rujukan off-page

Run: `runs/crust-and-crown-vague/05-noa-v4.md`, setelah aturan rujukan off-page ditambahkan.

- **Berhasil:** tidak ada lagi percakapan yang dikarang seolah sudah terjadi. Rujukan "I told you they would find it" memang tercatat di State (Promise 02).
- **`STATE UPDATE` tetap muncul**, dengan label `FACT baru`, `Status informasi`, `Thread`, dan `Promise`.
- **Bonus:** ia menangkap inkonsistensi di naskah sendiri (pisau sempat dibawa vs tertinggal di gang), mengikuti State, lalu mencatatnya.
- **Masih ada invensi plot** (warrant 700 roti, 40 silver), tetapi kini tercatat - sesuai kebijakan brief tipis.
- **Kesimpulan:** aturan off-page bekerja pada sampel ini; invensi tetap terkendali dan terdokumentasi.

## Sisa celah

- Karakter masih bisa mengarang detail kecil saat dialog.
- Dua fixture: satu genre, POV ketiga terbatas. Belum diuji POV orang pertama.
- Aturan "brief tipis" sudah diuji dua kali (v2, v3): invensi menyusut, belum hilang.
- Aturan off-page baru diuji sekali (v4): lolos pada sampel ini.
