# Verification progress

Rules and per-batch steps: `.claude/plans/00_master_plan.md` (the batch steps are in plans 01, 02 and 03).
Never redo a batch marked **Done**. Update this file at the end of every batch.

**Verification complete (19 Dec 2026).** All 11 batches are Done.

**Next IDs:** NF-028 · VI-035 (none used in Batch 11)

| Batch | Pages | ¶ / claims | Status | NF added | VI added | Date |
|---|---|---|---|---|---|---|
| 0 | — | Setup: extract DOCX and PDF | Done (PDF as text only; no PNGs: Docker paused) | — | — | 18 Dec 2026 |
| 1 | 1–5 | Title, ¶1–19, Table 1 | Done | 2 | 5 | 18 Dec 2026 |
| 2 | 6–10 | ¶20–43, Table 2 | Done | 9 | 7 | 18 Dec 2026 |
| 3 | 11–15 | ¶44–55, Table 3 | Done | 2 | 4 | 19 Dec 2026 |
| 4 | 16–20 | ¶56–75 | Done | 3 | 3 | 19 Dec 2026 |
| 5 | 21–25 | ¶76–90, Table 4 | Done | 5 | 4 | 19 Dec 2026 |
| 6 | 26–30 | ¶91–106, Table 5 | Done | 2 | 2 | 19 Dec 2026 |
| 7 | 31–35 | ¶107–126, Table 6 | Done | 2 | 5 | 19 Dec 2026 |
| 8 | 36–40 | ¶127–144 | Done | 2 | 2 | 19 Dec 2026 |
| 9 | 41–45 | ¶145–148, Table 7, Claims 1–8 | Done | 0 | 1 | 19 Dec 2026 |
| 10 | 46–50 | Claims 9–52 | Done | 0 | 1 | 19 Dec 2026 |
| 11 | 51–52 | Claim 53, Abstract, consolidation | Done | 0 | 0 | 19 Dec 2026 |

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
- VI-013 revised after Batch 3 (19 Dec 2026, at the user's request): the first text undersold the org tree. It now lists what the tree really controls (workspace access per node with inheritance that can only narrow, models and tools per node, paid allocations at the root, coin budgets down the tree, admins limited to their branch) and the four gaps. Rewritten in the findings file, the artifact and the Google Doc (the Google Doc had no comments, checked first); Related now adds VI-006.
- ¶[0055] runs onto Page 16, Line 1; it was covered here. Batch 4 starts at ¶[0056] (Page 16, Line 2).

**Batch 4 (19 Dec 2026):**
- Covered ¶[0056]–[0075]; ¶[0075] sits on Page 21, Line 1 and was covered here. Batch 5 starts at ¶[0076] (Page 21, Line 3).
- New: NF-014 HSM 240 and key set 242–248, gateway crypto module 106, encryption at rest (High: Claim 3, Page 44, Line 7); NF-015 namespaced KV-cache allocator 253 (Claim 51); NF-016 monitoring engine 180 (Claim 28); VI-017 admins can read users' chats (contradicts "without access to raw user contexts", governance interface 190); VI-018 step 410 identity assertion (signed session exists; no IdP, single role, no correlation id, audio not turned into text first); VI-019 ¶[0064]/[0065] order (Document defect).
- XR lines added under NF-001, 003, 004, 005, 006, 007, 008, 009, 010, 011, 013 and VI-006, 007, 008, 009, 010, 011, 013. The full step trace 410–470 with file:line is in the VI-008 XR.
- Figures 2, 3, 4 and 14: labels and numerals match ¶[0057]–[0075] (text check only; no PNGs). New numerals on these pages are all in Table 3 (some as ranges, e.g. 131–137, 242–248); 110a/b, 120a/b and 212 are already in VI-015.
- Not filed (implemented): context assembly, i.e. dedup and rerank in the legal service and numbered source tags in Nexus; streaming back to the portal; coin hold after model choice (matches ¶[0075]). Noted in the VI-008 XR: passages are capped by count (top 20), not by a token budget.
- For Batch 5 (¶76+): the legal service is called with the query only (`greenai_nexus/apps/api/server.py:2268-2315`); if the search fails, chat goes on without sources (`:2324`).

**Batch 5 (19 Dec 2026):**
- Covered ¶[0076]–[0090]; ¶[0090] runs onto Page 26, Lines 1–2 and was covered here. Batch 6 starts at ¶[0091] (Page 26, Line 3).
- New: NF-017 dense/hybrid search with rank fusion (only English BM25 exists); NF-018 bounded refill; NF-019 Table 4 metadata (2 of 8 fields: passage id, collection; 6 missing); NF-020 cosine dedup and token-budget truncation; NF-021 rule engine 144 and gate 146; VI-020 real search pipeline (100 candidates per collection, rerank, top 20, not 25–50); VI-021 assembly exists without entitlement; VI-022 raw query leaves the premises unmasked and is logged with passage text by default (contradicts ¶[0076]); VI-023 PII encoder vs encoder 142.
- XR lines added under NF-001, 003, 004, 005, 006, 007, 012, 013 and VI-007, 008, 009, 011, 012.
- Figures 5, 8, 9, 10, 11 (text check only, no PNGs): labels and numerals match the text; Fig 8 shows 3 of 10 removed, 7 kept, as in ¶[0086].
- Not filed (implemented): reranking (Qwen3-Reranker-0.6B cross-encoder), numbered source tags with links, sliding windows in the PII encoder.
- Wording fix after Batch 5 (19 Dec 2026, at the user's request): NF-021, VI-020, VI-021, VI-023 and the NF-001 XR now say the models are self-hosted, not "AI models" that readers could take for an outside service. The PII model CobuildX-AI/cbx-indic-pii-extractor-58M is baked into our own Docker image at build time (PII_Guardrail/Dockerfile:3-16) and uses only the CPU (CPU-only onnxruntime in requirements.txt:3; app/engine.py:40; no GPU request in docker-compose.yml). Second fix the same day: the team says the PII service runs on the rented E2E GPU server with the reranker, so the text now says it runs there but does not use the GPU. Not yet changed: NF-001's main text and master plan section 1 still say Hostinger runs PII_Guardrail (waiting for the user). No outside AI service is called by either. Changed in the md files, both artifacts and the Google Doc (no comments on it, checked first). Rule for later batches: say "self-hosted model" or "detection/ranking model we run ourselves", never just "AI model".
- For Batch 6 (Table 5): the PII service has a whole-prompt "block" action (PII_Guardrail/app/main.py:203-205), but Nexus never uses it; it calls /v1/detect and masks only (greenai_nexus/apps/api/model_router/privacy/client.py:138-142). Entity labels are listed in greenai_nexus/apps/api/model_router/privacy/settings.py:20-21.

**Batch 6 (19 Dec 2026):**
- Covered ¶[0091] (Page 26, Line 3) to ¶[0106] (Page 30, Line 6). Batch 7 starts at ¶[0107] (Page 30, Line 7).
- New: NF-022 Table 5 taxonomy (no class labels, no clearance token; Claim 12); NF-023 streaming classification, early pinning and speculative staging (¶93–95; Claim 14); VI-024 RESTRICTED_PII vs the 27 personal-data labels (masking, not routing; names kept unmasked by default); VI-025 cost formula Cest vs the coin estimate (price per token × estimated input and maximum output tokens; no Kmem/queue terms; Claim 17).
- XR lines added under NF-005, 006, 007, 009, 010, 013, 021 and VI-002, 008, 011.
- Figures 6, 7 and 11 (text check only): steps 630–660, 710–760 and boxes 151–157, 252 match the text. Fig 11 shows no running class or early lock for the streaming mode (noted in NF-023).
- Not filed: ¶[0105] (formula not claimed) is legal scope, XR to VI-002. Stall failover exists only between OpenRouter models (greenai_nexus/apps/api/auto_call.py:240-246, :305-308), noted in the NF-006 XR.
- Still waiting for the user (from Batch 5): NF-001's main text and master plan section 1 say Hostinger runs PII_Guardrail; the team now says it runs on the E2E GPU server.
- For Batch 7 (ledger ¶107+): estimate code is greenai_nexus/apps/api/billing/estimate.py (text_hold :411); included use has its own USD worst case (included/estimate.py:1-16) against a monthly budget.

**Batch 7 (19 Dec 2026):**
- Covered ¶[0107] (Page 30, Line 7) to ¶[0126] (Page 35, Line 5, ending on Page 36, Line 1). Batch 8 starts at ¶[0127] (Page 36, Line 2).
- New: NF-024 four-tier ledger (Claim 42; coins go down the tree in advance, a request checks one wallet); NF-025 Table 6 audit fields (4 of 7 groups partly stored); VI-026 Arem (included use takes the tighter of a monthly budget, a personal sub-budget and weekly/5-hour limits per person, with an 80% alert; off by default); VI-027 output-token ceiling (Claim 52: max_tokens always sent and sized from the coin hold, but in money, enforced by the provider, overruns logged as losses); VI-028 workflows (only legal research and moot court are built in; adoption path out of scope); VI-029 multi-tenancy (root nodes in one database, no network or key separation; Claim 39); VI-030 Figures 3, 5 and 15 lack details their descriptions claim (Document defect).
- XR lines added under NF-001, 003, 004, 008, 009, 010, 011, 012, 013, 014, 017, 018, 020 and VI-008, 010, 016, 025.
- Correction recorded in the VI-010 XR: a manually chosen model is no longer simply refused when coins are short; it answers in shorter form (billing/estimate.py:476-491). Auto step-down needs ROUTER_ENABLED, off by default (server.py:1937-1940); its live value is Unverified.
- Figures 1, 2, 4 and 12 match ¶[0122]-[0125] and ¶[0107] (text check only, no PNGs).
- Not filed (implemented): atomic check-and-reserve (wallet row lock, wallet.py:67-71, :375-413); settle after the answer (wallet.py:427-510); user notice of a step-down (app.js:1151-1162).
- Still waiting for the user (from Batch 5): NF-001's main text and master plan section 1 say Hostinger runs PII_Guardrail; the team now says it runs on the E2E GPU server.
- For Batch 8 (¶127+): Figure 7 text (¶128) shows the output-token ceiling, now covered by VI-027; Fig 8/9 examples map to NF-003/NF-005. Example 3 (budget exhaustion) should XR to NF-009, VI-010, VI-027; time embargo (Example 5): grep embargo, valid_from, release_at.

**Batch 8 (19 Dec 2026):**
- Covered ¶[0127] (Page 36, Line 2) to ¶[0144] (Page 40, Line 5, ending on Page 41, Line 1). Batch 9 starts at ¶[0145] (Page 41, Line 2).
- New: NF-026 best-mode hardware (¶137; every hardware item missing; containers and BM25 are the only matches; today's setup is rented servers, as stated by the team); NF-027 time embargo on passages with policy-epoch release (Example 5; only whole workspaces have start and end dates, workspace_access.py:40-47); VI-031 zero-training terms for external services (only included use sends data_collection "deny", included/privacy.py:28-32, server.py:2413-2427; paid chat sends none; the OpenRouter account setting is Unverified; privacy.html:40 promises no training to all); VI-032 Figures 6, 7, 10, 11 and 12 lack labels their descriptions claim (Document defect).
- XR lines added under NF-003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 018, 021, 022, 023, 024 and VI-004, 006, 008, 010, 012, 016, 024, 027, 028, 030.
- Figures: 8, 9, 13 (apart from tenants, VI-016) and 14 match. Figure 14 broken lines checked from the PDF drawing commands: only 1411, 1412 and 1414 are dashed, as ¶[0135] says. Figure 15 restated in ¶[0136]: XR to VI-030.
- Examples 1–6, "would today's code behave as described?": none would. 1: exam passages kept (NF-003). 2: retrieved memo never classified, goes out (NF-005). 3: no on-premises step-down or queue; Auto step-down, shorter answer, or refusal naming the coins needed (NF-009 XR). 4: labs separable only by workspace (VI-006 XR). 5: no embargo (NF-027). 6: retrieved personnel text never checked; names unmasked by default (VI-024 XR).
- Still waiting for the user (from Batch 5): NF-001's main text and master plan section 1 say Hostinger runs PII_Guardrail; the team now says it runs on the E2E GPU server.
- For Batch 9 (¶145–148, Table 7, Claims 1–8): Example 7 maps to the compositional class (NF-005, NF-022), Example 8 (OCR, no metadata) to NF-012/NF-019, Example 9 (fail-closed) to VI-011/NF-021. Table 7 metrics: compare with VI-012 (latency, Unverified).

**Batch 9 (19 Dec 2026):**
- Covered ¶[0145] (Page 41, Line 2) to Claim 8 (Page 46, Line 1). Page 41, Line 1 ends Example 6 (done in Batch 8). Batch 10 starts at Claim 9 (Page 46, Line 2).
- New: VI-033 Table 7 metrics (Unverified, Medium): no test or measurement for six of seven rows; only "no silent overspend" has evidence, in money: the included-use load test L4 recorded as passing (greenai_nexus/tests/load/included-admissions.js; result in greenai_nexus/.claude/plane/included-usage/STATUS.md:806, a log, not code), the overrun-as-loss billing test (greenai_nexus/tests/test_bill1_real_db.py:258) and the nightly coin check (billing/worker/jobs.py:281). No new NF: every feature on these pages was already filed.
- XR lines added under NF-001, 003, 004, 005, 006, 007, 008, 009, 010, 012, 013, 014, 019, 021, 022, 024 and VI-004, 006, 007, 008, 009, 010, 011, 012, 013, 021, 023, 025.
- Claims 1-6, element by element: no independent claim describes today's product. Claims 1, 2, 4, 5 need per-passage entitlement (NF-003) and assembled-context classification (NF-005); Claims 1-4 and 6 need the appliances or accelerators (NF-001, NF-007, NF-008); Claim 3 needs the HSM (NF-014); Claim 6 says the allocation is "in units of capacity of the inference accelerators", so the coin hold (VI-010) falls outside it even if the description is reworded (noted in the NF-009 XR). Implemented elements: an external model service reachable (OpenRouter), context assembly without entitlement (VI-021), atomic coin reserve and settle (VI-010).
- Claim step numerals in Claims 1 and 7 (420/510, 520, 530, 430/550, 440/620, 450/630, 640, 650, 460/710, 720-750) match Figures 4-7 (text check).
- Example 9: PII_GUARD=off and PII_FAIL_MODE=open by default (flags.py:39-50; .env.example:114, :117); compose.yml does not set them, it reads the server .env (not opened), so live values are Unverified. Noted in the VI-011 XR.
- Table 7 says encoder 142 is "quantised"; the PII model file is about 230 MB for 58M parameters, matching full 32-bit weights (PII_Guardrail/Dockerfile:12); noted in the VI-023 XR.
- Resolved after Batch 9 (see the hosting note below): PII_Guardrail runs on the E2E GPU server.
- For Batch 10: most claims 9-52 already have anchors (see the plan 03 table). Claim 15 hardware → NF-007; Claim 44 queue → NF-009 XR (already cites Page 49, Line 8); Claim 51 → NF-015; Claim 52 → VI-027; Claim 42 → NF-024.

**Hosting correction after Batch 9 (19 Dec 2026, at the user's request):**
- The user confirmed PII_Guardrail runs on the rented E2E cloud GPU server (with greenai_legal), not on Hostinger. Hostinger runs greenai_nexus and E-moot. The code agrees: the PII Caddyfile mentions "an E2E load balancer" (PII_Guardrail/deploy/Caddyfile:3). The model there uses only the CPU.
- Changed: master plan section 1; NF-001 (main text: two hosting providers, user messages travel Hostinger to E2E for masking when the PII check is on; GPU line; Why it matters); NF-014 XR (the PII link is HTTPS with a pinnable certificate, PII_Guardrail/deploy/nginx-pii-guardrail-ip.conf:1, :10-14, greenai_nexus/.env.example:122; the legal link stays Unverified); NF-026 (PII on the same E2E server, CPU only; suggestion); VI-023 item (3). Same changes in both artifacts and the Google Doc (no comments on it, checked first; seven lines replaced in place).
- Checked and left as they are (still correct): NF-001 XR for Page 24, NF-007, NF-008, NF-012, NF-021, VI-013, VI-020, VI-022.

**Batch 10 (19 Dec 2026):**
- Covered Claims 9-52: Page 46, Line 2 to Page 50, Line 7, plus Claim 52 on Page 51, Line 1 (page 51 also holds Claim 53, left for Batch 11). Every claim 9-52 is mapped by at least one XR line (checked with a script).
- New: VI-034 (Document defect, Low): Claim 11 ("claim 1 or claim 9") refers to "the shortlist buffer (133)" and Claim 22 (claim 1) to "the network interface (230)", neither introduced in Claim 1. All other dependent claims name a parent of the right type; other back-references were spot-checked only. No new NF: every claim-only detail is a sub-part of a feature already filed (for example "wholly in volatile memory", Claim 22, under NF-008; the clearance record's expiry, data limit and payload digest, Claim 49, already in ¶[0098], under NF-007).
- XR lines added under NF-001 to NF-019 (all except NF-020), NF-021 to NF-025, and VI-004, 005, 006, 007, 009, 010, 011, 012, 013, 018, 023, 024, 025, 026, 027, 028, 029, 030, 034.
- New code facts: the legal search container uses host networking and listens only on 127.0.0.1 (greenai_legal/retrieval_api/compose.yaml:9, :13), noted under NF-007 for Claim 27; its compose comment says an HTTPS gateway on the host is the entry point (:10-12), but no such config is in the repo, so the legal link's TLS stays Unverified (NF-014 XR). No entitlement cache, memory locking, load balancing, priority queue or deferral found; the only billing queue is the email outbox (billing/deals.py:90). No voice recording or speech-to-text; uploaded audio goes to the outside model (server.py:283, :346), VI-018 XR. Exam/rubric/grant appear only in E-moot's memorial rubric for human judges (E-moot/backend/app/constants/memorial_scoring.py:1-8).
- For Batch 11: Claim 53 (Page 51, Line 2) → NF-008 XR already cites it (Page 32 XR); abstract on Page 52; signature placeholders → VI-001 already lists them (Page 52 XR). Then the consolidation in plan 03.

**Batch 11 (19 Dec 2026), the last batch:**
- Covered Page 51, Line 2 (Claim 53) and all of Page 52 (abstract, signature block). Claim 52 (Page 51, Line 1) was done in Batch 10.
- No new NF or VI. XR lines added under NF-001, 003, 005, 006, 007, 008, 009, 014 and VI-006, 007, 008, 009, 010.
- Claim 53 (thermal or power-driven step-down): checked again; nothing reads temperature or power in any repo (the only "throttl" hits are email and login limits). The only model step-down is the coin-based Auto mode (ROUTER_ENABLED off by default, greenai_nexus/apps/api/model_router/config/flags.py:21); the legal reranker's batch size is fixed at start-up (greenai_legal/reranker_service.py:19). Details in the NF-009 XR.
- Abstract: 133 words in the body, 144 with the title (counted on the extracted text, numerals counted as words). Every element is in the body, its numerals match Table 3, and it leaves out admission control (not a defect). The signature placeholders were already in VI-001.
- Consolidation added at the end of both findings files: no duplicates (NF+VI pairs are on purpose; close pairs listed and kept); all 53 claims mapped (script); all 8 themes considered (no VI under Audit or Hardware, no NF under Document defects); all 15 figures compared (text only, no PNGs); totals; three-sentence summary for the manager.
- Artifacts: a summary band was added at the top of both (summary, coverage line, findings per theme); the counter now reads "findings in total". No entry is marked "Merged into".
- Google Doc: only the XR lines and "Progress: 11 of 11" were added. The summary is not a defect, so it was given to the user to decide whether to paste it.

**Team decisions on the High entries (19 Dec 2026, at the user's request):**
- Product positions stated by the user: no per-passage or role-based retrieval access (a workspace, legal or custom, is searched as a whole for its users); no automatic classifier, private material is protected by sovereign mode, chosen by the user or set by the admin for a whole workspace (option 1 only); sovereign mode will use an open-weight model on our own E2E GPU server through an inference engine such as vLLM; on-premises install of the whole product is planned; the manager wants the hardware kept in the IP doc and built during examination; budgets are GreenAI coins only (no role or department budgets, no waiting queue); free use has weekly and per-session limits.
- Decisions: NF-006, NF-008 Build; NF-001, NF-007, NF-014 Build, on-premises version; NF-003, NF-005, NF-009 Not planned; VI-006, VI-007, VI-008, VI-009, VI-010 Change the document. Written as the last line of each entry in both findings files, as status and decision fields in both artifacts (status pill, Team decision row, decision filter), and as a "Team decision" bullet in the Google Doc, with a legend paragraph under the Progress line in both tabs (no comments on the doc; nothing deleted). Format added to master plan section 5.
- Warning given to the user for the manager: dropping NF-003 and NF-005 removes core contributions 1 and 2 (title, Claims 1, 2, 4, 5, Table 1 novelty argument).
- Next: Medium entries, then Low, with the same format. Then a code sweep for features the product has but the document does not mention (new VI category "Missing from document", to be added to master plan section 5 first): free use with weekly and per-session limits, custom workspaces, Auto model router, personal-data masking, E-moot single sign-on, each to be checked in code before filing.

**New labels and Medium, part 1 (19 Dec 2026, at the user's request):**
- Labels renamed so the manager can tell them apart: NF "Build" → **Under development**; "Build, on-premises version" → **Under development – on-premises version**; "Not planned" → **Not in our product** (NF-009: "Not in our product as described"). VI: **Change the document**, plus **Keep in the document – under development** for a statement that stays because the feature will be built. The 8 High NF lines were switched to the new labels in the findings files, artifacts and Google Doc (find-and-replace; legends reworded).
- Medium part 1 (24 entries that follow from the High decisions, and the user's answers): NF-017 Under development (dense retrieval planned); NF-026 Under development – on-premises version; NF-004, NF-018, NF-019, NF-021, NF-022, NF-023, NF-024, NF-027 Not in our product; VI-020 Keep in the document – under development; VI-004, VI-012, VI-013, VI-018, VI-021, VI-023, VI-024, VI-025, VI-026, VI-027, VI-028, VI-029, VI-033 Change the document.
- VI-004 corrected after the user's note: the organisation tree also has Sub-admin nodes (node types admin, sub_admin, custom, user: `migrations/007_organization_role_hierarchy.sql:12`); the correction is inside its Team decision line, the original Code reality is kept.
- Added a "Decision summary" (Heading 2, one Heading 3 per label, a bullet per entry with the ID in bold) under the legend in both Google Doc tabs, and a matching "Decision summary" block, a status pill and a decision filter in both artifacts.
- Now decided: NF 18 of 27 (all 8 High, 10 Medium); VI 19 of 34 (all 5 High, 14 Medium). Verified by re-reading the doc: 18 and 19 decision bullets, each under its own entry.
- Next: Medium part 2 (12 entries needing the user's choice): NF-010, NF-011, NF-012, NF-013, NF-015, NF-016, NF-020, NF-025, VI-011, VI-017, VI-022, VI-031. Then Low (NF 1, VI 11). Then the "Missing from document" code sweep above.

**Medium, part 2 (19 Dec 2026, at the user's request):**
- Each of the 12 entries was checked again before writing: the quoted specification text against `.claude/extract/spec_pages.md` (all 12 match), and the code facts (no SSO, metrics, ingestion or chained log; dedup by ID only; fail-mode defaults; data_collection only for included use; history visibility rules). Two vLLM facts came from the vLLM docs (cache_salt for per-user cache isolation; Prometheus metrics with cache hits and waiting requests).
- User's answers used: per-chat records already exist and are shown (checked: Credits dashboard `greenai_nexus/apps/api/database.py:3417-3470`, Chat history `server.py:992-1022`, My usage `billing/usage.py:225-247`; retrieved passages are not stored); a custom workspace is loaded by our team like the legal workspace, with no user upload or continuous intake (loading scripts are not in the repos, so stated by the team); production runs masking on and fail-closed (separate production settings, not in the code; the repo `.env` has `PII_FAIL_MODE=open`); institution admins read their users' chats, personal accounts are private.
- Decided: NF-010, NF-011, NF-013, NF-015, NF-016, NF-020, NF-025 Under development; NF-012 Not in our product as described; VI-031 Keep in the document – under development; VI-011, VI-017, VI-022 Change the document. Written to both findings files, both artifacts, and the Google Doc (decision bullets and Decision summary), verified by re-reading the doc.
- Now decided: NF 26 of 27 (all High and Medium); VI 23 of 34 (all High and Medium).
- Next: Low entries (NF-002; 11 VI). Then the "Missing from document" code sweep (now also: personal accounts and their privacy rules, VI-017).

**Low (19 Dec 2026, at the user's request):**
- Re-checked: NF-002 and VI-005 against the code (no institution branding; only workspaces and workspace groups have a logo); the other ten against `.claude/extract/spec_pages.md` (placeholders, no product name, 710 used twice, six numerals missing from Table 3, ¶[0065] order, Claims 11 and 22 back-references).
- Scope agreed with the user: this review checks whether features are covered and described correctly. VI-001 (blanks in the form), VI-002 (prior-art citations) and VI-003 (product name) get no team decision; a "Left to the patent firm, not part of this review" line names them in the findings file, the VI artifact and the VI tab's Decision summary.
- Decided: NF-002 Under development (institution name and logo on the portal, user agreed to build); VI-005 Keep in the document – under development; VI-014, VI-015, VI-016, VI-019, VI-030, VI-032, VI-034 Change the document (most figure and claim fixes follow from the earlier decisions).
- Now decided: NF 27 of 27; VI 31 of 34 (the other 3 left to the patent firm). Verified by re-reading the doc.
- User's question answered: the document does not describe the Auto router (task-based model choice). Its only model switching is budget-driven "substitution", and Table 1 (Page 5, Line 10) lists "Complexity-based routing to smaller models" as prior art (ComplianceGate). Auto is first on the "Missing from document" list.
- Next: the "Missing from document" sweep, one feature at a time, each checked in code before filing: Auto router, free use with weekly and 5-hour limits, GreenAI coins (hold and settle), personal accounts and their privacy, custom workspaces, personal-data masking, the sub-admin organisation tree, E-moot single sign-on. The VI category "Missing from document" must be added to master plan section 5 first.

### Missing from document, and the new manager summary (19 December 2026)
- Filed VI-035 to VI-039 (category "Missing from document"): Auto router (Medium), free use (Medium), legal-only check (Low), other portal tools (Low), Service Chat API and E-moot sign-in (Low). Each was checked in code and the spec was searched first.
- Not filed again, because earlier decisions already cover them: personal accounts (VI-017), coins (VI-010/025/027), masking (VI-023/024), custom workspaces (VI-028, NF-012), sub-admin tree (VI-004).
- Google Doc: the new entries are under their themes, and a "Missing from the document – manager to decide" group is in the VI Decision summary. The opening of both tabs was rewritten in plain words for the manager: tab 1 "Summary for the manager" (what this is, main finding, decisions 11/4/12, needs your attention, how to read, status); tab 2 "About this tab" (3 keep / 28 change / 5 missing / 3 left to the patent firm).
- Artifacts: VI-035 to VI-039 added to the VI page; both summaries now match the doc. Smoke test: NF 27 cards and 27 pills; VI 39 cards, 36 pills, 3 decision groups.
- Next free IDs: NF-028, VI-040.

### Colleague's review comments (23 December 2026)
- Five open comments in the VI tab, each checked in code: VI-031 (do not name OpenRouter), VI-024 (list all 27 types), VI-012 (check; "Batch 3" was internal), VI-038 and VI-039 (implemented, so add).
- Team answers: replace OpenRouter everywhere with "the outside AI gateway"; drop the VI-012 "no delay" promise; describe the moot court app by kind; add VI-035 to VI-039 to the document (new label "Add to the document").
- Google Doc: one guarded batch (5 Team decision lines + 23 text replacements); re-read: 0 OpenRouter in both tabs, VI tab 36 Team decision lines, comments still attached and open for the colleague to resolve.
- Pages: same changes (about 40 OpenRouter mentions reworded). Smoke test: NF 27 cards and 27 pills; VI 39 cards, 36 pills, groups Keep / Change / Add.

### Fix list tab for the patent drafter (24 December 2026)
- New third tab "Fix list" in the Google Doc, tab id `t.32phtlrrv698`. Tabs 1 and 2 and the 6 comments are unchanged (checked word for word against the earlier copies).
- 67 items: Remove R-01 to R-12 (12), Change C-01 to C-46 (46), Add A-01 to A-09 (9). Items are numbered in document order. The tab also has "Start here", "The product today" (7-row table), "Keep, do not remove", a 201-row "Find by place" table, a list of places that need no edit, and a "For your patent agent" section (VI-001 to VI-003).
- Checks: all 63 decided IDs appear in a Review reference or in Keep; all 201 places are covered; 190 quotes were found word for word in the specification text; no banned names; live tab compared with the source (0 problems).
- Files changed: `findings/FIX_LIST.md` (new, source of the tab), `.claude/tools/gdoc_fix_list.py` (new, writes and checks the tab), `findings/PROGRESS.md`. `gdoc_add_entries.py` and the specification Word file are untouched. Nothing committed.

## Artifacts (private to you until you share them)

| Artifact | Local file | Slug | Live version |
|---|---|---|---|
| Features Not Implemented | `findings/artifacts/not_implemented.html` | `02c6c42d-651a-4339-b1d8-8189bb2e1209` | `1798005923-d180` |
| Verification Issues | `findings/artifacts/verification_issues.html` | `185d65cd-1bab-44a8-aea8-8f99de3ec95e` | `1798005926-ee0c` |

Links: https://claude.ai/artifact/1LtLH3RHXY6Z9DtQVozuAg · https://claude.ai/artifact/41WBLLTxzgAwLWRkiiTXPj

## Google Doc (shared with the manager)

"Nexus_IP_Docs_Review": https://docs.google.com/document/d/1vyupQO24zcRuSJVuFVdj1AEucBJRb10tVI41_c7bFxI/edit
- Tab 1 `t.0` = Features not implemented (NF)
- Tab 2 `t.7pba3jbh1toy` = Verification issues (VI)
- Tab 3 `t.32phtlrrv698` = Fix list (R, C, A items for the patent drafter; built from `findings/FIX_LIST.md`)
- Each tab has the 8 theme headings (Heading 2), with "No findings yet." under each until its first entry.
- Update it with `.claude/tools/gdoc_add_entries.py`, as described in master plan section 6.

To republish:
1. Edit the JSON block (`<script id="data">`) in the local HTML.
2. Escape `</` as `<\/` in any text.
3. Call `publish_files` with the slug and live version above.
4. Write the new version back here.
