# Stage: draft — earn the call, then test PULL on it

**Input:** dossiers gated `draft` or `nurture`, and their offer brief. Formats are in
`references/formats.md`. If the brief has no `sender` details, ask for them once.
`disqualified` → no message, even if asked: give the reason and the evidence that would change it.

## The split that drives everything
- **The message has one job: get them to take a call.** Make it interesting, not persuasive.
  No pitch, no features, no ROI, no pain-point framing.
- **The call is where PULL gets tested.** So the information pack is a call guide, not sales collateral.

## Message rules
1. **Short.** Email 25–60 words, LinkedIn DM 15–40. One idea per message.
2. **Lead with one of two openers** (these are the two variants):
   - **Hook-led:** one true, intriguing fact from the brief's `hooks` (a notable backer or customer, a
     surprising finding, an unusual way you work), plus why you thought of *them*. Only if the brief has
     a hook. Never invent or inflate one.
   - **Project-led:** the signal you noticed, or the end state they're working toward, in their words
     ("Saw you're hiring someone to own the Q1 audit prep"). Offer to compare notes or help them get
     unstuck. Don't describe the problem back to them.
3. **At most one signal**, mentioned lightly. No stacked personalisation, no "I read your post about…"
   unless it's the signal itself.
4. **Product: zero lines by default.** One plain clause at most, only if the message makes no sense
   without it.
5. **Close with a low-friction ask for a call:** "Open to a quick chat?" / "Worth 15 minutes?"
6. Plain, human, first person. No emojis, no exclamation marks, no buzzwords, no flattery.
7. No invented familiarity, urgency or claims (see `guardrails.md`).
8. **Email:** a subject line of 2–5 words naming the signal or the end state (not the product); the
   sender's sign-off; the brief's opt-out line, written naturally ("If it's not relevant, just say and I
   won't follow up."). The opt-out line doesn't count towards the word limit.

## How many drafts
- `draft`, brief has a hook → **one email + one DM per prospect**. Variants alternate across prospects in
  ranked order (1st hook-led, 2nd project-led, …), so the comparison is clean. Set `variant: hook` or
  `variant: project`.
- `draft`, no hook → project-led only (`variant: project`).
- `nurture` → one short project-led check-in per channel, asking about timing ("is ___ on the cards for
  next year?"). `variant: checkin`.

If the user prefers to send the other variant to a prospect, that's fine: learn records what was
actually sent.

## Champion mode
- The opener speaks to the project as the champion lives it day to day, not budget.
- The ask is still for a call. Add to the dossier a **forward-on note**: 2–3 sentences in the champion's
  voice that they could send their decision maker after the call. Plus the path-to-buyer status.

## Call guide (the information pack)
Generic questions and objections live **once per hypothesis** in the offer brief. In the dossier add only:
- **What we think is true:** one line each for project, unavoidable, looking and lacking, with its level. This is what the call must confirm or kill.
- **2–3 questions specific to this person**, aimed at whatever is `inferred` or `absent` (usually Looking and Lacking).
- **Disqualify-fast signal:** the answer that would mean no PULL, so you can end the call politely.

Set `status: drafted`.

## After drafting
1. Update the run file. In chat: show the top prospect's drafts in full; list the rest by dossier path.
2. Offer, and run only after approval: CRM sync or CSV export; saving emails to the mail tool **as drafts**.
3. Remind the user to log outcomes with the learn stage: reply → call booked → PULL confirmed on the call.

## Self-check before showing any draft
Word count within limits · opener is a real hook or a real signal · no feature or pain language ·
ends with a call ask · nothing in it the brief or the evidence doesn't support.
