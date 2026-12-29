#!/usr/bin/env python3
"""Install skill NOA ke OpenCode, Claude Code, Codex, dan Antigravity.

Sumber kebenaran tetap folder `skills/` di repo ini (format standar
Agent Skills: satu folder per skill berisi SKILL.md). Script ini hanya
menyalin (bukan memindah) ke direktori discovery tiap platform:

  target       global (home)                          project (di dalam repo/proyek tujuan)
  -----------  -------------------------------------  --------------------------------------
  opencode     ~/.config/opencode/skills              (commands project: .opencode/commands)
               ~/.config/opencode/commands
  claude       ~/.claude/skills                      .claude/skills
               ~/.claude/commands                    .claude/commands
  codex        ~/.agents/skills                       .agents/skills
  antigravity  ~/.gemini/config/skills                .agents/skills (dipakai bersama Codex)

Catatan:
- Codex dan Antigravity sama-sama membaca `.agents/skills` di level proyek,
  jadi install project untuk keduanya menulis ke folder yang sama (sekali).
- Antigravity global memakai ~/.gemini/config/skills (prioritas di atas
  ~/.agents/skills). Codex global memakai ~/.agents/skills.
- Command slash hanya ditulis untuk platform yang memakainya dari file
  command terpisah (OpenCode & Claude). Di Codex skill dipanggil dengan
  menyebut $nama-skill; di Antigravity skill otomatis jadi /nama-skill.

Contoh:
  python scripts/install.py --target all
  python scripts/install.py --target claude,codex --scope project
  python scripts/install.py --target antigravity --only noa-dialogue --dry-run
"""

import argparse
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
COMMANDS_DIR = REPO_ROOT / ".opencode" / "commands"
AGENTS_DIR = REPO_ROOT / ".opencode" / "agents"

# folder skill yang diabaikan saat menyalin
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".git")


def skill_names(only):
    names = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    if only:
        missing = [n for n in only if n not in names]
        if missing:
            sys.exit(f"Error: skill tidak ditemukan di skills/: {', '.join(missing)}")
        names = [n for n in names if n in only]
    return names


def command_files():
    if not COMMANDS_DIR.is_dir():
        return []
    return sorted(COMMANDS_DIR.glob("noa-*.md"))


def agent_files():
    if not AGENTS_DIR.is_dir():
        return []
    return sorted(AGENTS_DIR.glob("noa-*.md"))


def destinations(target, scope, home, project_dir):
    """Kembalikan daftar (label, skills_dir, commands_dir|None, agents_dir|None)."""
    if scope == "global":
        if target == "opencode":
            return [("opencode", home / ".config" / "opencode" / "skills",
                     home / ".config" / "opencode" / "commands",
                     home / ".config" / "opencode" / "agents")]
        if target == "claude":
            return [("claude", home / ".claude" / "skills", home / ".claude" / "commands",
                     home / ".claude" / "agents")]
        if target == "codex":
            return [("codex", home / ".agents" / "skills", None, None)]
        if target == "antigravity":
            return [("antigravity", home / ".gemini" / "config" / "skills", None, None)]
    else:  # project — folder tujuan relatif terhadap project_dir
        if target == "opencode":
            return [("opencode", project_dir / ".opencode" / "skills",
                     project_dir / ".opencode" / "commands",
                     project_dir / ".opencode" / "agents")]
        if target == "claude":
            return [("claude", project_dir / ".claude" / "skills",
                     project_dir / ".claude" / "commands",
                     project_dir / ".claude" / "agents")]
        if target in ("codex", "antigravity"):
            return [(target, project_dir / ".agents" / "skills", None, None)]
    raise ValueError(f"target/scope tidak dikenal: {target}/{scope}")


def copy_tree(src, dst, dry_run, label):
    print(f"{'[dry-run] ' if dry_run else ''}{label}: {src} -> {dst}")
    if dry_run:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst, ignore=IGNORE, dirs_exist_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Install skill NOA ke berbagai platform agent.")
    parser.add_argument("--target", default="opencode",
                        help="opencode, claude, codex, antigravity, all, atau daftar koma (default: opencode)")
    parser.add_argument("--scope", choices=["global", "project"], default="global",
                        help="global = folder home pengguna; project = di dalam --project-dir (default: global)")
    parser.add_argument("--project-dir", default=str(REPO_ROOT),
                        help="direktori proyek tujuan untuk --scope project (default: root repo ini)")
    parser.add_argument("--only", action="append", metavar="SKILL",
                        help="hanya install skill ini (boleh diulang)")
    parser.add_argument("--home", help="override direktori home (untuk uji)")
    parser.add_argument("--dry-run", action="store_true", help="cetak rencana tanpa menyalin apa pun")
    args = parser.parse_args()

    if not SKILLS_DIR.is_dir():
        sys.exit(f"Error: folder skills tidak ditemukan: {SKILLS_DIR}")

    raw = [t.strip() for t in args.target.split(",") if t.strip()]
    targets = []
    for t in raw:
        targets += ["opencode", "claude", "codex", "antigravity"] if t == "all" else [t]
    targets = list(dict.fromkeys(targets))  # dedupe, jaga urutan
    valid = {"opencode", "claude", "codex", "antigravity"}
    unknown = [t for t in targets if t not in valid]
    if unknown:
        sys.exit(f"Error: target tidak dikenal: {', '.join(unknown)} (pilihan: {', '.join(sorted(valid))}, all)")

    home = Path(args.home).expanduser() if args.home else Path.home()
    project_dir = Path(args.project_dir).expanduser().resolve()
    names = skill_names(args.only)
    cmds = command_files()
    agents = agent_files()

    # Codex & Antigravity project sama-sama menulis ke .agents/skills — sekali saja.
    seen_skill_dirs = set()
    for target in targets:
        for label, skills_dest, commands_dest, agents_dest in destinations(target, args.scope, home, project_dir):
            key = str(skills_dest).lower()
            if key in seen_skill_dirs:
                print(f"{label}: {skills_dest} (sudah ditulis target sebelumnya, dilewati)")
                continue
            seen_skill_dirs.add(key)
            for name in names:
                copy_tree(SKILLS_DIR / name, skills_dest / name, args.dry_run,
                          f"[{label}/{args.scope}] skill {name}")
            if commands_dest is not None and cmds:
                commands_dest.mkdir(parents=True, exist_ok=True) if not args.dry_run else None
                for cmd in cmds:
                    dst = commands_dest / cmd.name
                    print(f"{'[dry-run] ' if args.dry_run else ''}[{label}/{args.scope}] command: {cmd} -> {dst}")
                    if not args.dry_run:
                        shutil.copy2(cmd, dst)
            if agents_dest is not None and agents:
                agents_dest.mkdir(parents=True, exist_ok=True) if not args.dry_run else None
                for agent in agents:
                    dst = agents_dest / agent.name
                    print(f"{'[dry-run] ' if args.dry_run else ''}[{label}/{args.scope}] agent: {agent} -> {dst}")
                    if not args.dry_run:
                        shutil.copy2(agent, dst)

    print(f"\nSelesai: {len(names)} skill -> target {', '.join(targets)} (scope {args.scope})"
          + (" [dry-run, tidak ada yang ditulis]" if args.dry_run else ""))
    print("Catatan: restart sesi agent (atau /skills reload di Antigravity CLI) agar skill baru terbaca.")


if __name__ == "__main__":
    main()
