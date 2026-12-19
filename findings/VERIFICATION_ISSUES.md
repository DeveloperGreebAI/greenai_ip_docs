# Verification issues (VI)

Statements in the IP specification that are wrong, partial, outdated, ambiguous, out of scope or unverifiable against the code. Entry format: `.claude/plans/00_master_plan.md`, section 5.

## Batch 1 (pages 1–5)

### VI-001 | Page 1, Line 10, 12 | Form 2 header
- Theme: Document defects
- Category: Document defect
- Doc says: Applicant address "[ADDRESS TO BE INSERTED]" (Line 10). Inventor line "[NAME], [ADDRESS], Nationality: [    ]" (Line 12).
- Code reality: Not a code matter. Template placeholders are still in the text. The signature block on page 52 has more: date "______ day of ______, 20____", "[NAME], Patent Agent (IN/PA-____)", "Of [FIRM]" and "The Patent Office, at ____".
- Why it matters: The form cannot be filed with blanks, and the inventor must be named.
- Suggested change for doc authors: Fill in the applicant address, the inventor's name, address and nationality, and the agent, firm, date and patent office before filing.
- Severity: Low
- XR: Page 52, Lines 5-8 and 11 (signature block) → VI-001

### VI-002 | Page 4, ¶[0010]-[0013], Line 1-4 | 2.3 Review of the prior art, Table 1
- Theme: Document defects
- Category: Out of scope
- Doc says: Cites ComplianceGate (arXiv:2606.31163, A. Dey, 30 June 2026), US 2025/0086310 A1 (said to be granted as US 12,455,980 B2), US 2020/0410116 A1 and commercial AI gateways, and compares them in Table 1.
- Code reality: Not checked. Prior-art citations cannot be checked against code, and the review plan says not to look them up online. Also not checked against code, for the same reason: the market description in ¶[0004]-[0006] and ¶[0008], and the onboarding programmes in ¶[0007] (faculty development, pilots, roll-outs, subscriptions), which are business services.
- Why it matters: These statements need a patent professional, not a code review. Recorded once here, not per citation.
- Suggested change for doc authors: Ask the patent agent to confirm each citation number, author, date and grant status.
- Severity: Low
- XR: Page 3, ¶[0009], Line 9 → VI-002
- XR: Page 4, ¶[0014], Line 6 → VI-002
- XR: Page 5, Table 1, Lines 5-10 → VI-002
- XR: Page 30, ¶[0105], Line 5 (the cache-size relation and the cost formula are "not put forward as part of the invention"; legal scope, not checked) → VI-002

### VI-003 | Page 1, Line 8 | Title and whole document
- Theme: Document defects
- Category: Ambiguous
- Doc says: The title and text describe a "governed inference gateway" and an "institutional computing installation". The text never names the product.
- Code reality: A search of all 52 pages for "Nexus" and "GreenAI" finds only the applicant, "GREENAI SERVICES PRIVATE LIMITED" (Page 1, Line 10). The product in the code is "GreenAI Nexus" (greenai_nexus; portal header at greenai_nexus/apps/web/public/admin.html:6). Only the DOCX file name and the drawing sheet headers link the doc to the company.
- Why it matters: Readers cannot tell which product, or which release, the spec describes. That makes it unclear whether each feature is meant to exist in GreenAI Nexus today.
- Suggested change for doc authors: State in the review cover note (not in the patent text) which product and release the spec is meant to cover. The patent text itself does not need a product name.
- Severity: Low

### VI-004 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Category: Outdated
- Doc says: "Role-based access tailored to distinct institutional principals (including faculty, students, researchers, administrators, and institutional leaders)."
- Code reality: Accounts have only three roles: super_admin, admin and user (greenai_nexus/apps/api/migrations/001_initial.sql:10). Fixed roles student, faculty, researcher and staff were added (002_user_profiles.sql:11, 003_institutional_roles.sql:14-19) and later removed (016_remove_institutional_roles.sql:1-6). Today an admin can give a node in the organisation tree a free-text role name (007_organization_role_hierarchy.sql:3-12; database.py:1892-1900), and access follows that tree. E-moot has its own separate roles: tenant_admin, coordinator, judge, advocate, monitor (E-moot/backend/app/constants/roles.py:4-11).
- Why it matters: The doc relies on these roles later, for example a student who must not see exam papers. The code has no built-in faculty or student role to make that decision.
- Suggested change for doc authors: Describe roles as positions an institution defines in its organisation tree, or mark built-in faculty and student roles as planned.
- Severity: Medium
- XR: Page 15, ¶[0054], Line 6 (faculty, students, researchers, administrators, institutional leaders) → VI-004

### VI-005 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: "A single institution-branded portal."
- Code reality: The portal exists, but it shows the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36). Only workspaces and workspace groups can have their own logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3).
- Why it matters: Minor. The portal part is true; the institution-branding part is not.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: NF-002

