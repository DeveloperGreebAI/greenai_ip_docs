# 04: Add a "Fix list" tab to the review Google Doc

## Goal

The review of `GreenAI_Nexus_Concept_A_Complete_Specification.docx` is finished: 66 findings, 63 of them with a team decision. The findings are grouped by topic and mix evidence with decisions, so they are hard to work from. The person who will correct the Word file works at the outside company that wrote it. They know patent drafting, but they may never have seen the product, did not take part in the review and do not read code.

Add a third tab, titled **Fix list**, to the existing Google Doc "Nexus_IP_Docs_Review" (id `1vyupQO24zcRuSJVuFVdj1AEucBJRb10tVI41_c7bFxI`). Someone who has only that tab, the Word file and the drawings PDF must be able to make every correction without asking us anything. It tells them:

1. what the product is today, in plain words, so that the corrections make sense
2. what to **remove**
3. what to **change**, with the new wording
4. what to **add**, because the product has it and the document does not

They may get a separate product document later. Do not rely on it or mention it.

This is a reorganising and wording task. The decisions are already made. Do not review the 52 pages again and do not reopen a decision. You do not need a separate plan or my approval between steps: do it in one run and report at the end.

## Read first

Paths are relative to the `repos` folder that holds `greenai_ip_docs`, `greenai_nexus`, `greenai_legal`, `PII_Guardrail` and `E-moot`.

- `greenai_ip_docs/.claude/plans/00_master_plan.md`: the project rules. Follow sections 1, 3 and 4, and the Google Doc rules in section 6. Never commit.
- `greenai_ip_docs/findings/PROGRESS.md`: from "Team decisions on the High entries" to the end.
- The Google Doc, both tabs, in full, with comments. Tab 1 `t.0` holds NF entries, tab 2 `t.7pba3jbh1toy` holds VI entries.
- `greenai_ip_docs/.claude/extract/spec_pages.md`: the specification text by page and line. `drawings.md` in the same folder has the text of the figures.
- `greenai_ip_docs/findings/NEW_FEATURES_NOT_IMPLEMENTED.md` and `VERIFICATION_ISSUES.md`: use these to find the code behind an entry.

**Which source wins.** The "Team decision" line in the Google Doc is the instruction. It replaces the "Suggested change" on the same entry. Where the Google Doc and the findings files differ, the Google Doc is right. For example, VI-012's decision changed on 23 December. In `VERIFICATION_ISSUES.md` the new one, and the decisions for VI-035 to VI-039, are in the last section, "Review comments", not inside the entries.

## Known traps

- **Old cross-references.** VI-013, VI-018 and VI-021 say that NF-011 or NF-020 is "not yet decided". Both were decided later as Under development. Use those later decisions.
- **The 80% alert.** VI-036 says the alert is at 80% of a person's allowance. In the code it goes to the Super Admin when the monthly platform budget, or the personal-accounts budget, reaches 80% (`greenai_nexus/apps/api/included/jobs.py`, `run_budget_alert`). Write it that way.
- **Coins and the organisation tree.** NF-024 says there are no budget levels, and VI-013 says coins are passed down the tree. Both are true: admins can hand coins down the tree, but each request is checked only against that user's own coins. Word every item so the two do not seem to conflict.
- **One decision, many places.** An entry's "Also described at" line lists every other page, claim, table and figure that repeats the same statement. The fix is needed in all of them.
- **"Keep" entries can still need edits.** Several Under development entries say "keep it, but remove or reword ...", for example NF-010, NF-011, NF-013, NF-015, NF-016, NF-025 and VI-020. Those edits belong in Remove or Change.

## Build the list

Work from the 63 decided entries (NF-001 to NF-027, VI-004 to VI-039).

- **Merge** entries that ask for the same edit. NF and VI entries often come in pairs, such as NF-003 with VI-006. Each edit appears once, with every entry ID it came from.
- **Split** an entry that asks for different edits in different places.
- **Sort each edit into one group.**
  - Remove: the text goes and nothing replaces it.
  - Change: existing text is replaced or reworded, including tables, figures, reference numbers and claims.
  - Add: the product has it today and the document has no text about it. Start with VI-035 to VI-039, then look for additions inside other decisions, such as personal accounts in VI-017 and today's hosted setup in NF-001 and NF-026.
- **Order** each group by the place in the document, from page 1 to 52.

**Check facts against today's code** for each Add item and for each new wording that describes how the product works now. Also run `git log --since=2026-12-19` in the four code repos for changes that make a decision's facts out of date. Docs and README files are not evidence. If you find a built feature that neither the document nor any entry mentions, or a decision that today's code contradicts, do not put it in the tab: report it to me at the end.

## What each item looks like

Give items a fixed number: R-01, C-01, A-01 and so on. Use a Heading 3 of the form `C-07 · Page 21, ¶[0077] · Example shortlist size`, then bullets with bold labels:

- **Where:** every place the edit applies, as page, paragraph number and section, plus any claims, tables and figures. If a place needs a different edit from the main one, say what it is.
- **Now says:** a short exact quote from the document, long enough to find with Ctrl+F. For a long passage, give its first and last words. Omit this for an Add item and use **Put it after:** with a quote of the sentence it follows.
- **Do this:** one plain instruction.
- **New text:** finished wording to paste, in the style of the surrounding patent text. Needed for every Change and Add item in the description. For a figure, list the boxes, labels and numbers to delete, rename or draw.
- **Why:** one short sentence about what the product does or does not do. It must make sense to someone who has read only "The product today".
- **Review reference:** the entry IDs, such as NF-017, VI-020. This is for our own tracking, so no item may depend on the reader looking an ID up.

