#!/usr/bin/env node
"use strict";
/**
 * noa — install skill NOA ke OpenCode, Claude Code, Codex, dan Antigravity.
 *
 * Pemakaian:
 *   noa install [target...] [--scope global|project] [--project-dir DIR]
 *               [--only SKILL] [--dry-run] [--home DIR]
 *   noa uninstall [target...] [--scope global|project] [--home DIR]
 *
 * target: opencode | claude | codex | antigravity | all (default: all)
 * Logika sama dengan scripts/install.py; payload dibaca dari folder
 * skills/ + .opencode/commands/ di paket ini.
 */

const fs = require("fs");
const os = require("os");
const path = require("path");

const PKG_ROOT = path.resolve(__dirname, "..");
const SKILLS_DIR = path.join(PKG_ROOT, "skills");
const COMMANDS_DIR = path.join(PKG_ROOT, ".opencode", "commands");
const AGENTS_DIR = path.join(PKG_ROOT, ".opencode", "agents");
const ALL_TARGETS = ["opencode", "claude", "codex", "antigravity"];

function fail(msg) {
  console.error(`Error: ${msg}`);
  process.exit(1);
}

function parseArgs(argv) {
  const cmd = argv[0];
  const opts = { positional: [], scope: "global", only: [], dryRun: false };
  for (let i = 1; i < argv.length; i++) {
    const a = argv[i];
    switch (a) {
      case "--scope": opts.scope = argv[++i]; break;
      case "--project-dir": opts.projectDir = argv[++i]; break;
      case "--only": opts.only.push(argv[++i]); break;
      case "--home": opts.home = argv[++i]; break;
      case "--target": opts.positional.push(...argv[++i].split(",")); break;
      case "--dry-run": opts.dryRun = true; break;
      case "--help": case "-h": opts.help = true; break;
      case "--version": case "-v": opts.version = true; break;
      default:
        if (a.startsWith("--")) fail(`opsi tidak dikenal: ${a}`);
        opts.positional.push(a);
    }
  }
  if (!["global", "project"].includes(opts.scope)) fail(`--scope harus global|project, dapat: ${opts.scope}`);
  return { cmd, opts };
}

function usage() {
  console.log(`noa ${require("../package.json").version} — install skill NOA ke agent

Pemakaian:
  noa install [target...] [opsi]
  noa uninstall [target...] [opsi]

target: ${ALL_TARGETS.join(", ")}, all (default: all)
opsi:
  --scope global|project    global = home pengguna (default), project = di --project-dir
  --project-dir DIR         direktori proyek untuk --scope project (default: cwd)
  --only SKILL              hanya skill ini (boleh diulang)
  --target a,b              alternatif menulis target
  --home DIR                override direktori home (uji)
  --dry-run                 cetak rencana tanpa menulis
  -h, --help                bantuan ini
  -v, --version             versi`);
}

function skillNames(only) {
  if (!fs.existsSync(SKILLS_DIR)) fail(`folder skills tidak ditemukan di paket: ${SKILLS_DIR}`);
  let names = fs.readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(SKILLS_DIR, d.name, "SKILL.md")))
    .map((d) => d.name)
    .sort();
  if (only.length) {
    const missing = only.filter((n) => !names.includes(n));
    if (missing.length) fail(`skill tidak ditemukan: ${missing.join(", ")}`);
    names = names.filter((n) => only.includes(n));
  }
  return names;
}

function commandFiles() {
  if (!fs.existsSync(COMMANDS_DIR)) return [];
  return fs.readdirSync(COMMANDS_DIR).filter((f) => /^noa-.*\.md$/.test(f)).sort()
    .map((f) => path.join(COMMANDS_DIR, f));
}

function agentFiles() {
  if (!fs.existsSync(AGENTS_DIR)) return [];
  return fs.readdirSync(AGENTS_DIR).filter((f) => /^noa-.*\.md$/.test(f)).sort()
    .map((f) => path.join(AGENTS_DIR, f));
}

function destinations(target, scope, home, projectDir) {
  if (scope === "global") {
    if (target === "opencode") return [[target, path.join(home, ".config", "opencode", "skills"), path.join(home, ".config", "opencode", "commands"), path.join(home, ".config", "opencode", "agents")]];
    if (target === "claude") return [[target, path.join(home, ".claude", "skills"), path.join(home, ".claude", "commands"), path.join(home, ".claude", "agents")]];
    if (target === "codex") return [[target, path.join(home, ".agents", "skills"), null, null]];
    if (target === "antigravity") return [[target, path.join(home, ".gemini", "config", "skills"), null, null]];
  } else {
    if (target === "opencode") return [[target, path.join(projectDir, ".opencode", "skills"), path.join(projectDir, ".opencode", "commands"), path.join(projectDir, ".opencode", "agents")]];
    if (target === "claude") return [[target, path.join(projectDir, ".claude", "skills"), path.join(projectDir, ".claude", "commands"), path.join(projectDir, ".claude", "agents")]];
    if (target === "codex" || target === "antigravity") return [[target, path.join(projectDir, ".agents", "skills"), null, null]];
  }
  fail(`target tidak dikenal: ${target}`);
}

