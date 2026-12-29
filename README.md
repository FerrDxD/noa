# NOA - Novel cO-Author

Repo skill penulisan novel untuk AI agent. Struktur mengikuti pola repo multi-skill (`agent-skills`): satu folder per skill, ditambah referensi bersama, eval, dan script.

## Struktur

```
noa/
├─ skills/
│  ├─ noa-continue-story/
│  │  ├─ SKILL.md
│  │  └─ templates/
│  │     ├─ session-state.md
│  │     └─ scene-brief.md
│  ├─ noa-build-state/
│  │  ├─ SKILL.md
│  │  └─ templates/
│  │     └─ session-state.md
│  ├─ noa-manuscript-intake/
│  │  └─ SKILL.md
│  ├─ noa-split-manuscript/
│  │  ├─ SKILL.md
│  │  └─ scripts/
│  │     ├─ split-manuscript.py
│  │     └─ test-edge-cases.py
│  └─ noa-docs-to-md/
│     ├─ SKILL.md
│     └─ scripts/
│        ├─ convert-docx-to-md.py
│        └─ test-edge-cases.py
│  ├─ noa-idea-refine/
│  │  └─ SKILL.md
├─ scripts/
│  └─ sync.ps1
├─ references/
├─ evals/
├─ docs/
├─ AGENTS.md
└─ README.md
```

## Skill yang ada

| Skill | Fungsi |
|---|---|
| `noa-docs-to-md` | Mengubah naskah `.docx`/`.doc` menjadi `.md` setia isi (skrip bundel, tanpa instalasi); `.doc` lama ditolak. |
| `noa-manuscript-intake` | Menyiapkan naskah multi-file: urutkan, hitung kata, tolak file >30k, hasilkan manifest (peta struktur, audit isi, rencana baca bertahap, dua format output). |
| `noa-split-manuscript` | Memecah naskah `.md` >30k kata di batas scene/bab menjadi bagian ≤30k, setia isi (skrip bundel, verifikasi 1:1 otomatis). |
| `noa-build-state` | Membangun Session State dari naskah (satu file, atau hasil intake untuk banyak file). |
| `noa-continue-story` | Melanjutkan adegan/bab novel dari naskah + Session State + Scene Brief, dengan disiplin canon, dialog, dan format mobile. |
| `noa-idea-refine` | Memberikan rekomendasi kejadian lanjutan terkira untuk rentang waktu yang ditentukan, berdasarkan session state; output `idea-refine.md`. |

Urutan alur naskah: `noa-docs-to-md` (format) → `noa-manuscript-intake` (urut + manifest) → jika ada file >30k: `noa-split-manuscript` lalu ulangi intake → `noa-build-state` (bikin session state) → `noa-idea-refine` (rekomendasi lanjutan untuk rentang waktu) → `noa-continue-story` (tulis).

## Menambah skill baru

1. Buat folder `skills/<nama-skill>/`.
2. Tulis `SKILL.md` dengan frontmatter:
   - `name` = nama folder (dan berawalan `noa-` untuk konvensi repo ini),
   - `description` diawali "Use when..." dan menyebut gejala/trigger, bukan ringkasan alur.
3. Simpan template atau file pendukung di dalam folder skill itu (`templates/`, dll).
4. Uji dulu sebelum dipakai (lihat `evals/README.md`).
5. Jalankan sync hanya setelah disetujui.

## Sync / install ke agent

```bash
npm i -g @hypeglk/noa && noa install       # cara resmi (npm)
```

Alternatif dari clone repo ini:

```powershell
.\scripts\sync.ps1                         # khusus OpenCode (perilaku lama)
.\scripts\sync.ps1 -Targets all            # OpenCode + Claude Code + Codex + Antigravity
python scripts/install.py --target all --scope project
```

Script menyalin setiap folder di `skills/` ke direktori discovery tiap platform (`~/.config/opencode/skills`, `~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`) beserta command slash untuk OpenCode/Claude. Detail dan tabel tujuan: [INSTALL.md](INSTALL.md).
