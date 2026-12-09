# pull-prospector

A Claude plugin and skill that finds people who **already have the project your product serves**,
scores their demand with cited evidence, writes short outreach whose only job is to **earn a call**, and
learns from what happens on those calls.

It's built on the **PULL framework** by **Rob Snyder** (*The Physics of Startups*, Harvard Innovation
Labs). All credit for the framework is his. This is an independent implementation, and its files
describe PULL in our own words.
→ [The PULL framework](https://thephysicsofstartups.substack.com/p/the-pull-framework) ·
[Rob on Lenny's Podcast](https://www.lennysnewsletter.com/p/an-86-minute-guide-to-finding-pmf)

## PULL in one line
Someone pulls when they have a **P**roject on their to-do list, it's **U**navoidable now, they're
**L**ooking at options, and those options are **L**acking. You can't create that. You can only find it.

## How it works

```
offer  →  find  →  [you review]  →  draft  →  (you send)  →  learn
brief     scored     drop/keep        message +                 replies + calls →
          dossiers                    call guide                hypothesis results
```

| Stage | What you get |
|---|---|
| **offer** | Claude drafts your offer brief from your website, then pushes back until each hypothesis is a real *project* with a real deadline. Includes any true, interesting **hooks** you have. |
| **find** | Prospects found through **evidence of the project** (job posts, deadlines, announcements), or your own list qualified. Each letter scored evidenced, inferred or absent with dated sources, and gated `draft`, `nurture` or `disqualified`. |
| **draft** | One email and one LinkedIn DM per prospect, 25–60 words, ending in a light ask for a call. No pitch, no features. Opens with either a hook or the signal you noticed (alternated, so you learn which works). Plus a **call guide**: what we think is true, what to ask, and when to end the call. |
| **learn** | Logs replies, calls and what you learned on each call, updates scores, and reports the funnel per hypothesis: sent → replied → call booked → PULL confirmed. Suggests brief edits; never applies them. |

**Buyer mode** (default) targets the decision maker. **Champion mode** targets the person who lives with
the project, checks the path to the buyer, and adds a note they can forward.

See [`examples/pull-workspace`](examples/pull-workspace) for a complete, fictional run: an offer brief,
a `draft` dossier, a `disqualified` dossier and a run table.

## What it will never do
- **Send anything.** It writes drafts. You review and send.
- Write to someone without evidence of a live project, or invent a hook, signal, urgency or claim.
- Research personal-life information, guess email addresses, or scrape against a site's terms.
- Overwrite or delete CRM data. It adds notes and tags, only after you approve.

## Install

**Claude Code / Claude desktop (plugin):**
```
/plugin marketplace add JOSHMT0744/pull-prospector
/plugin install pull-prospector@pull-prospector
```
Then say *"use pull-prospector, our product is ___"*, or run one stage: `/pull-offer`, `/pull-find`,
`/pull-draft`, `/pull-learn`.

**claude.ai (skill):** download `pull-prospector-v<version>.zip` from the latest release (or run
`scripts/build-zip.sh`) and upload it under Settings → Capabilities → Skills. It's one file.

## Works best with
- **Web search + page fetch or a browser.** Needed for Evidenced scores. Without them it runs in degraded
  mode and gives you research to-dos instead of drafts.
- **A CRM connector** (HubSpot, Salesforce, Zoho, Pipedrive, Attio…) for notes and tags; otherwise CSV.
- **A mail connector** (optional) to save drafts.

## Files and formats
Everything lives in `pull-workspace/` as Markdown with YAML frontmatter:
`offers/` (briefs), `prospects/` (one dossier each), `runs/` (tables and rollups), `exports/` (CSV).
The frontmatter is formally defined by JSON Schemas in
[`skills/pull-prospector/schemas`](skills/pull-prospector/schemas), so you can build on it. Check a
workspace with:

```
pip install pyyaml jsonschema
python3 scripts/validate.py pull-workspace
```

## Repo layout
```
.claude-plugin/          plugin + marketplace manifests
commands/                /pull-offer, /pull-find, /pull-draft, /pull-learn
skills/pull-prospector/
  SKILL.md               router: picks the stage, loads only what it needs
  stages/                offer, find, draft, learn
  references/            primer, rubric, formats, guardrails, tools
  schemas/               offer + dossier JSON Schemas
examples/                a complete fictional workspace
scripts/                 build-zip.sh, validate.py
```

## Data protection (UK / EU)
B2B cold outreach to individuals in the UK/EU falls under UK GDPR / EU GDPR and PECR. You're the
controller of what you collect. Typically you'd rely on legitimate interest: keep a short
legitimate-interest assessment, include an opt-out in every email (the brief sets one), honour
objections at once (learn marks them `do-not-contact`), and delete dossiers you no longer need. This
isn't legal advice.

## Contributing and testing
There are no automated quality evals: quality is judged in the market through learn's funnel. Before a
release, run [`RELEASE-CHECKLIST.md`](RELEASE-CHECKLIST.md). Found a bad score, gate or draft?
[Open a "bad call" issue](../../issues/new?template=bad-call.md).

## Licence
MIT. The PULL framework itself is Rob Snyder's.
