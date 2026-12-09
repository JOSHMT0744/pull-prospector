# Changelog

All notable changes follow [Semantic Versioning](https://semver.org/).

## [0.2.0] - 2026-12-09
### Changed
- **One skill instead of five.** `pull-prospector` is now a router that loads only the files the current
  stage needs (`stages/`, `references/`). One zip for claude.ai; no more duplicated reference files or
  sync script. Claude Code gets `/pull-offer`, `/pull-find`, `/pull-draft` and `/pull-learn` commands.
- **Draft rebuilt around Rob Snyder's outreach advice:** the message only earns a call (interesting, not
  persuasive; 25–60 words; no pitch). Variants are now hook-led and project-led, alternated across
  prospects. The Lacking-led variant is gone.
- The information pack is now a **call guide**; generic call questions and objections live once per
  hypothesis in the offer brief.
- **Offer** stage drafts the brief from the website first, then pushes back in one round. Adds `hooks`
  and hypothesis IDs (`H1`–`H3`). Sender details are asked for at first draft.
- **Learn** tracks the funnel sent → replied → call booked → PULL confirmed, per hypothesis. Secondary
  splits only shown at 10+ sends.
- Dossier frontmatter is flat and matches the CSV columns. `status` (pipeline) is separate from
  `reply`, `call` and `pull` (outcomes).
- **Full words instead of codes everywhere:** score fields are `project`, `unavoidable`, `looking`,
  `lacking` (were `P`, `U`); levels are `evidenced` / `inferred` / `absent` (were E/I/A); lacking tiers are
  `inconvenient` / `inadequate` / `impossible` (were L1-L3); the gate value `dq` is now `disqualified`.
- Gate: `nurture` is now project `evidenced` with unavoidable not `evidenced` (was unavoidable `inferred`
  only), fixing a clash with learn's "later" update.
- Full run adds one checkpoint, after scoring and before drafting; other confirmations removed.

### Added
- JSON Schemas for the offer brief and dossier, and `scripts/validate.py` (schema + cross-file checks).
- `examples/pull-workspace`: a complete fictional run.
- "Report a bad call" issue template (referenced in 0.1.0 but missing).

### Removed
- Stray `claude-plugin/plugin.json`; `shared/`; `scripts/sync-shared.sh`; the unused LinkedIn connection
  note rule.

## [0.1.0] - 2026-11-14
### Added
- Skills: `pull-prospector` (orchestrator), `pull-offer`, `pull-find`, `pull-draft`, `pull-learn`.
- PULL scoring rubric, buyer and champion modes, dossier format, CRM-agnostic sync, CSV fallback,
  guardrails, release checklist.
