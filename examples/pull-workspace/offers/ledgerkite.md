---
offer: ledgerkite
product_one_liner: "Keeps payment reconciliations clean and audit-ready without a spreadsheet team."
default_mode: buyer
buyer_role: "Head of Finance or CFO"
champion_role: "Financial Controller or Finance Ops lead"
hypotheses:
  - id: H1
    project: "We need auditable reconciliations before our first statutory audit"
    who: "Head of Finance at a Series A-B payments or lending company"
    trigger: "First full audit, or a new regulatory authorisation"
    proof: named
    status: live
  - id: H2
    project: "We need to close the books in 5 days, not 15, by next quarter"
    who: "Newly hired CFO at a scaling fintech"
    trigger: "New CFO with a faster-close mandate"
    proof: unproven
    status: untested
hooks:
  - "We found that most audit adjustments at Series A-B fintechs trace back to three reconciliation patterns."
sender: { name: "Alex Smith", role: "Co-founder", company: "Ledgerkite", signoff: "Alex", opt_out_line: "If it's not relevant, just say and I won't follow up." }
status: partly-proven
created: 2026-12-01
updated: 2026-12-09
---

> Example only. Ledgerkite and every company and person in this workspace are fictional.

## H1: We need auditable reconciliations before our first statutory audit
- **Why it's unavoidable:** the audit date is fixed; unreconciled balances become audit findings.
- **Triggers:** first audit after a funding round; new regulatory authorisation; auditor appointed.
- **Where they show up publicly:** job posts for controllers "ahead of our first audit"; regulator registers; funding announcements.
- **Proof:** Initech Pay, who came to us two months before their first audit.
- **Call questions:**
  1. Where are you in the audit timeline, and what has to be true by then?
  2. How do reconciliations get done today, and by whom?
  3. What broke the last time you closed a quarter?
  4. What have you looked at so far, and why hasn't it stuck?
  5. Who else signs off on how this gets solved?
- **Likely objections:**
  - "Our ERP does this." Most ERPs reconcile bank feeds, not processor-level payouts; ask how they match those today.
  - "We'll hire another accountant." That works until volume doubles; ask what volume they plan for.

## H2: We need to close the books in 5 days, not 15, by next quarter
- **Why it's unavoidable:** board reporting dates move up as the company scales.
- **Triggers:** new CFO; board asks for monthly reporting.
- **Where they show up publicly:** CFO appointment announcements; "first 90 days" posts.
- **Proof:** unproven.
- **Call questions:** what's the close timeline today; where does it stall; what's the target and who set it.
- **Likely objections:** "Not before year end." Ask what happens to the board pack in the meantime.

## Alternatives and where they fall short
| Alternative | Falls short because | Tier |
|---|---|---|
| Spreadsheets | Break at volume; no audit trail | inadequate |
| ERP bank reconciliation | Can't match processor payouts to individual transactions | impossible |
| More headcount | Slow to hire; doesn't fix the audit trail | inconvenient |

## Firmographic hints (where to look, not who to target)
UK and EU payments, lending and embedded-finance companies, 30-300 staff.

## Disqualifiers
Already using a dedicated reconciliation platform; under 1,000 transactions a month.

## Suggested edits log
- 2026-12-09: H2 has no calls yet; keep it untested until 10 sends.
