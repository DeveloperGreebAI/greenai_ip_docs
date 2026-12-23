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
- XR: Page 39, ¶[0139] to Page 41, ¶[0144] (Examples use roles STUDENT, FACULTY, RESEARCHER and ADMINISTRATOR, departments LAW and CHEMICAL_ENG, group HR_COMPLIANCE and a laboratory identifier; none is built in; an institution could only name organisation-tree nodes this way) → VI-004
- XR: Page 45, Claims 6 and 7, Lines 10 and 15 (allocation tied to the user's role); Page 46, Claim 8, Line 1 (directory store defining roles of principals; today one fixed account role plus free-text node names) → VI-004
- XR: Page 47, Claim 19, Line 3 (roles faculty, student, researcher, administrator and institutional leader; none is built in) → VI-004
- Team decision (19 Dec 2026): Change the document. Roles are a tree the institution builds: Admin at the top, then Sub-admins and custom roles it names itself (for example Faculty or Student), as many levels deep as needed, with users under them. There are no fixed built-in faculty or student roles. Correction to the Code reality above: the tree also has Sub-admin nodes; the node types are Admin, Sub-admin, Custom and User. (greenai_nexus/apps/api/migrations/007_organization_role_hierarchy.sql:12; server.py:1663-1676: a Sub-admin or Custom node goes under an Admin, Sub-admin or Custom node, and an Admin is always a root)

### VI-005 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: "A single institution-branded portal."
- Code reality: The portal exists, but it shows the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36). Only workspaces and workspace groups can have their own logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3).
- Why it matters: Minor. The portal part is true; the institution-branding part is not.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: NF-002
- XR: Page 49, Claim 38, Line 2 (institution-branded portal 500) → VI-005
- Team decision (19 Dec 2026): Keep in the document – under development. The portal exists; each institution's own name and logo is being added (NF-002).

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
- XR: Page 40, ¶[0142], Line 3 (Example 4: two labs share one index with per-lab passage rules. Adds: today two labs can be kept apart only at workspace level, by giving each lab's organisation node its own workspace that searches a different search service (greenai_nexus/apps/api/database.py:1552-1563, :1844-1846); one shared index cannot be split by lab, and the same query gives the same context to everyone in the workspace) → VI-006
- XR: Page 43, Claim 1, Line 6; Page 43, Claim 2, Line 14; Page 44, Claim 4, Line 16; Page 45, Claim 5, Line 3; Page 46, Claim 8, Line 1 (today access is decided per workspace, not per passage) → VI-006
- XR: Page 46, Claims 9-11, Lines 2-4; Page 47, Claim 24, Line 8; Page 49, Claim 43, Line 7 (today access is decided per workspace, not per passage) → VI-006
- XR: Page 52, Abstract, Line 3 (entitlement evaluated individually for each candidate passage; today access is decided per workspace; see NF-003) → VI-006
- Team decision (19 Dec 2026): Change the document. Passage-by-passage access is not part of the product. Describe access as it is: users reach a workspace through their organisation unit, and everything in that workspace can be searched for them. Note for the authors: this is core contribution 1, named in the title and in independent Claims 1, 2, 4 and 5, so the title, those claims and the novelty argument (Table 1 calls workspace-level access prior art) need rewriting.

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
- XR: Page 43, Claim 1, Line 8; Page 45, Claim 5, Line 5 (adds: Claim 5 sets its classification apart from one "of the request alone"; today the only content check is of the user's request, and only when PII_GUARD is switched on, greenai_nexus/apps/api/model_router/config/flags.py:39-43) → VI-007
- XR: Page 49, Claim 40, Line 4 (a benign request that pulls in a restricted passage; the only check today sees the request, not the passage); Page 50, Claim 46, Line 2 (classification of the context's text; today only the user's message text is checked, and only when PII_GUARD is on, greenai_nexus/apps/api/model_router/config/flags.py:39-43) → VI-007
- XR: Page 52, Abstract, Line 3 (classification of the assembled context "rather than of the request alone"; today the only content check reads the user's own words and is off by default) → VI-007
- Team decision (19 Dec 2026): Change the document. There is no automatic classification of the assembled text; describe sovereign mode instead (NF-006). Our self-hosted personal-data detector stays an optional masking step and does not choose where a request goes. Note for the authors: this is core contribution 2, in the title and in Claims 1, 2, 4 and 5.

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
- XR: Page 35, ¶[0125], Line 4 (Figure 4 steps 410-470 restated; the text matches the drawing, step 460 in broken outline) → VI-008
- XR: Page 37, ¶[0135], Line 6 and Page 38, Line 1 (Figure 14, messages 1401-1418, restates steps 410-470; the drawing matches the text: seven lifelines, all 18 messages in order, and only 1411, 1412 and 1414 drawn as broken lines) → VI-008
- XR: Page 43, Claim 1, Lines 6-10 and Page 45, Claim 5, Lines 3-6 (order: retrieve, check each passage, exclude, assemble, classify, then select. Today the PII check runs before retrieval, greenai_nexus/apps/api/server.py:2170-2179 and :2266-2324, and there is no per-passage check and no classification after assembly) → VI-008
- XR: Page 52, Abstract, Line 3 (order restated: discard non-entitled passages before assembly, classify the assembled context, then route; the code checks the user's words first, then searches, then sends to the outside model) → VI-008
- Team decision (19 Dec 2026): Change the document. Describe the real order: check the user's access to the workspace and their coins, optionally mask personal data, search the workspace, then send to the model the mode allows (our own model in sovereign mode, an outside provider otherwise).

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
- XR: Page 43, Claim 1, Line 10; Page 44, Claim 2, Line 1; Page 45, Claim 5, Line 6 (sending on interface 120 inhibited; the only related control is the "sovereign" software setting, which still sends to OpenRouter) → VI-009
- XR: Page 46, Claim 15, Line 8; Page 48, Claim 27, Line 1; Page 49, Claims 40-41, Lines 4-5 (sending on interface 120 inhibited; today only the "sovereign" software setting exists, and it still sends to OpenRouter) → VI-009
- XR: Page 52, Abstract, Line 3 (a restricted context goes only through interface 110 while interface 120 is inhibited; today every answer comes from one outside service, OpenRouter) → VI-009
- Team decision (19 Dec 2026): Change the document. Today "sovereign" is only a setting, and messages still go to an outside provider. Once NF-006 is built, sovereign data stays on our own server. Physical separation applies only to the on-premises version (NF-001).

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
- XR: Page 31, ¶[0108], Line 3 (atomic compare and reserve: matches for coins; the wallet row is locked before the check and the hold is written in the same transaction, greenai_nexus/apps/api/billing/wallet.py:67-71, :375-413; included use locks wallet, meter, budget and reservation in a fixed order, included/gate.py:6-12); Page 31, ¶[0109], Lines 4-6 and Figure 15 (adds: (a) the step-down to a cheaper option exists only in Auto mode, and Auto needs ROUTER_ENABLED, which is off by default; with it off, Auto is refused (greenai_nexus/apps/api/server.py:1937-1940; model_router/config/flags.py:19-21; greenai_nexus/.env.example:85); whether it is on in the live deployment is not visible (Unverified); (b) correction to the text above: a manually chosen model is no longer simply refused; when coins are short the same model answers in a shorter form with less thinking, and is refused only below a minimum length (billing/estimate.py:476-491); (c) the user is told "Auto used a lighter option to fit your coins" (greenai_nexus/apps/web/public/app.js:1151-1159); (d) the step-down list is not filtered by any classification and has no on-premises models, since there is one venue (NF-006, NF-008)); Page 32, ¶[0111], Line 2 (output-token ceiling; see VI-027); Page 32, ¶[0113], Line 4 (step 760: the hold is released and the real cost charged, wallet.py:427-510, to the user's wallet only, not to all tiers; NF-024) → VI-010
- XR: Page 39, ¶[0139], Line 5 (Example 1: estimate 0.8 units against the 5.0 units left for the student's role and person, then reserve 0.8; matches for coins, but against one user's wallet with no role level, NF-024); Page 40, ¶[0141], Line 2 (Example 3; see the NF-009 XR) → VI-010
- XR: Page 45, Claim 6, Lines 11-13 (atomic reserve: matches for coins, the wallet row is locked first, greenai_nexus/apps/api/billing/wallet.py:67-71, :375-413; reconcile with consumption measured by controller 250: the hold is settled against the cost OpenRouter reports, server.py:541-553, not against accelerator use; substitute: only in Auto, which needs ROUTER_ENABLED, off by default; defer: none); Page 45, Claim 7, Line 15 (dispatch, substitute or defer: no deferral, a request is sent or refused, server.py:2468-2477) → VI-010
- XR: Page 46, Claim 16, Line 9 and Page 49, Claim 43, Line 7 (the step-down list for a restricted request limited to on-premises models; today's Auto step-down is not filtered by any class and has no on-premises model); Page 47, Claim 18, Line 2 (reserve atomically, then reconcile with measured use: matches for coins, settled against the cost OpenRouter reports, greenai_nexus/apps/api/billing/wallet.py:375-413, :427-510); Page 47, Claim 25, Line 9 (dispatch, substitute or defer: no deferral); Page 49, Claim 44, Line 8 (allocation updated from actual use: the coin balance is updated from the real cost after each answer, not from accelerator use) → VI-010
- XR: Page 51, Claim 53, Line 2 (switch to a lower-cost model when the accelerators run hot or draw too much power; the only step-down today is the coin-based Auto mode, off by default, and nothing reads temperature or power; see the NF-009 XR for this claim) → VI-010
- Team decision (19 Dec 2026): Change the document to describe what exists: before each answer the product estimates the most it can cost in GreenAI coins and holds that amount; afterwards the real cost is settled; users can keep going as long as they have coins; free use has weekly and per-session limits for each person; a cheaper option is chosen automatically only in Auto mode. Budgets per role or department, accelerator units and a waiting queue are not planned. Note for the authors: reword Claim 6 from "units of capacity of the inference accelerators" to a resource cost such as credits.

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
- XR: Page 41, ¶[0147], Line 4 (Example 9: low confidence or a fault resolves toward confinement, never toward egress on NIC 120. Adds: the defaults are still off and open: PII_GUARD=off and PII_FAIL_MODE=open (greenai_nexus/apps/api/model_router/config/flags.py:39-50; greenai_nexus/.env.example:114, :117). The Docker compose file does not set them; it reads the server's own .env file (greenai_nexus/infra/docker/compose.yml:44, :61, :106, :132), which was not opened, so the live values are Unverified. With enforce and closed, a fault refuses the chat with 503 (greenai_nexus/apps/api/model_router/privacy/protect.py:196-200; server.py:2171-2175); it does not run the request on premises. Low confidence cannot be detected, as the model gives no confidence score (NF-021)) → VI-011
- XR: Page 46, Claim 10, Line 3 (deny by default when entitlement cannot be confirmed; there is no entitlement check to fail); Page 46, Claim 13, Line 6 (restricted when confidence is below a threshold; no confidence score exists, NF-021); Page 49, Claim 41, Line 5 (any uncertainty or classifier fault keeps the request on interface 110, never 120. Adds: as for Page 41 above, the defaults are off and open (greenai_nexus/apps/api/model_router/config/flags.py:39-50), and with enforce and closed a fault refuses the chat with 503 (server.py:2171-2175) instead of running it on premises) → VI-011
- Team decision (19 Dec 2026): Change the document. In production, personal-data masking is on and set to fail closed (stated by the team; production settings are kept outside the code): if the masking check cannot run, the chat is refused and nothing is sent. Describe fail-closed this way. It does not move the chat to our own server, and there is no classifier confidence to fail on (NF-005, NF-021). For "auditable", see NF-010 and NF-013. (greenai_nexus/apps/api/server.py:2170-2174; the code's defaults are off and open, model_router/config/flags.py:39-50, so each installation must set PII_GUARD=enforce and PII_FAIL_MODE=closed)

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
- XR: Page 39, ¶[0139], Line 5 (Example 1: classifier under 50 ms on a 4,000-token context; no such classifier exists, so this cannot be measured) → VI-012
- XR: Page 42, Table 7, rows "Passage-level entitlement evaluation latency", "Assembled-context classification latency" and "Combined added latency", Lines 4-6 (under 20 ms per candidate, under 50 ms for about 4,000 tokens, tens of milliseconds in all; not measured; see VI-033) → VI-012
- XR: Page 50, Claim 50, Line 6 (staging shortens the time to the first answer word; not measured) → VI-012
- Team decision (19 Dec 2026): Change the document. Reword the promise to what remains: choosing the mode (standard or sovereign) adds no noticeable delay. The per-passage check and the classifier it also covered are not in our product.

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
- XR: Page 44, Claim 4, Line 15; Page 46, Claim 8, Line 1 (directory store 300 with roles and access lists or attribute rules per passage; today the organisation tree decides access per workspace only); Page 42, Table 7, Line 4 (in-memory indexed directory store 300 and epoch-synchronised cache 136; neither exists) → VI-013
- XR: Page 46, Claims 10-11, Lines 3-4 (in-memory indexed directory store 300 with cache 136); Page 48, Claim 36, Line 10 (directory 300 synced with an identity provider; users are added by hand or by bulk import, NF-011) → VI-013
- Team decision (19 Dec 2026): Change the document. The directory is the organisation tree kept by the product: the institution, sub-admins, custom roles and users, with workspace access, allowed models and tools, and coins set per node and passed down the tree. There are no per-passage rights. Sync with the institution's own sign-in system depends on NF-011, not yet decided.

### VI-014 | Page 14, Table 3, Line 24 | Master reference numeral index (Table 3), rows "160 | Pre-dispatch admission controller | 700" and "200 | On-premises inference appliance | 710–760"
- Theme: Document defects
- Category: Document defect
- Doc says: Table 3 gives 710–740 to the institutional knowledge sources and 750 to the ingestion pipeline (Line 24). It also gives 710–760 to the method steps of Figure 7 (Line 28).
- Code reality: Not a code matter. The text uses both meanings: "learning management system 710" (Page 16, Line 1; Page 33, Line 15) and "At step 710" (Page 29, Line 6); "ingestion pipeline 750" (Page 22, Line 2) and "(step 750)" for deferral (Page 31, Line 7). The claims use both too: "(460, 710) … admitting (720–750)" (Page 45, Line 15) and "learning-management systems (710) … ingestion pipeline (750)" (Page 49, Line 1).
- Why it matters: Each reference numeral should point to one thing. The double use makes the figures and claims confusing, and an examiner may object.
- Suggested change for doc authors: Renumber one of the two sets, then update the text, Figures 7 and 13, Table 3 and the claims.
- Severity: Low
- XR: Page 14, Table 3, Line 28 → VI-014
- Team decision (19 Dec 2026): Change the document. After NF-012, the knowledge sources 710–740 and the ingestion pipeline 750 are rewritten (our team loads each institution's documents). Give whatever stays of them numbers that do not clash with the method steps 710–760 of Figure 7, then update the text, Figures 7 and 13, Table 3 and the claims.

### VI-015 | Page 14, ¶[0050], Line 5 | Master reference numeral index (Table 3)
- Theme: Document defects
- Category: Document defect
- Doc says: Table 3 "summarises the principal reference numerals utilised across Figures 1 to 15".
- Code reality: Not a code matter. Some numerals used in the text, figures and claims are not in Table 3: 110a/110b and 120a/120b, the bonded network card pairs (Page 16, Line 5; Figure 2; Claim text on Page 48, Line 3); 132a, 132b and 132c, the vector index, lexical index and combiner (Page 21, Line 4; Figure 10; Page 46, Line 2); and 212, the high-bandwidth fabric (Page 17, Line 9; Figure 3; Page 48, Line 7). All other numerals used in the 52 pages and the figure text are in the table (checked with a script). The spot-check list (110, 120, 130, 133, 135, 137, 140, 150, 160, 170, 200, 210, 240, 250, 252, 260, 300, 400, 500) is all present and used.
- Why it matters: Minor. The table says "principal" numerals, so leaving some out may be on purpose, but the claims use these numerals.
- Suggested change for doc authors: Add 110a–110b, 120a–120b, 132a–132c and 212 to Table 3.
- Severity: Low      - Related: VI-014
- Team decision (19 Dec 2026): Change the document. Add 110a–110b and 120a–120b (bonded network cards), 132a–132c (meaning-based index, keyword index and their combiner) and 212 (accelerator fabric) to Table 3. These features stay in the document: the cards and the fabric in the on-premises version (NF-001, NF-007), the indexes with meaning-based search (NF-017).

### VI-016 | Page 14, ¶[0049], Line 1 | 6 Brief description of the drawings; Figure 13 (PDF page 13)
- Theme: Document defects
- Category: Document defect
- Doc says: Figure 13 shows integration "with institutional identity providers, knowledge ingestion pipelines, branded institutional portal workflows, and multi-tenant boundaries".
- Code reality: Not a code matter. In the PDF, Figure 13 has one dashed boundary, around installation 10, and no label for tenants or units (Figure 13, PDF page 13; checked from the drawing commands and text in the PDF, since no images were made). The other 14 titles in ¶[0049] match their figures, and Figure 4 does draw step 460 in a dashed box, as ¶[0049] says.
- Why it matters: The figure list promises something the figure does not show.
- Suggested change for doc authors: Add tenant boundaries to Figure 13, or remove "and multi-tenant boundaries" from its description.
- Severity: Low
- XR: Page 34, ¶[0120], Line 3 (multi-tenant deployments with per-tenant boundaries; Figure 13 still shows none; see VI-029) → VI-016
- XR: Page 37, ¶[0134], Line 5 (Figure 13 description again says "multi-tenant institutional units"; the drawing still shows none) → VI-016
- Team decision (19 Dec 2026): Change the document. Several institutions do share one hosted system, each with its own node, plans, coins and workspaces (VI-029), so draw those boundaries in Figure 13 instead of removing them from the text. Redraw the figure's document intake too: our team loads each institution's documents (NF-012).

## Batch 4 (pages 16–20)

### VI-017 | Page 17, ¶[0060], Line 7 | 7.2 Gateway appliance (Figure 2), stage 6
- Theme: Identity, portal & integration
- Category: Wrong/contradicts
- Doc says: An administrative governance interface 190 lets authorised administrators configure role allocations, sensitivity taxonomy policies and model catalogues "without gaining access to raw restricted user contexts".
- Code reality: Configuration exists: per organisation node, admins choose the models and tools allowed in each workspace (greenai_nexus/apps/api/migrations/043_workspace_assignment_access.sql:1-6) and hand coin budgets down the tree (migrations/011_node_credit_budgets.sql:1-3; database.py:3199, :3265); see VI-013. There is no sensitivity taxonomy setting (NF-005). But admins can read users' conversations: the History page (greenai_nexus/apps/api/server.py:992-1022) shows full transcripts. A super_admin sees every institutional account, an admin sees every institutional account in their branch of the tree, and any user with people reporting to them sees those people (database.py:3989-4020; can_review_history, server.py:1836-1837). Personal accounts are hidden; a super_admin can open one only under a time-limited exceptional grant, and each transcript opened that way is written to the audit table (database.py:4176-4196; server.py:1013-1014; migrations/068_accounts.sql:118).
- Why it matters: The doc promises that administrators never see raw user contexts. Today they can read questions and answers, which may contain material drawn from restricted documents.
- Suggested change for doc authors: Describe the current reviewer access (and its logging for personal accounts), or mark the separation of admins from user content as planned.
- Severity: Medium      - Related: VI-013, NF-005, NF-010
- Team decision (19 Dec 2026): Change the document. Remove "without gaining access to raw restricted user contexts" and describe the real rules: an institution's admins can read the chats of the institutional users in their part of the organisation tree, and a user can read the chats of the people who report to them. Personal (individual) accounts are private to their owner; the GreenAI Super Admin can open one only under a time-limited exceptional access with a written reason, and every chat opened that way is logged. The document never mentions personal accounts: add them. There is no sensitivity taxonomy setting (NF-005). (greenai_nexus/apps/api/database.py:3989-4020, :4176-4196; server.py:1835-1836; migrations/068_accounts.sql:17, :118)

### VI-018 | Page 19, ¶[0068], Line 7 | 7.4 End-to-end method, step 410 (Figures 4, 14)
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: The user signs in through portal 500 against identity provider 600. The gateway checks a cryptographically signed identity assertion with the principal identifier, an authoritative role set and a department identifier, and gives the request a unique correlation identifier. Voice or multimodal input is turned into text before the request is formed.
- Code reality: Mostly there. After sign-in, Nexus issues a session cookie signed with HMAC-SHA256 that carries the user id, email, role, organisation node (the department) and an expiry (greenai_nexus/apps/api/server.py:1822-1830). Every request checks the signature and expiry and reloads the user from the database (server.py:1838-1858; main.py:220-229). Differences: (1) Nexus signs the assertion with its own login, not an institutional identity provider (NF-011); (2) one role per account, not a role set (migrations/001_initial.sql:10); (3) no request correlation id: searched request_id, correlation_id, x-request-id, trace_id in greenai_nexus/apps/api; a chat is tracked by the conversation id the browser sends (server.py:1898) and the saved message ids; (4) audio is attached and the model is asked to transcribe or analyse it, so it is not turned into text before the request (server.py:283, :346).
- Why it matters: Step 410 is the first step of the claimed method. The signed session is a good match, but the doc's role set and identity provider do not exist yet.
- Suggested change for doc authors: Describe the signed session as the identity assertion, with one role and the organisation node. Mark identity-provider sign-in, role sets and request correlation ids as planned.
- Severity: Medium      - Related: NF-011, VI-004, VI-013
- XR: Page 47, Claim 21, Line 5 (voice or multimodal input turned into text on the premises before retrieval. Adds: the portal has no voice recording or speech-to-text: searched getUserMedia, MediaRecorder, SpeechRecognition, microphone, whisper, transcri in greenai_nexus/apps: no such code. An uploaded audio file is sent to the outside model with an instruction to transcribe or analyse it (greenai_nexus/apps/api/server.py:283, :346), so the audio goes to an outside provider) → VI-018
- Team decision (19 Dec 2026): Change the document. Describe sign-in as it is: after login the product issues a signed session that carries the user, their role and their place in the organisation tree, and checks it on every request. Uploaded audio is sent to the AI model as audio, not turned into text first. Sign-in through the institution's own system depends on NF-011, not yet decided.

### VI-019 | Page 18, ¶[0064], Line 3 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Document defects
- Category: Document defect
- Doc says: ¶[0064] says controller 250 works "through three cooperating modules", but the list does not follow it. ¶[0065] comes next and describes a feature of "the model runtime and hot-swap manager 252" before 252 is introduced. The three modules (252, 254, 256) then appear as unnumbered bullets after ¶[0065] (Page 18, Line 5 to Page 19, Line 3).
- Code reality: Not a code matter. The order was checked in the extracted text (.claude/extract/spec_pages.md, Page 18, Lines 3-5 and Page 19, Lines 1-3). Figure 3 shows all of 250, 252, 253, 254 and 256, so the figure is consistent.
- Why it matters: Minor. A reader meets the hot-swap manager before it is introduced, and the bullet list ends up inside ¶[0065] by numbering. A claim reader citing "¶[0064]" for the three modules will not find them there.
- Suggested change for doc authors: Move ¶[0065] after the three bullets (or after the bullet for 252), so the list follows ¶[0064] directly.
- Severity: Low
- Team decision (19 Dec 2026): Change the document. Move ¶[0065] after the three bullets (or after the bullet for 252), so the list follows ¶[0064] directly. The content of ¶[0065] is softened by NF-015.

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
- Team decision (19 Dec 2026): Keep in the document – under development. Meaning-based search is being added (see NF-017). Authors: widen the example shortlist from "25 to 50" to "25 to 100", because the search keeps 100 candidates before ranking; the top 20 after ranking go to the AI.

### VI-021 | Page 23, ¶[0083], Line 2 | 7.5 Context assembly, steps 540-550
- Theme: Retrieval & entitlement
- Category: Partial
- Doc says: Only entitled passages reach assembler 135, which reranks them, removes near-duplicates, truncates to a token budget, adds citation anchors and provenance, and writes context buffer 137. If none survive, it builds a zero-retrieval context or returns a notice.
- Code reality: Most of it exists, without the entitlement part. Reranking: yes, with a cross-encoder reranker, but over all 100 candidates, since none are removed for access (greenai_legal/retrieval_api/retrieval_service.py:304-317). Deduplication and truncation: different (NF-020). Citation anchors: yes, each passage becomes "[Source N]" with title, court, case number and link (greenai_nexus/apps/api/retrieval.py:161-189), and the model's [Source N] markers are later replaced with the links (retrieval.py:192-226). No sources: chat goes on without them (greenai_nexus/apps/api/server.py:2305-2306); for included (free) use, the user is offered paid use instead (server.py:2328-2329). If the search fails, chat also goes on without sources and only prints a log line (server.py:2323-2324).
- Why it matters: The assembly step is real and can be described as it is. The doc's version adds entitlement and token rules that the code does not have.
- Suggested change for doc authors: Describe today's assembly as it is; keep entitlement and token budgeting as planned.
- Severity: Medium      - Related: NF-020, NF-003, VI-008
- XR: Page 43, Claim 1, Line 7 (steps 430/550); Page 43, Claim 2, Line 15 (context assembler 135); Page 45, Claim 5, Line 4 (assembly exists, without the entitlement step before it) → VI-021
- Team decision (19 Dec 2026): Change the document. Describe assembly as it is: our own ranking model re-orders the passages, exact repeats are removed, a fixed number is kept, and each passage gets a numbered source with a link; if none are found, the chat goes on without sources. There is no access check before assembly. Near-duplicate removal and a token budget depend on NF-020, not yet decided.

### VI-022 | Page 21, ¶[0076], Line 3 | 7.5 Retrieval, query embedding generator 131
- Theme: Routing & egress
- Category: Wrong/contradicts
- Doc says: The query embedding generator 131 runs on the gateway or the inference appliance "so that raw user queries never leave the premises during retrieval".
- Code reality: The opposite happens. Nexus builds the search query from the user's original words (greenai_nexus/apps/api/server.py:1916), and the code comment says the unmasked text is kept "for the legal retrieval search" (server.py:2166-2167). The PII check masks only the copy sent to the model (server.py:2169-2176). The unmasked question goes to the legal service (chat_engine.py:660), even with the PII Guardrail on. That service runs on E2E cloud, not on the premises (stated by the team). It turns the query into terms itself (greenai_legal/retrieval_api/retrieval_service.py:257) and writes the full query, and by default the full text of every returned passage, to its log (LOG_RETRIEVED_CHUNKS defaults to true; retrieval_service.py:37, :360-381).
- Why it matters: The doc says raw questions stay inside. Today they leave the institution unmasked and are kept in a cloud log.
- Suggested change for doc authors: Remove or reword "raw user queries never leave the premises", or mark it as planned. (Outside the doc: the team may want to review that search gets the unmasked question and that the log keeps passage text by default.)
- Severity: Medium      - Related: NF-001, VI-007, NF-017, NF-013
- Team decision (19 Dec 2026): Change the document. For the hosted service, remove "so that raw user queries never leave the premises during retrieval": the legal search, on our own server on E2E cloud, receives the original question, and only the copy sent to the AI model is masked. In the on-premises version the search runs inside the institution, so the sentence holds there. Recommendation outside the document: the legal service's log should keep passage IDs only, not the passage text. (greenai_nexus/apps/api/server.py:1916, :2165-2167; chat_engine.py:660; greenai_legal/retrieval_api/retrieval_service.py:37, :379: LOG_RETRIEVED_CHUNKS is true by default)

### VI-023 | Page 24, ¶[0089], Line 6 | 7.6 Classifier 140, encoder 142 (Figure 11)
- Theme: Classification & PII
- Category: Partial
- Doc says: Encoder 142 is a compact fine-tuned transformer encoder (BERT, RoBERTa, DeBERTa, XLM-R or IndicBERT) on the gateway processor or a gateway neural processing unit. It reads the assembled context with sliding or hierarchical windows, outputs calibrated probabilities over institutional sensitivity classes, classifies 4,000 tokens in under 50 ms, and can be re-trained on the institution's own restricted documents.
- Code reality: An encoder exists, but it does a different job. The PII Guardrail runs one small open encoder, CobuildX-AI/cbx-indic-pii-extractor-58M, self-hosted: its files are baked into our own Docker image at build time (PII_Guardrail/Dockerfile:3-16), and it runs with ONNX Runtime on the CPU only, not the server's GPU (PII_Guardrail/requirements.txt:3; PII_Guardrail/app/engine.py:1-5, :38-40; PII_Guardrail/docker-compose.yml:11-44). No outside AI service is called. It does use overlapping sliding windows on long text (engine.py:44-61), which matches the doc. But: (1) it tags each token with a personal-data type (name, phone, Aadhaar and so on) by argmax, with no probabilities and no sensitivity classes (engine.py:56, :63-100); (2) it reads user turns only, not the assembled context (VI-007); (3) it runs as a separate service on our rented E2E cloud GPU server, apart from Nexus on Hostinger, not inside a gateway appliance (stated by the team); (4) no repo has training or fine-tuning code (searched train, fine-tune, Trainer in PII_Guardrail); (5) the 50 ms figure is not measured (VI-012).
- Why it matters: A reader could take the PII Guardrail for encoder 142. It shares the model type and the sliding windows, but not the input or the output.
- Suggested change for doc authors: Describe the PII Guardrail as a personal-data tagger; mark the sensitivity-class encoder as planned.
- Severity: Medium      - Related: NF-005, NF-021, VI-007, VI-012
- XR: Figure 11 (PDF page 11), box 142 → VI-023
- XR: Page 42, Table 7, row "Assembled-context classification latency", Line 5 (adds: Table 7 calls encoder 142 "quantised". No quantisation step was found for the PII model (searched quant, int8 in PII_Guardrail: none), and its ONNX file is noted as about 230 MB (PII_Guardrail/Dockerfile:12), which matches full 32-bit weights for 58M parameters) → VI-023
- XR: Page 46, Claim 13, Line 6 and Page 47, Claim 26, Line 10 (a lightweight transformer encoder 142 on the assembled context; the PII encoder reads the user's message only) → VI-023
- Team decision (19 Dec 2026): Change the document. Our self-hosted personal-data model finds words such as names, phone numbers and ID numbers and masks them; it does not give the text a sensitivity class and does not choose where a request goes. Describe it that way.

## Batch 6 (pages 26–30)

### VI-024 | Page 26, ¶[0092], Table 5, Line 7 | 7.6 Table 5, row "RESTRICTED_PII"
- Theme: Classification & PII
- Category: Partial
- Doc says: RESTRICTED_PII is triggered by "student or staff personal records, identity numbers, medical, disciplinary or payroll records", and such a context may use the first NIC 110 only (Line 7).
- Code reality: Only the identity-number part has a real counterpart, and it acts differently. The PII Guardrail knows 27 personal-data types, among them AADHAAR, PAN, PASSPORT, VOTER_ID, EMPLOYEE_ID and PATIENT_ID (greenai_nexus/apps/api/model_router/privacy/settings.py:19-23; the service reads its label list from the model's config, PII_Guardrail/app/engine.py:21). They mark words in a sentence, not the class of a whole context: (1) a found item is replaced by a placeholder and the request still goes to the same outside model (model_router/privacy/protect.py:167; NF-005); (2) medical, disciplinary or payroll records get no label unless they contain one of these items; (3) by default Nexus leaves PERSON, DATE, AMOUNT, URL and IP_ADDRESS as written (settings.py:24; greenai_nexus/.env.example:125), so a staff member's name is sent unmasked; (4) the service can refuse a whole prompt when a "block" label is found (PII_Guardrail/app/main.py:203-205), but Nexus calls only /v1/detect and never uses that (model_router/privacy/client.py:138-142); (5) the check is off by default (VI-007, VI-011).
- Why it matters: A reader could take the privacy service's labels for RESTRICTED_PII. They overlap only in identity numbers, and they mask text instead of keeping it on the internal interface.
- Suggested change for doc authors: Describe the 27 personal-data types as what exists today (masking, not routing), and keep RESTRICTED_PII as planned.
- Severity: Medium      - Related: NF-022, NF-005, VI-023, VI-007
- XR: Page 40, ¶[0144], Line 5 to Page 41, Line 1 (Example 6: employee names and personnel case ids keep the request on premises. Adds: today such passages come from search and are never checked, since only the user's message goes to the PII service (greenai_nexus/apps/api/model_router/privacy/__init__.py:22); and even in the user's message, names (PERSON) are left unmasked by default (greenai_nexus/.env.example:123-125)) → VI-024
- XR: Page 46, Claim 12, Line 5 (personal data as a restricted trigger; today, personal data that is found is masked, not routed) → VI-024
- Team decision (19 Dec 2026): Change the document. Replace RESTRICTED_PII with what exists: 27 personal-data types that can be masked before the text goes to an outside model. Private records are protected by choosing sovereign mode (NF-006), not by an automatic class.

### VI-025 | Page 29, ¶[0102], Line 6 | 7.8 Pre-dispatch cost estimate Cest, step 710 (Figure 7)
- Theme: Admission control & budgets
- Category: Partial
- Doc says: At step 710 the admission controller estimates Cest(M) = αM × (cpre(M) × Tin + cdec(M) × Tout) × (1 + β × Kmem / Vav) × (1 + γ × Qdepth / Qnom) (Page 30, Line 1). Tin is the exact token count of the assembled context; Tout is predicted from workflow priors, maximum-token caps and rolling history; cpre and cdec are measured accelerator occupancy weights; Kmem is the key-value cache size from the model's layers, heads and precision (¶[0104], ¶[0106]). The result is in accelerator compute-seconds and bytes, compared with what telemetry reporter 256 reports; money is only a reporting mapping over that capacity (¶[0103], ¶[0106], Page 30, Lines 2 and 6). Claim 17 claims an estimate from model size, token lengths and key-value cache (Page 47, Line 1).
- Code reality: A price version exists and runs before every paid chat: usd = in_tokens × price_in + out_tokens × price_out + price_request (+ web search) (+ the Auto fee), then coins (greenai_nexus/apps/api/billing/estimate.py:3-4, :411-459). It has the shape of the first factor of Cest, with per-token weights on input and output tokens, but: (1) the weights are OpenRouter's prices in USD per token (estimate.py:11), not measured prefill and decode occupancy, and nothing converts compute-seconds; (2) Tin is estimated as UTF-8 bytes / 4 (1,000 per image), "a generous estimate", not an exact count (estimate.py:23-24, :115-139); like the doc, it does include the system prompt and retrieved sources; (3) Tout is the max_tokens ceiling for the call's thinking level, or the model's own limit (estimate.py:6-10, :376-436): the cap part matches, but nothing predicts it from workflow priors or past answers (searched predict, estimate_output, historic, percentile in billing and included; the router's p95 cost is kept for logs only, estimate.py:39); (4) there is no Kmem, Vav, Qdepth or Qnom term (searched kv_cache, n_layers, head_dim, num_key_value_heads, kmem, vram, hbm, accelerator in all four repos: none) and no telemetry reporter 256 (NF-008); (5) money is the quantity checked, not a reporting layer (VI-010). Included (free) use works out a USD worst case the same way, against a monthly budget (greenai_nexus/apps/api/included/estimate.py:1-16).
- Why it matters: Claim 17 claims this estimate, and Claim 6 rests on an occupancy estimate before dispatch (see NF-009). The product estimates price instead. ¶[0102] itself allows "equivalent normalised compute-cost units for external model services", which is close to what exists.
- Suggested change for doc authors: Present the coin estimate (price per token × input tokens and maximum answer tokens) as the embodiment for external services, which ¶[0102] already allows; mark the occupancy, key-value memory and queue terms as planned.
- Severity: Medium      - Related: NF-009, VI-010, NF-008
- XR: Figure 7 (PDF page 7), step 710 "Estimate accelerator occupancy: tier, tokens, KV footprint, queue" → VI-025
- XR: Page 32, ¶[0113], Line 4 (adds: the gap between actual and estimated use is fed back into a rolling calibration model. Not found: the estimate uses the current price list and fixed answer caps, and settling does not change later estimates. Searched calibrat, residual, ewma, rolling in greenai_nexus/apps/api/billing and included; the only "calibrated" code scores model quality for the router, model_router/selection/scoring.py:7) → VI-025
- XR: Page 45, Claim 6, Line 9 (expected occupancy from compute tier, context token length, predicted output length, key-value cache footprint and queue depth; today: price per token times estimated input and maximum output tokens, greenai_nexus/apps/api/billing/estimate.py:411-459, with no footprint or queue term) → VI-025
- XR: Page 47, Claim 17, Line 1 (as above) → VI-025
- Team decision (19 Dec 2026): Change the document. Present the cost estimate as it is: the most an answer can cost, in GreenAI coins, from the model's price per token times the input tokens and the maximum answer tokens. Remove the accelerator-memory and queue terms.

## Batch 7 (pages 31–35)

### VI-026 | Page 31, ¶[0107], Line 2 | 7.8 Effective remaining allocation Arem (Figure 12)
- Theme: Admission control & budgets
- Category: Partial
- Doc says: Arem = min(Ainst, Adept, Arole, Aprin): the allocation left is the smallest headroom across the tiers, with soft-quota alerts (for example 80 per cent) and a reset schedule per tier (Page 30, Line 7 to Page 31, Line 2).
- Code reality: Parts exist, in two separate systems. (1) Paid use (coins): the tree only hands out coins in advance; a request checks one wallet (NF-024). (2) Included (free) use does take the tighter of several limits: a monthly platform budget and, for personal accounts, a personal sub-budget ("what is left under the tighter of the two limits", greenai_nexus/apps/api/included/budget.py:39-50), plus a per-person limit over a one-week window and a 5-hour session window (included/meter.py:1-8). The week resets every Monday 00:00 India time and the budgets every month (meter.py:24-40). A background job sends one alert when a monthly budget reaches 80 per cent (included/jobs.py:38, :128-153). So soft-quota alerts and reset schedules exist for included use. Differences: the levels are platform, personal pool and person, not institution, department, role and person; a node can only switch included use on or off (included/eligibility.py:72), with no amount per node; the unit is US dollars of model price, not accelerator capacity; and included use is off by default (included/config.py:26).
- Why it matters: The "smallest headroom across levels" idea is real, but only for included use, only when it is switched on, and with different levels.
- Suggested change for doc authors: Describe the included-use limits (monthly budget, personal sub-budget, weekly and 5-hour limits per person, 80 per cent alert) as an embodiment of the ledger, and mark department and role tiers as planned.
- Severity: Medium      - Related: NF-024, VI-010, NF-009
- XR: Page 49, Claim 42, Line 6 (each tier with a periodic reset and an optional soft-quota alert; these exist only for included use, which is off by default) → VI-026
- Team decision (19 Dec 2026): Change the document. Describe the limits that exist: paid use is limited only by the user's coins; free use has a monthly platform budget, a personal sub-budget, a weekly and a 5-hour limit per person, and an alert at 80 per cent of a budget. There are no institution, department or role levels (see NF-024).

### VI-027 | Page 32, ¶[0111], Line 2 | 7.8 Output-token ceiling derived from the reservation (Figure 7, step 740)
- Theme: Admission control & budgets
- Category: Partial
- Doc says: Because the answer length Tout is only a prediction, the admission controller derives a hard output-token ceiling from the reserved headroom: the most output tokens whose key-value cache fits in the memory reserved. The ceiling is sent with the dispatch; runtime 252 stops generation at it and reports that it was applied, so the reservation is a true upper bound and out-of-memory errors are prevented. Claim 52 claims it (Page 51, Line 1). Figure 7 shows "Derive output-token ceiling".
- Code reality: The same idea exists, in money instead of memory, and runs on every paid chat. A max_tokens cap is always sent with the model call, and the coin hold prices exactly that many output tokens, "so it is a true upper bound" (greenai_nexus/apps/api/billing/estimate.py:411-417; server.py:2441-2443, :2480). When the user's coins do not cover the full cap, max_tokens is cut to what the coins pay, and the call is refused only below a minimum useful length (estimate.py:476-491). Included use does the same against the remaining budget: its fit function returns the max_tokens that fit (included/estimate.py:200-209; server.py:2482). The portal tells the user when an answer was shortened or its thinking lowered (greenai_nexus/apps/web/public/app.js:1151-1162). Differences: (1) the ceiling comes from coins or dollars, not from key-value cache memory (no Kmem; VI-025); (2) the cap is enforced by the outside provider through OpenRouter, not by a runtime 252 we run (NF-008); (3) it is not a strict upper bound: the input size is estimated, so the real cost can pass the hold; the extra is taken from free coins, and what cannot be paid is logged as an "overrun" loss (billing/wallet.py:486-491); (4) for the highest thinking levels no cap is sent (estimate.py:433-434).
- Why it matters: Claim 52 has a close real counterpart. The doc's version is about accelerator memory, so it does not describe what the product does.
- Suggested change for doc authors: Describe the answer-length cap sized from the coin reservation as an embodiment of Claim 52 for external services, and keep the memory-based ceiling as planned.
- Severity: Medium      - Related: NF-009, VI-025, NF-008, VI-010
- XR: Figure 7 (PDF page 7), "Derive output-token ceiling" at step 740 → VI-027
- XR: Page 36, ¶[0128], Line 3 (Figure 7: output-token ceiling derived at step 740 and sent with the dispatch; matches in coins, as above) → VI-027
- XR: Page 51, Claim 52, Line 1 (as above. Adds: the claim says use "cannot exceed the reservation"; today the real cost can pass the hold, and the extra is taken from free coins or logged as a loss, greenai_nexus/apps/api/billing/wallet.py:486-491; see item 3) → VI-027
- Team decision (19 Dec 2026): Change the document. Present the answer-length cap as it is: every call carries a maximum answer length sized from the coins held (or the free budget left), so the hold normally covers the whole cost; if coins are short, the answer is shortened. Reword Claim 52 from a memory-based ceiling to a cost-based one.

### VI-028 | Page 34, ¶[0119], Line 2 | 7.10 Domain workflows through portal 500
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: Through one portal the installation delivers structured workflows: curriculum planning, rubric-assisted grading, literature synthesis, grant drafting, examination-paper preparation, academic-integrity checks, legal research and administrative policy drafting, across several model families. It also describes an adoption path (faculty workshops, pilot, staged roll-out, subscription, custom departmental assistants). Claim 38 claims a portal presenting teaching, research and administrative workflows (Page 49, Line 2).
- Code reality: The portal works through "workspaces": an admin creates a workspace with its own instructions (system prompt), starter prompts, logo, models and tools, and switches it on for chosen nodes of the organisation tree (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:2-30; 025_workspace_models_and_starters.sql; 043_workspace_assignment_access.sql:1-6). So an institution could set up any listed task as a workspace. Built in today: legal research (the Vidhilab legal workspace with the legal search service and clickable citations, migrations 048 to 055) and the E-moot moot-court workspace (057_emoot_workspace.sql), plus a general workspace and tools for files, images, slides, audio and video (044). The other seven workflows have no built-in workspace or code; a built-in teaching assistant workspace was removed (024_remove_builtin_teaching_workspace.sql:3). E-moot scores memorials against a rubric, but the marks are given by human judges, not by a model (E-moot/backend/app/modules/memorial_scoring/models.py:32, :57). Several model families: yes, through OpenRouter. The adoption path is a business process, not product code: Out of scope.
- Why it matters: The list reads as features the product has. Only legal research (and moot court) ships today; the rest would be prompts an admin writes.
- Suggested change for doc authors: Say that workflows are configurable workspaces, give legal research and moot court as built-in examples, and present the others as examples an institution may configure.
- Severity: Medium      - Related: NF-002, VI-005
- XR: Page 40, ¶[0143], Line 4 (Example 5: an examination-revision workflow on portal 500; none built in) → VI-028
- XR: Page 47, Claim 19, Line 3 (grading rubrics and course materials; the only rubric in the code is E-moot's marking rubric for human judges); Page 49, Claim 38, Line 2 (teaching, research and administrative workflows) → VI-028
- Team decision (19 Dec 2026): Change the document. Workflows are workspaces an institution sets up (instructions, starter prompts, models and tools, switched on for chosen parts of the organisation tree). Built in today: legal research and moot court. Present the other workflows as examples an institution may set up.

### VI-029 | Page 34, ¶[0120], Line 3 | 7.10 Multi-tenant consortia and non-LLM workloads
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: In alternative embodiments, the appliances serve several colleges, consortia or agencies, each with its own boundary: separate internal VLANs on interface 110, cryptographically separated knowledge partitions and HSM key namespaces, and independent allocation ledgers. The same design also serves non-LLM workloads (scientific models, legal entailment encoders, tabular risk models, vision-language or speech-to-text), with voice or images turned into text or embeddings on premises before retrieval and classification. Claim 39 claims tenants isolated by dedicated network boundaries, separated knowledge and keys (Page 49, Line 3).
- Code reality: Several institutions can share one Nexus deployment: each is a root node of the organisation tree, buys its own plans and coins (greenai_nexus/apps/api/migrations/072_institution_billing.sql:1-12; 011_node_credit_budgets.sql:30-36), gets its own paid workspaces (023_managed_workspaces.sql:15-21), and its admins can manage only their own branch (database.py:1350-1351). E-moot also has tenants (E-moot/backend/app/modules/tenants/models.py:18). This is separation by rows in one shared database, not the doc's isolation: (1) no network or VLAN per tenant: all tenants share the same containers and Docker networks (greenai_nexus/infra/docker/compose.yml); (2) no encryption keys or HSM per tenant (NF-014); (3) no knowledge partition per tenant: every institution with the legal workspace searches the same legal corpus (NF-003). Non-LLM workloads: the product runs two non-LLM models we host ourselves, the PII encoder and the legal reranker, but as fixed helper services, not as workloads users send through the gateway. Image, audio and video generation go to outside models through OpenRouter, and voice is sent to the outside model rather than turned into text on our side (VI-018). Searched: tenant, consortium, vlan, namespace in greenai_nexus/apps and greenai_nexus/infra.
- Why it matters: Claim 39 claims isolation by network boundary and keys. What exists is logical separation inside one database, which is a weaker guarantee.
- Suggested change for doc authors: Describe today's multi-institution model (top units with their own billing and workspaces, admins limited to their branch) as an embodiment, and mark network, key and knowledge separation per tenant as planned.
- Severity: Medium      - Related: VI-016, NF-014, NF-003, VI-013, VI-018
- XR: Page 49, Claim 39, Line 3 (as above) → VI-029
- Team decision (19 Dec 2026): Change the document. Describe today's sharing: several institutions can use one system; each is its own top-level node with its own plans, coins and workspaces, and its admins see only their own institution. They share the servers and one database. Full separation (own network, keys and documents) comes with the on-premises version (NF-001).

### VI-030 | Page 35, ¶[0124], Line 3 | 7.11 Figures 3, 5 and 15 against their descriptions
- Theme: Document defects
- Category: Document defect
- Doc says: ¶[0124] says Figure 3 shows, for allocator 253, "the namespace key and the scrubbing of a page prior to its return". ¶[0126] says Figure 5 shows "the ceiling and latency-budget conditions upon which [the refill] path terminates" (Page 36, Line 1). ¶[0109] says the unrestricted branch of Figure 15 lists external models 400a and 400b and on-premises models 258b and 258c, and that step 750 may defer or refuse (Page 31, Lines 6-7).
- Code reality: Not a code matter. In the PDF text: Figure 3 box 253 is labelled only "KV NAMESPACE", with no scrubbing step; Figure 5 shows a "refill" arrow and "fail closed", with no ceiling or latency-budget label; Figure 15's unrestricted branch shows 400a, 400b and "258c or local compact", with no 258b, and both branches end in "DEFER IF NONE FITS", with no refusal (Figure 3, PDF page 3; Figure 5, PDF page 5; Figure 15, PDF page 15). Checked from the PDF text only, since no images were made; a symbol without a text label would not show. Figures 1, 2, 4 and 12 match ¶[0122]-[0125] and ¶[0107].
- Why it matters: Minor. The text says the figures show details they do not label, and Claims 47 and 51 rely on those details.
- Suggested change for doc authors: Add the missing labels to Figures 3, 5 and 15, or trim the descriptions.
- Severity: Low      - Related: VI-016
- XR: Page 38, ¶[0136], Line 2 (Figure 15 description again; adds: the "architectural wall" against fallback to external services and the release of staged allocations are not labelled in the drawing; its right branch matches ¶[0136] (400a, 400b, 258c), so the 258b mismatch is with ¶[0109] only) → VI-030
- XR: Page 50, Claim 47, Line 3 (Figure 5 does not label the refill ceiling or time budget); Page 50, Claim 51, Line 7 (Figure 3 shows no page scrubbing) → VI-030
- Team decision (19 Dec 2026): Change the document. Fix these together with the earlier decisions, which remove most of the missing details: page scrubbing in Figure 3 becomes "may" (NF-015); the refill path of Figure 5 goes, because there is no per-passage check to refill after (NF-018); in Figure 15 the role allocations and deferral go, because budgets are GreenAI coins with no waiting queue (NF-009). Then make each figure and its description match, including 258b in ¶[0109].

## Batch 8 (pages 36–40)

### VI-031 | Page 39, ¶[0137], Line 2 | 8.1 External services 400 with zero-training retention terms
- Theme: Routing & egress
- Category: Partial
- Doc says: External services 400 are "approved institutional enterprise endpoints (400a frontier tier, 400b economy mid-size tier) configured with zero-training contractual retention terms and reachable exclusively via NIC 120 for affirmatively cleared unrestricted contexts".
- Code reality: All answers come from one outside gateway, OpenRouter, which passes requests on to many providers (greenai_nexus/apps/api/chat_engine.py:26). A no-retention rule is sent with the call only for included (free) use: every included call carries provider data_collection "deny", which tells OpenRouter to use only providers that do not keep or train on the data, and the call is refused if none is available (greenai_nexus/apps/api/included/privacy.py:28-32; server.py:2413-2427). Included use is off by default (included/config.py:26). Paid (coins) chat, the normal path, sends no such setting: the body gets only max_price in Auto (greenai_nexus/apps/api/auto_call.py:176-181), and no other data_collection, zdr or data-policy setting appears in greenai_nexus/apps/api. A data policy set on the OpenRouter account itself would also apply, but account settings are not in the code (Unverified). The public privacy page promises "Your data is never used for training" (greenai_nexus/apps/web/public/legal/privacy.html:40). Tiers: Auto passes a cost tier to OpenRouter's router (auto_call.py:170), the nearest thing to frontier and economy tiers. "Exclusively via NIC 120 for cleared contexts": there are no interfaces and no clearance, so every context may go out (NF-007, NF-022).
- Why it matters: The doc presents no-training terms as part of the setup. Today only free included use asks for them on each call; for paid use it depends on an account setting that cannot be seen in the code, while the privacy page promises it to everyone.
- Suggested change for doc authors: Say how no-retention is enforced (a setting on each call, or an account-wide policy), or soften to "may be configured with". Separately, the team may want to confirm that the OpenRouter account setting covers paid chat.
- Severity: Medium      - Related: NF-006, NF-007, NF-022, VI-009
- Team decision (19 Dec 2026): Keep in the document – under development. Free use already asks OpenRouter, on every call, to use only providers that do not keep or train on the data. We will add the same rule to paid (coins) chat, so it matches the document and our privacy page. There is no NF entry for it: it is a small change. "Reachable exclusively via NIC 120 for affirmatively cleared contexts" is not in our product: there is no clearance step (NF-005), and separate network ports belong to the on-premises version (NF-007). (greenai_nexus/apps/api/included/privacy.py:28-32; paid Auto calls send only max_price, auto_call.py:176-181)

### VI-032 | Page 36, ¶[0127], Line 2 | 7.11 Figures 6, 7, 10, 11 and 12 against their descriptions
- Theme: Document defects
- Category: Document defect
- Doc says: ¶[0127] says Figure 6 shows "the compositional branch of step 620" (Page 36, Line 2). ¶[0128] lists "predicted output length" among the step 710 inputs (Page 36, Line 3). ¶[0131] says Figure 10 shows syncing "by policy epoch", buffers 133 and 137 "in disjoint virtual address spaces" and "the barrier-ordered overwrite of a denied passage" (Page 37, Line 2). ¶[0132] says Figure 11 shows "separate operating-system namespaces", the "kernel verification map read by egress guard 125" and the "streaming monotonic early-pinning signal" (Page 37, Line 3). ¶[0133] says Figure 12 shows "the closed-loop reconciliation feed from telemetry reporter 256" (Page 37, Line 4).
- Code reality: Not a code matter. In the PDF text: Figure 6 has no compositional label at step 620; Figure 7 step 710 lists "tier, tokens, KV footprint, queue", with no output length; Figure 10 has no policy-epoch, address-space or overwrite label; Figure 11 has no namespace, verification-map or early-pinning label (box 252 says only "STAGING ON 200"); Figure 12 has no 256 or reconciliation label (Figures 6, 7, 10, 11 and 12, PDF pages 6, 7, 10, 11 and 12). Checked from the PDF text only, since no images were made; a symbol without a text label would not show. Matches: Figure 8 (P2, P6 and P9 wiped, seven kept), Figure 9, Figure 13 (except tenants, VI-016) and Figure 14 (seven lifelines, messages 1401-1418 in order; the PDF drawing commands draw only 1411, 1412 and 1414 as broken lines, as ¶[0135] says).
- Why it matters: Minor. The text says the figures show details they do not label.
- Suggested change for doc authors: Add the missing labels to Figures 6, 7, 10, 11 and 12, or trim the descriptions.
- Severity: Low      - Related: VI-030, VI-016, NF-023
- Team decision (19 Dec 2026): Change the document. Fix these together with the earlier decisions: the classification steps of Figures 6 and 11 go (NF-005, NF-023), while routing by sovereign mode and, for the on-premises version, the egress guard stay (NF-006, NF-007); Figure 7's inputs become the coin estimate from the model's price, the input tokens and the maximum answer length (VI-025), without memory footprint or queue; the policy epoch, separate buffers and overwrite in Figure 10 go (NF-003, NF-004); Figure 12's four-level ledger goes (NF-024) and should show the coin hold settled after each call instead (VI-010). Then make each figure and its description match.

## Batch 9 (pages 41–45)

XR lines were added under VI-004, VI-006, VI-007, VI-008, VI-009, VI-010, VI-011, VI-012, VI-013, VI-021, VI-023, VI-025.

### VI-033 | Page 42, ¶[0148], Table 7, Line 3 | 8.3 Table 7, illustrative performance and verification characteristics
- Theme: Routing & egress
- Category: Unverified
- Doc says: Table 7 (Lines 4-10) gives seven "illustrative operational targets": entitlement under 20 ms per candidate; classification under 50 ms for about 4,000 tokens; combined added latency of tens of milliseconds; no non-entitled passage ever included; no transmission of a restricted context on NIC 120; no silent overspend, with deterministic substitution or deferral; and independent proof after the fact that no restricted context crossed NIC 120. ¶[0148] says they are "derived from the architectural design" and may vary.
- Code reality: No measurement or test backs six of the seven rows, and five describe parts that are not built. Row by row: (1) entitlement time: there is no per-passage check to time (NF-003). (2) classification time: there is no context classifier (NF-005); the PII service times each call (PII_Guardrail/app/main.py:243-253) and has a load test with four short prompts and no stored results (PII_Guardrail/scripts/load_test.py:15-20, :72). (3) combined time: cannot be measured (VI-012). (4) passage isolation: no test of passage-level denial (searched passage and entitle in test names in greenai_nexus/tests and greenai_legal/tests: none). (5) no sending on NIC 120: no test (searched egress and clearance as whole words in greenai_nexus/tests, greenai_legal/tests and PII_Guardrail/tests: none) and no such interface (NF-007). (6) no silent overspend: partly backed, in money. A load test of included (free) use, run against a fake OpenRouter, is recorded as passing: 14,337 admissions, budget used plus reserved never above the budget, p95 time to first byte 41 ms (script greenai_nexus/tests/load/included-admissions.js:1-5, :33; result in the team's run log greenai_nexus/.claude/plane/included-usage/STATUS.md:806, a log, not code). Billing tests check that a paid answer costing more than its hold is taken from free coins and the rest logged as a loss (greenai_nexus/tests/test_bill1_real_db.py:258), and a nightly job lists coin imbalances (greenai_nexus/apps/api/billing/worker/jobs.py:281, :304). So overspend is recorded, not silent, but it can pass the hold (VI-027); there is no deferral (NF-009) and no appliance telemetry 256 or HSM (NF-008, NF-014). (7) proof after the fact: no hash chain, signature or non-transmission attestation (NF-013, NF-010). Searched latency, elapsed, perf_counter, p50, p95, benchmark in greenai_nexus/tests, greenai_legal/tests, PII_Guardrail/tests and PII_Guardrail/scripts; the only other timing is a scan rate in a legal duplicate check (greenai_legal/tests/integration/qdrant_duplicate_audit.py:132, :199).
- Why it matters: The table reads like measured results. Most rows are targets for parts that are not built yet, and only the budget row has any test behind it.
- Suggested change for doc authors: Label the table clearly as design targets, not measurements, or drop the rows for parts not yet built. Once they are built, add measured figures with the test setup.
- Severity: Medium      - Related: VI-012, NF-016, NF-003, NF-005, NF-007, NF-009, NF-013, VI-027
- Team decision (19 Dec 2026): Change the document. Remove rows 1 to 4 of Table 7 (per-passage check time, classification time, combined delay, passage isolation), which describe features not in our product, and label rows 5 to 7 clearly as design targets, not measurements.

## Batch 10 (pages 46–50)

Claims 9-52 (Claim 52 sits on Page 51, Line 1). XR lines were added under VI-004, VI-005, VI-006, VI-007, VI-009, VI-010, VI-011, VI-012, VI-013, VI-018, VI-023, VI-024, VI-025, VI-026, VI-027, VI-028, VI-029, VI-030.

### VI-034 | Page 46, Claim 11, Line 4 | 9 Claims, dependent Claims 11 and 22 (back-references with no earlier mention)
- Theme: Document defects
- Category: Document defect
- Doc says: Claim 11 depends on "claim 1 or claim 9" and refers to "the candidate passages held in the shortlist buffer (133)" (Page 46, Line 4). Claim 22 depends on claim 1 alone and refers to "the network interface (230) of the inference appliance (200)" (Page 47, Line 6).
- Code reality: Not a code matter. Checked in the extracted claim text (.claude/extract/spec_pages.md, Page 43, Lines 4-10; Page 44, Lines 6 and 9; Page 46, Lines 2 and 4; Page 47, Line 6). Claim 1 introduces neither a shortlist buffer 133 nor a network interface 230: buffer 133 first appears in Claim 9, and interface 230 in Claim 3, an independent claim on which Claim 22 does not depend. So when Claim 11 is read with Claim 1 alone, and Claim 22 in every case, "the" points to something not introduced earlier. Every other dependent claim from 9 to 52 names a parent claim of the right type (method, gateway appliance, inference appliance or installation); the other back-references were spot-checked, not checked one by one.
- Why it matters: Minor drafting point. A back-reference to something never introduced can make a claim unclear, and an examiner may raise it. Its legal weight is for the patent agent and is out of scope here.
- Suggested change for doc authors: In Claim 11, depend on claim 9 only, or write "a shortlist buffer (133)". In Claim 22, write "a network interface (230)". Ask the patent agent to check every back-reference in all 53 claims.
- Severity: Low      - Related: VI-014, VI-015
- XR: Page 47, Claim 22, Line 6 → VI-034
- Team decision (19 Dec 2026): Change the document. Claim 11 is about checking each passage's access in the shortlist buffer, which is not in our product (NF-003, NF-004), so it is likely to be removed. Claim 22 stays with the on-premises version: write "a network interface (230)" instead of "the network interface (230)". The patent agent should check the back-references in all claims.

## Batch 11 (pages 51–52)

No new VI entries. XR lines were added under VI-006, VI-007, VI-008, VI-009 and VI-010.
- Signature block (Page 52, Lines 5-11): the blanks for date, agent name, agent number, firm and patent office were already merged into VI-001 in Batch 1 (its XR line for Page 52), so no new entry.
- Abstract (Page 52, Line 3): it has 133 words, or 144 with the title. Every element is also in the body, and its numerals match Table 3. More detail is in the NF file, Batch 11.

## Consolidation (Batch 11, 19 December 2026)

Final check over all 27 NF and 34 VI entries. Nothing above was rewritten; this section only adds.

**Duplicates: none found.** No entry is marked "Merged into".
- Some features have both an NF and a VI entry. This is on purpose: a feature that is partly built gets both (master plan, section 3). The pairs are NF-002/VI-005, NF-003/VI-006, NF-005/VI-007, NF-006/VI-009, NF-009/VI-010, NF-011/VI-013, NF-017/VI-020, NF-020/VI-021, NF-021/VI-011, NF-022/VI-024 and NF-024/VI-026.
- These entries are close but name different gaps, so they stay apart:
  - VI-007 (what is checked: only the user's own words) and VI-008 (the order of the steps).
  - VI-012 (the "no material latency" promise in ¶[0025]) and VI-033 (the seven targets in Table 7, three of them timings; VI-033 already points to VI-012).
  - NF-001 (the hardware base as a whole) and NF-026 (the best-mode parts list).
  - NF-010 (proof that nothing restricted went out), NF-013 (hash chain and HSM signature) and NF-025 (the fields of an audit record).
  - VI-016, VI-030 and VI-032 (each about different figures).

**Coverage.**
- Claims: every claim from 1 to 53 is named in at least one XR line (checked with a script over all XR lines in both files). The independent Claims 1-6 are named 12, 9, 5, 9, 12 and 9 times.
- Themes: all eight were considered. Entries per theme (NF / VI):

| Theme | NF | VI |
|---|---|---|
| Retrieval & entitlement | 8 | 3 |
| Classification & PII | 4 | 5 |
| Routing & egress | 1 | 5 |
| Admission control & budgets | 2 | 4 |
| Audit & cryptography | 4 | 0 |
| Identity, portal & integration | 2 | 7 |
| Hardware / deployment | 6 | 0 |
| Document defects | 0 | 10 |

  - No NF under "Document defects": drafting points are filed as VI.
  - No VI under "Audit & cryptography": no issues found. Every audit gap is a feature not built (NF-010, NF-013, NF-016, NF-025). The legal service's query log is part of VI-022.
  - No VI under "Hardware / deployment": no issues found. Hardware is filed as NF by rule (NF-001, NF-007, NF-008, NF-014, NF-015, NF-026), and today's hosting is described in NF-001.
- Figures: all 15 were compared with their descriptions, but only from the PDF's text and drawing commands. No images were made: Docker was paused in Batch 0, and `.claude/extract/` still has no `figs` folder. The titles of all 15 match ¶[0049] (Batch 3). Where each figure was checked:
  - Figure 1: Batch 7
  - Figure 2: Batches 4 and 7
  - Figure 3: Batch 4, VI-030
  - Figure 4: Batches 3, 4 and 7 (step 460 dashed, as stated)
  - Figure 5: Batch 5, VI-030
  - Figure 6: Batch 6, VI-032
  - Figure 7: Batch 6, VI-032
  - Figure 8: Batches 5 and 8
  - Figure 9: Batches 5 and 8
  - Figure 10: Batch 5, VI-032
  - Figure 11: Batches 5 and 6, VI-032
  - Figure 12: Batch 7, VI-032
  - Figure 13: Batch 3 (VI-016) and Batch 8
  - Figure 14: Batches 4 and 8 (only 1411, 1412 and 1414 dashed, as stated)
  - Figure 15: Batch 7 (VI-030) and Batch 8

**Totals.**
- NF: 27 entries (High 8, Medium 18, Low 1).
- VI: 34 entries (High 5, Medium 18, Low 11). By category: Partial 18, Document defect 8, Wrong/contradicts 3, Unverified 2, Outdated 1, Ambiguous 1, Out of scope 1.

**Summary for the manager.** The specification describes a hardware-based system run on the institution's own premises, but the product today is software on rented servers that sends every prompt to outside AI models, so none of the six independent claims describes it as it stands. Of the three core ideas, checking the budget before a request is sent exists in a simpler form (coins are held before each request and settled after it), while passage-by-passage access checks and the classification of the assembled text to decide where it may go are not built: access is decided per workspace, and the only content check is an optional masking of personal data in the user's own words. In all we found 27 features that are not built (8 High) and 34 issues with the text (5 High; 10 of them are about the document itself, such as blank placeholders and figure labels), and the authors should either mark the missing parts as planned or reword the description and claims to match the product.

## Team decisions (19 December 2026)

The team decided on each High entry; the decision is the last line of the entry ("Team decision"). It replaces any earlier "Suggested change" on the same entry. Status **Change the document**: the authors change the text as the decision says.

Decided: VI-006, VI-007, VI-008, VI-009, VI-010 (all Change the document). Features the product has but the document does not mention (for example free use with weekly and per-session limits) will be filed after a separate code sweep. Medium and Low entries are not decided yet.

## Team decisions: new label and Medium, part 1 (19 December 2026)

A second VI label was added at the user's request:
- **Keep in the document – under development**: the text stays, because we will build the feature (the NF entry named in the decision tracks it).
- **Change the document**: the authors change the text as the decision says.

Medium, part 1 decided: VI-020 (Keep in the document – under development); VI-004, VI-012, VI-013, VI-018, VI-021, VI-023, VI-024, VI-025, VI-026, VI-027, VI-028, VI-029, VI-033 (Change the document). VI-004's decision corrects its Code reality: the organisation tree also has Sub-admin nodes. Medium, part 2 (VI-011, VI-017, VI-022, VI-031) and the Low entries are not decided yet.

## Team decisions: Medium, part 2 (19 December 2026)

Each entry was checked again against the specification text and the code before its decision was written. Medium, part 2 decided: VI-031 (Keep in the document – under development); VI-011, VI-017, VI-022 (Change the document). VI-011 relies on the team's statement that production runs with masking on and fail-closed; the production settings are not in the code. All Medium entries are now decided; the Low entries are not decided yet.

## Team decisions: Low (19 December 2026)

Each Low entry was checked again (VI-005 against the code; the others against the specification text, since they are document matters). Decided: VI-005 (Keep in the document – under development); VI-014, VI-015, VI-016, VI-019, VI-030, VI-032, VI-034 (Change the document; most of the figure and claim fixes follow from the earlier decisions).

Left to the patent firm, not part of this review: VI-001 (blanks in the form), VI-002 (prior-art citations) and VI-003 (product name). This review checks whether features are covered and described correctly; these three get no team decision.

## Missing from document (19 December 2026)

Features the product has that the specification does not describe. Each was checked in the code, and the specification text was searched for it ("auto", "router", "free", "weekly", "moot", "topic", "web search", "image", "audio", "video", "API", "coins", "mask"). Not filed again, because an earlier decision already asks the authors to add them: personal accounts and their privacy (VI-017), GreenAI coins (VI-010, VI-025, VI-027), personal-data masking (VI-023, VI-024), custom workspaces (VI-028, NF-012), the sub-admin organisation tree (VI-004).

### VI-035 | Page 5, Table 1, Line 10 | 2.3 Review of the prior art, Table 1
- Theme: Admission control & budgets
- Category: Missing from document
- Doc says: The Auto router is not described as part of the invention. The only model switching in the document is "substitution": a cheaper model is used when the budget runs short or the accelerators run hot (Page 31, ¶[0109]; Figure 15). Table 1 (Line 10) lists "Complexity-based routing to smaller models" as something the prior art (ComplianceGate) already does.
- Code reality: Built. In Auto mode, OpenRouter's Decisions API ("Jev") reads each message and estimates what it needs; Nexus's own code then picks the model: the cheapest one that clears the quality floor for the task, with fallbacks from other makers (greenai_nexus/apps/api/model_router/selection/selector.py:1-20; model_router/jev/client.py:1-5). If Jev is unavailable, a built-in rule-based estimate is used, so a chat is never blocked (model_router/jev/analyser.py:1-10). A workspace can instead use OpenRouter's own Auto Router; the default engine is Nexus's own (migrations/086_auto_router_engine.sql:11; auto_call.py:170). Each decision is recorded (migrations/058_intelligent_router.sql). The router is off unless ROUTER_ENABLED is set (model_router/config/flags.py:19-21); whether it is on in production is in the production settings, not in the code.
- Why it matters: Choosing the right model for each task is one of the product's main features, and the document does not describe it. As written, the document treats complexity-based routing as someone else's idea (Table 1), so claiming it would need a clear difference from ComplianceGate.
- Suggested change for doc authors: Manager and patent firm to decide: add the Auto router as an embodiment (an analysis of each message, then a fixed rule that picks the cheapest model strong enough for it, with fallbacks) and explain how it differs from ComplianceGate, or leave it out of this patent (it could be a separate filing).
- Severity: Medium      - Related: NF-009, VI-002, VI-031
- XR: Page 31, ¶[0109], Line 4 (budget-driven substitution, the nearest text in the document) → VI-035

### VI-036 | Page 30, ¶[0107], Line 7 | 7.8 Hierarchical allocation ledger (Figure 12)
- Theme: Admission control & budgets
- Category: Missing from document
- Doc says: Free use is not mentioned. The document's budgets are allocations for the institution, departments, roles and users (¶[0107]).
- Code reality: Built ("included use"). People can use the product free within limits: a monthly platform budget, a separate budget for personal accounts, and, per person, a weekly limit and a limit for each 5-hour session; an alert goes out at 80 per cent of a budget (greenai_nexus/apps/api/included/config.py:25-30; included/meter.py:18; included/jobs.py:38). Free calls go only to providers that do not keep or train on the data (included/privacy.py:28-32). Abuse checks cover devices, IP addresses and disposable email addresses (included/config.py:31-37). It is off by default and switched on by the Super Admin (included/config.py:26).
- Why it matters: Free use is a main part of the offer to students and institutions, and the manager asked for it to be in the document.
- Suggested change for doc authors: Add free use as part of the budget control: a free allowance per person with weekly and 5-hour limits, under a monthly platform budget, held and settled for each request like paid coins (VI-010).
- Severity: Medium      - Related: VI-010, VI-026, VI-031, NF-024

### VI-037 | Page 34, ¶[0119], Line 2 | 7.10 Domain workflows through portal 500
- Theme: Classification & PII
- Category: Missing from document
- Doc says: The legal-only check is not mentioned. The document's only checks on content are the sensitivity classifier (not in our product, NF-005) and personal-data handling.
- Code reality: Built, off by default. In a legal workspace, each message can be checked by OpenRouter's Decisions API (Jev) to see whether it is a legal question; small talk passes without a call. In "shadow" mode the result is only recorded; in "enforce" mode a non-legal question is refused before the model is called (greenai_nexus/apps/api/model_router/topic/guard.py:1-12; model_router/config/flags.py:31-37; migrations/060_router_topic_checks.sql). It needs the router to be on (ROUTER_ENABLED).
- Why it matters: It keeps a subject workspace on its subject, which institutions may value, but the document does not describe it.
- Suggested change for doc authors: Optional: add it as a feature of subject workspaces (legal today), or leave it out. Manager to decide.
- Severity: Low      - Related: VI-035, VI-028

### VI-038 | Page 34, ¶[0119], Line 2 | 7.10 Domain workflows through portal 500
- Theme: Identity, portal & integration
- Category: Missing from document
- Doc says: The portal's other tools are not mentioned. The document describes text questions answered from institutional sources; images and speech appear only as inputs turned into text (Page 34, ¶[0120], Line 3).
- Code reality: Built. Besides chat, the portal offers web search, questions about an uploaded document, reading an image, and making images, speech, video and slides; each is charged in GreenAI coins and listed on the usage page (greenai_nexus/apps/api/billing/usage.py:51-54; web search: chat_engine.py:37).
- Why it matters: These are visible product features. Most are common to AI products and probably not part of the invention, but a reader of the document would not know the product has them.
- Suggested change for doc authors: Optional: mention them in one sentence as other tools offered through the portal, or leave them out. Manager to decide.
- Severity: Low      - Related: VI-028, VI-018

### VI-039 | Page 15, ¶[0054], Line 6 | 7.1 Overview of the installation
- Theme: Identity, portal & integration
- Category: Missing from document
- Doc says: Users reach the AI through the institution-branded portal 500 (¶[0054]). No other way in is described, and the moot court is not mentioned ("moot" does not appear in the document).
- Code reality: Two more ways in exist. (1) A Service Chat API lets a trusted internal service ask Nexus a question for a Nexus user, under the same account, coin and model rules as the portal; it saves no chat history, and the public web server refuses it (greenai_nexus/apps/api/service_api.py:1-10). (2) Sign-in hand-off to E-Moot Court: Nexus gives a signed-in user a one-minute signed token, which E-moot checks once and turns into its own session (emoot.py:1-12). Moot court use is charged and shown as "E-Moot Court" on the usage page (billing/usage.py:53).
- Why it matters: The document says all use goes through the portal. The product also serves another app (E-moot), and the moot court is not described anywhere.
- Suggested change for doc authors: Add one sentence: trusted institutional apps (such as the moot court app) may use the same governed service through an internal API, under the same account and budget rules. Manager to decide whether moot court is named.
- Severity: Low      - Related: VI-028, VI-018, NF-011


## Review comments (23 December 2026)

A colleague left five comments in the Google Doc (Verification issues tab). Each was checked against the code. The doc and the artifact pages were changed in place; this section records the changes, and the entries above are kept as first written.

- **Wording rule (comment on VI-031):** the shared doc and the pages no longer name OpenRouter, because the provider may change. They say "the outside AI gateway", and the Decisions API (Jev) is "an outside service that analyses each question". This applies to both tabs: 18 places in the doc (NF-001, NF-006, NF-026, VI-009, VI-028, VI-031, VI-035, VI-037). This file keeps the real name, because it is the technical record.
- **VI-031:** Code reality rewritten without OpenRouter, and a broken sentence fixed: only free (included) use sends the no-training rule (included/privacy.py:28-32); paid use sends none (auto_call.py:176-181); an account-level setting would also apply but is not in the code (Unverified).
- **VI-024 (comment: list all 27):** the Code reality now lists all 27 types (PII_Guardrail/config/clients.json:2; greenai_nexus/apps/api/model_router/privacy/settings.py:19-22) and adds that the privacy service's own default masks all 27, while Nexus keeps PERSON, DATE, AMOUNT, URL and IP_ADDRESS by default (settings.py:7, :23), so Nexus's setting decides.
- **VI-012 (comment: please check):** Code reality rewritten without the internal "Batch 3" reference. It now says what can be timed today: each privacy check logs its time (model_router/privacy/protect.py:116-122), the Auto router stores the analysis time with each decision (migrations/058_intelligent_router.sql:75), and the privacy service's guide states 20-40 ms (PII_Guardrail/docs/DEPLOYMENT.md:66) with no kept test results. Team decision replaced (the team chose to drop the promise): Change the document. Remove the "no latency penalty" promise here, and the speed figures that repeat it (¶[0046], ¶[0084], ¶[0089], ¶[0139] and the speed benefit in Claim 50). They describe features that are not in our product, and nothing measures the steps we do have. Table 7 is covered by VI-033.
- **VI-038 and VI-039 (comments: it is implemented, change it), and VI-035 to VI-037 (the team applied the same rule):** all five features are built, so all five are added to the document. New status label: **Add to the document**. The Decision summary group "Missing from the document – manager to decide" is now "Add to the document". The moot court app is described by kind, not by name (product names can change); this file and the review keep the name E-Moot Court.
- VI-035 Team decision: Add to the document. Auto is one of the product's main features and is built. Describe it: an outside service analyses each question for what it needs, and our own code then picks the cheapest model that meets the quality floor for that task, with fallbacks. Table 1 (Line 10) lists complexity-based routing to smaller models as earlier work by others, so the patent firm should word this part so that what is new is clear. Describe the analysing service and the AI gateway in general terms, not by product name.
- VI-036 Team decision: Add to the document. Free use is built and is a main part of our offer. Add it to the budget part: a free allowance for each person with weekly and 5-hour limits, an alert at 80% of the allowance, checks against misuse (same device, same network, throw-away email addresses), and the rule that free use goes only to AI providers that do not keep or train on the data. Leave the exact amounts out of the document, as they can change.
- VI-037 Team decision: Add to the document, as an optional feature. The check is built but switched off by default. Add one sentence: a subject workspace (legal today) can check that each question is on its subject, and either only record the result or refuse an off-subject question before any model is called.
- VI-038 Team decision: Add to the document. These tools are built and offered today. Add one sentence: besides answering questions from institutional sources, the portal offers web search, questions about an uploaded document, reading an image, and making images, speech, video and slides, each charged in GreenAI coins under the same account and budget rules.
- VI-039 Team decision: Add to the document. Both ways in are built. Add one sentence: trusted institutional apps, for example a moot court practice app, can use the same governed service through an internal interface, and a signed-in user can move to such an app with a one-minute sign-in token, under the same account and budget rules. Our app is E-Moot Court; describe the kind of app, not its name, as product names can change.
