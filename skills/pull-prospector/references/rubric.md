# PULL scoring rubric and gate

Score each **person** against **one hypothesis** in one offer brief. Evidence can come from the person or
from their company (`person` or `account` level). Account-level evidence counts for the person only if
their role plausibly owns the project.

## Levels (P, U, Looking, Lacking)

| Code | Level | Rule |
|---|---|---|
| `E` | Evidenced | A citable source shows it directly: URL, published date, one-line paraphrase. P sources must be under 12 months old, U sources under 6 months. A prospect's own reply or call counts (source `reply` or `call`). |
| `I` | Inferred | Reasoned from indirect signals. Write the reasoning in one sentence. |
| `A` | Absent | No signal, or a signal that contradicts it. |

Never upgrade a level because the story is plausible. If unsure, use `I`.

## Lacking tier and fit
Lacking also gets a tier: `L1` inconvenient (alternatives work but are slow, costly or annoying), `L2`
inadequate (they fail a critical requirement), `L3` can't (they structurally can't do it).

**Fit:** compare the prospect's shortfall with the brief's alternatives table. `fit: no` if the product
doesn't fix what they're short of; `unclear` if you can't tell.

## Signal library

| | Look for |
|---|---|
| **P** | Job posts naming the initiative; announced programmes or migrations; public roadmaps; tenders; talks or posts saying "we're about to…"; a new hire whose mandate is the project |
| **U** | Regulatory or compliance deadlines; funding with a stated use; a new leader's first-90-days mandate; an incident; growth breaking a process; a renewal or end-of-life date; a public commitment to customers |
| **Looking** | Public requests for recommendations; job posts to "evaluate / select / implement"; review-site or community activity; RFPs; published comparisons |
| **Lacking** | Complaints about current tools; visible workarounds (spreadsheets, extra headcount); switching away from a competitor; stated needs the alternatives don't meet |

## The gate
Applied to the buyer in buyer mode and to the champion in champion mode.

| Gate | Rule | Gets |
|---|---|---|
| `draft` | P = E, U = E, fit ≠ no | Outreach + call guide |
| `nurture` | P = E, U ≠ E, fit ≠ no | A short timing check-in + call guide |
| `dq` | P ≠ E, or fit = no, or no named person, or no matching hypothesis | One-line reason only |

Why only P and U gate: Looking and Lacking are rarely visible in public. A real, time-bound project is
enough to earn a call, and the call tests the rest. Looking and Lacking rank prospects and shape the
call guide.

**Ranking:** gate (draft > nurture), then Lacking tier (L3 > L2 > L1 > none), then Looking (E > I > A),
then the most recent U source.

## Champion mode: path to the buyer
Record `buyer` (name and role, or `unknown`) and `buyer_cares` (E/I/A: evidence the decision maker
cares about this project). This is a flag in the dossier, never a block: champion calls are often how you
find the buyer.
