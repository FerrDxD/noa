# Contributing to noa

Terima kasih sudah membantu. Repo ini kecil dengan beberapa permukaan yang
berpasangan: folder `skills/` sebagai sumber kebenaran, CLI npm `bin/noa.js`,
installer Python `scripts/install.py`, command slash di `.opencode/commands/`,
dan paket npm-nya. Perubahan di satu sisi biasanya butuh penyesuaian di sisi
lainnya.

## Sebelum mulai

- Node.js ≥ 18 untuk `bin/noa.js` dan npm; Python 3 (stdlib saja) untuk
  script bundel skill dan `scripts/install.py`.
- Tidak ada dependensi runtime, tidak ada build step.
- Kerjakan dari clone; `main` adalah branch default.
- **Commit identity:** biarkan git config global yang berlaku. Jangan set
  `user.name`/`user.email` lokal repo — commit dengan email yang tidak
  terhubung ke akun GitHub tidak teratribusi.
- Baca `AGENTS.md` — konvensi repo ini mengikat semua perubahan.

## Di mana apa tinggal

| Path | Ubah saat |
|---|---|
| `skills/noa-*/SKILL.md` | Alur kerja, aturan, self-check skill. Sumber kebenaran. |
| `skills/noa-*/templates/`, `skills/noa-*/scripts/` | Template dan script bundel milik skill itu. |
| `.opencode/commands/noa-*.md` | Command slash (frontmatter `description` + prompt `$ARGUMENTS`). |
| `bin/noa.js` | Perilaku CLI npm (`noa install`/`uninstall`) dan tabel tujuan platform. |
| `scripts/install.py` | Installer Python multi-platform (cermin `bin/noa.js`). |
| `scripts/sync.ps1` | Sync PowerShell khusus OpenCode + delegasi multi-target. |
| `package.json` | Nama/versi paket npm, `files`, `bin`. |
| `evals/` | Fixture, run, dan catatan dampak per skill. Canon fixture **jangan diubah untuk memudahkan hasil**. |
| `references/` | Hanya materi yang dipakai lebih dari satu skill. |
| `README.md` | Instruksi install dan gambaran repo untuk pengguna. |

## Aturan authoring skill

- Satu skill = satu folder di `skills/`; `name` di frontmatter sama dengan
  nama folder, dan semua skill berawalan `noa-`.
- `description` dimulai dengan "Use when...", menyebut trigger/gejala, dan
  panjangnya 1–1024 karakter. Jangan merangkum alur kerja di deskripsi —
  agent akan mengikutinya dari deskripsi alih-alih membaca skill-nya.
- Jika `description` mengandung `: `, pakai folded scalar (`>-`) atau tanda
  kutip. Description tanpa kutip yang mengandung `:` bisa gagal parse YAML
  dan skill-nya dilewati diam-diam oleh loader.
- Instruksi skill berbahasa Indonesia, dengan istilah teknis secukupnya.
  Prosa contoh/eval mengikuti bahasa naskah.
- Template dan file pendukung tinggal di dalam folder skill-nya
  (`templates/`, `scripts/`), bukan di root.
- Jaga `SKILL.md` di bawah ~500 baris. Detail besar pindah ke file terpisah
  yang dirujuk relatif dari skill.
- Script bundel adalah black box: skill menginstruksikan menjalankannya
  (dengan `--help` dulu bila perlu), bukan membaca source-nya ke konteks.
- Jangan menjalankan `scripts/sync.ps1` tanpa persetujuan eksplisit —
  repo ini sumber kebenaran, folder aktif hanyalah salinan.

## Versioning

Saat isi skill atau perilaku installer berubah, naikkan versi paket npm
secara serentak:

- `package.json` → `version` (`npm version patch|minor|major` sekalian
  membuat commit + tag)
- Tag git `vX.Y.Z` yang sama dengan versi paket

Publish npm adalah proses manual dua langkah (bypass token hanya bisa
*stage*; promosi butuh approval 2FA):

```bash
npm publish --access public   # token granular bypass-2FA (env NPM_TOKEN)
npm stage approve <stage-id>  # atau lewat tab Staged Packages di npmjs.com
```

## Checks sebelum membuka PR

```bash
node --check bin/noa.js        # CLI bersih sintaks
npm pack --dry-run             # isi paket ramping; evals/ tidak ikut
python scripts/install.py --target all --dry-run
git diff --check               # tidak ada whitespace error
```

Plus: jalankan test bundel skill yang berubah, mis.
`python skills/noa-split-manuscript/scripts/test-edge-cases.py`, uji skill
baru dengan fixture di `evals/` (lihat `evals/README.md`), dan pastikan
tidak ada artefak terlarang yang ikut ter-commit (`node_modules/`, `*.tgz`,
`.npmrc`, `.env`, `__pycache__/`).

## Commits dan PR

- Pakai Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`,
  `refactor:`, `test:`. Satu perubahan logis per commit.
- Jangan rewrite atau force-push `main` tanpa persetujuan eksplisit.
- Di deskripsi PR, sebutkan permukaan yang terpengaruh (skill apa,
  platform apa) dan checks yang sudah dijalankan.

## License

Dengan berkontribusi kamu setuju perubahanmu dilisensikan di bawah
Apache 2.0. Lihat `LICENSE`.
