# Stage: find — find and score PULL

Requires an offer brief. Score everything against it using `references/rubric.md`, and write dossiers
in the format in `references/formats.md`.

## 1. Candidates
Defaults: scan 25, research the top 5. The user can change either.

- **Supplied list** (CSV, pasted names, a CRM view): normalise to person + company (+ role). If only
  companies are given, pick the person in step 2.
- **Discovery:** search for **evidence of the project**, not for job titles. For each hypothesis in
  the brief, turn its triggers and "where they show up" into 4–8 searches, using the signal library in
  the rubric. Use firmographic hints only to narrow. Skip anything that matches a disqualifier.

De-duplicate against `prospects/`. Re-score an existing dossier only if it's over 30 days old or the
user asks. Skip anyone with `status: do-not-contact`.

## 2. Pick the person
- **Buyer mode:** whoever decides and pays for this project (`buyer_role`). Note 1–2 possible champions
  (name and role only).
- **Champion mode:** whoever owns the project day to day (`champion_role`). Also try to name the buyer.
- Use public professional sources only. If no person can be named, record `prospect: unknown`. It can't
  pass the gate until someone is named.

## 3. Scan (cheap)
Score **project and unavoidable only**, with one line of evidence each, without deep reading. Drop anyone whose project is `absent`. Rank and take
the top N.

## 4. Research (top N)
For each prospect:
1. Read the primary sources. Record each with URL, published date, `person`/`account` level, and a
   one-line paraphrase. Don't copy passages.
2. Score project, unavoidable, looking and lacking strictly by the rubric. If unsure, use `inferred` and write the reasoning.
3. Assign the brief hypothesis it matches (`hypothesis: H1`). If it matches none, it's `disqualified` ("no
   matching hypothesis"), but note the project: it may be a new hypothesis.
4. Write the project in their own words.
5. Apply the gate and write `gate_reason` in one line.
6. Write the dossier. Leave the drafts and call guide for the draft stage.

## 5. Report
- Write the run file (`references/formats.md`).
- In chat: counts by gate, one line per `draft` or `nurture` prospect on why, and the two or three most
  common `disqualified` reasons. If most candidates fail for the same reason, say plainly that the hypothesis may
  be wrong. That's a result, not a failure.
- In a full run, this is the checkpoint: wait for the user before drafting.