function resolveTargets(positional) {
  let targets = positional.flatMap((t) => t.split(",").map((s) => s.trim()).filter(Boolean));
  if (!targets.length) targets = ["all"];
  const expanded = targets.flatMap((t) => (t === "all" ? ALL_TARGETS : [t]));
  const unknown = expanded.filter((t) => !ALL_TARGETS.includes(t));
  if (unknown.length) fail(`target tidak dikenal: ${unknown.join(", ")} (pilihan: ${ALL_TARGETS.join(", ")}, all)`);
  return [...new Set(expanded)];
}

function copyEntry(src, dst, label, dryRun) {
  console.log(`${dryRun ? "[dry-run] " : ""}${label}: ${src} -> ${dst}`);
  if (dryRun) return;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  const stat = fs.statSync(src);
  if (stat.isDirectory()) {
    fs.cpSync(src, dst, {
      recursive: true,
      force: true,
      filter: (s) => !s.includes("__pycache__") && !s.endsWith(".pyc"),
    });
  } else {
    fs.copyFileSync(src, dst);
  }
}

function doInstall(opts) {
  const home = opts.home ? path.resolve(opts.home) : os.homedir();
  const projectDir = path.resolve(opts.projectDir || process.cwd());
  const targets = resolveTargets(opts.positional);
  const names = skillNames(opts.only);
  const cmds = commandFiles();
  const agents = agentFiles();
  const seen = new Set();
  for (const target of targets) {
    for (const [label, skillsDest, commandsDest, agentsDest] of destinations(target, opts.scope, home, projectDir)) {
      const key = skillsDest.toLowerCase();
      if (seen.has(key)) {
        console.log(`${label}: ${skillsDest} (sudah ditulis target sebelumnya, dilewati)`);
        continue;
      }
      seen.add(key);
      for (const name of names) {
        copyEntry(path.join(SKILLS_DIR, name), path.join(skillsDest, name),
          `[${label}/${opts.scope}] skill ${name}`, opts.dryRun);
      }
      if (commandsDest) {
        for (const cmd of cmds) {
          copyEntry(cmd, path.join(commandsDest, path.basename(cmd)),
            `[${label}/${opts.scope}] command`, opts.dryRun);
        }
      }
      if (agentsDest) {
        for (const agent of agents) {
          copyEntry(agent, path.join(agentsDest, path.basename(agent)),
            `[${label}/${opts.scope}] agent`, opts.dryRun);
        }
      }
    }
  }
  console.log(`\nSelesai: ${names.length} skill -> ${targets.join(", ")} (scope ${opts.scope})` +
    (opts.dryRun ? " [dry-run, tidak ada yang ditulis]" : ""));
  console.log("Catatan: restart sesi agent (atau /skills reload di Antigravity CLI) agar skill baru terbaca.");
}

function doUninstall(opts) {
  const home = opts.home ? path.resolve(opts.home) : os.homedir();
  const projectDir = path.resolve(opts.projectDir || process.cwd());
  const targets = resolveTargets(opts.positional);
  const names = skillNames([]);
  const seen = new Set();
  for (const target of targets) {
    for (const [label, skillsDest, commandsDest, agentsDest] of destinations(target, opts.scope, home, projectDir)) {
      const key = skillsDest.toLowerCase();
      if (seen.has(key)) continue;
      seen.add(key);
      for (const name of names) {
        const dst = path.join(skillsDest, name);
        console.log(`${opts.dryRun ? "[dry-run] " : ""}[${label}/${opts.scope}] hapus skill: ${dst}`);
        if (!opts.dryRun) fs.rmSync(dst, { recursive: true, force: true });
      }
      if (commandsDest && fs.existsSync(commandsDest)) {
        for (const f of fs.readdirSync(commandsDest).filter((f) => /^noa-.*\.md$/.test(f))) {
          const dst = path.join(commandsDest, f);
          console.log(`${opts.dryRun ? "[dry-run] " : ""}[${label}/${opts.scope}] hapus command: ${dst}`);
          if (!opts.dryRun) fs.rmSync(dst, { force: true });
        }
      }
      if (agentsDest && fs.existsSync(agentsDest)) {
        for (const f of fs.readdirSync(agentsDest).filter((f) => /^noa-.*\.md$/.test(f))) {
          const dst = path.join(agentsDest, f);
          console.log(`${opts.dryRun ? "[dry-run] " : ""}[${label}/${opts.scope}] hapus agent: ${dst}`);
          if (!opts.dryRun) fs.rmSync(dst, { force: true });
        }
      }
    }
  }
  console.log(`\nSelesai: skill NOA dihapus dari ${targets.join(", ")} (scope ${opts.scope}).`);
}

function main() {
  const { cmd, opts } = parseArgs(process.argv.slice(2));
  if (opts.version || cmd === "--version" || cmd === "-v") { console.log(require("../package.json").version); return; }
  if (!cmd || opts.help || cmd === "--help" || cmd === "-h") { usage(); return; }
  if (cmd === "install") doInstall(opts);
  else if (cmd === "uninstall") doUninstall(opts);
  else fail(`perintah tidak dikenal: ${cmd} (pakai install|uninstall, atau --help)`);
}

main();
