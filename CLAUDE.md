# NOA - Novel cO-Author

Repository skill penulisan novel untuk AI agent. Berisi 6 skill utama untuk alur kerja naskah novel dari konsorsi DOCX hingga penulisan berkelanjutan.

## Struktur Utama

```
noa/
├─ skills/
│  ├─ noa-docs-to-md/          # Konversi DOCX/DOC ke Markdown
│  ├─ noa-manuscript-intake/   # Analisis kata, urut file, buat manifest
│  ├─ noa-split-manuscript/    # Pecah naskah >30k kata di batas adegan
│  ├─ noa-build-state/         # Bangun Session State dari naskah
│  ├─ noa-continue-story/      # Lanjutkan cerita dari Session State
│  └─ noa-idea-refine/         # Rekomendasi kejadian berikutnya
├─ evals/                      # Evaluation runs (TIDAK DIEDIT)
├─ docs/                       # Dokumentasi
├─ references/                 # File referensi bersama
├─ scripts/sync.ps1            # Sync ke OpenCode (hanya setelah disetujui)
├─ README.md                   # Ringkasan repo & cara menambah skill baru
└─ AGENTS.md                   # Konvensi untuk agent
```

## Skill Utama (urutan alur)

1. **noa-docs-to-md** → Konversi DOCX/DOC ke Markdown (0 instalasi, stdlib Python)
2. **noa-manuscript-intake** → Urut file, hitung kata, tolak >30k, buat manifest
3. **noa-split-manuscript** → Jika ada file >30k, pecah di batas scene/bab
4. **noa-build-state** → Bangun Session State (canon facts, knowledge state, dll)
5. **noa-idea-refine** → Rekomendasi kejadian untuk rentang waktu tertentu
6. **noa-continue-story** → Tulis lanjutan cerita

## Konvensi Skill

- Satu skill = satu folder di `skills/`
- `name` di frontmatter = nama folder
- Semua skill berawalan `noa-`
- `description` dimulai dengan "Use when..." dan menyebut trigger
- Template/file pendukung di dalam folder skill-nya

## File Penting untuk Dibaca

Setiap skill memiliki struktur konsisten:
- `SKILL.md` - Dokumentasi lengkap skill
- `templates/` - Template output (session-state.md, scene-brief.md)
- `scripts/` - Skrip Python bundel (jika ada)

## Bahasa

- Instruksi skill: **Indonesia** (dengan istilah teknis secukupya)
- Prosa contoh/eval: Mengikuti bahasa naskah

## Catatan Penting

- Jangan jalankan `scripts/sync.ps1` tanpa persetujuan pengguna
- Repo ini sumber kebenaran, folder aktif hanyalah salinan
- Jangan ubah canon cerita contoh di `evals/`