# Install skill NOA di berbagai platform

Skill di repo ini memakai format standar Agent Skills: satu folder per skill berisi `SKILL.md` (frontmatter `name` + `description`). Format yang sama dibaca OpenCode, Claude Code, Codex, dan Antigravity — yang berbeda hanya folder tujuannya. Repo ini sumber kebenaran; installer hanya menyalin, tidak memindah.

## Cara install (resmi, via npm)

```bash
npm i -g @hypeglk/noa
noa install                 # semua platform, global
noa install claude codex    # platform tertentu saja
noa install --scope project # di dalam proyek saat ini
noa uninstall               # bersihkan yang tersalin
```

## Cara install (manual, dari clone repo ini)

```bash
# semua platform, global (folder home pengguna)
python scripts/install.py --target all

# satu platform saja
python scripts/install.py --target claude
python scripts/install.py --target codex
python scripts/install.py --target antigravity

# level proyek (di dalam repo/proyek tujuan, bisa di-commit)
python scripts/install.py --target all --scope project

# satu skill saja / lihat rencana dulu tanpa menulis
python scripts/install.py --target claude --only noa-dialogue
python scripts/install.py --target all --dry-run
```

Di PowerShell bisa juga lewat `.\scripts\sync.ps1 -Targets all` (tanpa `-Targets` perilakunya tetap khusus OpenCode seperti sebelumnya).

## Tabel tujuan

| Platform | Global (semua proyek) | Proyek | Command slash |
|---|---|---|---|
| OpenCode | `~/.config/opencode/skills` + `~/.config/opencode/commands` | `.opencode/skills` + `.opencode/commands` | `/noa-build-state`, `/noa-dialogue`, dst |
| Claude Code | `~/.claude/skills` + `~/.claude/commands` | `.claude/skills` + `.claude/commands` | `/noa-build-state`, `/noa-dialogue`, dst |
| Codex | `~/.agents/skills` | `.agents/skills` | sebut `$noa-build-state` di prompt |
| Antigravity | `~/.gemini/config/skills` | `.agents/skills` (berbagi dengan Codex) | `/noa-build-state`, `/noa-dialogue`, dst |

Catatan:

- Level proyek Codex dan Antigravity memakai folder yang sama (`.agents/skills`), jadi install `--scope project --target all` menulisnya sekali saja.
- Antigravity global sengaja ke `~/.gemini/config/skills` (prioritas resmi Antigravity); Codex global ke `~/.agents/skills` (juga dibaca Antigravity sebagai lokasi cross-tool).
- Setelah install, restart sesi agent agar skill terbaca. Khusus Antigravity CLI ada `/skills reload` tanpa restart.

## Verifikasi cepat

```bash
ls ~/.claude/skills/*/SKILL.md          # Claude Code
ls ~/.agents/skills/*/SKILL.md          # Codex
ls ~/.gemini/config/skills/*/SKILL.md   # Antigravity
ls ~/.config/opencode/skills/*/SKILL.md # OpenCode
```

Lalu panggil satu skill secara eksplisit di tiap platform (mis. sebut `$noa-dialogue` di Codex, `/noa-dialogue` di Antigravity) dan pastikan agent memuat isinya.
