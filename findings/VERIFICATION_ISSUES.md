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

### VI-011 | Page 6, ¶[0026], Line 8 | 3 Objects of the invention
- Theme: Classification & PII
- Category: Partial
- Doc says: "A fail-closed and auditable environment."
- Code reality: Fail-closed is possible but not the default. The PII check is off by default (PII_GUARD=off), and when it is on and the PII service is down, the default is to send the original text (PII_FAIL_MODE=open; greenai_nexus/apps/api/model_router/config/flags.py:46-50; greenai_nexus/.env.example:114, :117). Only with enforce and closed does chat refuse with 503 (server.py:2171-2175). "Auditable": an audit table exists but records admin actions only (see NF-010). "Supports adoption by stages" is a business service and is not checked (see VI-002).
- Why it matters: By default the product fails open, which is the opposite of the doc's promise.
- Suggested change for doc authors: Say that fail-closed is a setting the institution turns on, or change the default before filing.
- Severity: Medium      - Related: NF-010, VI-007

### VI-012 | Page 6, ¶[0025], Line 7 | 3 Objects of the invention
- Theme: Routing & egress
- Category: Unverified
- Doc says: Isolation and routing come "without a latency penalty material in relation to the inference that follows".
- Code reality: Cannot be checked. The per-passage isolation and classification routing do not exist (NF-003, NF-005, NF-006), so their latency cannot be measured. Benchmarks in the repos are checked in Batch 3 with the latency figures of ¶[0046].
- Why it matters: A performance claim with no measurement behind it is weak evidence.
- Suggested change for doc authors: Back the claim with measurements once the features exist, or remove it.
- Severity: Medium      - Related: NF-003, NF-006
- XR: Page 11, ¶[0046], Line 5 and Page 12, Line 1 (adds: targets of under 20 ms per candidate on a 25–50 shortlist, under 5 ms per directory lookup, and under 50 ms to classify about 4,000 tokens. Nothing measures these. The PII service times each call, PII_Guardrail/app/main.py:243-253, and has a load test with four short prompts and no stored results, PII_Guardrail/scripts/load_test.py:15-20, :72. Searched latency, p95, benchmark, perf_counter, elapsed in all four repos) → VI-012

## Batch 3 (pages 11–15)

### VI-013 | Page 15, ¶[0055], Line 7 | 7.1 Overview of the installation
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: A directory store 300 on the premises holds "institutional principals, role hierarchies, departmental memberships, attribute predicates, and passage-level entitlements", and is kept in sync with the institution's identity provider 600 (continues on Page 16, Line 1).
- Code reality: Partly. Nexus keeps users and an organisation tree in its own Postgres database: tree nodes with a parent, and each user placed on one node (greenai_nexus/apps/api/migrations/004_organization_hierarchy.sql:3-18), with node types and free-text role names (007_organization_role_hierarchy.sql:3-12). That covers principals, a role hierarchy and departments. Missing: attribute predicates (no attribute rules found in workspace_access.py or database.py), passage-level entitlements (NF-003), and sync with an identity provider (NF-011). Users are added by hand or by an admin bulk import (greenai_nexus/apps/api/database.py:555-577), not synced. The database runs on rented hosting, not on premises (stated by the team).
- Why it matters: The doc treats the directory store as the authority for every per-passage decision. Today the tree only decides which workspaces a user can open.
- Suggested change for doc authors: Describe the organisation tree as the directory store that exists; mark attribute predicates, passage entitlements and identity-provider sync as planned.
- Severity: Medium      - Related: NF-011, NF-003, VI-004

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
