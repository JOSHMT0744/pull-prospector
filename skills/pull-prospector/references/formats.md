# File formats

Frontmatter is the machine-readable record, validated by `schemas/*.schema.json`. The body is for people.
Never repeat a frontmatter value in the body except in the scorecard. Leave out fields that don't apply
yet. Dates are `YYYY-MM-DD`.

## Offer brief: `offers/<offer>.md`

```markdown
---
offer: acme-recon                       # slug, matches the file name
product_one_liner: "..."                # in a buyer's words
default_mode: buyer                     # buyer | champion
buyer_role: "..."                       # decides and pays
champion_role: "..."                    # lives with the project day to day
hypotheses:
  - id: H1
    project: "We need to ___ by ___"
    who: "<role> at <kind of company>"
    trigger: "..."
    proof: unproven                     # named | unproven
    status: untested                    # untested | live | retired
hooks:                                  # true, interesting, checkable; may be empty
  - "..."
sender: { name: , role: , company: , signoff: , opt_out_line: "If it's not relevant, just say and I won't follow up." }
status: hypothesis                      # hypothesis | partly-proven | proven
created: 2026-12-09
updated: 2026-12-09
---

## H1: We need to ___ by ___
- **Why it's unavoidable:** …
- **Triggers:** …
- **Where they show up publicly:** …
- **Proof:** <named example, or "unproven">
- **Call questions:** 4–6, about the project, why now, what they've tried, what's missing, who decides
- **Likely objections:** 2–4, each with a one-line answer

## Alternatives and where they fall short
| Alternative | Falls short because | Tier |
|---|---|---|

## Firmographic hints (where to look, not who to target)
## Disqualifiers
## Suggested edits log
(learn appends dated suggestions here; never applied automatically)
```

## Dossier: `prospects/<company>--<person>.md`

Frontmatter fields, in this order (this is also the CSV column order):

| Field | Values | Set by |
|---|---|---|
| `prospect`, `role`, `company`, `domain` | text (`prospect: unknown` if no person yet) | find |
| `linkedin`, `email` | public profile URL; published work email only | find |
| `offer`, `hypothesis`, `mode` | brief slug; `H1`…; `buyer` \| `champion` | find |
| `project`, `unavoidable`, `looking`, `lacking` | `evidenced` \| `inferred` \| `absent` | find, learn |
| `lacking_tier`, `fit` | `inconvenient` \| `inadequate` \| `impossible`; `yes` \| `no` \| `unclear` (quote yes and no) | find |
| `gate`, `gate_reason` | `draft` \| `nurture` \| `disqualified`; one line | find, learn |
| `buyer`, `buyer_cares` | champion mode: "name, role" or `unknown`; `evidenced` \| `inferred` \| `absent` | find |
| `champions` | buyer mode: list of "name, role" | find |
| `status` | `researched` \| `drafted` \| `sent` \| `closed` \| `do-not-contact` | all |
| `variant` | `hook` \| `project` \| `checkin` (what was, or will be, sent) | draft, learn |
| `sent_on` | date | learn |
| `reply` | `none` \| `engaged` \| `declined` \| `opt-out` | learn |
| `call` | `booked` \| `held` \| `no-show` | learn |
| `pull` | `confirmed` \| `later` \| `none` \| `unclear` | learn |
| `referral` | "name, role" | learn |
| `crm_system`, `crm_id`, `crm_synced` | text; text; date | sync |
| `created`, `updated` | date | all |

Body:

```markdown
# Jane Doe: VP Finance, Acme Ltd
**Gate: draft.** Project and unavoidable evidenced; audit deadline in Q1; fit yes.

## Scorecard
| | Level | Evidence |
|---|---|---|
| Project | evidenced | Job post names the reconciliation rebuild [1] |
| Unavoidable | evidenced | First audit as a regulated firm, March [2] |
| Looking | inferred | Hiring a systems analyst to "evaluate tooling" (reasoning) |
| Lacking | inferred · inadequate · fit yes | Ops team still on spreadsheets [3] |

## Their project, in their words
## Possible champions                (buyer mode)   /   ## Path to buyer   (champion mode)
## Drafts
### Email: <variant>
Subject: …
### LinkedIn DM: <variant>
## Call guide
- **What we think is true:** one line per letter, with its level
- **Questions for this person:** 2–3, aimed at whatever is inferred or absent
- **Disqualify fast if:** …
- **Objections heard:** (added by learn)
## Forward-on note                   (champion mode)
## Manual research                   (degraded mode only)
## Sources
1. Title. URL. Published date. person|account. One-line paraphrase.
```

For `disqualified` prospects keep only the frontmatter, the gate line, the scorecard and the sources.

## Run file: `runs/<date>-<offer>.md`

A one-line header (offer, mode, scan size, N, tools used), then one table, ranked:

`# | Prospect | Role | Company | Hypothesis | Mode | Project | Unavoidable | Looking | Lacking | Fit | Gate | Why / next step | Dossier`

End with counts by gate and the top `disqualified` reasons.
