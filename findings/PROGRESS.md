# Verification progress

Rules and per-batch steps: `.claude/plans/00_master_plan.md` (the batch steps are in plans 01, 02 and 03).
Never redo a batch marked **Done**. Update this file at the end of every batch.

**Next IDs:** NF-014 · VI-017

| Batch | Pages | ¶ / claims | Status | NF added | VI added | Date |
|---|---|---|---|---|---|---|
| 0 | — | Setup: extract DOCX and PDF | Done (PDF as text only; no PNGs: Docker paused) | — | — | 18 Dec 2026 |
| 1 | 1–5 | Title, ¶1–19, Table 1 | Done | 2 | 5 | 18 Dec 2026 |
| 2 | 6–10 | ¶20–43, Table 2 | Done | 9 | 7 | 18 Dec 2026 |
| 3 | 11–15 | ¶44–55, Table 3 | Done | 2 | 4 | 19 Dec 2026 |
| 4 | 16–20 | ¶56–75 | Not started | | | |
| 5 | 21–25 | ¶76–90, Table 4 | Not started | | | |
| 6 | 26–30 | ¶91–106, Table 5 | Not started | | | |
| 7 | 31–35 | ¶107–126, Table 6 | Not started | | | |
| 8 | 36–40 | ¶127–144 | Not started | | | |
| 9 | 41–45 | ¶145–148, Table 7, Claims 1–8 | Not started | | | |
| 10 | 46–50 | Claims 9–52 | Not started | | | |
| 11 | 51–52 | Claim 53, Abstract, consolidation | Not started | | | |

## Notes carried forward

**Batch 0 (18 Dec 2026):**
- `spec_pages.md`: 52 pages from 51 rendered breaks; checks pass, except that the Abstract heading is on **page 52** (claims 52–53 fill page 51).
- `drawings.md`: Docker Desktop was paused, so the PDF text was read with a standard-library script. There are no `figs/page_NN.png` images. To make them, unpause Docker and run `.claude/extract/pdf2md.py` (command in plan 01, step 0.2). PDF page N = FIG. N.

**For Batch 2 (anchors).** Batch 1 made no entries for these on purpose. Batch 2 should add them as XR lines (`alsoAt`) on the anchor entries it creates:
- ¶[0003] item (i), passage-level entitlement → `Page 2, ¶[0003], Line 4`; deficiency 2 → `Page 5, ¶[0017], Line 2`
- ¶[0003] item (ii), assembled-context classification → `Page 2, ¶[0003], Line 4`; deficiency 1 → `Page 4, ¶[0016], Line 8`. Already seen: PII checks user turns only, never retrieved text (`greenai_nexus/apps/api/model_router/privacy/__init__.py:22`).
- ¶[0003] item (iii), physical interface routing → `Page 2, ¶[0003], Line 4`; deficiency 3 → `Page 5, ¶[0018], Line 3`. The hardware umbrella is NF-001; link specific NIC/appliance entries to it.
- ¶[0003] item (iv), pre-dispatch admission → `Page 2, ¶[0003], Line 4`; deficiency 4 → `Page 5, ¶[0019], Line 4`
- Roles faculty/students (¶54, Batch 3) → XR to VI-004.

**Changes after Batch 1 (18 Dec 2026, at the user's request):**
- Google Doc: every "Code reality" line was rewritten in plain words with no file paths (it goes to the manager). The findings files and artifacts keep the paths. Rule added to master plan, section 6.
- NF-001 now states the hosting (Hostinger; E2E cloud for greenai_legal), as stated by the team. Facts added to master plan, section 1.

**Batch 2 (18 Dec 2026):**
- Anchor entries for the core features. Later batches add XR lines to them instead of new entries:
  - passage-level entitlement → NF-003, VI-006 (memory details: NF-004)
  - assembled-context classification → NF-005, VI-007; pipeline order → VI-008
  - classification-driven routing → NF-006, VI-009; interfaces 110/120, egress guard 125, clearance token → NF-007
  - inference appliance 200 (aspect 3) → NF-008 (Batch 4 adds Fig 3 details as XR)
  - pre-dispatch admission → NF-009, VI-010
  - egress audit record → NF-010; fail-closed default → VI-011; latency (¶25) → VI-012, Unverified (Batch 3 ¶46 should XR to it)
  - identity provider / repositories → NF-011 (Batch 3 ¶54–55 should XR to it)
- All Batch 1 anchor notes above were added as `alsoAt` lines on these entries.
- Seen in code, not a doc issue: the router package docstring says nothing calls it until WP7 (`greenai_nexus/apps/api/model_router/__init__.py:5`), but it is wired into chat (`server.py:104-107`). Noted in VI-009.

**Batch 3 (19 Dec 2026):**
- New: NF-012 ingestion pipeline 750 (anchor for ¶118, Batch 7); NF-013 hash-chained, HSM-signed audit log (anchor for 7.9 audit, Batch 7); VI-013 directory store 300 (org tree exists); VI-014 numerals 710–750 used twice; VI-015 numerals missing from Table 3; VI-016 Fig 13 has no multi-tenant boundaries.
- XR lines added under NF-001, 003, 005, 006, 007, 008, 009, 010, 011 and VI-004, 008, 010, 012 (in the md files they sit under the original entry).
- Figures: all 15 titles in ¶[0049] match. Docker was still paused, so no PNGs; the dashed-line check was done on the PDF drawing commands (Fig 4 step 460 is dashed, as stated).
- For Batch 7 (ledger, ¶107+): coins can be granted down the org tree (`greenai_nexus/apps/api/migrations/011_node_credit_budgets.sql:5`, returns in 013), but `wallet.reserve` checks only the user's wallet (`billing/wallet.py:375-400`). Check whether any node pool is ever charged.
- For Batch 7 (audit): E-moot audit table is append-only via revoked UPDATE/DELETE/TRUNCATE (`E-moot/backend/migrations/versions/20261020_0003_identity_tables.py:318-330`); already cited in NF-013.
- ¶[0055] runs onto Page 16, Line 1; it was covered here. Batch 4 starts at ¶[0056] (Page 16, Line 2).

## Artifacts (private to you until you share them)

| Artifact | Local file | Slug | Live version |
|---|---|---|---|
| Features Not Implemented | `findings/artifacts/not_implemented.html` | `02c6c42d-651a-4339-b1d8-8189bb2e1209` | `1797622197-6dd8` |
| Verification Issues | `findings/artifacts/verification_issues.html` | `185d65cd-1bab-44a8-aea8-8f99de3ec95e` | `1797622200-cfa6` |

Links: https://claude.ai/artifact/1LtLH3RHXY6Z9DtQVozuAg · https://claude.ai/artifact/41WBLLTxzgAwLWRkiiTXPj

## Google Doc (shared with the manager)

"Nexus_IP_Docs_Review": https://docs.google.com/document/d/1vyupQO24zcRuSJVuFVdj1AEucBJRb10tVI41_c7bFxI/edit
- Tab 1 `t.0` = Features not implemented (NF)
- Tab 2 `t.7pba3jbh1toy` = Verification issues (VI)
- Each tab has the 8 theme headings (Heading 2), with "No findings yet." under each until its first entry.
- Update it with `.claude/tools/gdoc_add_entries.py`, as described in master plan section 6.

To republish:
1. Edit the JSON block (`<script id="data">`) in the local HTML.
2. Escape `</` as `<\/` in any text.
3. Call `publish_files` with the slug and live version above.
4. Write the new version back here.
