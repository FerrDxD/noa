# noa

NOA — Novel cO-Author: **delapan skill** untuk co-writing novel bersama AI
agent, dari naskah mentah sampai adegan jadi — konversi format, intake
multi-file, pembangunan Session State, desain karakter, dialog, sampai
melanjutkan cerita dengan disiplin canon.

Semua skill memakai format terbuka Agent Skills (`SKILL.md`) dan terpasang di
OpenCode, Claude Code, Codex, dan Antigravity lewat satu installer yang sama.

## Quick start — semua agent

Butuh Node.js ≥ 18. Install paketnya sekali, lalu salin skill ke agent kamu:

```bash
npm i -g @ferrdxd/noa
noa install                 # semua platform, global
noa install claude codex    # platform tertentu saja
noa install --scope project # di dalam proyek saat ini
noa uninstall               # cabut skill NOA dari platform
```

`noa install` hanya menyalin; ia tidak menjalankan kode apa pun dari
naskahmu. Setelah install, restart sesi agent (atau `/skills reload` di
Antigravity CLI) agar skill baru terbaca.

Alternatif dari clone repo ini memakai installer Python (stdlib saja):

```bash
python scripts/install.py --target all
python scripts/install.py --target all --scope project
```

## Per platform

### OpenCode

```bash
npm i -g @ferrdxd/noa && noa install opencode
```

Skill masuk ke `~/.config/opencode/skills/` dan command slash
(`/noa-build-state`, `/noa-dialogue`, dst) ke `~/.config/opencode/commands/`.

### Claude Code

```bash
npm i -g @ferrdxd/noa && noa install claude
```

Skill masuk ke `~/.claude/skills/`, command slash ke `~/.claude/commands/`.

### Codex

```bash
npm i -g @ferrdxd/noa && noa install codex
```

Skill masuk ke `~/.agents/skills/` dan dipanggil dengan menyebutnya di
prompt, misalnya `$noa-dialogue`. Level proyek: `.agents/skills/` (dibaca
Codex dari folder kerja sampai root repo).

### Antigravity

```bash
npm i -g @ferrdxd/noa && noa install antigravity
```

Skill masuk ke `~/.gemini/config/skills/` (prioritas resmi Antigravity) dan
otomatis menjadi slash command `/noa-dialogue` dst. Level proyek berbagi
folder `.agents/skills/` dengan Codex.

## Manual install

Salin folder `skills/noa-*/` ke direktori skills agent kamu:

| Agent | Global | Proyek |
|---|---|---|
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |

Detail dan opsi installer: [INSTALL.md](INSTALL.md).

## Requirements

- Node.js ≥ 18 untuk paket npm dan CLI `noa`; Python 3 (stdlib saja) untuk
  script bundel di dalam skill (`noa-build-state`, `noa-docs-to-md`,
  `noa-split-manuscript`) dan untuk `scripts/install.py`.
- Tidak ada dependensi runtime, tidak ada network access saat skill berjalan,
  dan tidak ada postinstall script. Naskah adalah satu-satunya sumber
  kebenaran — skill tidak pernah mengarang canon.

## Skill yang ada

| Skill | Fungsi |
|---|---|
| `noa-docs-to-md` | Mengubah naskah `.docx`/`.doc` menjadi `.md` setia isi (skrip bundel, tanpa instalasi); `.doc` lama ditolak. |
| `noa-manuscript-intake` | Menyiapkan naskah multi-file: urutkan, hitung kata, tolak file >30k, hasilkan manifest (peta struktur, audit isi, rencana baca bertahap, dua format output). |
| `noa-split-manuscript` | Memecah naskah `.md` >30k kata di batas scene/bab menjadi bagian ≤30k, setia isi (skrip bundel, verifikasi 1:1 otomatis). |
| `noa-build-state` | Membangun Session State dari naskah: ledger per file lalu merge akumulatif 1..N, supaya canon tidak hanya terbaca dari bagian akhir. |
| `noa-character-design` | Mendesain profil karakter terstruktur: identitas, kepribadian, ciri visual, latar belakang. |
| `noa-dialogue` | Menulis dan memperbaiki dialog yang konsisten dengan voice, pengetahuan, dan relasi tiap karakter. |
| `noa-idea-refine` | Memberikan rekomendasi kejadian lanjutan terkira untuk rentang waktu yang ditentukan, berdasarkan session state; output `idea-refine.md`. |
| `noa-continue-story` | Melanjutkan adegan/bab novel dari naskah + Session State + Scene Brief, dengan disiplin canon, dialog, dan format mobile. |

Urutan alur naskah: `noa-docs-to-md` (format) → `noa-manuscript-intake` (urut + manifest) → jika ada file >30k: `noa-split-manuscript` lalu ulangi intake → `noa-build-state` (bikin session state) → `noa-idea-refine` (rekomendasi lanjutan untuk rentang waktu) → `noa-continue-story` (tulis). `noa-character-design` dan `noa-dialogue` dipakai di sepanjang alur itu.

Setiap skill juga punya command slash di OpenCode/Claude Code:
`/noa-build-state`, `/noa-character-design`, `/noa-dialogue`,
`/noa-continue-story`, `/noa-docs-to-md`, `/noa-idea-refine`,
`/noa-manuscript-intake`, `/noa-split-manuscript`.

## Repository layout

[![Architecture diagram of FerrDxD/noa](https://gitdiagram.com/FerrDxD/noa/diagram.png)](https://gitdiagram.com/FerrDxD/noa?utm_source=readme&utm_medium=picture)

```
skills/noa-*/            delapan skill (SKILL.md + templates/scripts pendukung)
.opencode/commands/      command slash noa-* (frontmatter description + prompt)
bin/noa.js               CLI npm: noa install / uninstall (Node, tanpa dependensi)
scripts/install.py       installer Python multi-platform (alternatif bin/noa.js)
scripts/sync.ps1         sync PowerShell (OpenCode default; -Targets untuk semua platform)
references/              materi bersama antar-skill
evals/                   fixture, run, dan catatan dampak tiap skill
docs/                    dokumentasi pendukung
package.json             npm metadata: versi, files, bin
INSTALL.md               panduan install per platform
CONTRIBUTING.md          setup, aturan authoring skill, versioning, PR checks
LICENSE                  Apache-2.0
README.md                panduan ini
```

## Verifikasi install

```bash
noa install --home /tmp/noa-test-home     # tulis ke home sementara
npm pack --dry-run                        # isi paket tetap ramping (tanpa evals/)
```

Lalu panggil satu skill secara eksplisit di tiap platform (mis. sebut
`$noa-dialogue` di Codex, `/noa-dialogue` di Antigravity) dan pastikan agent
memuat isinya. Aturan menambah skill baru ada di [AGENTS.md](AGENTS.md) dan
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0. Lihat `LICENSE`.