**Claims, title and abstract.** Dropping passage-level access and automatic classification removes the main ideas of the title and of Claims 1, 2, 4 and 5. Say which words no longer match the product and what is true instead, then write "Claim wording: to be agreed between your patent agent and GreenAI". Do not draft claim language. Every claim from 1 to 53 that an entry touches must be covered by an item.

**Features under development** stay in the document. In new text, do not say or imply that they are already built.

## Layout of the tab

1. **Start here**: about 150 words. Say what the tab is for and which two files to edit (the Word file and the drawings PDF). Say to work on a copy, to use the current paragraph numbers throughout, and to renumber paragraphs, claims and reference numbers only once at the end. Say that the title and main claims must be agreed between the patent agent and GreenAI before the related edits are final. Give the number of items in each group.
2. **The product today**: 400 to 600 words for someone who has never seen it. See the next section.
3. **Remove**
4. **Change**
5. **Add**
6. **Keep, do not remove**: one line for each feature the document describes that is not built yet but stays, with its entry ID, so the person does not delete it by mistake.
7. **Find by place**: a table with the columns Place, Section and Items, in document order, covering paragraphs, tables, claims, figures and abstract. The person uses it to work through the file from top to bottom and see all edits for one paragraph together.
8. **For your patent agent**: VI-001 (blanks in the form), VI-002 (earlier patents and papers cited) and VI-003 (product name), one line each, written so they make sense on their own.

**What "The product today" covers.** Use short sub-headings or bullets, and check every statement against today's code or a team decision:

- What GreenAI Nexus is, who uses it, and where it runs today (our own rented servers, not hardware inside the institution).
- What happens to one question, step by step: sign-in, choosing a workspace, the coin check and hold, optional masking of personal data, the search, the answer from an AI model with numbered sources, and the final coin charge. Use VI-008 for the order.
- The few words the reader needs, each explained in one sentence: workspace, organisation tree, GreenAI coins, free use, Auto, sovereign mode, on-premises version.
- A small table with three columns: "In the product today", "Being built, stays in the document" and "Not in the product, comes out of the document". Name the main features only. This is the quickest way for the reader to see the pattern behind the fixes.

**Language.** Plain, short English for a reader outside our company who knows neither the product nor the code. Explain a product word the first time it appears, and use the same word for the same thing throughout. Address the reader as "you" and call us "GreenAI".

**The reader is outside the company.** Leave out internal matters: who on our team said what, review comments, opinions about weaknesses in the product, security gaps, production settings, and recommendations meant for our own developers (such as the one on search logs in VI-022). State what the product does and what to write. No file names, code paths, function names, setting names or test names. Do not name outside providers or our internal services: write "the outside AI gateway", "an outside service that analyses each question" and "a moot court practice app" (not OpenRouter, Jev or E-Moot Court). Leave out exact prices and limits. Match the headings and bullet style of the two existing tabs.

## Steps

1. Read the sources above. Save the text of tabs 1 and 2 to a scratch file for the check in step 5.
2. Write the full content to `greenai_ip_docs/findings/FIX_LIST.md` first.
3. Check that file with a script, and fix it until all of these pass:
   - all 63 decided entry IDs appear in an item or in "Keep, do not remove"
   - every place in those entries, both the main location and "Also described at", appears in "Find by place", or is on a short list with the reason no edit is needed there
   - every "Now says" and "Put it after" quote is found word for word in `spec_pages.md` (or `drawings.md` for a figure)
   - none of the names or code references banned above appear, and nothing internal is included
   - every product word used in an item is explained in "The product today" or in the item itself
   - no two items give conflicting instructions for the same paragraph
4. Create the tab and write the content.
   - Load the `google-workspace` skill first and read its Docs reference.
   - If a tab called "Fix list" already exists, stop and ask me. Do not create a second one.
   - Create it with an `addDocumentTab` request through `update_doc`. The connector's description does not list this request, but it is part of the Google Docs API. The reply gives the new `tabId`. If the request is refused, ask me to add an empty tab named "Fix list" by hand, then read the doc to get its `tabId`.
   - Put the new `tabId` on every location and range. A request without a `tabId` writes into tab 1.
   - Read the doc again before each batch and send its `revisionId` as `requiredRevisionId`. Send the content in a few batches, not one huge one.
   - `gdoc_add_entries.py` only knows the two old tabs. Write a new script in `greenai_ip_docs/.claude/tools/` for this tab and leave the old one as it is.
   - Do not change tabs 1 and 2, or any comment.
5. Read the doc again. Confirm that the tab matches `FIX_LIST.md`, that headings, bullets and the table are real Google Docs formatting, and that the text of tabs 1 and 2 is the same as in step 1.
6. Add a short dated section to `greenai_ip_docs/findings/PROGRESS.md` with the new tab's id, the item counts and the files changed.

## Report to me

Give the link to the new tab, the number of items in each group, and the results of the checks. Then list anything I must decide: decisions that conflict or that today's code contradicts, and built features that nobody has decided on yet. Give your recommendation for each. If something could not be done or checked, say so.
