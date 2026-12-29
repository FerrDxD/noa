# Evals

Tempat menguji skill sebelum dipakai. Skill penulisan tidak diuji dengan unit test biasa, tapi dengan skenario dan perbandingan output.

## Pola uji

1. **Baseline (RED):** beri subagent tugas yang sama tanpa skill. Catat kegagalan alaminya secara verbatim (rekap, bocor rahasia POV, dinding teks, melewati batas akhir).
2. **Dengan skill (GREEN):** jalankan tugas yang sama dengan skill dimuat. Bandingkan.
3. **Refactor:** setiap celah baru yang muncul jadi aturan baru di `SKILL.md`, lalu uji lagi.

## Fixture

Simpan fixture sebagai folder kecil berisi input lengkap, misalnya:

```
evals/fixtures/<nama-kasus>/
├─ session-state.md
├─ manuscript.md
└─ scene-brief.md
```

Fixture harus sengaja memuat jebakan: rahasia yang belum diketahui POV, batas akhir yang jelas, dan godaan untuk menambah adegan setelahnya.

## Hasil

Catat hasil per rep (lulus/gagal + catatan) di `evals/skill-impact-<nama-skill>.md` - satu file per skill, jangan digabung.
