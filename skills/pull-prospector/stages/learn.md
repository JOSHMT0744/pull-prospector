# Stage: learn — close the loop

Outreach is an experiment on the brief's hypotheses. This stage turns replies and calls into evidence
about those hypotheses, not just about individual leads.

## 1. Log what happened
For each contacted prospect, record in the dossier (fields in `references/formats.md`):
- **Sent:** `status: sent`, `sent_on`, and which `variant` actually went out. Ask the user to confirm.
- **Reply** (pasted in, or read from the mail tool only if the user asks, limited to threads with known
  prospects): `reply: engaged | declined | opt-out`. After 10 days without one (or the user's threshold),
  `reply: none`.
- **Call:** `call: booked | held | no-show`.
- **PULL on the call** (ask the user after each call; a reply that answers it also counts):
  `pull: confirmed | later | none | unclear`.
- **Referral:** if they pointed to someone else, put the name in `referral` and create a dossier for them.
- **Objections** heard: add them under the dossier's call guide.

## 2. Update scores and gate
| Evidence | Update |
|---|---|
| `pull: confirmed` | project and unavoidable → `evidenced`, with source `call` or `reply` and the date. Looking and lacking → `evidenced` if they were discussed. |
| `pull: later` | project → `evidenced`; unavoidable → `absent`. Gate → `nurture`. |
| `pull: none` | project → `absent`. Gate → `disqualified`, reason "no project per prospect, <date>". Can be re-checked after 6 months. |
| `reply: opt-out` | `status: do-not-contact`. Never draft for them again. |

Set `status: closed` once the outcome is final, and update `updated`.

## 3. Sync
Offer a CRM update or refreshed CSV export (`references/tools.md`). Write only after approval.

## 4. Rollup → `runs/<date>-learn.md`
Count from the dossier files. Don't estimate.

**Funnel per hypothesis** (the main result):
sent → replied → call booked → call held → PULL confirmed.
Headline numbers: **call-booked rate** (booked ÷ sent) and **PULL-confirmed rate** (confirmed ÷ held).

**Secondary splits**, shown only for groups with 10 or more sends: variant (hook vs project), mode
(buyer vs champion), gate at send (draft vs nurture), lacking tier. Below 10, write "too few to call".

## 5. Suggest, don't apply
Append dated suggestions to the brief's **Suggested edits log**. For example: retire a hypothesis that
keeps getting `pull: none`; add a trigger seen in confirmed calls; add a disqualifier; promote an
unmatched project to a new hypothesis; drop a hook that never earns calls. Never edit the rest of the
brief. The user decides.

In chat, three lines: what the data says, what it can't say yet, and the one experiment to run next.
