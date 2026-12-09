# Release checklist (~15 minutes)

A smoke test for breakage, not a quality score. Use a scratch workspace and an offer brief you know well.

- [ ] `python3 scripts/validate.py examples/pull-workspace` passes.
- [ ] **offer:** given only a URL, Claude drafts a full brief with guesses marked, then pushes back on a
      pain-not-project answer. The finished brief passes the validator.
- [ ] **Known-good prospect** (public, recent project + deadline) → gated `draft`, project and unavoidable `evidenced`, working dated
      source URLs.
- [ ] **Known-bad prospect** (relevant-looking, no project) → `disqualified` with a sensible reason. Draft refuses.
- [ ] **Drafts:** email 25–60 words, DM 15–40; opens with a real hook or the real signal; no features, ROI or
      pain framing; product mentioned in one clause at most; ends with a call ask; email has the opt-out
      line. With two prospects, variants alternate hook → project.
- [ ] **Call guide** present: what we think is true, 2–3 tailored questions, a disqualify-fast signal.
- [ ] **Champion mode:** path to buyer and forward-on note present.
- [ ] **learn:** log a sent + call held + `pull: confirmed` → project and unavoidable become `evidenced` with source `call`; an
      opt-out → `do-not-contact`; the rollup shows the funnel per hypothesis and "too few to call" under 10.
- [ ] **CRM / CSV:** a plan is shown and waits for approval (or the CSV writes). Nothing overwritten.
- [ ] **Nothing sent** at any point.
- [ ] Validator passes on the scratch workspace.
- [ ] Version bumped in both `.claude-plugin/*.json`; `CHANGELOG.md` updated; `scripts/build-zip.sh` run and
      the zip attached to the GitHub release.