## Batch 2 (pages 6–10)

### VI-006 | Page 6, ¶[0021], Line 3 | 3 Objects of the invention
- Theme: Retrieval & entitlement
- Category: Partial
- Doc says: Entitlement is checked per passage inside retrieval, not "merely at the boundary of a collection" (¶[0035]).
- Code reality: What exists is exactly the collection-level control the doc calls prior art. A user can chat in a workspace only if their organisation node gives access (greenai_nexus/apps/api/database.py:1552-1563; migrations/056 renames per-user rows away so access comes from nodes). The workspace then searches its whole corpus for everyone (server.py:2199-2200, :2266-2324). Paid workspaces have date-bound allocations (greenai_nexus/apps/api/workspace_access.py:1-20; migrations/070).
- Why it matters: The doc's own Table 1 lists "collection-level portal access control" as the prior-art weakness. The product today has that weakness.
- Suggested change for doc authors: Describe workspace-level access as what exists, and per-passage entitlement as planned.
- Severity: High      - Related: NF-003
- XR: Page 8, ¶[0035], Line 7 → VI-006
- XR: Page 9, ¶[0039], Line 11 → VI-006
- XR: Page 19, ¶[0069], Line 8 (step 420) → VI-006

### VI-007 | Page 6, ¶[0022], Line 4 | 3 Objects of the invention
- Theme: Classification & PII
- Category: Partial
- Doc says: The doc says prompt-only checks fail and that the system classifies the assembled context instead.
- Code reality: The only content check is prompt-only. The PII Guardrail sends user turns only; system prompts, retrieved text, answers and files are never checked (greenai_nexus/apps/api/model_router/privacy/__init__.py:22; protect.py:8). It is off by default (PII_GUARD=off; model_router/config/flags.py:39-43; greenai_nexus/.env.example:114). When on, it masks personal data and the request still goes to the same outside model. It is wired into chat (server.py:2170-2179) and the Service API, as its docstring states (privacy/__init__.py:1-6).
- Why it matters: The doc's Table 1 names prompt-only classification as the prior-art weakness. The product today does a prompt-only check, and only when switched on.
- Suggested change for doc authors: Describe the PII Guardrail as a separate, optional privacy step. Mark assembled-context classification as planned.
- Severity: High      - Related: NF-005, VI-008
- XR: Page 4, ¶[0016], Line 8 → VI-007
- XR: Page 8, ¶[0036], Line 8 → VI-007
- XR: Page 20, ¶[0071], Line 3 (step 440) → VI-007
- XR: Page 24, ¶[0087], Line 3; Page 24, ¶[0088], Line 4 (adds: today the product follows the upper, prompt-only branch of Figure 9: the PII check, when on, sees only the user's sentence, and retrieved text goes to OpenRouter unchecked) → VI-007

### VI-008 | Page 9, Table 2, Line 6 | 5.1 Table 2, row "Pipeline ordering"
- Theme: Classification & PII
- Category: Wrong/contradicts
- Doc says: "Retrieve candidates, evaluate entitlement per passage, exclude, assemble, classify the assembled context, then select the physical interface."
- Code reality: The code runs in a different order: access and coin checks, then the PII check on the user's words (greenai_nexus/apps/api/server.py:2170-2179), then model routing starts (:2183-2197), then retrieval (:2266-2324), then the prompt is sent to OpenRouter. There is no entitlement step and no classification after assembly. This matches the order the doc's Table 1 gives for prior art: "Classify prompt → route → infer" (Page 5, Line 8).
- Why it matters: The doc's argument for novelty rests on this ordering. The code follows the prior-art order instead.
- Suggested change for doc authors: Say that the claimed ordering is planned, or describe the current order as a separate embodiment.
- Severity: High      - Related: NF-005, VI-007, NF-003
- XR: Page 9, ¶[0036], Line 1 → VI-008
- XR: Page 12, ¶[0047], Line 3 → VI-008
- XR: Page 12, ¶[0048], Line 4 (adds: ¶[0048] says a check on the request before retrieval cannot see the retrieved passages. That is what the code does: PII check at greenai_nexus/apps/api/server.py:2170-2179, retrieval later at :2266-2324) → VI-008
- XR: Page 17, ¶[0060], Line 1 (six stages in a strict, mandatory sequence); Page 19, ¶[0067], Line 6 to Page 21, ¶[0075], Line 1 (steps 410–470) (adds: the real chat path, in order: session check (greenai_nexus/apps/api/server.py:1838-1858); early coin check (:2159); PII check on user turns (:2172); Auto routing starts (:2195); legal search (:2268-2315), deduplicated and reranked by the legal service (greenai_legal/retrieval_api/retrieval_service.py:297, :304-317) and formatted with numbered source tags (greenai_nexus/apps/api/retrieval.py:161-189; chat_engine.py:669-686); coin hold on the final prompt (server.py:2468-2477); send to OpenRouter (chat_engine.py:282) and stream back (server.py:2698); settle (server.py:541-553). The assembler limits passages by count, top 20 (retrieval_service.py:34), not by a token budget. Admission after model choice matches ¶[0075]; the missing steps are the entitlement check (420) and classification of the assembled context (440)) → VI-008
- XR: Page 24, ¶[0087], Line 3 (classification strictly after retrieval and assembly is "the architectural ordering upon which the present invention rests") → VI-008
- XR: Page 26, ¶[0091], Line 3 (adds: a classifier placed before retrieval cannot see the combination; that is where the PII check runs today, greenai_nexus/apps/api/server.py:2170-2179, before retrieval at :2266-2324) → VI-008

### VI-009 | Page 6, ¶[0020], Line 2 | 3 Objects of the invention
- Theme: Routing & egress
- Category: Partial
- Doc says: Data sovereignty is enforced as a physical path, "rather than as a policy asserted in software".
- Code reality: There is a software setting only. A workspace routing policy can set data_mode to "sovereign" (greenai_nexus/apps/api/model_router/selection/policy.py:182). It only turns off Auto model choice and the Jev analysis call (policy.py:186-189; model_router/service.py:86); the admin panel warns that Auto is not available (model_router/admin/panel.py:225-227). Messages in that workspace still go to OpenRouter like any other (chat_engine.py:26, :282). For included-usage calls, Nexus asks OpenRouter to use only providers that do not keep data (data_collection: deny; greenai_nexus/apps/api/included/privacy.py:28-31). Both are software policies at an outside provider. Note: the router package docstring still says nothing calls it until WP7 (model_router/__init__.py:5), but it is wired into chat (server.py:104-107, main.py:113).
- Why it matters: The doc criticises "software policy routing" in prior art. The product today has only software settings, and even "sovereign" mode sends data outside.
- Suggested change for doc authors: Describe the "sovereign" setting honestly (it does not keep data on premises), and mark physical routing as planned.
- Severity: High      - Related: NF-006, NF-007
- XR: Page 5, ¶[0018], Line 3 → VI-009
- XR: Page 9, Table 2, row "Sovereignty enforcement mechanism", Line 7 → VI-009
- XR: Page 20, ¶[0072], Line 4 (step 450) → VI-009
- XR: Page 24, ¶[0088], Line 4 (restricted case dispatched on interface 110 only) → VI-009

### VI-010 | Page 6, ¶[0024], Line 6 | 3 Objects of the invention
- Theme: Admission control & budgets
- Category: Partial
- Doc says: Estimate the request's accelerator use before dispatch, admit, downgrade or defer against the role's allocation, and reconcile afterwards.
- Code reality: A money version exists and runs on every paid chat. Before the call, Nexus estimates the most the answer can cost in coins and holds that amount (greenai_nexus/apps/api/server.py:2441-2467; billing/charging.py:63-79; billing/wallet.py:375). After the answer, the hold is settled against the real cost reported by OpenRouter (server.py:541-553; wallet.py:532-568). In Auto mode, if the user cannot pay, a cheaper model or no web search is chosen instead (billing/afford.py:1-20; server.py:2378-2386). Differences: coins, not accelerator use; per user wallet, not per role (wallet.py:375-392); for included usage, a monthly platform budget (included/budget.py:1-5); no deferral, only refusal (server.py:2469-2477); manual model choice is refused, not downgraded; the super_admin is never charged (charging.py:41-42).
- Why it matters: This is the nearest real feature to the third core contribution. It is a useful basis, but it differs from what the doc claims on four points.
- Suggested change for doc authors: Describe the coin hold and settle as an embodiment of pre-dispatch admission, and mark accelerator occupancy, role allocations and deferral as planned.
- Severity: High      - Related: NF-009
- XR: Page 8, ¶[0033], Line 3 → VI-010
- XR: Page 9, ¶[0036], Line 1 → VI-010
- XR: Page 9, Table 2, row "Resource and budget governance", Line 8 → VI-010
- XR: Page 11, ¶[0044], Line 2 → VI-010
- XR: Page 11, ¶[0045], Line 3 (adds: the coin hold is atomic, as the wallet row is locked first, greenai_nexus/apps/api/billing/wallet.py:70, :375-400, but it checks only the user's own wallet. Coins can be handed down the organisation tree, greenai_nexus/apps/api/migrations/011_node_credit_budgets.sql:5, yet a hold does not check those node pools. Batch 7 checks the ledger in full) → VI-010
- XR: Page 20, ¶[0073], Line 5 and Page 20, ¶[0074], Line 6 (adds: option (iii) now includes refusing, which is what the code does today: 402 or 409, greenai_nexus/apps/api/server.py:2468-2477. Reconciling from appliance telemetry corresponds to settling the hold against the cost OpenRouter reports, server.py:541-553) → VI-010

### VI-011 | Page 6, ¶[0026], Line 8 | 3 Objects of the invention
- Theme: Classification & PII
- Category: Partial
- Doc says: "A fail-closed and auditable environment."
- Code reality: Fail-closed is possible but not the default. The PII check is off by default (PII_GUARD=off), and when it is on and the PII service is down, the default is to send the original text (PII_FAIL_MODE=open; greenai_nexus/apps/api/model_router/config/flags.py:46-50; greenai_nexus/.env.example:114, :117). Only with enforce and closed does chat refuse with 503 (server.py:2171-2175). "Auditable": an audit table exists but records admin actions only (see NF-010). "Supports adoption by stages" is a business service and is not checked (see VI-002).
- Why it matters: By default the product fails open, which is the opposite of the doc's promise.
- Suggested change for doc authors: Say that fail-closed is a setting the institution turns on, or change the default before filing.
- Severity: Medium      - Related: NF-010, VI-007
- XR: Page 20, ¶[0072], Line 4 (fail closed on low confidence or fault) → VI-011
- XR: Page 22, ¶[0082], Line 13 (entitlement deny-by-default, fail-closed); Page 25, ¶[0089], Line 2 (gate 146 returns restricted on timeout or fault) → VI-011
- XR: Page 26, Table 5, row "RESTRICTED_FAIL_CLOSED", Line 11 (a classifier timeout, low confidence, corrupted metadata or unknown encoding gives a restricted class; today, when the PII service fails, the original text is sent by default) → VI-011

### VI-012 | Page 6, ¶[0025], Line 7 | 3 Objects of the invention
- Theme: Routing & egress
- Category: Unverified
- Doc says: Isolation and routing come "without a latency penalty material in relation to the inference that follows".
- Code reality: Cannot be checked. The per-passage isolation and classification routing do not exist (NF-003, NF-005, NF-006), so their latency cannot be measured. Benchmarks in the repos are checked in Batch 3 with the latency figures of ¶[0046].
- Why it matters: A performance claim with no measurement behind it is weak evidence.
- Suggested change for doc authors: Back the claim with measurements once the features exist, or remove it.
- Severity: Medium      - Related: NF-003, NF-006
- XR: Page 11, ¶[0046], Line 5 and Page 12, Line 1 (adds: targets of under 20 ms per candidate on a 25–50 shortlist, under 5 ms per directory lookup, and under 50 ms to classify about 4,000 tokens. Nothing measures these. The PII service times each call, PII_Guardrail/app/main.py:243-253, and has a load test with four short prompts and no stored results, PII_Guardrail/scripts/load_test.py:15-20, :72. Searched latency, p95, benchmark, perf_counter, elapsed in all four repos) → VI-012
- XR: Page 23, ¶[0084], Line 3 (repeats under 5 ms per lookup and under 20 ms per candidate); Page 24, ¶[0089], Line 6 (repeats 4,000 tokens in under 50 ms) → VI-012

## Batch 3 (pages 11–15)

### VI-013 | Page 15, ¶[0055], Line 7 | 7.1 Overview of the installation
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: A directory store 300 on the premises holds "institutional principals, role hierarchies, departmental memberships, attribute predicates, and passage-level entitlements", and is kept in sync with the institution's identity provider 600 (continues on Page 16, Line 1).
- Code reality: Partly (revised 19 December 2026 after a recheck). Nexus keeps its own users and an organisation tree in its Postgres database: nodes with a parent, each user placed on one node (greenai_nexus/apps/api/migrations/004_organization_hierarchy.sql:3-18), node types and free-text role names (007_organization_role_hierarchy.sql:3-12). The tree is the live access-control backbone: (a) workspaces are switched on per node, and a child node inherits its parent's settings and can only narrow them (greenai_nexus/apps/api/database.py:1391-1396); access comes only from nodes (migrations/056_tree_only_workspace_access.sql:1-5); (b) per node, the admin picks the models and tools (file upload, image, slide, audio, video) allowed in each workspace, and empty means none (migrations/043_workspace_assignment_access.sql:1-6); (c) paid workspaces are allocated to the institution's root node with start and end dates (root_workspace_allocations; workspace_access.py:1-7; migrations/070); (d) coin budgets flow down the tree, institution to child nodes to accounts (migrations/011_node_credit_budgets.sql:1-3; database.py:3199, :3265); (e) a node admin can manage only their own branch (database.py:1350-1351). So principals, a role hierarchy, departmental membership and inherited node-level permissions exist. Missing: (1) attribute predicates: access depends only on the node, with no rules on user attributes such as year or clearance (none found in workspace_access.py or database.py); (2) passage-level entitlements: the finest level is a workspace, and its whole corpus is searched for everyone allowed in (NF-003, VI-006); (3) identity-provider sync: users are added by hand or by admin bulk import (database.py:555-577) (NF-011); (4) on premises: rented hosting (stated by the team).
- Why it matters: The doc treats the directory store as the authority for every per-passage decision. Today's tree is a solid base for collection-level control (which workspaces, models, tools and coins a node gets), but it never decides access to a single passage.
- Suggested change for doc authors: Describe the organisation tree, with its inherited node-level permissions, as the directory store that exists today; mark attribute rules, per-passage rights and identity-provider sync as planned.
- Severity: Medium      - Related: NF-011, NF-003, VI-004, VI-006
- XR: Page 19, ¶[0069], Line 8 (evaluator 134 checks the principal's roles and attributes in directory store 300 or cache 136) → VI-013

### VI-014 | Page 14, Table 3, Line 24 | Master reference numeral index (Table 3), rows "160 | Pre-dispatch admission controller | 700" and "200 | On-premises inference appliance | 710–760"
- Theme: Document defects
- Category: Document defect
- Doc says: Table 3 gives 710–740 to the institutional knowledge sources and 750 to the ingestion pipeline (Line 24). It also gives 710–760 to the method steps of Figure 7 (Line 28).
- Code reality: Not a code matter. The text uses both meanings: "learning management system 710" (Page 16, Line 1; Page 33, Line 15) and "At step 710" (Page 29, Line 6); "ingestion pipeline 750" (Page 22, Line 2) and "(step 750)" for deferral (Page 31, Line 7). The claims use both too: "(460, 710) … admitting (720–750)" (Page 45, Line 15) and "learning-management systems (710) … ingestion pipeline (750)" (Page 49, Line 1).
- Why it matters: Each reference numeral should point to one thing. The double use makes the figures and claims confusing, and an examiner may object.
- Suggested change for doc authors: Renumber one of the two sets, then update the text, Figures 7 and 13, Table 3 and the claims.
- Severity: Low
- XR: Page 14, Table 3, Line 28 → VI-014

### VI-015 | Page 14, ¶[0050], Line 5 | Master reference numeral index (Table 3)
- Theme: Document defects
- Category: Document defect
- Doc says: Table 3 "summarises the principal reference numerals utilised across Figures 1 to 15".
- Code reality: Not a code matter. Some numerals used in the text, figures and claims are not in Table 3: 110a/110b and 120a/120b, the bonded network card pairs (Page 16, Line 5; Figure 2; Claim text on Page 48, Line 3); 132a, 132b and 132c, the vector index, lexical index and combiner (Page 21, Line 4; Figure 10; Page 46, Line 2); and 212, the high-bandwidth fabric (Page 17, Line 9; Figure 3; Page 48, Line 7). All other numerals used in the 52 pages and the figure text are in the table (checked with a script). The spot-check list (110, 120, 130, 133, 135, 137, 140, 150, 160, 170, 200, 210, 240, 250, 252, 260, 300, 400, 500) is all present and used.
- Why it matters: Minor. The table says "principal" numerals, so leaving some out may be on purpose, but the claims use these numerals.
- Suggested change for doc authors: Add 110a–110b, 120a–120b, 132a–132c and 212 to Table 3.
- Severity: Low      - Related: VI-014

### VI-016 | Page 14, ¶[0049], Line 1 | 6 Brief description of the drawings; Figure 13 (PDF page 13)
- Theme: Document defects
- Category: Document defect
- Doc says: Figure 13 shows integration "with institutional identity providers, knowledge ingestion pipelines, branded institutional portal workflows, and multi-tenant boundaries".
- Code reality: Not a code matter. In the PDF, Figure 13 has one dashed boundary, around installation 10, and no label for tenants or units (Figure 13, PDF page 13; checked from the drawing commands and text in the PDF, since no images were made). The other 14 titles in ¶[0049] match their figures, and Figure 4 does draw step 460 in a dashed box, as ¶[0049] says.
- Why it matters: The figure list promises something the figure does not show.
- Suggested change for doc authors: Add tenant boundaries to Figure 13, or remove "and multi-tenant boundaries" from its description.
- Severity: Low

## Batch 4 (pages 16–20)

### VI-017 | Page 17, ¶[0060], Line 7 | 7.2 Gateway appliance (Figure 2), stage 6
- Theme: Identity, portal & integration
- Category: Wrong/contradicts
- Doc says: An administrative governance interface 190 lets authorised administrators configure role allocations, sensitivity taxonomy policies and model catalogues "without gaining access to raw restricted user contexts".
- Code reality: Configuration exists: per organisation node, admins choose the models and tools allowed in each workspace (greenai_nexus/apps/api/migrations/043_workspace_assignment_access.sql:1-6) and hand coin budgets down the tree (migrations/011_node_credit_budgets.sql:1-3; database.py:3199, :3265); see VI-013. There is no sensitivity taxonomy setting (NF-005). But admins can read users' conversations: the History page (greenai_nexus/apps/api/server.py:992-1022) shows full transcripts. A super_admin sees every institutional account, an admin sees every institutional account in their branch of the tree, and any user with people reporting to them sees those people (database.py:3989-4020; can_review_history, server.py:1836-1837). Personal accounts are hidden; a super_admin can open one only under a time-limited exceptional grant, and each transcript opened that way is written to the audit table (database.py:4176-4196; server.py:1013-1014; migrations/068_accounts.sql:118).
- Why it matters: The doc promises that administrators never see raw user contexts. Today they can read questions and answers, which may contain material drawn from restricted documents.
- Suggested change for doc authors: Describe the current reviewer access (and its logging for personal accounts), or mark the separation of admins from user content as planned.
- Severity: Medium      - Related: VI-013, NF-005, NF-010

### VI-018 | Page 19, ¶[0068], Line 7 | 7.4 End-to-end method, step 410 (Figures 4, 14)
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: The user signs in through portal 500 against identity provider 600. The gateway checks a cryptographically signed identity assertion with the principal identifier, an authoritative role set and a department identifier, and gives the request a unique correlation identifier. Voice or multimodal input is turned into text before the request is formed.
- Code reality: Mostly there. After sign-in, Nexus issues a session cookie signed with HMAC-SHA256 that carries the user id, email, role, organisation node (the department) and an expiry (greenai_nexus/apps/api/server.py:1822-1830). Every request checks the signature and expiry and reloads the user from the database (server.py:1838-1858; main.py:220-229). Differences: (1) Nexus signs the assertion with its own login, not an institutional identity provider (NF-011); (2) one role per account, not a role set (migrations/001_initial.sql:10); (3) no request correlation id: searched request_id, correlation_id, x-request-id, trace_id in greenai_nexus/apps/api; a chat is tracked by the conversation id the browser sends (server.py:1898) and the saved message ids; (4) audio is attached and the model is asked to transcribe or analyse it, so it is not turned into text before the request (server.py:283, :346).
- Why it matters: Step 410 is the first step of the claimed method. The signed session is a good match, but the doc's role set and identity provider do not exist yet.
- Suggested change for doc authors: Describe the signed session as the identity assertion, with one role and the organisation node. Mark identity-provider sign-in, role sets and request correlation ids as planned.
- Severity: Medium      - Related: NF-011, VI-004, VI-013

### VI-019 | Page 18, ¶[0064], Line 3 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Document defects
- Category: Document defect
- Doc says: ¶[0064] says controller 250 works "through three cooperating modules", but the list does not follow it. ¶[0065] comes next and describes a feature of "the model runtime and hot-swap manager 252" before 252 is introduced. The three modules (252, 254, 256) then appear as unnumbered bullets after ¶[0065] (Page 18, Line 5 to Page 19, Line 3).
- Code reality: Not a code matter. The order was checked in the extracted text (.claude/extract/spec_pages.md, Page 18, Lines 3-5 and Page 19, Lines 1-3). Figure 3 shows all of 250, 252, 253, 254 and 256, so the figure is consistent.
- Why it matters: Minor. A reader meets the hot-swap manager before it is introduced, and the bullet list ends up inside ¶[0065] by numbering. A claim reader citing "¶[0064]" for the three modules will not find them there.
- Suggested change for doc authors: Move ¶[0065] after the three bullets (or after the bullet for 252), so the list follows ¶[0064] directly.
- Severity: Low

## Batch 5 (pages 21–25)

### VI-020 | Page 21, ¶[0077], Line 4 | 7.5 Retrieval, hybrid index search engine 132
- Theme: Retrieval & entitlement
- Category: Partial
- Doc says: Hybrid dense plus BM25 search fused into a shortlist of "for example, K equal to 25 to 50 initial candidates". ¶[0084] (Page 23, Line 3) gives 25 to 50 as the preferred shortlist.
- Code reality: Search exists but differs. It is keyword-only BM25 in English (NF-017). It searches up to three routed collections in parallel, 100 candidates each (greenai_legal/retrieval_api/retrieval_service.py:33, :257-283), removes exact repeats (:297), keeps 100 (:300), reranks them with the Qwen3-Reranker-0.6B cross-encoder on our own self-hosted GPU service, on E2E cloud as stated by the team (:304-317; greenai_legal/qwen3_legal_reranker.py:17) and returns 20 (:34). So the shortlist is 100, not 25 to 50. A court named in the question narrows the search (:262-265).
- Why it matters: The numbers in the doc do not match the product, and the main idea (dense plus keyword search) is only half there.
- Suggested change for doc authors: State the real pipeline (route, BM25, remove repeats, 100 candidates, rerank, top 20), or present the doc's numbers as an example of a planned embodiment.
- Severity: Medium      - Related: NF-017, NF-018
- XR: Page 23, ¶[0084], Line 3 (shortlist of 25 to 50) → VI-020

### VI-021 | Page 23, ¶[0083], Line 2 | 7.5 Context assembly, steps 540-550
- Theme: Retrieval & entitlement
- Category: Partial
- Doc says: Only entitled passages reach assembler 135, which reranks them, removes near-duplicates, truncates to a token budget, adds citation anchors and provenance, and writes context buffer 137. If none survive, it builds a zero-retrieval context or returns a notice.
- Code reality: Most of it exists, without the entitlement part. Reranking: yes, with a cross-encoder reranker, but over all 100 candidates, since none are removed for access (greenai_legal/retrieval_api/retrieval_service.py:304-317). Deduplication and truncation: different (NF-020). Citation anchors: yes, each passage becomes "[Source N]" with title, court, case number and link (greenai_nexus/apps/api/retrieval.py:161-189), and the model's [Source N] markers are later replaced with the links (retrieval.py:192-226). No sources: chat goes on without them (greenai_nexus/apps/api/server.py:2305-2306); for included (free) use, the user is offered paid use instead (server.py:2328-2329). If the search fails, chat also goes on without sources and only prints a log line (server.py:2323-2324).
- Why it matters: The assembly step is real and can be described as it is. The doc's version adds entitlement and token rules that the code does not have.
- Suggested change for doc authors: Describe today's assembly as it is; keep entitlement and token budgeting as planned.
- Severity: Medium      - Related: NF-020, NF-003, VI-008

### VI-022 | Page 21, ¶[0076], Line 3 | 7.5 Retrieval, query embedding generator 131
- Theme: Routing & egress
- Category: Wrong/contradicts
- Doc says: The query embedding generator 131 runs on the gateway or the inference appliance "so that raw user queries never leave the premises during retrieval".
- Code reality: The opposite happens. Nexus builds the search query from the user's original words (greenai_nexus/apps/api/server.py:1916), and the code comment says the unmasked text is kept "for the legal retrieval search" (server.py:2166-2167). The PII check masks only the copy sent to the model (server.py:2169-2176). The unmasked question goes to the legal service (chat_engine.py:660), even with the PII Guardrail on. That service runs on E2E cloud, not on the premises (stated by the team). It turns the query into terms itself (greenai_legal/retrieval_api/retrieval_service.py:257) and writes the full query, and by default the full text of every returned passage, to its log (LOG_RETRIEVED_CHUNKS defaults to true; retrieval_service.py:37, :360-381).
- Why it matters: The doc says raw questions stay inside. Today they leave the institution unmasked and are kept in a cloud log.
- Suggested change for doc authors: Remove or reword "raw user queries never leave the premises", or mark it as planned. (Outside the doc: the team may want to review that search gets the unmasked question and that the log keeps passage text by default.)
- Severity: Medium      - Related: NF-001, VI-007, NF-017, NF-013

### VI-023 | Page 24, ¶[0089], Line 6 | 7.6 Classifier 140, encoder 142 (Figure 11)
- Theme: Classification & PII
- Category: Partial
- Doc says: Encoder 142 is a compact fine-tuned transformer encoder (BERT, RoBERTa, DeBERTa, XLM-R or IndicBERT) on the gateway processor or a gateway neural processing unit. It reads the assembled context with sliding or hierarchical windows, outputs calibrated probabilities over institutional sensitivity classes, classifies 4,000 tokens in under 50 ms, and can be re-trained on the institution's own restricted documents.
- Code reality: An encoder exists, but it does a different job. The PII Guardrail runs one small open encoder, CobuildX-AI/cbx-indic-pii-extractor-58M, self-hosted: its files are baked into our own Docker image at build time (PII_Guardrail/Dockerfile:3-16), and it runs with ONNX Runtime on the CPU only, not the server's GPU (PII_Guardrail/requirements.txt:3; PII_Guardrail/app/engine.py:1-5, :38-40; PII_Guardrail/docker-compose.yml:11-44). No outside AI service is called. It does use overlapping sliding windows on long text (engine.py:44-61), which matches the doc. But: (1) it tags each token with a personal-data type (name, phone, Aadhaar and so on) by argmax, with no probabilities and no sensitivity classes (engine.py:56, :63-100); (2) it reads user turns only, not the assembled context (VI-007); (3) it runs as a separate service on our rented hosting, not inside a gateway appliance (stated by the team); (4) no repo has training or fine-tuning code (searched train, fine-tune, Trainer in PII_Guardrail); (5) the 50 ms figure is not measured (VI-012).
- Why it matters: A reader could take the PII Guardrail for encoder 142. It shares the model type and the sliding windows, but not the input or the output.
- Suggested change for doc authors: Describe the PII Guardrail as a personal-data tagger; mark the sensitivity-class encoder as planned.
- Severity: Medium      - Related: NF-005, NF-021, VI-007, VI-012
- XR: Figure 11 (PDF page 11), box 142 → VI-023

## Batch 6 (pages 26–30)

### VI-024 | Page 26, ¶[0092], Table 5, Line 7 | 7.6 Table 5, row "RESTRICTED_PII"
- Theme: Classification & PII
- Category: Partial
- Doc says: RESTRICTED_PII is triggered by "student or staff personal records, identity numbers, medical, disciplinary or payroll records", and such a context may use the first NIC 110 only (Line 7).
- Code reality: Only the identity-number part has a real counterpart, and it acts differently. The PII Guardrail knows 27 personal-data types, among them AADHAAR, PAN, PASSPORT, VOTER_ID, EMPLOYEE_ID and PATIENT_ID (greenai_nexus/apps/api/model_router/privacy/settings.py:19-23; the service reads its label list from the model's config, PII_Guardrail/app/engine.py:21). They mark words in a sentence, not the class of a whole context: (1) a found item is replaced by a placeholder and the request still goes to the same outside model (model_router/privacy/protect.py:167; NF-005); (2) medical, disciplinary or payroll records get no label unless they contain one of these items; (3) by default Nexus leaves PERSON, DATE, AMOUNT, URL and IP_ADDRESS as written (settings.py:24; greenai_nexus/.env.example:125), so a staff member's name is sent unmasked; (4) the service can refuse a whole prompt when a "block" label is found (PII_Guardrail/app/main.py:203-205), but Nexus calls only /v1/detect and never uses that (model_router/privacy/client.py:138-142); (5) the check is off by default (VI-007, VI-011).
- Why it matters: A reader could take the privacy service's labels for RESTRICTED_PII. They overlap only in identity numbers, and they mask text instead of keeping it on the internal interface.
- Suggested change for doc authors: Describe the 27 personal-data types as what exists today (masking, not routing), and keep RESTRICTED_PII as planned.
- Severity: Medium      - Related: NF-022, NF-005, VI-023, VI-007

### VI-025 | Page 29, ¶[0102], Line 6 | 7.8 Pre-dispatch cost estimate Cest, step 710 (Figure 7)
- Theme: Admission control & budgets
- Category: Partial
- Doc says: At step 710 the admission controller estimates Cest(M) = αM × (cpre(M) × Tin + cdec(M) × Tout) × (1 + β × Kmem / Vav) × (1 + γ × Qdepth / Qnom) (Page 30, Line 1). Tin is the exact token count of the assembled context; Tout is predicted from workflow priors, maximum-token caps and rolling history; cpre and cdec are measured accelerator occupancy weights; Kmem is the key-value cache size from the model's layers, heads and precision (¶[0104], ¶[0106]). The result is in accelerator compute-seconds and bytes, compared with what telemetry reporter 256 reports; money is only a reporting mapping over that capacity (¶[0103], ¶[0106], Page 30, Lines 2 and 6). Claim 17 claims an estimate from model size, token lengths and key-value cache (Page 47, Line 1).
- Code reality: A price version exists and runs before every paid chat: usd = in_tokens × price_in + out_tokens × price_out + price_request (+ web search) (+ the Auto fee), then coins (greenai_nexus/apps/api/billing/estimate.py:3-4, :411-459). It has the shape of the first factor of Cest, with per-token weights on input and output tokens, but: (1) the weights are OpenRouter's prices in USD per token (estimate.py:11), not measured prefill and decode occupancy, and nothing converts compute-seconds; (2) Tin is estimated as UTF-8 bytes / 4 (1,000 per image), "a generous estimate", not an exact count (estimate.py:23-24, :115-139); like the doc, it does include the system prompt and retrieved sources; (3) Tout is the max_tokens ceiling for the call's thinking level, or the model's own limit (estimate.py:6-10, :376-436): the cap part matches, but nothing predicts it from workflow priors or past answers (searched predict, estimate_output, historic, percentile in billing and included; the router's p95 cost is kept for logs only, estimate.py:39); (4) there is no Kmem, Vav, Qdepth or Qnom term (searched kv_cache, n_layers, head_dim, num_key_value_heads, kmem, vram, hbm, accelerator in all four repos: none) and no telemetry reporter 256 (NF-008); (5) money is the quantity checked, not a reporting layer (VI-010). Included (free) use works out a USD worst case the same way, against a monthly budget (greenai_nexus/apps/api/included/estimate.py:1-16).
- Why it matters: Claim 17 claims this estimate, and Claim 6 rests on an occupancy estimate before dispatch (see NF-009). The product estimates price instead. ¶[0102] itself allows "equivalent normalised compute-cost units for external model services", which is close to what exists.
- Suggested change for doc authors: Present the coin estimate (price per token × input tokens and maximum answer tokens) as the embodiment for external services, which ¶[0102] already allows; mark the occupancy, key-value memory and queue terms as planned.
- Severity: Medium      - Related: NF-009, VI-010, NF-008
- XR: Figure 7 (PDF page 7), step 710 "Estimate accelerator occupancy: tier, tokens, KV footprint, queue" → VI-025
