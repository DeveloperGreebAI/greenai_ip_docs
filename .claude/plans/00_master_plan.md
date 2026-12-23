# 00 — Master plan: verify the IP specification against the code

Owner of findings: the reviewer (the user). Readers: the user's manager, then the doc authors.

## 0. Start here (every new session)

1. Read this file fully, then open `findings/PROGRESS.md`.
2. Take the first batch not marked **Done** and open its plan file:
   - Batch 0–4: `01_plan_batches_1-4.md`
   - Batches 5–8: `02_plan_batches_5-8.md`
   - Batches 9–11: `03_plan_batches_9-11.md`
3. Work through that batch only (section 8). Then stop and report to the user.
4. All paths in these plans are relative to `c:\Users\alazo\Desktop\repos\`, unless they start with `findings/` or `.claude/`. Those two are inside `greenai_ip_docs/`.
5. **Search patterns in tables are written `a\|b`, because `|` would break the markdown table.** In the actual regex, type `a|b`.
6. Never commit. The user reviews and commits. Report which files changed.

## 1. Scope

**Documents (`greenai_ip_docs/`, read-only):**
- `GreenAI_Nexus_Concept_A_Complete_Specification.docx` is the 52 pages under review. It is an Indian patent "Complete Specification", Form 2.
  - Title: *Governed Inference Gateway with Passage-Level Entitlement-Bound Retrieval and Context-Classified Interface Routing*.
- `Concept_A_Drawings_Figures_1_to_15.pdf` holds Figures 1–15. Check a figure only in the batch whose pages refer to it.

**Code (read-only):**

| Repo | What it is |
|---|---|
| `greenai_nexus` | Core platform. FastAPI, Postgres, Redis. Plain JS web UI in `apps/web/public`. |
| `greenai_legal` | Legal RAG service: Qdrant, BM25 sparse search, Qwen3 reranker. `POST /v1/retrieve`. |
| `PII_Guardrail` | PII detection API: ONNX token-classification encoder. `/v1/detect`, `/v1/sanitize`, `/v1/guardrail`. |
| `E-moot` | Moot-court platform. Calls the Nexus Service Chat API and uses SSO entry tokens. |

**Not evidence of implementation** (use only to *find* code):
- `.claude/plane/`, `.claude/docs/`, `docs/*.md`, `README*`, `ARCHITECTURE.md`, `IMPLEMENTED_FEATURES.md`.

**Never open:** `.venv*`, `node_modules/`, `backups/`, `tests.zip`, `secrets/`, `.env`, `.env.test-accounts`.
- Use `.env.example` instead. Never quote secrets.

**Deployment facts (stated by the team, 18 Dec 2026; not visible in the code):**
- Hosted on rented servers, not on the institution's premises: Hostinger runs `greenai_nexus` and `E-moot`; a rented E2E cloud GPU server runs `greenai_legal` (the RAG service, with its GPU reranker) and `PII_Guardrail` (which uses only the CPU there; confirmed by the user, 19 Dec 2026).
- The `db_host` network in `greenai_nexus/infra/docker/compose.yml` was for local testing only and has been removed.
- Cite these as "stated by the team", never as code evidence.

## 2. Repo map (topic → where to look first)

In this table, "nexus `X`" means `greenai_nexus/apps/api/X`, except `infra/`, `tests/` and `.env.example`, which sit at the `greenai_nexus/` root. Migrations are in `greenai_nexus/apps/api/migrations/`. "legal" = `greenai_legal/`, "E-moot" = `E-moot/backend/app/`.

| Topic | Look first in |
|---|---|
| Identity, roles, SSO, directory | nexus `apps/api/server.py`, `accounts/`, `database.py`, `migrations/001,003,016`; E-moot `backend/app/constants/roles.py`, `integrations/nexus/entry_token.py` |
| Collections, ingestion, passage metadata | legal `retrieval_api/retrieval_service.py` (payload fields), `build_legal_nexus_bundle.sh`; nexus `apps/api/retrieval.py`, `workspace_access.py` |
| Retrieval: hybrid, rerank, shortlist | legal `sparse_bm25_retrieve.py`, `routed_sparse_retrieve.py`, `legal_query_router.py`, `qwen3_legal_reranker.py`, `reranker_service.py` |
| Entitlement / access control | nexus `workspace_access.py`, `migrations/043,056,070`; legal `retrieval_service.py` (`build_court_filter`, API key) |
| Sensitivity / PII classification, fail-closed | PII_Guardrail `app/engine.py`, `app/main.py`, `config/clients.json`; nexus `apps/api/model_router/privacy/`, `model_router/config/flags.py`, `model_router/hooks/presend.py` |
| Routing local vs external, egress | nexus `chat_engine.py`, `model_router/selection/policy.py` (`data_mode`), `auto_call.py`, `model_router/auto_router.py`, `infra/docker/compose.yml` (networks) |
| Budgets, admission, substitution | nexus `apps/api/billing/{wallet,estimate,afford,charging}.py`, `apps/api/included/{budget,gate,eligibility,meter,settle}.py`, `migrations/010,011,020,066`; E-moot `modules/credits/service.py` |
| Audit, crypto, keys, TLS | nexus `migrations/001_initial.sql` (`audit_events`), `server.py` (Fernet), `model_router/privacy/client.py` (cert pinning); E-moot `modules/audit/`; legal `retrieval_service.py` (`audit_log`) |
| Local model runtime, GPU, HSM, NICs, thermal | expected absent; only GPU use is legal `qwen_reranker/` |
| Portal, workflows, multimodal, tenancy | nexus `apps/web/public/`, `emoot.py`, `service_api.py`, `server.py` (media), `migrations/004,072`; E-moot `backend/app/modules/` |
| Tech stack, deployment | each repo's `compose*.yml`, `Dockerfile`, `requirements*.txt` |

## 3. Verification rules

1. **Format first.** The DOCX is extracted per page (Batch 0) into `.claude/extract/spec_pages.md`, and the PDF into `.claude/extract/drawings.md`. Page breaks come from Word's saved breaks: 51 breaks, so 52 pages.
2. **Per batch:**
   - Read the 5 pages.
   - List every concrete claim: feature, architecture, tech stack, model, API, flow, metric, name, version, number.
   - Verify each claim against code and cite `repo/path:line`.
3. **Classify:**
   - Implemented and correct → no entry.
   - In the doc but not in code → **NF**.
   - Wrong, contradicting, outdated, ambiguous, out of scope or unverifiable → **VI**.
   - Partly implemented, or present but different → **both** NF and VI, cross-linked ("see VI-007").
   - Hardware (NICs, kernel egress guard, HSM, accelerators, thermal) → NF under theme "Hardware / deployment". It also gets a VI if the code contradicts it.
4. **"Implemented" means wired.**
   - The code is called on the real request path and is on by default.
   - If it needs a flag, or is off by default, say so. That counts as Partial (VI).
5. **Do not touch code or the IP docs.**
   - Only append to `findings/`, rebuild the artifact HTML, and add entries to the Google Doc (section 6).
   - In the Google Doc, never delete or rewrite text: the manager may have commented on it.
   - Running code is not needed. If it ever is, use Docker only, never a `.venv`.
6. **No guessing.**
   - If a claim cannot be checked, mark it "Unverified" and say what was searched.
   - Prior art, legal formalities and dates are "Out of scope". Record them once, not per claim.
7. **Never redo a batch marked Done in `findings/PROGRESS.md`.**
8. **IDs are global and sequential** (NF-001…, VI-001…) and are never renumbered or reused.
   - The next free ID is in PROGRESS.md.
   - When later pages repeat a feature, do not add a new entry. Append a cross-reference line instead (section 5).
9. **Claims pages (42–51):** map each claim to existing IDs. Check the code again only for details that appear in the claims alone.

## 4. Location format

`Page X, ¶[00NN], Line Y`
- **Page:** the page heading in `spec_pages.md`.
- **¶:** the patent's own paragraph number. Readers find it with Ctrl+F `[0077]` in Word, even if their print paginates differently.
- **Line:** the line number inside that page block of `spec_pages.md`, where one paragraph or table row is one line.
- **Claims:** `Page X, Claim N`. **Tables:** `Page X, Table N, row "<first words>"`. **Figures:** `Figure N (PDF page P)`.

## 5. Entry formats (plain English, manager-friendly)

**NF entry** (`findings/NEW_FEATURES_NOT_IMPLEMENTED.md`):
```
### NF-001 | Page 21, ¶[0077], Line 2 | 7.5 Retrieval
- Theme: Retrieval & entitlement
- Doc says: "<short quote or paraphrase>"
- Code reality: not found; searched: <terms> in <repos>   (or what exists, file:line)
- Why it matters: <one or two plain sentences>
- Suggested change for doc authors: <mark as planned / future embodiment / remove / reword>
- Severity: High | Medium | Low      - Related: VI-00x (if any)
```
**VI entry** (`findings/VERIFICATION_ISSUES.md`): the same fields, plus `- Category:` (see below).

**Cross-reference line** (appended when a later page repeats a known item):
`- XR: Page 45, Claim 1 → NF-001, VI-003 (adds: "<new detail, if any>")`

**Team decision line** (added after verification, when the team decides on an entry; it is the entry's last line and replaces its "Suggested change"):
`- Team decision (19 Dec 2026): <Status>. <what the team will do or what the authors must change>`
- NF statuses: **Under development** (will be built; the document keeps it as part of the invention; the review still says "not implemented" until the code exists and is checked, then "Built (checked)") · **Under development – on-premises version** (applies to an install on the institution's own servers and hardware; the document keeps it) · **Not in our product** (not a feature of our app; the document must change; name the VI entry that says how).
- VI statuses: **Change the document** · **Keep in the document – under development** (the statement stays because the feature will be built; name the NF entry); **Add to the document** (for a `Missing from document` entry: the feature is built, so the authors add it). Shared doc and pages: call outside providers by kind, not by name ("the outside AI gateway", not OpenRouter); the findings files keep real names.
- Google Doc: each tab has a "Decision summary" under the legend (Heading 2, one Heading 3 per status, a bullet "ID – short title" with the ID in bold). Add each newly decided entry to it.
- Never mark a feature as built in the review before the code is checked.
- Artifact JSON: add `"status"` and `"decision"` to the entry. Google Doc: a line `{"kind":"nf","xr":"NF-003","label":"Team decision","text":"Not in our product. ..."}` for the helper.
- The team's product positions behind the High decisions are in findings/PROGRESS.md ("Team decisions").

**VI categories** (use exactly one): `Wrong/contradicts` · `Outdated` · `Partial` · `Ambiguous` · `Unverified` · `Out of scope` · `Document defect` (placeholder, internal inconsistency, numbering) · `Missing from document` (a feature the product has that the specification does not describe; checked in code, and the specification searched for it; anchor it at the nearest related text; Medium for a main product feature, Low otherwise; not filed when an earlier decision already asks the authors to add it).

**Severity:**
- **High:** an independent claim (1–6) or one of the three core contributions is missing or contradicted. The core contributions are passage-level entitlement, assembled-context classification driving routing, and pre-dispatch admission control.
- **Medium:** a dependent claim, figure, metric, number or supporting detail.
- **Low:** wording, naming, placeholders, cosmetic inconsistency.

**Themes** (headings in both artifacts):
1. Retrieval & entitlement
2. Classification & PII
3. Routing & egress
4. Admission control & budgets
5. Audit & cryptography
6. Identity, portal & integration
7. Hardware / deployment
8. Document defects

## 6. Outputs

| File | Role |
|---|---|
| `findings/NEW_FEATURES_NOT_IMPLEMENTED.md` | NF entries, appended under `## Batch N (pages a–b)` |
| `findings/VERIFICATION_ISSUES.md` | VI entries, same layout |
| `findings/PROGRESS.md` | batch checklist, counts, next IDs, artifact slugs |
| `findings/artifacts/not_implemented.html` | private artifact "IP Spec Verification — Features Not Implemented" |
| `findings/artifacts/verification_issues.html` | private artifact "IP Spec Verification — Verification Issues" |
| Google Doc "Nexus_IP_Docs_Review", id `1vyupQO24zcRuSJVuFVdj1AEucBJRb10tVI41_c7bFxI` | the copy the manager reads: Tab 1 (`t.0`) = NF, Tab 2 (`t.7pba3jbh1toy`) = VI |
| `.claude/tools/gdoc_add_entries.py` | builds the Google Doc edit for a batch (tested) |

**One entry, the shared format** for the artifact JSON and the Google Doc helper. Theme names must match section 5 exactly:
```json
{"kind":"nf","id":"NF-001","theme":"Retrieval & entitlement","severity":"High",
 "page":21,"para":"¶[0077]","line":2,"section":"7.5 Retrieval",
 "docSays":"…","codeReality":"… (greenai_legal/sparse_bm25_retrieve.py:66)","why":"…","suggestion":"…",
 "related":["VI-003"],"alsoAt":["Page 45, Claim 1"]}
```
- VI entries add `"category"`.
- `"kind"` is only needed by the Google Doc helper. The artifact ignores it.
- An XR line for the Google Doc helper is written: `{"kind":"nf","xr":"NF-001","label":"Also described at","text":"Page 45, Claim 1"}`.

**Artifact refresh after every batch:**
1. Add the batch's new entries to the `<script id="data">` JSON `entries` array in each HTML file.
   - XR lines go into `alsoAt` on the original entry.
   - Escape `</` as `<\/` inside the JSON.
2. Set `meta.batchesDone` and `meta.updated` (for example "19 December 2026").
3. Republish with `publish_files`, using the slug and live version from PROGRESS.md. In a new session, call the artifacts `guide` (topic `pages`) once first.
4. Store the new version in PROGRESS.md.

**Google Doc update after every batch.** In a new session, load the `google-workspace` skill first. Each step depends on the one before.
1. Write the batch's new entries and XR lines (same format as above) to a scratch `new.json`.
   - **The Google Doc is for the manager: no code paths.** In `new.json`, write `codeReality` (and any other field) in plain words, with no `file:line`, file names, function names, search terms or repo folder paths. Say what the product does, not where. Keep the paths in the findings files and artifacts only.
2. Call `read_doc` on the doc id. Save the result to a scratch `doc.json`; if the tool already saved it to a file, use that path.
3. Run in Bash (not PowerShell, whose `>` changes the encoding): `py -I greenai_ip_docs/.claude/tools/gdoc_add_entries.py doc.json new.json --batches-done N --date "19 December 2026" > update.json`.
4. Send `update.json` with `update_doc`: its `requests` and `writeControl`.
   - The call is guarded by the revision. If it fails with a revision error, someone edited the doc: repeat from step 2.
5. Read the doc again. Check that each new entry sits under its theme as a heading with bullets, and that "Progress: N of 11" changed in both tabs.
- The helper removes "No findings yet." under a theme when the first entry arrives. It only adds; it never deletes entries or comments.
- Give one XR line per entry per run. Combine several references into one `text` with "; ".

## 7. Batch table (baseline)

| # | Pages | ¶ / claims | Sections | Plan file | Status |
|---|---|---|---|---|---|
| 0 | — | — | Setup: extract DOCX and PDF | 01 | Not started |
| 1 | 1–5 | Title, ¶1–19, Table 1 | Form 2 header, 1 Field, 2 Background 2.1–2.4 | 01 | Not started |
| 2 | 6–10 | ¶20–43, Table 2 | 3 Objects, 4 Summary (aspects 1–6), 5.1, 5.2 contributions 1–2 | 01 | Not started |
| 3 | 11–15 | ¶44–55, Table 3 | Contribution 3, 5.3 latency, 5.4, 6 Drawings, numeral index, 7.1 | 01 | Not started |
| 4 | 16–20 | ¶56–75 | 7.2 gateway (Fig 2), 7.3 inference appliance (Fig 3), 7.4 steps 410–470 (Figs 4, 14) | 01 | Not started |
| 5 | 21–25 | ¶76–90, Table 4 | 7.5 retrieval and entitlement (Figs 5, 8, 10), 7.6 classifier (Figs 6, 9, 11) | 02 | Not started |
| 6 | 26–30 | ¶91–106, Table 5 | Taxonomy, streaming, 7.7 routing and egress, 7.8 cost estimate | 02 | Not started |
| 7 | 31–35 | ¶107–126, Table 6 | Allocation ledger, 7.9 crypto and audit, 7.10 integration, Figs 1–4 text | 02 | Not started |
| 8 | 36–40 | ¶127–144 | Figs 5–15 text, 8.1 best mode, Examples 1–6 | 02 | Not started |
| 9 | 41–45 | ¶145–148, Table 7, Claims 1–8 | Examples 7–9, 8.3 metrics, independent claims | 03 | Not started |
| 10 | 46–50 | Claims 9–52 | Dependent claims (cross-reference) | 03 | Not started |
| 11 | 51–52 | Claim 53, Abstract | Last claim, abstract, signature page, then consolidation | 03 | Not started |

The live status is in `findings/PROGRESS.md`. This table is the original baseline.

## 8. Working loop for one batch

1. Open PROGRESS.md and take the first batch not marked Done. Note the next IDs.
2. Read the batch pages in `spec_pages.md`, then list the claims in scratch notes (not saved).
3. Grep with the batch's terms from the 01/02/03 plan file, then open hits and cite `file:line`.
4. Classify each claim (section 3), then append entries and XR lines to the two findings files.
5. Rebuild both artifact HTML files and republish (section 6).
6. Add the same entries to the Google Doc with the helper (section 6).
7. Mark the batch Done in PROGRESS.md, with counts, date, next IDs and the new artifact versions.
8. Tell the user: the counts, the High items in one line each, and which files changed.
