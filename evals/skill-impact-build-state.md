# Skill Impact - noa-build-state

Ringkasan hasil uji khusus skill `noa-build-state`. Terpisah dari catatan `noa-continue-story` (`skill-impact.md`). Output lengkap ada di `runs/`.

---

## crust-and-crown - 2026-12-22

**Input:** satu file naskah Crust and Crown (`fixtures/crust-and-crown/I Sold Bread...md`), 1.037 baris, ±20.231 kata - di bawah batas 30k.
**Metode:** subagent membaca `skills/noa-build-state/SKILL.md`, membangun state murni dari naskah (tanpa melihat state buatan pengguna).
**Output:** `runs/build-state-crust-and-crown/session-state.md` (1.083 baris, 18 bagian template + audit notes).

### Hasil

| Kriteria | Hasil |
|---|---|
| Naskah dihitung dan dilaporkan | ✓ 20.231 kata, di bawah 30k |
| Current Scene dari akhir naskah | ✓ |
| Knowledge state per karakter | ✓ |
| Secrets dipisah dan diberi status | ✓ |
| Provenance (nomor baris) | ✓ hampir setiap fakta |
| Kontradiksi dicatat, bukan dirapikan | ✓ (9 kontradiksi + bagian tipis) |
| Output disimpan ke path yang diminta | ✓ |

### Yang berhasil

- Menyatakan naskah lengkap (berakhir pada beat penutup), bukan terpotong.
- Menangkap kontradiksi nyata: pisau ibu Lyrielle (dibawa saat misi vs tertinggal di gang), warna mata Andrae ("dark eyes" vs "stormy gray"), marga Sifrut = nama kota, janji makan malam yang tidak terjadi.
- Thread dan promise lengkap: gaun, Treasury, Lower District, pisau, konsens pertunangan yang belum resmi.
- Tidak mengarang canon; ambiguitas ditandai.

### Yang perlu diperbaiki

1. **Rujukan samar:** "Lyrielle (until ms. 887-ish)" - nomor baris tidak boleh dikarang. Jika tidak yakin: "sekitar adegan X".
2. **"Known by Everyone" terlalu longgar:** penangkapan Vance baru diketahui dari surat pribadi Neikos, bukan pengetahuan publik. "Everyone" harus berarti publik, bukan sekadar tokoh utama.
3. **Trust diturunkan ke "Medium to High"** padahal naskah menunjukkan kepercayaan tinggi. Jangan menurunkan penilaian tanpa bukti eksplisit.
4. **Sangat panjang** (1.083 baris). Bukan kesalahan, tetapi event rutin bisa dipadatkan.

### Verifikasi v2

Run: `runs/build-state-crust-and-crown/session-state-v2.md`, setelah tiga aturan perbaikan ditambahkan.

- **Rujukan baris:** lolos - tidak ada nomor baris sama sekali, jadi tidak ada lagi "ms. 887-ish". Catatan: provenance berbasis nomor baris ikut hilang; rujukan kini lewat nama adegan.
- **Known by Everyone:** lolos - hanya fakta publik (kota, guild, parade). Penangkapan Vance tidak lagi dimasukkan.
- **Penilaian relasi:** lolos sebagian - trust Lyrielle-Andrae masih "Medium, rising", tetapi kini disertai bukti dan counter-evidence, bukan angka tanpa alasan.
- **Kontradiksi:** 7 ditemukan, termasuk yang baru (waktu solstice, pemegang satchel/ledger, utang Lyrielle).

### Belum diuji

- Multi-file dan penolakan file >30k: tanggung jawabnya dipindah ke `noa-manuscript-intake` (belum diuji).
- Merge dengan state lama yang sudah ada.

### Verdict

Bekerja sesuai syarat: wajib naskah, batas 30k dihormati, ekstraksi jujur dan dapat dilacak. Kekurangan kecil di presisi rujukan.
