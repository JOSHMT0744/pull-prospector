# Tools, workspace and sync

## Detect tools (start of every run)
Check what's actually available and say in one line what you'll use.

| Capability | If missing |
|---|---|
| Web search | **Degraded mode** (below) |
| Page fetch or browser | Use search snippets only; anything not read directly is at most `inferred` |
| CRM (HubSpot, Salesforce, Zoho, Pipedrive, Attio, Close, Copper…) | CSV export |
| Mail tool that can create drafts (Gmail, Outlook…) | Drafts stay in the dossier |

**Degraded mode.** Say at the top: *"No web access here, so nothing can be scored evidenced and no drafts
will be written."* Still write dossiers for supplied prospects with every score `inferred` or `absent`, plus a
**Manual research** list per prospect: the specific searches a person should run to check project and unavoidable.

## Workspace
Default `./pull-workspace/`. Ask once if the user wants another location.

```
pull-workspace/
  offers/<offer>.md                       offer briefs
  prospects/<company>--<person>.md        one dossier per prospect
  runs/<YYYY-MM-DD>-<offer>.md            find/draft run table
  runs/<YYYY-MM-DD>-learn.md              learn rollups
  exports/<YYYY-MM-DD>-<offer>.csv        CSV export
```

Slugs: lowercase ASCII with hyphens. If a dossier exists, update it; never create a duplicate.

## CRM sync
1. Find the contact by work email, else name + company domain. Find the company by domain.
2. Show a plan: records to create (only if missing), notes and tags to add. Wait for approval. A batch can
   be approved once.
3. Write a **note** on the contact (scorecard, gate and reason, hypothesis, dossier path, source URLs) and
   **tags**: `pull:<gate>`, `pull:mode-<mode>`, `pull:offer-<offer>`, and after learn,
   `pull:<pull value>` or `pull:do-not-contact`. If the CRM has no tags, put them on the note's first line
   as `Tags: …`.
4. Record `crm_system`, `crm_id` and `crm_synced` in the dossier.

## CSV export
One row per dossier. Columns are the dossier frontmatter fields, in the order listed in `formats.md`,
plus `dossier_path`.
