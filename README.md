# noa

NOA — Novel cO-Author: **eight skills** for co-writing novels with an AI
agent, from raw manuscript to finished scene — format conversion, multi-file
intake, Session State building, character design, dialogue, and continuing the
story under canon discipline.

Every skill uses the open Agent Skills format (`SKILL.md`) and installs into
OpenCode, Claude Code, Codex, and Antigravity through one shared installer.

<div align="center">
  <img src="assets/noa-banner.webp" width="100%" alt="NOA — Novel cO-Author" />
</div>

## Quick start — any agent

Requires Node.js ≥ 18. Install the package once, then copy the skills to
your agent:

```bash
npm i -g @ferrdxd/noa
noa install                 # all platforms, global
noa install claude codex    # specific platforms only
noa install --scope project # into the current project
noa uninstall               # remove the NOA skills
```

`noa install` only copies files; it never executes anything from your
manuscript. Restart your agent session afterwards (or run `/skills reload`
in Antigravity CLI) so the new skills are picked up.

Alternative from a clone of this repo, using the Python installer
(stdlib only):

```bash
python scripts/install.py --target all
python scripts/install.py --target all --scope project
```

## Per platform

### OpenCode

```bash
npm i -g @ferrdxd/noa && noa install opencode
```

Skills land in `~/.config/opencode/skills/` and the slash commands
(`/noa-build-state`, `/noa-dialogue`, etc.) in `~/.config/opencode/commands/`.

### Claude Code

```bash
npm i -g @ferrdxd/noa && noa install claude
```

Skills land in `~/.claude/skills/`, slash commands in `~/.claude/commands/`.

### Codex

```bash
npm i -g @ferrdxd/noa && noa install codex
```

Skills land in `~/.agents/skills/` and are invoked by mentioning them in the
prompt, e.g. `$noa-dialogue`. Project scope: `.agents/skills/` (Codex scans
it from the working directory up to the repo root).

### Antigravity

```bash
npm i -g @ferrdxd/noa && noa install antigravity
```

Skills land in `~/.gemini/config/skills/` (Antigravity's preferred personal
location) and automatically become slash commands (`/noa-dialogue`, etc.).
Project scope shares `.agents/skills/` with Codex.

## Manual install

Copy each `skills/noa-*/` folder into your agent's skills directory:

| Agent | Global | Project |
|---|---|---|
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |

Details and installer options: [INSTALL.md](INSTALL.md).

## Requirements

- Node.js ≥ 18 for the npm package and the `noa` CLI; Python 3 (stdlib only)
  for the bundled skill scripts (`noa-build-state`, `noa-docs-to-md`,
  `noa-split-manuscript`) and for `scripts/install.py`.
- No runtime dependencies, no network access while a skill runs, and no
  postinstall script. The manuscript is the only source of truth — skills
  never invent canon.

## Skills

| Skill | What it does |
|---|---|
| `noa-docs-to-md` | Converts `.docx`/`.doc` manuscripts to faithful `.md` (bundled script, zero installs); legacy binary `.doc` is rejected. |
| `noa-manuscript-intake` | Prepares multi-file manuscripts: ordering, word counts, >30k rejection, and a manifest (structure map, content audit, staged reading plan, two output formats). |
| `noa-split-manuscript` | Splits `.md` files over 30k words at scene/chapter boundaries into ≤30k parts, content-faithful (bundled script, automatic 1:1 reassembly check). |
| `noa-build-state` | Builds the Session State from a manuscript: per-file ledgers merged cumulatively 1..N, so canon never collapses to only the final part. |
| `noa-character-design` | Designs structured character profiles: identity, personality, visual traits, background. |
| `noa-dialogue` | Writes and refines dialogue consistent with each character's voice, knowledge state, and relationships. |
| `noa-idea-refine` | Recommends plausible next-story events for a requested time span, based on the session state; output `idea-refine.md`. |
| `noa-continue-story` | Continues a scene/chapter from manuscript + Session State + Scene Brief, with canon discipline, dialogue craft, and a mobile-friendly format. |

Manuscript pipeline order: `noa-docs-to-md` (format) →
`noa-manuscript-intake` (order + manifest) → if any file exceeds 30k:
`noa-split-manuscript`, then intake again → `noa-build-state` (make the
session state) → `noa-idea-refine` (next-event ideas for a time span) →
`noa-continue-story` (write). `noa-character-design` and `noa-dialogue` run
throughout.

Every skill also ships as a slash command in OpenCode/Claude Code:
`/noa-build-state`, `/noa-character-design`, `/noa-dialogue`,
`/noa-continue-story`, `/noa-docs-to-md`, `/noa-idea-refine`,
`/noa-manuscript-intake`, `/noa-split-manuscript`.

## Repository layout

<div align="center">
  <img src="assets/noa-diagram.webp" width="100%" alt="NOA architecture diagram" />
</div>

```
skills/noa-*/            the eight skills (SKILL.md + templates/scripts)
.opencode/commands/      noa-* slash commands (description frontmatter + prompt)
.opencode/agents/       noa-flow subagent: coordinates the whole pipeline
bin/noa.js               npm CLI: noa install / uninstall (Node, zero deps)
scripts/install.py       multi-platform Python installer (alternative to bin/noa.js)
scripts/sync.ps1         PowerShell sync (OpenCode default; -Targets for all platforms)
references/              material shared between skills
evals/                   fixtures, runs, and per-skill impact notes
docs/                    supporting documentation
assets/                  README banner and architecture diagram (WebP)
package.json             npm metadata: version, files, bin
INSTALL.md               per-platform install guide
CONTRIBUTING.md          setup, skill authoring rules, versioning, PR checks
LICENSE                  Apache-2.0
README.md                this file
```

## Verify an install

```bash
noa install --home /tmp/noa-test-home     # write into a throwaway home
npm pack --dry-run                        # package stays lean (no evals/)
```

Then invoke one skill explicitly on each platform (e.g. `$noa-dialogue` in
Codex, `/noa-dialogue` in Antigravity) and confirm the agent loads it.
Rules for adding a new skill live in [AGENTS.md](AGENTS.md) and
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0. See `LICENSE`.
