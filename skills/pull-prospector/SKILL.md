---
name: pull-prospector
description: PULL-framework prospecting (Rob Snyder). Builds an offer brief, finds people who already have the project the product serves, scores their PULL with cited evidence, writes short outreach that earns a call plus a call guide, and learns from replies and calls. Use for finding customers, ICPs, prospect research, cold outreach, or when PULL is named.
---

# pull-prospector

Find people who already have the project your product serves. Write to them only to earn a call. Use the
call to test whether the PULL is real. Learn which hypotheses hold.

## Stages

| Stage | Use when the user… | Load |
|---|---|---|
| **offer** | has no offer brief, or wants to define or refine who they sell to | `stages/offer.md`, `references/primer.md`, `references/formats.md` |
| **find** | wants prospects found, a list qualified, or one person or company researched | `stages/find.md`, `references/rubric.md`, `references/formats.md`, `references/tools.md` |
| **draft** | wants outreach for researched prospects | `stages/draft.md`, `references/formats.md` |
| **learn** | has replies or call outcomes, or asks what's working | `stages/learn.md`, `references/formats.md`, `references/tools.md` |

Always load `references/guardrails.md`. Load only the files for the stage you're running. Read
`references/primer.md` once if the user is new to PULL or asks about it.

Prerequisites: find needs an offer brief, so run offer first if there isn't one. Draft needs a dossier,
so run find on that one prospect first if it's missing.

## Full run

If the user asks for the whole thing ("use pull-prospector, our product is ___"):

1. **Setup.** Detect tools and locate or create the workspace (`references/tools.md`). State in one line
   what's available. If there's no web search, explain degraded mode before going further.
2. **offer.** Use the existing brief, ask which one if there are several, or build a new one.
3. **find.** Discovery, a supplied list, or both.
4. **Checkpoint.** Show the ranked run table. Let the user drop or promote prospects before
   any drafting. This is the one place their judgement matters most, so wait for it.
5. **draft** on the prospects the user kept.
6. **Close.** Offer CRM sync or CSV export, and mail drafts if a mail tool exists. Remind the user to run
   learn when replies arrive and after each call.

Don't ask for confirmation anywhere else. Use the brief's defaults (mode, scan size) and say which ones
you used.

## Non-negotiables
- Never send anything. Drafts only.
- No message for a prospect gated `disqualified` or marked `do-not-contact`, even if asked. Give the reason and say
  what evidence would change it.
- Every `evidenced` score has a dated, working source URL.
- Never invent a hook, a signal, urgency or a product claim.

PULL is Rob Snyder's framework (The Physics of Startups). This skill is an independent implementation.
