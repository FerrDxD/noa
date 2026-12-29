# Contributing to noa

Thanks for helping. This is a small repo with a few coupled surfaces: the
`skills/` folders as source of truth, the npm CLI in `bin/noa.js`, the Python
installer in `scripts/install.py`, the slash commands in `.opencode/commands/`,
and the npm package itself. A change in one usually needs a matching change
in another.

## Before you start

- Node.js ≥ 18 for `bin/noa.js` and npm; Python 3 (stdlib only) for the
  bundled skill scripts and `scripts/install.py`.
- No runtime dependencies, no build step.
- Work from a clone; keep `main` as the default branch.
- **Commit identity:** let the global git config apply. Do not set a
  repo-local `user.name` / `user.email` — commits made with an unlinked
  email are not attributed to the GitHub account and disappear from the
  contributors list.
- Read `AGENTS.md` — this repo's conventions bind every change. (Skill
  instructions in this repo are written in Indonesian; see below.)

## Where things live

| Path | Change it when |
|---|---|
| `skills/noa-*/SKILL.md` | The workflow, rules, and self-check of a skill. Source of truth. |
| `skills/noa-*/templates/`, `skills/noa-*/scripts/` | Templates and bundled scripts belonging to that skill. |
| `.opencode/commands/noa-*.md` | Slash commands (frontmatter `description` + `$ARGUMENTS` prompt). |
| `.opencode/agents/noa-*.md` | Subagent definitions (the `noa-flow` pipeline conductor). |
| `bin/noa.js` | npm CLI behavior (`noa install`/`uninstall`) and the platform destination table. |
| `scripts/install.py` | The multi-platform Python installer (mirror of `bin/noa.js`). |
| `scripts/sync.ps1` | PowerShell sync for OpenCode, plus multi-target delegation. |
| `package.json` | npm package name/version, `files`, `bin`. |
| `evals/` | Fixtures, runs, and per-skill impact notes. **Never modify fixture canon to make results easier.** |
| `references/` | Only material used by more than one skill. |
| `README.md` | User-facing install instructions and repo overview. |

## Skill authoring rules

- One skill = one folder in `skills/`; the frontmatter `name` matches the
  folder name, and every skill is prefixed `noa-`.
- `description` starts with "Use when...", names its triggers/symptoms, and
  is 1–1024 characters. Do not summarize the workflow in the description —
  agents follow the summary instead of reading the skill.
- If `description` contains `: `, use a folded scalar (`>-`) or quotes. An
  unquoted description containing a colon can fail YAML parsing and the
  skill gets silently skipped by loaders.
- Skill instructions in this repo are written in Indonesian, with technical
  terms as needed. Example/eval prose follows the language of the manuscript.
- Templates and supporting files live inside the skill's own folder
  (`templates/`, `scripts/`), not at the repo root.
- Keep `SKILL.md` under ~500 lines. Move large detail into separate files
  referenced by relative path from the skill.
- Bundled scripts are black boxes: the skill instructs running them (with
  `--help` first if needed) rather than reading their source into context.
- Never run `scripts/sync.ps1` without explicit approval — this repo is the
  source of truth; the synced folders are only copies.

## Versioning

When skill content or installer behavior changes, bump the package version
in lockstep:

- `package.json` → `version` (`npm version patch|minor|major` also makes
  the commit + tag)
- Git tag `vX.Y.Z` matching the package version

Publishing to npm is a manual two-step process (bypass tokens can only
*stage*; promotion needs a 2FA approval):

```bash
npm publish --access public   # granular bypass-2FA token (env NPM_TOKEN)
npm stage approve <stage-id>  # or the Staged Packages tab on npmjs.com
```

## Checks before opening a PR

```bash
node --check bin/noa.js        # CLI syntax is clean
npm pack --dry-run             # package stays lean; evals/ stays out
python scripts/install.py --target all --dry-run
git diff --check               # no whitespace errors
```

Also run the bundled tests of any skill you touched, e.g.
`python skills/noa-split-manuscript/scripts/test-edge-cases.py`; test new
skills against the fixtures in `evals/` (see `evals/README.md`); and make
sure no forbidden artifacts are committed (`node_modules/`, `*.tgz`,
`.npmrc`, `.env`, `__pycache__/`).

## Commits and PRs

- Use Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`,
  `test:`. One logical change per commit.
- Do not rewrite or force-push `main` without explicit approval.
- In the PR description, name the affected surface (which skill, which
  platform) and the checks you ran.

## License

By contributing you agree that your changes are licensed under Apache 2.0.
See `LICENSE`.
