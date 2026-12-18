# Verification progress

Rules and per-batch steps: `.claude/plans/00_master_plan.md` (the batch steps are in plans 01, 02 and 03).
Never redo a batch marked **Done**. Update this file at the end of every batch.

**Next IDs:** NF-003 · VI-006

| Batch | Pages | ¶ / claims | Status | NF added | VI added | Date |
|---|---|---|---|---|---|---|
| 0 | — | Setup: extract DOCX and PDF | Done (PDF as text only; no PNGs: Docker paused) | — | — | 18 Dec 2026 |
| 1 | 1–5 | Title, ¶1–19, Table 1 | Done | 2 | 5 | 18 Dec 2026 |
| 2 | 6–10 | ¶20–43, Table 2 | Not started | | | |
| 3 | 11–15 | ¶44–55, Table 3 | Not started | | | |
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

## Artifacts (private to you until you share them)

| Artifact | Local file | Slug | Live version |
|---|---|---|---|
| Features Not Implemented | `findings/artifacts/not_implemented.html` | `02c6c42d-651a-4339-b1d8-8189bb2e1209` | `1797616148-b2b1` |
| Verification Issues | `findings/artifacts/verification_issues.html` | `185d65cd-1bab-44a8-aea8-8f99de3ec95e` | `1797614116-993c` |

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
