# AGENTS.md

Aturan untuk agent yang bekerja di repo ini.

## Konvensi skill

- Satu skill = satu folder di `skills/`.
- `name` di frontmatter harus sama dengan nama folder.
- Semua skill di repo ini berawalan `noa-`.
- `description` dimulai dengan "Use when...", menyebut trigger/gejala, dan tidak merangkum alur kerja skill.
- Template dan file pendukung tinggal di dalam folder skill-nya, bukan di root.

## Alur kerja

- Baca `README.md` dan skill yang relevan sebelum mengubah apa pun.
- Jangan menjalankan `scripts/sync.ps1` tanpa persetujuan pengguna: repo ini sumber kebenaran, folder aktif hanyalah salinan.
- Jangan mengubah canon cerita contoh di `evals/` untuk memudahkan hasil.

## Bahasa

- Instruksi skill: Indonesia, dengan istilah teknis secukupnya.
- Prosa contoh/eval: mengikuti bahasa naskah.
