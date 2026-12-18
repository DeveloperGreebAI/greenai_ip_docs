# Verification progress

Rules and per-batch steps: `.claude/plans/00_master_plan.md` (the batch steps are in plans 01, 02 and 03).
Never redo a batch marked **Done**. Update this file at the end of every batch.

**Next IDs:** NF-001 · VI-001

| Batch | Pages | ¶ / claims | Status | NF added | VI added | Date |
|---|---|---|---|---|---|---|
| 0 | — | Setup: extract DOCX and PDF | Not started | — | — | |
| 1 | 1–5 | Title, ¶1–19, Table 1 | Not started | | | |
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

## Artifacts (private to you until you share them)

| Artifact | Local file | Slug | Live version |
|---|---|---|---|
| Features Not Implemented | `findings/artifacts/not_implemented.html` | `02c6c42d-651a-4339-b1d8-8189bb2e1209` | `1797611116-6466` |
| Verification Issues | `findings/artifacts/verification_issues.html` | `185d65cd-1bab-44a8-aea8-8f99de3ec95e` | `1797611118-d5f0` |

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
