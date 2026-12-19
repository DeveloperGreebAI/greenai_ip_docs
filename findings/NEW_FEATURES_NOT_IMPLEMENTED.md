# New features not implemented (NF)

Features the IP specification describes that are not in the code. Entry format: `.claude/plans/00_master_plan.md`, section 5.

## Batch 1 (pages 1–5)

### NF-001 | Page 2, ¶[0002], Line 3 | 1 Field of the invention
- Theme: Hardware / deployment
- Doc says: The invention is a "hardware-anchored managed artificial intelligence operating environment". ¶[0003] item (iii) adds an on-premises inference appliance with hardware accelerators and a hardware security module (HSM), and routing across separate physical internal and external network interfaces.
- Code reality: No hardware layer found. The product runs as software containers on Docker (greenai_nexus/infra/docker/compose.yml:5-181). The team hosts it on rented servers, not on the institution's premises: Hostinger runs greenai_nexus and E-moot; a rented E2E cloud GPU server runs greenai_legal, with its GPU reranker, and PII_Guardrail, which uses only the CPU there (stated by the team on 18 and 19 December 2026, confirmed by the reviewer on 19 December 2026; hosting is not visible in the code, though the PII proxy settings mention an E2E load balancer, PII_Guardrail/deploy/Caddyfile:3). So the product spans two hosting providers: when the PII check is on, each user message travels from the Hostinger server to the E2E server to be masked, and every legal search query goes there too. Its networks are Docker virtual networks, not physical interfaces: the API joins "frontend" (internet access) and "backend" (internal: true) (compose.yml:94, :183-186). Every model answer comes from one external cloud service, OpenRouter (greenai_nexus/apps/api/chat_engine.py:26, :282; included/privacy.py:58). The only GPU use is the legal reranker (greenai_legal/qwen_reranker/compose.reranker.yaml:21-23), which ranks search results and does not write answers; the PII service on the same server does not use the GPU (see the XR for Page 24 below). No HSM, inference appliance or local model runtime was found. Searched: hardware, appliance, on-prem, operating system, hsm, accelerator, gpu, nvidia, vllm, ollama, llama.cpp, tgi, triton in greenai_nexus, greenai_legal, PII_Guardrail and E-moot. The only "on_premises" hit is a sales enquiry option (greenai_nexus/apps/api/billing/inquiries.py:41).
- Why it matters: Independent claims 2 to 6 rest on hardware: a gateway appliance, an inference appliance, an installation with two network interfaces, and accelerators. None of it exists today, so the doc describes a product that has not been built yet. The doc also promises that restricted data never leaves the premises. Today the data sits on rented servers at two outside hosting providers, and prompts go to outside AI providers.
- Suggested change for doc authors: State clearly that the hardware is a planned embodiment, or add the current software-only deployment as an embodiment. Specific parts (appliance 200, interfaces 110 and 120, HSM 240) get their own entries in later batches.
- Severity: High
- XR: Page 2, ¶[0003], Line 4 (item iii) → NF-001
- XR: Page 15, ¶[0052], Line 4 (gateway 100, inference appliance 200, directory store 300 and portal 500 all inside premises boundary 12) → NF-001
- XR: Page 15, ¶[0054], Line 6 (adds: an institutional firewall sends all AI requests to the gateway over the internal network. Today users reach the hosted portal over the internet; such a firewall would be the institution's, not part of the product) → NF-001
- XR: Page 16, ¶[0056], Line 2 (all parts inside premises boundary 12 give an "architectural sovereignty guarantee") → NF-001
- XR: Page 16, ¶[0057], Line 4 (gateway 100 as a dedicated rack-mounted appliance, or a hardware-isolated virtual appliance, with processor 102 and memory 104 split into isolated execution domains) → NF-001
- XR: Page 24, ¶[0089], Line 6 (encoder 142 on the gateway processor complex 102 or a dedicated gateway neural processing unit; adds: the self-hosted PII model runs on our rented E2E cloud server, which has a GPU (stated by the team, 19 December 2026), but the code uses only the CPU: the CPU-only onnxruntime package (PII_Guardrail/requirements.txt:3), CPUExecutionProvider (PII_Guardrail/app/engine.py:40) and no GPU request in PII_Guardrail/docker-compose.yml, unlike the reranker, which does request the GPU (greenai_legal/qwen_reranker/compose.reranker.yaml:20-23)) → NF-001
- XR: Page 34, ¶[0122], Line 6 to Page 35, Line 1 (Figure 1: premises boundary 12, portal 500, gateway 100 with interfaces 110 and 120, directory 300 and appliance 200 inside; external services 400a and 400b outside; labels match the drawing); Page 35, ¶[0123], Line 2 (Figure 2: processor 102, memory 104, crypto module 106, bonded pairs 110a/110b and 120a/120b, egress guard 125; labels match) → NF-001
- XR: Page 43, Claim 1, Lines 5 and 9; Page 43, Claim 2, Line 12; Page 44, Claim 3, Line 3; Page 44, Claim 4, Lines 11-14; Page 45, Claim 6, Line 8 (five of the six independent claims need a gateway appliance 100, an inference appliance 200 with accelerators 210, or both; Claim 5 needs an apparatus with two network interfaces. None exists; today's product is containers on rented servers, as stated by the team) → NF-001
- XR: Page 46, Claim 15, Line 8; Page 47, Claims 22-23, Lines 6-7; Page 48, Claims 27 and 29-35, Lines 1 and 3-9; Page 49, Claim 44, Line 8; Page 50, Claims 48-51, Lines 4-7 (these dependent claims add hardware or kernel detail to the gateway and inference appliances: network namespaces, bonded network cards, accelerators, the HSM, the model runtime and memory handling. None exists, since the product is software containers on rented servers, as stated by the team; details under NF-004, NF-007, NF-008, NF-014, NF-015) → NF-001
- XR: Page 52, Abstract, Line 3 (gateway 100 in an institutional computing installation 10, with an on-premises inference appliance 200 holding accelerators 210 and an HSM 240. None exists: the product is software containers on rented servers, as stated by the team) → NF-001
- Team decision (19 Dec 2026): Under development – on-premises version. The whole product (application, database and AI model) will be installable on an institution's own servers. The hardware described (gateway and inference appliances, separate network ports, HSM) belongs to this version. Authors: keep it, and describe two ways to run the product: hosted on our servers, and installed on the institution's servers.

### NF-002 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Doc says: "A single institution-branded portal exposing approved artificial intelligence applications and multiple model families."
- Code reality: A portal exists, but it carries the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36, help.html:25). There is no setting for an institution's own name, logo or colours. Only workspaces and workspace groups can have a logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3; database.py:771-813). Multiple model families are offered through OpenRouter, which matches the doc. Searched: brand, logo, white label, theme colour, custom domain in greenai_nexus/apps.
- Why it matters: Minor. A buyer reading the doc may expect the portal to show their own brand.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: VI-005
- XR: Page 49, Claim 38, Line 2 (an institution-branded portal 500 with teaching, research and administrative workflows across model families, all requests passing through gateway 100. Adds: every portal request does pass through the Nexus server before it reaches the outside model, which matches in software; the branding and the hardware gateway do not, NF-001, VI-005, VI-028) → NF-002

## Batch 2 (pages 6–10)

### NF-003 | Page 6, ¶[0021], Line 3 | 3 Objects of the invention
- Theme: Retrieval & entitlement
- Doc says: Entitlement is checked "against each candidate passage separately", inside the retrieval path, so a passage the user may not see is removed before any context is built and can never reach a language model. This is core contribution 1 and part of aspects 1, 2, 4 and 5.
- Code reality: Not found. Nexus sends the legal service only the question text and one shared service key: {"query": query} with X-API-Key (greenai_nexus/apps/api/chat_engine.py:660). The service accepts only a query field (greenai_legal/retrieval_api/retrieval_service.py:50-51) and checks one global key (retrieval_service.py:226-245). No user, role or group reaches it, so it cannot judge each passage for a user. The only filter is a court filter taken from the words of the question (retrieval_service.py:135-150, :262), which narrows the topic, not access. Passage payload fields carry no access or sensitivity label (retrieval_service.py:56, LLM_PAYLOAD_FIELDS). The other search type also sends only query, collection and limit (greenai_nexus/apps/api/server.py:2318). Searched: acl, entitle, permission, allowed_roles, principal, user_id, role in greenai_legal and greenai_nexus/apps/api.
- Why it matters: This is the first of the three core contributions and is in independent claims. Today, anyone allowed into a workspace gets every passage of its corpus. The exam-paper example in the doc is not prevented by the code.
- Suggested change for doc authors: Mark per-passage entitlement as a planned embodiment, or build it before filing. If kept, describe how the user's identity reaches the retrieval service.
- Severity: High      - Related: VI-006
- XR: Page 2, ¶[0003], Line 4 (item i) → NF-003
- XR: Page 5, ¶[0017], Line 2 → NF-003
- XR: Page 7, ¶[0028], Line 1 → NF-003
- XR: Page 7, ¶[0029], Line 2 → NF-003
- XR: Page 7, ¶[0031], Line 4 and Page 8, Line 1 (directory store with entitlements to individual passages) → NF-003
- XR: Page 8, ¶[0032], Line 2 → NF-003
- XR: Page 8, ¶[0034], Line 4 → NF-003
- XR: Page 8, ¶[0035], Line 7 → NF-003
- XR: Page 9, Table 2, row "Entitlement granularity", Line 4 → NF-003
- XR: Page 9, ¶[0039], Line 11 → NF-003
- XR: Page 12, ¶[0047], Line 3 (items a and b) → NF-003
- XR: Page 15, ¶[0055], Line 7 (passage-level entitlements held in directory store 300) → NF-003
- XR: Page 17, ¶[0060], Line 2 (stage 130) → NF-003
- XR: Page 18, ¶[0062], Line 1 (passage-level entitlement metadata stored, immutable, with each passage) → NF-003
- XR: Page 19, ¶[0069], Line 8 and Page 20, Line 1 (adds: step 420 checks each passage with evaluator 134 against directory store 300 or cache 136, and logs each exclusion to audit writer 170. Today the legal search is sent the query only, and all returned passages go into the prompt, greenai_nexus/apps/api/server.py:2268-2315) → NF-003
- XR: Page 22, ¶[0081], Line 12 and ¶[0082], Line 13 (adds: evaluator 134 with cache 136 keyed by principal, role-set hash, passage id and policy epoch; deny-overrides for the ACL; ABAC predicate; deny when the directory cannot be reached. None found: searched entitle, deny, abac, policy_epoch, cache in greenai_legal and greenai_nexus/apps/api); Page 23, ¶[0084], Line 3 (concurrent checks over the shortlist); Page 23, ¶[0086], Line 5 to Page 24, Line 1, and Figure 8 (PDF page 8) (adds: the student exam example. The legal collections hold public Indian law only, acts_india, legal_corpus_v1 and legal_corpus_v2, greenai_legal/legal_query_router.py:159-171; a student and a faculty member in the same workspace get the same passages. Figure 8 matches the text: 3 of 10 passages removed, 7 kept); Figure 10 (PDF page 10), boxes 134, 136, 300 → NF-003
- XR: Page 35, ¶[0126], Line 5 (Figure 5, step 520: each passage checked against directory 300 or cache 136 under a fail-closed rule) → NF-003
- XR: Page 36, ¶[0129], Line 4 (Figure 8: three of ten passages wiped by evaluator 134, seven kept; labels match the drawing); Page 37, ¶[0131], Line 2 (Figure 10: evaluator 134 with cache 136 and directory 300); Page 39, ¶[0139], Line 5 (Example 1: a law student's ten candidates are checked one by one and three exam passages removed. Today the legal search returns the same results to everyone who can open the workspace, so exam passages would be kept; the real search keeps 20 passages, not 10, VI-020); Page 40, ¶[0144], Line 5 to Page 41, Line 1 (Example 6: personnel passages stripped for non-HR staff; no such per-passage rule) → NF-003
- XR: Page 43, Claim 1, Line 6 (steps 420/510, 520 and 530); Page 43, Claim 2, Line 14; Page 44, Claim 4, Lines 15-16; Page 45, Claim 5, Line 3; Page 46, Claim 8, Line 1 (each passage checked through a directory store with access lists or attribute rules per passage); Page 42, Table 7, row "Intra-collection passage isolation", Line 7 (no test checks it: searched passage, entitle in test names in greenai_nexus/tests and greenai_legal/tests: none; see VI-033). Claims 1, 2, 4 and 5 all need this step, so none of them describes today's product → NF-003
- XR: Page 46, Claim 9, Line 2 (non-entitled passages dropped from shortlist 133 before context buffer 137); Page 46, Claim 10, Line 3 (entitlement cache 136 keyed by principal, role-set hash, passage id and policy epoch, deny by default. Adds: no cache of any access decision exists; searched cache, ttl, lru in greenai_nexus/apps/api/workspace_access.py and retrieval.py: none); Page 46, Claim 11, Line 4 (checks run at the same time, over the shortlist only. Adds: the only parallel work is the search itself, over up to three collections at once (greenai_legal/retrieval_api/retrieval_service.py:20, :270-284); no access check runs); Page 47, Claim 24, Line 8; Page 49, Claim 40, Line 4 and Claim 43, Line 7 (context built from passages the user is individually entitled to) → NF-003
- XR: Page 52, Abstract, Line 3 (retrieval stage 130 checks the user's entitlement for each candidate passage and discards non-entitled passages before assembly, so they never reach any language model. Search itself exists in the legal service; the per-passage check does not; see VI-006) → NF-003
- Team decision (19 Dec 2026): Not in our product. Each workspace (the legal workspace, or a custom workspace built from an institution's own documents) is searched as a whole for the users who have access to it. The document must change: see VI-006.

### NF-004 | Page 9, ¶[0040], Line 12 | 5.2 First technical contribution
- Theme: Retrieval & entitlement
- Doc says: A denied passage is zeroised in a "shortlist buffer 133" before anything is written to the "context buffer 137". The two buffers live in processes with separate address spaces; buffer 133 uses pinned pages that never go to swap; the overwrite is ordered by a compiler barrier (continues on Page 10, Line 1).
- Code reality: Not found. There is no denial step, so nothing is zeroised. The legal service keeps candidates in ordinary Python lists in one process (greenai_legal/retrieval_api/retrieval_service.py:268-300). Nexus builds the prompt text from returned chunks with string formatting (greenai_nexus/apps/api/retrieval.py:161; chat_engine.py:669-678). Searched: zeroi, memset, mlock, pinned, swap, compiler barrier in all four repos.
- Why it matters: The doc presents this memory handling as a technical effect it relies on. It depends on NF-003, which also does not exist.
- Suggested change for doc authors: Mark as a planned embodiment, or remove the memory-management details until they are built.
- Severity: Medium      - Related: NF-003
- XR: Page 9, Table 2, row "Entitlement granularity", Line 4 (memory overwritten in shortlist buffer 133) → NF-004
- XR: Page 18, ¶[0065], Line 4 (buffers 133 and 137); Page 20, ¶[0069], Line 1 (excluded passages wiped from buffer 133) → NF-004
- XR: Page 23, ¶[0084], Line 3 (exclusion by overwriting the passage in buffer 133); Page 23, ¶[0085], Line 4 (pinned pages, separate address spaces for retrieval and dispatchers 153/154, zeroisation ordered by a compiler barrier); Figure 5 (PDF page 5), steps 510 and 530 → NF-004
- XR: Page 35, ¶[0126], Line 5 and Page 36, Line 1 (Figure 5: step 530 discards and zeroises each non-entitled passage; buffer 133 in pinned pages, in an address space apart from dispatchers 153 and 154) → NF-004
- XR: Page 37, ¶[0131], Line 2 (Figure 10: buffers 133 and 137 in separate address spaces, barrier-ordered overwrite; not labelled in the drawing, VI-032); Page 39, ¶[0139], Line 5 (Example 1: exam passages zeroised in buffer 133 at step 530, never written to buffer 137) → NF-004
- XR: Page 42, Table 7, row "Intra-collection passage isolation", Line 7 (mandatory discard and buffer zeroisation at step 530) → NF-004
- XR: Page 46, Claim 9, Line 2 (discarding and zeroising in shortlist 133); Page 47, Claim 24, Line 8; Page 50, Claim 48, Line 4 (shortlist 133 in pinned pages never written to swap, not mapped into the process that holds interface 120, and overwritten in an order fixed by a compiler barrier. Adds: searched mlock, mlockall, madvise, MAP_LOCKED, memlock in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend: none) → NF-004
- Team decision (19 Dec 2026): Not in our product. Passages are never denied one by one (see NF-003), so there is nothing to wipe from memory. The document must change: remove the details on wiping the shortlist buffer.

### NF-005 | Page 6, ¶[0022], Line 4 | 3 Objects of the invention
- Theme: Classification & PII
- Doc says: A classifier on the gateway gives the assembled context (the retrieved passages put together for this user) a sensitivity classification, restricted or unrestricted, and that classification decides where the request runs. It must also catch passages that are harmless alone but restricted together (¶[0042]).
- Code reality: Not found. No code gives a request or its context a restricted or unrestricted label. The only check on text is the PII Guardrail, which finds personal data (names, phones and similar) in user turns and swaps it for placeholders (greenai_nexus/apps/api/model_router/privacy/protect.py:8-9, :106, :142). Retrieved text is never sent to it (protect.py:8). It runs before retrieval (greenai_nexus/apps/api/server.py:2170-2179, retrieval at :2266-2324). Its result masks text; it never changes the model or the destination. The PII model is a token tagger for personal data, not a sensitivity classifier (PII_Guardrail/app/engine.py:1-21). Searched: classif, restricted, sensitiv, label, aggregate in greenai_nexus/apps/api and PII_Guardrail.
- Why it matters: This is the second core contribution and is in independent claims. Without it, nothing stops restricted retrieved material from going to an outside model.
- Suggested change for doc authors: Mark assembled-context classification as a planned embodiment, or build it. Do not present the PII Guardrail as this classifier: it does a different job.
- Severity: High      - Related: VI-007, VI-008
- XR: Page 2, ¶[0003], Line 4 (item ii) → NF-005
- XR: Page 4, ¶[0016], Line 8 → NF-005
- XR: Page 7, ¶[0028], Line 1 → NF-005
- XR: Page 7, ¶[0029], Line 2 → NF-005
- XR: Page 8, ¶[0031], Line 1 → NF-005
- XR: Page 8, ¶[0032], Line 2 → NF-005
- XR: Page 8, ¶[0034], Line 4 → NF-005
- XR: Page 8, ¶[0036], Line 8 → NF-005
- XR: Page 9, Table 2, row "Target of sensitivity classification", Line 5 → NF-005
- XR: Page 10, ¶[0041], Line 2 → NF-005
- XR: Page 10, ¶[0042], Line 3 → NF-005
- XR: Page 11, ¶[0046], Line 5 and Page 12, Line 1 (adds: the classifier is a lightweight encoder running alongside a deterministic rule engine, with no decoder. The PII Guardrail is one 58M-parameter encoder with no rule engine, PII_Guardrail/app/engine.py:1-5) → NF-005
- XR: Page 12, ¶[0047], Line 3 (item c) → NF-005
- XR: Page 12, ¶[0048], Line 4 (retrieval-induced escalation of sensitivity) → NF-005
- XR: Page 17, ¶[0060], Line 4 (stage 140) → NF-005
- XR: Page 20, ¶[0071], Line 3 (step 440: classify the assembled context, bind an immutable, tamper-checked tag) → NF-005
- XR: Page 17, ¶[0060], Line 7 (admins set sensitivity taxonomy policies through interface 190; no such setting exists, see VI-017) → NF-005
- XR: Page 24, ¶[0087], Line 3; Page 24, ¶[0088], Line 4 and Figure 9 (PDF page 9); Page 25, ¶[0090], Line 3 to Page 26, Line 2 (adds: mosaic escalation, missing or stale tags, and tagged restricted passages. The PII service's only whole-text decision is a plain 'any of these labels' rule: block if any found label is on the client's block list, PII_Guardrail/app/main.py:203-205. Nexus does not use even that: it calls /v1/detect and only masks, greenai_nexus/apps/api/model_router/privacy/client.py:138-142) → NF-005
- XR: Page 26, ¶[0091], Line 3 (encoder 142 and engine 144 work together; the combination exists only in context buffer 137, after retrieval, so a classifier before retrieval or over the stored repository cannot see it) → NF-005
- XR: Page 36, ¶[0127], Line 2 (Figure 6, steps 610-620 on the full assembled context, with the compositional branch); Page 36, ¶[0130], Line 5 to Page 37, Line 1 (Figure 9: prompt-only against assembled-context classification; labels match the drawing); Page 39, ¶[0140], Line 6 to Page 40, Line 1 (Example 2: a harmless faculty prompt pulls in a confidential grant memo and the context is classed restricted. Today only the user's own message goes to the PII service, never retrieved text (greenai_nexus/apps/api/model_router/privacy/__init__.py:22), so this is the prompt-only path that Figure 9 calls a breach; the memo would go to the outside model); Page 40, ¶[0142], Line 3 (Example 4: the same query gives different contexts and classes per user) → NF-005
- XR: Page 41, ¶[0145], Line 2 (Example 7: two passages that are harmless alone become restricted together, and only a check of the assembled context finds it. Adds: no code combines signals across passages; searched aggregat, composit, combin, mosaic, re-identif, quasi in PII_Guardrail/app and greenai_nexus/apps/api/model_router/privacy: none. Today both passages would go to the outside model unchecked, since only the user's message is checked, greenai_nexus/apps/api/model_router/privacy/__init__.py:22); Page 41, ¶[0146], Line 3 (Example 8: the text is classified even when its tags are missing); Page 43, Claim 1, Line 8 (steps 440/620); Page 43, Claim 2, Line 16; Page 44, Claim 4, Line 16; Page 45, Claim 5, Line 5 ("the context so assembled rather than of the request alone") → NF-005
- XR: Page 46, Claim 13, Line 6 and Page 47, Claim 26, Line 10 (classifier 140 as encoder 142 beside engine 144; see NF-021); Page 49, Claim 40, Line 4 (a harmless request that pulls in one restricted passage gets a restricted class, as in Example 2); Page 49, Claim 43, Line 7; Page 49, Claim 45, Line 9 to Page 50, Line 1 (restricted when two or more harmless passages together allow re-identification, aggregation or correlation, as in Example 7; no such logic, see the Page 41 XR above); Page 50, Claim 46, Line 2 (classify the text itself, whatever the passage tags say. Adds: the PII check does read only text and no tags, but only the user's own message, never the assembled context, greenai_nexus/apps/api/model_router/privacy/__init__.py:22) → NF-005
- XR: Page 52, Abstract, Line 3 (classifier 140 classifies the assembled context "rather than of the request alone"; see VI-007, VI-008) → NF-005
- Team decision (19 Dec 2026): Not in our product. There is no automatic classifier: private material is protected by sovereign mode, chosen by the user or set by the administrator for a whole workspace (see NF-006). The document must change: see VI-007 and VI-008.

### NF-006 | Page 6, ¶[0020], Line 2 | 3 Objects of the invention
- Theme: Routing & egress
- Doc says: For each request the system decides which network interface the data may use and on which hardware it runs. A restricted context goes only to an on-premises model through the internal interface; only an unrestricted context may go to an external model service.
- Code reality: Not found. Every model answer goes to one external service, OpenRouter, at a fixed URL (greenai_nexus/apps/api/chat_engine.py:26, :282). No local or on-premises model is ever a destination; no local model runtime exists in any repo (searched vllm, ollama, llama.cpp, text-generation-inference, triton, local model). The model choice (manual list, or Auto router) picks among OpenRouter models by price and quality (greenai_nexus/apps/api/billing/afford.py:1-20; server.py:2338-2386), never by the sensitivity of the data. See VI-009 for the "sovereign" setting that exists.
- Why it matters: Routing by classification is the heart of core contribution 2 and of independent claims. Today all prompts and retrieved text leave for an outside provider.
- Suggested change for doc authors: Mark local-versus-external routing as a planned embodiment, or add the current "all external" setup as a separate embodiment.
- Severity: High      - Related: NF-005, NF-007, NF-008, VI-009
- XR: Page 2, ¶[0003], Line 4 (item iii) → NF-006
- XR: Page 5, ¶[0018], Line 3 → NF-006
- XR: Page 7, ¶[0028], Line 1 → NF-006
- XR: Page 7, ¶[0029], Line 2 (router) → NF-006
- XR: Page 8, ¶[0031], Line 1 → NF-006
- XR: Page 8, ¶[0032], Line 2 → NF-006
- XR: Page 9, ¶[0036], Line 1 → NF-006
- XR: Page 9, Table 2, row "Pipeline ordering", Line 6 (then select the physical interface) → NF-006
- XR: Page 10, ¶[0041], Line 2 → NF-006
- XR: Page 12, ¶[0047], Line 3 (item d) → NF-006
- XR: Page 12, ¶[0048], Line 4 (restricted context kept to interface 110 and appliance 200) → NF-006
- XR: Page 17, ¶[0060], Line 5 (stage 150) → NF-006
- XR: Page 20, ¶[0072], Line 4 (step 450) → NF-006
- XR: Page 20, ¶[0074], Line 6 (step 470: dispatch only through the chosen physical interface) → NF-006
- XR: Page 24, ¶[0088], Line 4 and Figure 9 (PDF page 9) (router 150 sends a restricted context only through interface 110 to appliance 200 and blocks interface 120) → NF-006
- XR: Page 27, ¶[0096], Line 5 to Page 28, Line 1, and Figure 6 (PDF page 6), steps 630-660 (router 150 with intake 151, destination selector 152, internal dispatcher 153 and external dispatcher 154; a restricted or uncertain context goes only to appliance 200 through interface 110; an unrestricted one may go to service 400, or to appliance 200 when it is idle and cheaper. Figure 6 matches the text); Page 29, ¶[0100], Line 3 (no spill-over to an external service when the appliance is busy or under maintenance; adds: the only failover today is between outside models: when the OpenRouter Auto call fails or stalls, one direct call to another OpenRouter model follows, greenai_nexus/apps/api/auto_call.py:240-246, :305-308; billing/afford.py:17. There is no on-premises venue for it to protect) → NF-006
- XR: Page 36, ¶[0127], Line 2 (Figure 6, steps 630-660: branch on the class and bind restricted work to interface 110 and appliance 200; labels match the drawing); Page 39, ¶[0140] to Page 41, ¶[0144] (Examples 2, 3, 4 and 6: restricted contexts run only on appliance 200. Today every example would go to the same outside model through OpenRouter) → NF-006
- XR: Page 41, ¶[0145]-[0147], Lines 2-4 (Examples 7, 8 and 9 keep the request on NIC 110 and appliance 200. Today all three would go to the same outside model through OpenRouter, greenai_nexus/apps/api/chat_engine.py:26, :282); Page 43, Claim 1, Lines 9-10 (steps 450/630 and 640); Page 44, Claim 2, Line 1 (router 150); Page 44, Claim 4, Line 16; Page 45, Claim 5, Line 6 → NF-006
- XR: Page 46, Claim 16, Line 9 and Page 49, Claim 43, Line 7 (a restricted request over budget may switch only to a smaller model on the appliance, never to an external one); Page 49, Claim 40, Line 4 (interface 110 leads to the on-premises appliance, interface 120 to the external service). Today there is one venue, OpenRouter, so this choice cannot arise (greenai_nexus/apps/api/chat_engine.py:26, :282) → NF-006
- XR: Page 52, Abstract, Line 3 (router 150, guided by the classification, sends a restricted context only through interface 110 to appliance 200; see VI-009) → NF-006
- Team decision (19 Dec 2026): Under development. Sovereign mode, chosen by the user for a question or set by the administrator for a whole workspace: the question, the retrieved text, any files and the answer stay on an open-weight AI model we run on our own server. Nothing is sent to an outside AI provider; if our model is unavailable, the request is refused. Authors: describe routing by the chosen mode, not by an automatic classification.

### NF-007 | Page 10, ¶[0043], Line 4 | 5.2 Effects of interface segregation
- Theme: Hardware / deployment
- Doc says: Two separate network interfaces, 110 (internal) and 120 (external). The restricted dispatcher 153 runs in a network namespace that has no interface 120, its sockets are bound to interface 110, the external dispatcher 154 needs a cryptographic clearance token, and an egress guard 125 on interface 120 drops restricted packets (continues on Page 11).
- Code reality: Not found. The deployment is Docker containers. Its two networks are virtual: "frontend" (internet access) and "backend" (internal: true), and the API container joins both (greenai_nexus/infra/docker/compose.yml:94, :183-186). There is no dispatcher split, no clearance token, no interface binding and no egress guard. Searched: netns, namespace, SO_BINDTODEVICE, clearance token, ebpf, nftables, iptables, egress in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend. Hosting is on rented servers (Hostinger, E2E cloud), as stated by the team.
- Why it matters: These parts are what the doc says turn sovereignty from a software rule into a physical fact. They are in aspects 1, 2, 4 and 5 and in the independent claims.
- Suggested change for doc authors: Mark as a planned hardware embodiment. Part of the umbrella hardware gap in NF-001.
- Severity: High      - Related: NF-001, NF-006
- XR: Page 6, ¶[0027], Line 10 → NF-007
- XR: Page 6, ¶[0028], Line 11 (gateway with two interfaces) → NF-007
- XR: Page 7, ¶[0029], Line 2 → NF-007
- XR: Page 7, ¶[0031], Line 4 → NF-007
- XR: Page 8, ¶[0032], Line 2 → NF-007
- XR: Page 8, ¶[0034], Line 4 (processor 102, gateway 100, interface 110) → NF-007
- XR: Page 8, ¶[0035], Line 7 → NF-007
- XR: Page 9, Table 2, row "Sovereignty enforcement mechanism", Line 7 → NF-007
- XR: Page 10, ¶[0041], Line 2 → NF-007
- XR: Page 12, ¶[0047], Line 3 (item d: two physical interfaces, sending blocked on the second) → NF-007
- XR: Page 15, ¶[0053], Line 5 (dual-homed gateway; interface 110 on a VLAN or 10 GbE LAN, interface 120 to the external network) → NF-007
- XR: Page 16, ¶[0057], Line 4 (PCIe passthrough or SR-IOV keeps the interfaces apart) → NF-007
- XR: Page 16, ¶[0058], Line 5 (bonded 10 or 25 GbE pairs 110a/110b and 120a/120b with LACP; separate kernel namespaces or VRFs; IP forwarding off) → NF-007
- XR: Page 16, ¶[0059], Line 6 (adds: egress guard 125 built as an eBPF hook on the NIC 120 transmit queue or a SmartNIC filter; dropped packets raise a high-severity audit event. Searched again for ebpf, nftables, iptables, tc filter, smartnic, sr-iov, pcie in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend: none) → NF-007
- XR: Figure 11 (PDF page 11) (egress inhibitor 155, egress guard 125, socket hook 157, dispatchers 153 and 154; their text is checked in Batch 6) → NF-007
- XR: Page 28, ¶[0097], Lines 2-6 (four layers: a network namespace without interface 120; sockets bound to interface 110 with SO_BINDTODEVICE and mutual TLS pinned to certificate 244 in HSM 240; a signed taint tag on buffer 137 and a fresh, request-bound clearance token that external dispatcher 154 checks; egress guard 125 with a destination allow-list for services 400a and 400b); Page 28, ¶[0098], Lines 7-8 to Page 29, Line 1 (socket hook 157 above the encryption boundary, or kernel TLS; a kernel clearance map keyed by socket cookie, control group or user id, and destination address and port, so the guard works on ciphertext); Page 29, ¶[0099], Line 2 (decision made in kernel space); Figure 11 (PDF page 11), boxes 151-157 (text matches) (adds: searched again for sni, egress, iptables, nftables, ebpf, bpf, sockmap, sk_msg, so_bindtodevice, ktls, cgroup, socket_cookie, netns and clearance in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend: none. The only allow-lists are lists of models a workspace may use (greenai_nexus/apps/api/model_router/auto_router.py:37, :109; database.py:2942), not network destinations. The only certificate pinning is Nexus checking the PII server's certificate (model_router/privacy/client.py:5, :96-100), which is one-way, not mutual TLS) → NF-007
- XR: Page 36, ¶[0127], Line 2 (Figure 6, step 660: a clearance record in the kernel verification map lets egress guard 125 pass packets); Page 37, ¶[0132], Line 3 (Figure 11: dispatchers 153 and 154 in separate OS namespaces, socket hook 157, verification map); Page 37, ¶[0135], Line 6 and Page 38, Line 1 (Figure 14: message 1413 under mutual TLS on interface 110, 1414 under TLS on interface 120 with a clearance token); Page 39, ¶[0139], Line 5 (Example 1: dispatch with a signed clearance token) → NF-007
- XR: Page 41, ¶[0147], Line 4 (Example 9: no clearance token issued for NIC 120); Page 42, Table 7, row "External interface egress of restricted contexts", Line 8 (namespaces, socket binding to NIC 110, signed clearance tokens, egress guard 125; no test checks it: searched egress and clearance as whole words in greenai_nexus/tests, greenai_legal/tests and PII_Guardrail/tests: none; see VI-033); Page 43, Claim 1, Lines 5 and 10 (two interfaces; inhibiting step 650); Page 43, Claim 2, Line 13 and Page 44, Line 1; Page 44, Claim 4, Line 12; Page 45, Claim 5, Lines 2 and 6 → NF-007
- XR: Page 46, Claim 15, Line 8 (network-namespace isolation, socket binding to interface 110, kernel egress guard 125); Page 47, Claim 23, Line 7 (mutual TLS over interface 110); Page 48, Claim 27, Line 1 (interfaces 110 and 120 in separate namespaces with IP forwarding off between them; guard 125 passes only payloads carrying a clearance token. Adds: the one network setting found goes the other way: the legal search container shares its server's own network stack (network_mode: host, greenai_legal/retrieval_api/compose.yaml:9) and listens only on the local address (:13). Searched netns, ip_forward, sysctl, SO_BINDTODEVICE, bpf, network_mode, cap_add in greenai_nexus/infra, PII_Guardrail/docker-compose.yml, PII_Guardrail/deploy and greenai_legal: no other hit); Page 48, Claim 29, Line 3 (bonded pairs 110a-110b and 120a-120b); Page 49, Claims 40-41, Lines 4-5; Page 50, Claim 49, Line 5 (socket hook 157, or a kernel clearance record keyed by socket, process and destination, carrying an expiry, a data limit and a payload digest, as ¶[0098] on Page 28 also says; none, as above) → NF-007
- XR: Page 52, Abstract, Line 3 (first interface 110 on the internal premises network 14, second interface 120 on the external network 16; sending through 120 is inhibited for a restricted context) → NF-007
- Team decision (19 Dec 2026): Under development – on-premises version. Separate network ports and the egress guard apply when the product runs on the institution's own hardware. Authors: keep it.

### NF-008 | Page 6, ¶[0023], Line 5 | 3 Objects of the invention
- Theme: Hardware / deployment
- Doc says: An on-premises inference appliance with hardware accelerators, the institutional knowledge store, an internal-only network interface, and a hardware security module holding keys, model weights and audit records. Aspect 3 (¶[0030]) claims it, with a controller that reports accelerator use to the admission controller.
- Code reality: Not found. No inference appliance, local model runtime, model weights or HSM in any repo (searched vllm, ollama, llama.cpp, triton, hsm, pkcs11, accelerator). The only GPU is the legal reranker, which ranks search results and does not write answers (greenai_legal/qwen_reranker/compose.reranker.yaml:21-23). Nothing reports accelerator use to billing: billing counts coins (see VI-010).
- Why it matters: Aspect 3 is an independent claim. The doc's promise that restricted work runs "without any egress whatever" depends on this appliance.
- Suggested change for doc authors: Mark as a planned embodiment. Part of the umbrella hardware gap in NF-001; Batch 4 will add the appliance details (Fig 3).
- Severity: High      - Related: NF-001, NF-006, NF-009
- XR: Page 7, ¶[0028], Line 1 → NF-008
- XR: Page 7, ¶[0030], Line 3 → NF-008
- XR: Page 7, ¶[0031], Line 4 → NF-008
- XR: Page 8, ¶[0035], Line 7 → NF-008
- XR: Page 10, ¶[0040], Line 1 (accelerators 210, appliance 200) → NF-008
- XR: Page 11, ¶[0045], Line 3 (smaller co-resident models 258b, 258c; telemetry reporter 256; accelerator memory, queue and thermal limits) → NF-008
- XR: Page 12, ¶[0047], Line 3 (item d: appliance with accelerators and HSM) → NF-008
- XR: Page 15, ¶[0053], Line 5 (appliance only on the internal subnet, no default route, air-gapped) → NF-008
- XR: Page 16, ¶[0055], Line 1 (store 220 on the appliance) → NF-008
- XR: Page 17, ¶[0061], Line 9 (accelerators 210a–210d on fabric 212, NVMe store 220, interface 230, HSM 240, controller 250, thermal 260) → NF-008
- XR: Page 18, ¶[0062], Line 1 (store partitions 222, 224 and 226) → NF-008
- XR: Page 18, ¶[0065], Line 5 and Page 19, Lines 1-3 (runtime and hot-swap manager 252 with models 258a about 70B, 258b 14–32B and 258c 7–8B; egress-inhibition verifier 254; telemetry reporter 256. Searched hot swap, kv cache, paged attention, continuous batching in all four repos: none) → NF-008
- XR: Page 19, ¶[0066], Line 4 (thermal and power subsystem 260. Searched nvml, nvidia-smi, thermal, power draw: none) → NF-008
- XR: Page 32, ¶[0112], Line 3 (adds: thermal subsystem 260 reports junction temperature and power draw; near the throttle point the admission controller steps down from 258a, which spans several accelerators, to 258b or 258c on one accelerator, lowers batch concurrency or defers; Claim 53, Page 51, Line 2. Searched thermal, junction, temperature, power draw, nvml, nvidia-smi in all four repos: none); Page 35, ¶[0124], Line 3 (Figure 3 restated; labels match the drawing; see VI-030 for the scrubbing detail) → NF-008
- XR: Page 38, ¶[0136], Line 2 (Figure 15, left branch: step down 258a, 258b, 258c on premises); Page 39, ¶[0140], Line 6 (Example 2: large model 258a on appliance 200 over mutual TLS, reporter 256 reconciles accelerator use); Page 40, ¶[0141], Line 2 (Example 3: 258a at 3.2 units, 258c at 0.9 units, on premises); best-mode appliance specs: NF-026 → NF-008
- XR: Page 43, Claim 1, Line 9 (models 258a-258c on appliance 200 with accelerators 210); Page 44, Claim 3, Lines 3-8 (appliance 200, accelerators 210, store 220, interface 230, and controller 250 that runs restricted requests); Page 44, Claim 4, Line 13; Page 45, Claim 6, Lines 8 and 13 (accelerators 210; consumption measured and reported by controller 250) → NF-008
- XR: Page 46, Claim 16, Line 9 (smaller co-resident models 258b and 258c); Page 47, Claim 18, Line 2 and Page 48, Claim 31, Line 5 (the appliance reports measured accelerator use); Page 47, Claim 22, Line 6 (adds: inference runs wholly in volatile memory of the appliance, the context memory is zeroised when generation ends, and the answer returns only through interface 230; this wording appears only in the claims. No appliance or model runtime exists: answers come from OpenRouter, greenai_nexus/apps/api/chat_engine.py:282); Page 48, Claims 33-34, Lines 7-8 (GPUs, TPUs or NPUs on fabric 212 with co-resident models; hot-swap manager 252, verifier 254, reporter 256); Page 49, Claim 44, Line 8 (predictive load balancing across accelerators 210a-210d, also in ¶[0065]. Adds: searched load balanc, priority queue, heapq, PriorityQueue in greenai_nexus/apps/api: none; the only load balancer mentioned is the E2E one in front of the PII service, PII_Guardrail/deploy/Caddyfile:3, which is not this); Page 50, Claim 50, Line 6 (model staged on the appliance while assembly continues; see NF-023) → NF-008
- XR: Page 51, Claim 53, Line 2 (the appliance receives the junction temperature or power draw of accelerators 210; already named in the Page 32 XR above; checked again, none, see the NF-009 XR for this claim); Page 52, Abstract, Line 3 (appliance 200 with accelerators 210 and HSM 240) → NF-008
- Team decision (19 Dec 2026): Under development. First, an inference engine running an open-weight model on our own GPU server, used by sovereign mode (NF-006); then the same on the institution's own GPU server for the on-premises version. Authors: keep it.

### NF-009 | Page 6, ¶[0024], Line 6 | 3 Objects of the invention
- Theme: Admission control & budgets
- Doc says: Before dispatch, estimate how much accelerator capacity a request will use, compare it with the allocation left for the user's role, and dispatch, downgrade to a cheaper model, or defer. Substitution stays inside the venue the classification allows. Afterwards, reconcile against measured use.
- Code reality: Partly. What exists is a money check, not an accelerator check (see VI-010). Missing: an estimate of accelerator occupancy (GPU time or memory); an allocation per role (coins are per user wallet, greenai_nexus/apps/api/billing/wallet.py:375-392); deferral (a request that cannot be paid is refused with 402, or 409 if another answer is running, greenai_nexus/apps/api/server.py:2469-2477); and a venue limit on substitution (there is only one venue). Searched: defer, queue, Retry-After, gpu, accelerat, kv in greenai_nexus/apps/api/billing, included and server.py; the only Retry-After is for login limits (server.py:1218).
- Why it matters: Pre-dispatch admission is the third core contribution and aspect 6 is an independent claim.
- Suggested change for doc authors: Reword to describe the coin estimate, hold and settle that exist, and mark accelerator occupancy, role allocations and deferral as planned.
- Severity: High      - Related: VI-010, NF-008
- XR: Page 2, ¶[0003], Line 4 (item iv) → NF-009
- XR: Page 5, ¶[0019], Line 4 → NF-009
- XR: Page 7, ¶[0028], Line 1 (in embodiments) → NF-009
- XR: Page 7, ¶[0029], Line 2 (admission controller) → NF-009
- XR: Page 7, ¶[0030], Line 3 (controller reports consumption) → NF-009
- XR: Page 8, ¶[0033], Line 3 → NF-009
- XR: Page 9, ¶[0036], Line 1 → NF-009
- XR: Page 9, Table 2, row "Resource and budget governance", Line 8 → NF-009
- XR: Page 11, ¶[0044], Line 2 → NF-009
- XR: Page 11, ¶[0045], Line 3 (adds: occupancy reserved atomically against a hierarchical ledger and reconciled with measured telemetry; a request over accelerator memory, queue or thermal limits is not placed; deferral to a priority queue; substitution list filtered by classification) → NF-009
- XR: Page 12, ¶[0048], Line 4 and Page 13, Line 1 (admission as a separate aspect; sovereignty-preserving substitution) → NF-009
- XR: Page 17, ¶[0060], Line 6 (stage 160) → NF-009
- XR: Page 20, ¶[0073], Line 5 (step 460) → NF-009
- XR: Page 21, ¶[0075], Line 1 (step 460 is optional; admission picks a model tier only inside the venue set at step 450) → NF-009
- XR: Page 29, ¶[0100], Line 3 (a restricted request is queued or deferred when the appliance is busy; today a request is never queued: it is sent, or refused with 402 or 409); Page 29, ¶[0101], Line 5 (admission controller 160); Page 29, ¶[0102], Line 6 to Page 30, ¶[0106], Line 6 (an occupancy estimate in accelerator bytes and compute-seconds, checked against telemetry 256; see VI-025. Searched kv_cache, n_layers, head_dim, num_key_value_heads, kmem, vram, hbm, accelerator in all four repos: none); Figure 7 (PDF page 7), steps 710-760 (text matches ¶[0102]; step 750 "defer or decline") → NF-009
- XR: Page 31, ¶[0108], Line 3 (also checks accelerator memory and thermal headroom before reserving: none; see VI-010 for the atomic coin hold); Page 31, ¶[0109], Line 7 (adds: step 750 puts the request in a persistent, premises-encrypted priority queue and runs it when load drops or at the next reset, or declines with an allocation-exhausted response; Claim 44, Page 49, Line 8. No queue exists: a request is sent, or refused with 402 or 409, greenai_nexus/apps/api/server.py:2468-2477; the only waiting line found is the legal search service's limit of 2 searches at a time, greenai_legal/retrieval_api/retrieval_service.py:36, :47, :369, which makes searches wait, not model calls); Page 31, ¶[0110], Line 8 to Page 32, Line 1 (three effects: use bounded by reservations, graceful step-down, budget pressure never sends a restricted context out); Page 32, ¶[0113], Line 4 (measured accelerator use from reporter 256 at step 760: none, NF-008) → NF-009
- XR: Page 36, ¶[0128], Line 3 (Figure 7, steps 710-760: occupancy estimate from tier, tokens, output length, KV footprint and queue depth, with temperature and power inputs at 720 and 730; none of these inputs exist, VI-025); Page 38, ¶[0136], Line 2 (Figure 15 restated); Page 40, ¶[0141], Line 2 (Example 3, budget exhaustion. Adds: today, with too few coins, Auto picks a cheaper model or drops web search (needs ROUTER_ENABLED; VI-010), a chosen model gives a shorter answer, and when even the shortest answer cannot be paid the request is refused with a message giving the coins needed and the coins left (greenai_nexus/apps/api/billing/estimate.py:283-289, :476-491; billing/afford.py:15). There is no queue until the next allocation cycle, and the step-down never depends on a classification) → NF-009
- XR: Page 45, Claim 6, Lines 8-13 (estimate occupancy, compare with the role's allocation, reserve atomically, substitute or defer, reconcile with measured use); Page 45, Claim 7, Line 15 (dispatch, substitute or defer); Page 42, Table 7, row "Pre-dispatch budget and accelerator enforcement", Line 9 (see VI-033). Adds: Claim 6 says the remaining allocation is "expressed in units of capacity of the inference accelerators" (Line 10). So the coin hold that exists (VI-010), which ¶[0102] allows for external services, would still fall outside Claim 6 as worded, even if the description is reworded → NF-009
- XR: Page 46, Claim 16, Line 9 and Page 49, Claim 43, Line 7 (substitution for a restricted request limited to on-premises models; deferral without sending the context out); Page 47, Claim 17, Line 1 (occupancy from model size, token lengths, key-value footprint and queue depth; see VI-025); Page 47, Claim 18, Line 2 (atomic reserve, measured use, reconcile; see VI-010); Page 47, Claim 25, Line 9 (dispatch, substitute or defer); Page 48, Claim 31, Line 5; Page 49, Claim 44, Line 8 (deferred requests kept in a premises-encrypted priority queue; allocation updated from measured accelerator use. Adds: searched defer and queue in greenai_nexus/apps/api/billing: the only queue is the email outbox (billing/deals.py:90, :413); a request is still sent or refused, server.py:2468-2477); Page 51, Claim 52, Line 1 (see VI-027) → NF-009
- XR: Page 51, Claim 53, Line 2 (near the throttle point, lower the occupancy treated as available, then switch to a lower-cost model on fewer accelerators or lower the batch concurrency, so the accelerators never shut down from heat; also in ¶[0112], Page 32, Line 3. Checked again: nothing reads temperature or power in any of the four repos (searched thermal, junction, power draw, nvml, nvidia-smi, throttl; the only hits are email-sending and login limits, greenai_nexus/apps/api/notify/transports.py:25 and greenai_nexus/apps/api/migrations/036_login_rate_limits.sql:1); the only switch to a cheaper model is the coin-based Auto mode, off by default (ROUTER_ENABLED, greenai_nexus/apps/api/model_router/config/flags.py:21; server.py:1938; see VI-010); the only batch setting is the legal reranker's batch size, fixed at start-up and never lowered while running (greenai_legal/reranker_service.py:19; greenai_legal/qwen_reranker/compose.reranker.yaml:15 sets 1)) → NF-009
- Team decision (19 Dec 2026): Not in our product as described. The product already checks the budget before each answer, in GreenAI coins. Budgets per role or department, accelerator units and a waiting queue are not planned. The document must change: see VI-010.

### NF-010 | Page 6, ¶[0025], Line 7 | 3 Objects of the invention
- Theme: Audit & cryptography
- Doc says: An auditor should be able to prove, from the record alone, that no restricted assembled context was ever sent on the external interface.
- Code reality: Not found. The audit table exists (greenai_nexus/apps/api/migrations/001_initial.sql:53-61), but it records admin actions such as user created, user imported and coins allocated (greenai_nexus/apps/api/database.py:534, :576, :1301, :3256; accounts/service.py:289; billing/store.py:35). No record holds a classification, a chosen interface or a clearance decision per request. Chat history and usage rows exist, but they do not say whether data was restricted. The legal service logs each query to its own audit log (greenai_legal/retrieval_api/retrieval_service.py:361-381), but not who asked. Searched: audit_events inserts in greenai_nexus/apps/api.
- Why it matters: Without such a record, nobody can show after the fact that restricted data stayed inside.
- Suggested change for doc authors: Mark the egress audit record as planned, or describe the audit records that exist today.
- Severity: Medium      - Related: NF-006, VI-011
- XR: Page 11, ¶[0043], Line 1 (auditor shows from the signed chain that no restricted context left on interface 120) → NF-010
- XR: Page 16, ¶[0059], Line 6 (dropped packets raise a high-severity audit event); Page 20, ¶[0069], Line 1 (each excluded passage logged) → NF-010
- XR: Page 29, ¶[0099], Line 2 (a non-transmission attestation, saying whether a clearance record was issued and whether guard 125 dropped any packet, written to audit log 170); Page 27, ¶[0095], Line 3 (the audit record carries the class and the id of the passage that triggered it) → NF-010
- XR: Page 33, Table 6, row "routing_and_egress_proof", Line 10 (interface used and egress guard attestation in each record; see NF-025) → NF-010
- XR: Page 39, ¶[0140], Line 6 to Page 40, Line 1 (Example 2: the signed audit record carries a non-transmission attestation for interface 120) → NF-010
- XR: Page 42, Table 7, row "Ex-post verifiability", Line 10 (no test or record shows this; see VI-033); Page 44, Claim 3, Line 9 (a signed record that the context ran on the accelerators and was not sent elsewhere) → NF-010
- XR: Page 47, Claim 20, Line 4 (each decision, the interface chosen and the egress check recorded, so that it can be shown no restricted context left on interface 120); Page 48, Claim 28, Line 2 (audit writer 170 records each decision, class, route and admission outcome) → NF-010

### NF-011 | Page 6, ¶[0026], Line 8 | 3 Objects of the invention
- Theme: Identity, portal & integration
- Doc says: The environment "integrates with the identity provider and the knowledge repositories" the institution already runs.
- Code reality: Not found. No LDAP, Active Directory, SAML or OpenID Connect sign-in in any repo, and no connector to existing repositories such as SharePoint, Google Drive, Moodle, Confluence or OneDrive. Accounts are local to Nexus. The one sign-in link between products is Nexus's own token for E-moot (JWT HS256, greenai_nexus/apps/api/emoot.py:10, :62; E-moot/backend/app/integrations/nexus/entry_token.py:4), which is not an institutional identity provider. Knowledge comes only from search services set on a workspace (greenai_nexus/apps/api/database.py:1844-1846). Searched: ldap, saml, oidc, openid, active directory, sharepoint, moodle, google drive, confluence, onedrive in greenai_nexus/apps, greenai_legal, PII_Guardrail and E-moot/backend.
- Why it matters: Institutions will expect single sign-on with their own accounts. The doc's role and directory claims (aspect 4) also depend on it.
- Suggested change for doc authors: Mark identity-provider and repository integration as planned. Batch 3 (¶[0054]-[0055]) adds the details.
- Severity: Medium
- XR: Page 16, ¶[0055], Line 1 (adds: identity provider 600 named as LDAP, Active Directory, SAML 2.0 or OpenID Connect, synced to directory store 300; sources 700: learning management system 710, research repositories 720, administrative databases 730, exam archives 740. Searched again for ldap, saml, oidc, openid, oauth, active directory, scim, keycloak: the only OAuth is E-moot's Google Meet sign-in for meetings, E-moot/backend/app/integrations/google_meet/token_provider.py:1) → NF-011
- XR: Page 19, ¶[0068], Line 7 (step 410 sign-in against identity provider 600; see VI-018) → NF-011
- XR: Page 33, ¶[0117], Line 14 (adds: adapters for LDAPv3, Kerberos or Active Directory, SAML 2.0 and OIDC mirror role changes within minutes and raise a policy epoch, so old rights are revoked at passage level. None of these adapters exist. There is no policy epoch; the nearest is that the user record is read again on every request, so an admin's move of a user in the organisation tree applies at the next request (greenai_nexus/apps/api/server.py:1856-1859), and session_version signs a user out everywhere, but only on password change or account closure (greenai_nexus/apps/api/migrations/037_session_version.sql:1-3; accounts/service.py:580, :624)) → NF-011
- XR: Page 37, ¶[0134], Line 5 (Figure 13: identity provider 600 syncs with directory store 300; labels match the drawing); Page 38, ¶[0137], Line 8 to Page 39, Line 1 (best mode: replicated in-memory LDAP and attribute-based policy engine synced by SAML 2.0 or OIDC, with passage lookups under 5 ms; none exists, so the 5 ms figure cannot be checked: Unverified) → NF-011
- XR: Page 46, Claim 10, Line 3 (policy epoch raised whenever entitlements change in directory 300; none, see the Page 33 XR above); Page 48, Claim 36, Line 10 (directory 300 synced with identity provider 600 over LDAP, Active Directory, SAML or OIDC); Page 49, Claim 37, Line 1 (sources 710-740) → NF-011

## Batch 3 (pages 11–15)

### NF-012 | Page 16, ¶[0055], Line 1 | 7.1 Overview of the installation
- Theme: Retrieval & entitlement
- Doc says: Knowledge collections (exam papers, rubrics, syllabi, research data, HR files, policies) are taken in from the institution's sources 700 through "a secure on-premises ingestion pipeline 750" into store 220 on the inference appliance. (¶[0055] starts on Page 15, Line 7.)
- Code reality: Not found. No repo has code that takes in documents, splits them into passages or writes them to the search index. The legal service only reads a Qdrant collection that is already loaded: there is no ingest, upsert or create_collection call in greenai_legal/retrieval_api/retrieval_service.py or the retrieval scripts. Its deploy bundle leaves out data, snapshots and Qdrant storage on purpose (greenai_legal/build_legal_nexus_bundle.sh:7-21). Nexus does not take in documents either: a workspace only stores the address of an outside search service (greenai_nexus/apps/api/database.py:1844-1847, :1877-1885). How the legal corpus was loaded is not in these repos. Hosting is off premises (E2E cloud for greenai_legal, stated by the team). Searched: ingest, upsert, create_collection, snapshot, chunk, embed in greenai_legal and greenai_nexus/apps/api.
- Why it matters: The per-passage access labels the doc relies on (NF-003) would have to be attached when documents are taken in. With no pipeline in the code, nothing creates them.
- Suggested change for doc authors: Mark the ingestion pipeline as planned, or describe how the corpus is loaded today.
- Severity: Medium      - Related: NF-003, NF-011, NF-008
- XR: Page 22, ¶[0080], Line 2 (each passage is taken in by pipeline 750 as its own unit with an immutable metadata header; see NF-019) → NF-012
- XR: Page 33, ¶[0118], Line 15 to Page 34, Line 1 (adds: continuous ingestion from sources 710-740, OCR for scans in Indic and English scripts, passages of 250 to 600 tokens with overlap, ACL and ABAC labels inherited from folder permissions, embeddings computed on premises. None found. The only OCR-like step is for PDFs a user attaches in chat: OpenRouter's file parser reads them before the model sees them, outside our servers (greenai_nexus/apps/api/limits.py:21-25). Searched ocr, tesseract, easyocr, paddleocr, ingest, chunk, embed in all four repos) → NF-012
- XR: Page 37, ¶[0134], Line 5 (Figure 13: sources 710 LMS, 720 research, 730 admin and 740 exams feed ingestion pipeline 750 into store 220; labels match the drawing) → NF-012
- XR: Page 41, ¶[0146], Line 3 (Example 8: a passage from a scanned archive, read by OCR through pipeline 750, whose paper confidentiality marking was lost. Adds: no OCR or ingestion code exists, as above) → NF-012
- XR: Page 47, Claim 19, Line 3 (collections of exam papers, grading rubrics, course materials, unpublished research data, grant memos, administrative records and policies. Adds: no product holds such collections. Searched exam paper, examination, rubric, grant memo in greenai_nexus/apps, greenai_legal, PII_Guardrail/app and E-moot/backend/app: hits only in E-moot, where the memorial rubric is a list of marking criteria for human moot-court judges (E-moot/backend/app/constants/memorial_scoring.py:1-8), not a searchable collection; the legal collections hold public Indian law only, NF-003); Page 49, Claim 37, Line 1 (on-premises pipeline 750 from sources 710-740, splitting documents into passages and keeping passage-level entitlement data without stopping live use) → NF-012

### NF-013 | Page 11, ¶[0043], Line 1 | 5.2 Effects of interface segregation
- Theme: Audit & cryptography
- Doc says: Each entitlement decision, classification, interface choice and egress-guard attestation is written to "the hash-chained audit log 170" and signed with audit key 246 held in the HSM 240, so an auditor can check the signed chain alone.
- Code reality: Not found. No audit log in any repo is hash-chained or signed. The Nexus audit_events table is a plain table: id, actor, event type, target, metadata, time (greenai_nexus/apps/api/migrations/001_initial.sql:53-61). The legal service writes audit lines as JSON to the container log (greenai_legal/retrieval_api/retrieval_service.py:170-178). The nearest feature is in E-moot: its audit table is append-only, because the database takes away update, delete and truncate rights (E-moot/backend/migrations/versions/20261020_0003_identity_tables.py:318-330). That stops changes, but there is no chain or signature an outsider could check. There is no HSM (NF-008). Searched: prev_hash, hash_chain, chain_hash, previous_hash, entry_hash, and sign or hmac near audit, in all four repos.
- Why it matters: The doc's "verifiability" effect, and the auditor in Figure 13, rely on a signed chain. Without it, an auditor has to trust the operator's database.
- Suggested change for doc authors: Mark the hash-chained, signed log as planned. The E-moot append-only table could be described as a simpler embodiment.
- Severity: Medium      - Related: NF-010, NF-008
- XR: Page 17, ¶[0060], Line 7 (audit writer 170 with cryptographically chained logs of every check) → NF-013
- XR: Page 18, ¶[0063], Line 2 (signing key 246 signs attestation receipts; see NF-014) → NF-013
- XR: Page 20, ¶[0074], Line 6 (final HSM-signed transaction record) → NF-013
- XR: Page 22, ¶[0082], Line 13 to Page 23, Line 1 (each exclusion is logged to audit writer 170 with passage id, hashed principal and reason code, never the passage text; adds: no exclusion events exist. The legal service's own log keeps the full query and, by default, the full text of returned passages, greenai_legal/retrieval_api/retrieval_service.py:37, :360-381; see VI-022) → NF-013
- XR: Page 29, ¶[0099], Line 2 (attestation signed under HSM key 246); Page 27, ¶[0095], Line 3 (the record is sealed after the subclass is written) → NF-013
- XR: Page 33, ¶[0114], Line 2 (HSM 240 joined with audit writer 170 for verifiable proof); Page 33, ¶[0116], Line 4 (append-only, hash-chained store; each record holds the digest of the one before; restricted records signed with key 246; see NF-025 for the Table 6 fields) → NF-013
- XR: Page 37, ¶[0134], Line 5 (Figure 13: external auditors verify HSM-signed logs from audit store 170); Page 38, ¶[0135], Line 1 (Figure 14, message 1418: record signed under key 246); Page 39, ¶[0140], Line 6 (Example 2: HSM 240 signs the audit receipt) → NF-013
- XR: Page 42, Table 7, row "Ex-post verifiability", Line 10 (hash-chained records signed under key 246); Page 44, Claim 3, Line 9 (signing a record of execution and non-transmission) → NF-013
- XR: Page 47, Claim 20, Line 4 (hash-chained, tamper-evident log 170 signed with key 246 in HSM 240); Page 48, Claim 28, Line 2 (hash-chained audit store) → NF-013

## Batch 4 (pages 16–20)

### NF-014 | Page 18, ¶[0063], Line 2 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Hardware / deployment
- Doc says: A hardware security module 240 (for example a FIPS 140-3 Level 3 card) keeps, inside hardware, a root key 242, mutual-TLS keys and certificates 244 for every internal session with the gateway, an audit-log signing key 246, and keys 248 that unlock the encrypted model weights 224 and the encrypted knowledge partition 222. The gateway has its own crypto module 106, a TPM 2.0 chip or HSM link holding its mutual-TLS key (¶[0057], Page 16, Line 4). The store 220 is encrypted at rest (¶[0062], Page 18, Line 1). Claim 3 names the HSM (Page 44, Line 7).
- Code reality: Not found. No HSM, TPM, PKCS#11 or key-management service in any repo (searched hsm, pkcs11, fips, kms, tpm in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend: no real hits). Keys are secrets in environment variables: API keys that admins enter are encrypted with Fernet, using a key made from CREDENTIAL_ENCRYPTION_KEY (greenai_nexus/apps/api/server.py:501-506; greenai_nexus/.env.example:3-5), and session cookies are signed with SESSION_SECRET (server.py:1816-1830). No mutual TLS between services: Nexus calls the legal search with an API key (server.py:2268-2281; greenai_legal/retrieval_api/retrieval_service.py:351), and the PII client can pin the PII server's certificate, which checks the server only, not the client (greenai_nexus/apps/api/model_router/privacy/client.py:5, :96-100). There are no model weights to encrypt (NF-008). Encryption at rest of the search index or database: none set in the code; whether the hosting disks are encrypted is not visible (Unverified).
- Why it matters: Claim 3 requires the HSM, and the doc's signed audit receipts, encrypted model weights and encrypted knowledge store all depend on it.
- Suggested change for doc authors: Mark the HSM, the gateway crypto module and the key set 242–248 as a planned hardware embodiment. Optionally describe today's software key handling as a simpler embodiment.
- Severity: High      - Related: NF-008, NF-013, NF-001
- XR: Page 33, ¶[0115], Line 3 (adds: mutual TLS with short-lived session keys and hardware-bound certificates on every gateway-appliance link; weights 224 and partitions 222 envelope-encrypted under key 242; periodic Merkle-tree check of stored passage hashes; Claims 23, 30 and 32, Page 47, Line 7 and Page 48, Lines 4 and 6. None found. Inside the Nexus stack, traffic between containers is plain HTTP: Nginx to the API (greenai_nexus/infra/docker/nginx.conf:90) and the Service Chat API at http://api:3000 (nginx.conf:170); TLS for users ends at a shared host Nginx in front of the stack (greenai_nexus/infra/docker/compose.yml:1-2). The legal search address in the example settings is plain HTTP (greenai_nexus/.env.example:65); two links run from Hostinger to the E2E server: the PII service is set up for HTTPS behind host Nginx with its own certificate, which Nexus can pin (PII_Guardrail/deploy/nginx-pii-guardrail-ip.conf:1, :10-14; greenai_nexus/.env.example:122), a check of the server only; whether the legal search link uses TLS is not visible in the code (Unverified). Searched mtls, client_cert, ssl_verify_client, cert_reqs, merkle in all four repos: none; the only certificate code is the PII server pin, which checks the server only) → NF-014
- XR: Page 44, Claim 3, Lines 7 and 9 (HSM 240 with keys 242-248, used to authenticate the session with gateway 100, unwrap encrypted weights 224 into accelerator memory, or sign the attestation record) → NF-014
- XR: Page 47, Claim 23, Line 7 (mutually authenticated encrypted session between module 106 and HSM 240; a session that fails authentication is refused, never sent another way); Page 48, Claims 30 and 32, Lines 4 and 6 (as above); Page 48, Claim 35, Line 9 (store 220 encrypted at rest under HSM-held keys and checked continuously against passage content hashes; no passage has a content hash, NF-019); Page 50, Claim 50, Line 6 (weights 224 unwrapped for staging). Adds, on the legal search link: a comment in the legal service's compose file says an HTTPS gateway on its server is the public entry point (greenai_legal/retrieval_api/compose.yaml:10-12), but no such gateway configuration is in the repo, and the example legal address is plain HTTP to a local host name (greenai_nexus/.env.example:65); the live address is in the server's own .env, which was not opened, so whether that link uses TLS stays Unverified → NF-014
- XR: Page 52, Abstract, Line 3 (HSM 240 in appliance 200) → NF-014
- Team decision (19 Dec 2026): Under development – on-premises version. Authors: keep it, and allow "a hardware security module or an equivalent key store", so a software or cloud key store also fits.

### NF-015 | Page 18, ¶[0065], Line 4 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Hardware / deployment
- Doc says: A namespaced allocator 253 gives each restricted request key-value cache pages in accelerator memory under a key made of the principal, their role set and the policy epoch. Pages are never shared across keys, and each page is overwritten before reuse, so no trace of one person's restricted context reaches another person's request. Claim 51 claims it (Page 50, Line 7).
- Code reality: Not found. There is no local model runtime, so there is no key-value cache to manage: every answer comes from OpenRouter (greenai_nexus/apps/api/chat_engine.py:26, :282). Searched: hot swap, kv cache, paged attention, continuous batching, namespace in greenai_nexus/apps, greenai_legal, PII_Guardrail and E-moot/backend: none.
- Why it matters: This is the doc's answer to leakage between users inside shared accelerator memory. It is a separate dependent claim (Claim 51).
- Suggested change for doc authors: Mark as a planned embodiment of the inference appliance.
- Severity: Medium      - Related: NF-008, NF-004
- XR: Page 50, Claim 50, Line 6 (key-value cache pages pre-allocated for an estimated length); Page 50, Claim 51, Line 7 (as above; Figure 3 does not show the scrubbing, VI-030) → NF-015

### NF-016 | Page 17, ¶[0060], Line 7 | 7.2 Gateway appliance (Figure 2), stage 6
- Theme: Audit & cryptography
- Doc says: A monitoring instrumentation engine 180 records operational latency, throughput, cache hit ratios and accelerator queue metrics. Claim 28 includes it (Page 48, Line 2).
- Code reality: Not found. No metrics system in any repo (searched prometheus, opentelemetry, otel, statsd, /metrics, cache_hit, hit_ratio in greenai_nexus/apps/api, greenai_nexus/infra, greenai_legal, PII_Guardrail/app and E-moot/backend/app: none). Some timings exist but are not a monitoring engine: router decision rows keep the latency of the Jev routing call (greenai_nexus/apps/api/migrations/058_intelligent_router.sql:75; 060_router_topic_checks.sql:25), a chat keeps its start time to manage its deadline (server.py:1875; chat_engine.py:258-265), and the PII service times each call (PII_Guardrail/app/main.py:243-253). No throughput, cache-hit or accelerator-queue figures.
- Why it matters: The doc's latency targets (VI-012) and its accelerator-aware admission both need these measurements.
- Suggested change for doc authors: Mark the monitoring engine as planned, or describe the timings that are stored today.
- Severity: Medium      - Related: VI-012, NF-009
- XR: Page 48, Claim 28, Line 2 (monitoring engine 180 records latency, throughput and entitlement-decision statistics; none, and there are no entitlement decisions to count, NF-003) → NF-016

## Batch 5 (pages 21–25)

### NF-017 | Page 21, ¶[0077], Line 4 | 7.5 Retrieval, hybrid index search engine 132 (Figures 5, 10)
- Theme: Retrieval & entitlement
- Doc says: A query embedding generator 131 turns the question into a dense multilingual vector (¶[0076], Line 3). Search engine 132 then queries a dense nearest-neighbour index 132a (HNSW or IVF-PQ, for English and Indic documents) and a BM25 lexical index 132b, and a reciprocal rank fusion combiner 132c merges both lists into shortlist buffer 133.
- Code reality: Only the lexical half exists. The legal service builds a BM25 sparse vector with the English-only Qdrant/bm25 model (greenai_legal/sparse_bm25_retrieve.py:66-81, language="english" at :73) and queries only the "sparse" vector (:113). On the request path no dense query vector is made, no nearest-neighbour search runs and no rank fusion happens (greenai_legal/retrieval_api/retrieval_service.py:257-300). A script option mentions "stored dense and sparse vectors" (sparse_bm25_retrieve.py:50), so the collections may hold dense vectors, but no code queries them. Searched: dense, hnsw, ivf, rrf, reciprocal, fusion, hybrid, embedding, cosine in greenai_legal and greenai_nexus/apps/api.
- Why it matters: Search by meaning and support for Indian languages are part of the claimed retrieval stage. English keyword-only search misses passages worded differently or written in regional languages.
- Suggested change for doc authors: Describe the search as BM25 keyword search with reranking (see VI-020), and mark dense and hybrid search as planned.
- Severity: Medium      - Related: VI-020, VI-015
- XR: Figure 5 (PDF page 5), step 510 → NF-017
- XR: Figure 10 (PDF page 10), boxes 131, 132a, 132b, 132c → NF-017
- XR: Page 35, ¶[0126], Line 5 (Figure 5, step 510: query embeddings and a hybrid shortlist) → NF-017
- XR: Page 37, ¶[0131], Line 2 (Figure 10: embedding generator 131, vector index 132a, lexical index 132b, combiner 132c; labels match the drawing); Page 38, ¶[0137], Line 7 (best mode: hybrid HNSW and BM25 indexes 226; only BM25 exists) → NF-017
- XR: Page 46, Claim 9, Line 2 (hybrid index 132: nearest-neighbour vector index 132a plus lexical index 132b; only the lexical BM25 half exists) → NF-017
- Team decision (19 Dec 2026): Under development. Meaning-based search (dense retrieval) will be added beside today's keyword search, and the two result lists merged. Authors: keep it in the document.

### NF-018 | Page 21, ¶[0079], Line 6 | 7.5 Retrieval, bounded iterative refill
- Theme: Retrieval & entitlement
- Doc says: When the entitlement check removes too many candidates, the search runs again at a greater depth, in proportion to the share removed, until enough allowed passages are found or a depth or time limit is reached (continues on Page 22, Line 1). Figures 5 and 10 show this "refill" loop.
- Code reality: Not found. The legal service runs one search per collection with a fixed limit (CANDIDATE_COUNT, default 100; greenai_legal/retrieval_api/retrieval_service.py:33, :270-283), keeps the top 100 after deduplication (:300) and returns the top 20 after reranking (:34, :317). There is no second pass and no exclusion ratio, because no passage is ever removed for access (NF-003). Searched: refill, exclusion, ratio, retry, max_rounds, fetch_depth in greenai_legal and greenai_nexus/apps/api.
- Why it matters: The refill is how the doc keeps answers good for users with limited rights. It depends on the per-passage check (NF-003), which does not exist either.
- Suggested change for doc authors: Mark the bounded refill as a planned embodiment.
- Severity: Medium      - Related: NF-003
- XR: Figure 5 (PDF page 5), step 520 "refill" → NF-018
- XR: Figure 10 (PDF page 10), "refill" arrow → NF-018
- XR: Page 36, ¶[0126], Line 1 (Figure 5 refill path, ended by a ceiling and a latency budget; see VI-030) → NF-018
- XR: Page 37, ¶[0131], Line 2 (Figure 10, refill path back to search engine 132) → NF-018
- XR: Page 50, Claim 47, Line 3 (share of excluded candidates measured; the store searched again at a greater depth until the target count, a depth ceiling or a time budget is reached; Figure 5 does not label the ceiling or the budget, VI-030) → NF-018
- Team decision (19 Dec 2026): Not in our product. There is no per-passage access check, so the search is never repeated to replace removed passages. The document must change: remove the refill loop, including from Figures 5 and 10.

### NF-019 | Page 22, ¶[0080], Table 4, Line 3 | 7.5 Table 4, passage metadata schema
- Theme: Retrieval & entitlement
- Doc says: Every stored passage carries an immutable metadata header with eight fields: passage_id (UUID), collection_id and document_id, entitlement_acl (grants and explicit denies), abac_predicate (policy rule such as role, department and embargo date), sensitivity_hint (for example EXAM_BANK, HR_PII), policy_epoch (version counter), content_hash (SHA-256) and retention_class (Lines 4-11).
- Code reality: Checked field by field against the code that reads passages (the stored data itself is not in the repos). Found: (1) passage id: deduplication uses payload chunk_id or the Qdrant point id (greenai_legal/routed_sparse_retrieve.py:36-38); whether it is a UUID cannot be told from the code. (2) Collection and document: the collection is the Qdrant collection name (acts_india, legal_corpus_v1, legal_corpus_v2; greenai_legal/legal_query_router.py:159-171), and the document is described by title, act number, case number and source URL (greenai_legal/retrieval_api/retrieval_service.py:56-95, :104-107); there is no separate document_id field. Missing: entitlement_acl, abac_predicate, sensitivity_hint, policy_epoch, content_hash and retention_class. None is read or written anywhere. The only filter fields are court and court_type, which narrow the topic, not access (retrieval_service.py:135-150, :262). Searched: acl, abac, entitle, sensitivity, policy_epoch, sha256, content_hash, retention, embargo in greenai_legal and greenai_nexus/apps/api; the only content_hash is for the model catalogue (greenai_nexus/apps/api/model_router/catalog/snapshot.py:81).
- Why it matters: Six of the eight fields are missing, including every access and sensitivity field. These are what per-passage entitlement (NF-003) and the classifier's provenance signal (NF-021) would read.
- Suggested change for doc authors: Mark the schema as planned, or describe the fields that exist today (passage id, collection, legal metadata).
- Severity: Medium      - Related: NF-003, NF-012, NF-021
- XR: Page 41, ¶[0146], Line 3 (Example 8: a passage with no sensitivity_hint. Adds: no passage has any sensitivity field, so the legal service has no default for a missing one; searched provenance, missing, default, sensitiv, hint in greenai_legal/retrieval_api/retrieval_service.py: the only hits are a JSON formatting default (:177) and the API-key check (:227-241)); Page 46, Claim 8, Line 1 (access lists or attribute rules mapped to individual passages) → NF-019
- XR: Page 48, Claim 35, Line 9 (passage content hashes for integrity checks; there is no content_hash field); Page 50, Claim 46, Line 2 (passage tags absent, stale, or set on the whole document instead of the passage; no passage has any sensitivity tag today) → NF-019
- Team decision (19 Dec 2026): Not in our product. Passages carry no access or sensitivity labels. The document must change: describe the fields that exist (a passage id, the collection, and legal details such as title, court, case number and source link).

### NF-020 | Page 23, ¶[0083], Line 2 | 7.5 Context assembly, step 550
- Theme: Retrieval & entitlement
- Doc says: Assembler 135 removes near-duplicate passages "via cosine-similarity thresholding" and truncates the passages "to fit the target token budget (for example, 4,000 to 16,000 context tokens)".
- Code reality: Not found in this form. Deduplication removes only exact repeats with the same chunk_id or point id (greenai_legal/routed_sparse_retrieve.py:36-54, called at greenai_legal/retrieval_api/retrieval_service.py:297); near-duplicates with different ids stay. Passages are cut by count, not by tokens: the top 20 in the legal service (retrieval_service.py:34, :317), then the workspace limit in Nexus (greenai_nexus/apps/api/chat_engine.py:665-666). No token count is taken. Searched: cosine, similarity, near_dup, token_budget, max_context, tiktoken in greenai_legal and greenai_nexus/apps/api.
- Why it matters: These are concrete steps of the claimed assembly. A count limit can overfill or underuse the model's context when passages differ in length.
- Suggested change for doc authors: Describe deduplication and the limit as they are (exact repeats, fixed count), or mark the cosine and token-budget steps as planned.
- Severity: Medium      - Related: VI-021, VI-008
- XR: Figure 5 (PDF page 5), step 550 → NF-020
- XR: Page 35, ¶[0126], Line 5 (Figure 5, step 550: re-rank, deduplicate, token-budget truncation) → NF-020

### NF-021 | Page 25, ¶[0089], Line 1 | 7.6 Classifier 140: rule engine 144 and fail-closed gate 146 (Figure 11)
- Theme: Classification & PII
- Doc says: Beside the encoder, a deterministic rule engine 144 checks (a) the sensitivity_hint and retention_class tags of each passage and (b) pattern detectors: regular expressions, checksummed national and student ID detectors, financial account detectors, watermark headers and domain word lists. Gate 146 combines both "according to a strict conservative lattice": restricted if any tag or rule fires, if the encoder's restricted score passes a threshold, or on low confidence, timeout or fault; unrestricted only with a confident clearance (Line 2).
- Code reality: Not found. There is no rule engine. The PII Guardrail finds ID numbers (Aadhaar, PAN, bank account, IFSC and others) only as labels of its encoder model (greenai_nexus/apps/api/model_router/privacy/settings.py:20-21; PII_Guardrail/config/clients.json:8-9), not with regular expressions or checksums: the service code has no pattern detectors (PII_Guardrail/app/engine.py, app/main.py). That model is self-hosted: the open CobuildX-AI/cbx-indic-pii-extractor-58M files are downloaded once at build time, pinned to one revision, and baked into our own Docker image (PII_Guardrail/Dockerfile:3-16); it uses only the CPU, not the server's GPU, inside our own PII service containers (PII_Guardrail/requirements.txt:3; PII_Guardrail/app/engine.py:40; PII_Guardrail/docker-compose.yml:11-44). No outside AI service is called. There are no passage tags to read (NF-019). There is no aggregator: the model picks one tag per token by argmax and gives no probability or confidence (PII_Guardrail/app/engine.py:56), so there is no score to compare with a threshold. Refusing on timeout or fault exists only as an option of the PII check, off by default (VI-011). Searched: regex, re.compile, rule, pattern, checksum, luhn, verhoeff, watermark, lexicon, threshold, confidence in PII_Guardrail/app and greenai_nexus/apps/api/model_router.
- Why it matters: The doc presents the rule engine as the deterministic floor that catches tagged restricted material without relying on the model. Without it, every decision would rest on one model.
- Suggested change for doc authors: Mark the rule engine 144 and gate 146 as planned.
- Severity: Medium      - Related: NF-005, NF-019, VI-011, VI-023
- XR: Figure 11 (PDF page 11), boxes 144 and 146 → NF-021
- XR: Page 26, ¶[0090], Line 2 (item 3: a tagged restricted passage is caught by engine 144) → NF-021
- XR: Page 26, ¶[0091], Line 3 (engine 144 is the deterministic floor over the metadata); Page 27, ¶[0095], Line 3 (engine 144 resolves the Table 5 subclass after routing) → NF-021
- XR: Page 36, ¶[0127], Line 2 (Figure 6, step 620: encoder 142 and rule and provenance engine 144 through gate 146); Page 37, ¶[0132], Line 3 (Figure 11, classifier blocks; labels match the drawing); Page 41, ¶[0144], Line 1 (Example 6: the deterministic personal-data detectors in engine 144 and encoder 142 both flag personnel data) → NF-021
- XR: Page 41, ¶[0145]-[0147], Lines 2-4 (Examples 7-9: engine 144 finds no tag, and encoder 142 with gate 146 decides; in Example 9 a confidence below the threshold gives a fail-closed restricted class. Adds: the PII model gives no confidence score at all, as it picks one tag per token by argmax (PII_Guardrail/app/engine.py:56), so there is nothing to compare with a threshold); Page 42, Table 7, row "Assembled-context classification latency", Line 5 (encoder 142 running beside engine 144) → NF-021
- XR: Page 46, Claim 13, Line 6 and Page 47, Claim 26, Line 10 (encoder 142 running beside engine 144; gate 146 gives restricted if either engine flags, or if confidence is below a set threshold. Adds: the PII model gives no confidence, as it picks one tag per token by argmax, PII_Guardrail/app/engine.py:56); Page 49, Claim 41, Line 5 (uncertainty or a classifier fault fails closed) → NF-021
- Team decision (19 Dec 2026): Not in our product. There is no automatic classifier, so no rule engine or gate decides where a request goes; sovereign mode does (see NF-006). The document must change.

## Batch 6 (pages 26–30)

### NF-022 | Page 26, ¶[0092], Table 5, Line 4 | 7.6 Table 5, sensitivity taxonomy and routing permissions
- Theme: Classification & PII
- Doc says: Table 5 (Lines 5-12) defines seven classification labels and maps each to a network interface: RESTRICTED_EXAMINATION, RESTRICTED_PII, RESTRICTED_RESEARCH, RESTRICTED_ADMIN, RESTRICTED_COMPOSITIONAL and RESTRICTED_FAIL_CLOSED may use the first NIC 110 only, with NIC 120 "hard inhibited"; UNRESTRICTED may use NIC 120 or NIC 110, "permitted with clearance token". Claim 12 claims a taxonomy with restricted and unrestricted classes (Page 46, Line 5).
- Code reality: Not found. None of the seven labels appears in any repo (searched RESTRICTED_, UNRESTRICTED, EXAMINATION, clearance, sensitivity in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend). The only "restricted" flags are unrelated: a switch on a model allow-list (greenai_nexus/apps/api/database.py:3089-3094) and the Google Meet access type in E-moot (E-moot/backend/app/constants/meet.py:37). No request is given a class, and no class picks an interface: there is one route, to OpenRouter (NF-006). There is no clearance token (NF-007). The nearest real label set is the PII Guardrail's 27 personal-data types, which are not sensitivity classes (see VI-024).
- Why it matters: The taxonomy is how the doc turns a classification into a routing rule, and Claim 12 claims it. Without it, the doc's examples (exam papers, research data, HR files) have nothing to map to.
- Suggested change for doc authors: Mark the taxonomy as planned, or present it clearly as an example that an institution would configure.
- Severity: Medium      - Related: NF-005, NF-006, NF-007, VI-024
- XR: Page 39, ¶[0139] to Page 41, ¶[0144] (Examples 1-6 use the classes unrestricted (Example 1), restricted research (Examples 2, 3 and 4) and restricted personal data (Example 6); none exists) → NF-022
- XR: Page 41, ¶[0145], Line 2 (Example 7: the compositional restricted class of Table 5); Page 41, ¶[0147], Line 4 (Example 9: the fail-closed restricted class) → NF-022
- XR: Page 46, Claim 12, Line 5 (as above: restricted for exam material, personal data, unpublished research or confidential administrative records); Page 48, Claim 27, Line 1 (clearance token for unrestricted contexts); Page 49, Claim 45, Line 9 (the compositional class); Page 50, Claim 49, Line 5 (a clearance record written only for an unrestricted class) → NF-022
- Team decision (19 Dec 2026): Not in our product. There are no sensitivity classes. The document must change: replace Table 5 with the two modes that decide where a request goes: standard (outside AI providers allowed) and sovereign (our own model only).

### NF-023 | Page 26, ¶[0093], Line 13 | 7.6 Streaming classification, early pinning and speculative staging (Figure 11)
- Theme: Classification & PII
- Doc says: In a streaming mode, the classifier keeps a running class that can only go up as passages arrive. As soon as one passage makes the context restricted, the route is locked to the first interface 110, the appliance connection pool is warmed, and later deep-scan passes are skipped (continues on Page 27, Line 1). While assembly finishes, the gateway tells hot-swap manager 252 to stage the model: unwrap the weights under key 248, pin them in accelerator memory, pre-allocate key-value cache pages and open the mutual-TLS session; the staging is released if the request is not sent or a smaller model is substituted (¶[0094], Page 27, Line 2). The router acts on the binary result at once; engine 144 resolves the Table 5 subclass later and writes it to the audit record before the record is sealed (¶[0095], Page 27, Line 3). Claim 14 claims the streaming mode (Page 46, Line 7).
- Code reality: Not found. Passages are not classified at all (NF-005), so there is nothing to stream, lock or stage. The PII check runs once over the user turns, before retrieval (greenai_nexus/apps/api/server.py:2170-2179; model_router/privacy/protect.py:142). The only "streaming" in the privacy code puts real values back into the answer while it streams to the user (greenai_nexus/apps/api/model_router/privacy/restore.py:1; protect.py:67-68), and the only "pinning" is of the PII server's certificate (model_router/privacy/client.py:5, :96-100); neither is this feature. There is no appliance, model weights, hot-swap manager or key-value cache to stage (NF-008, NF-014, NF-015), and no audit record that is sealed (NF-013). Figure 11 shows box 252 "staging on 200", but no running class or early lock. Searched: stream, incremental, pin, early, monoton, lattice, stage, warm, prewarm, speculat in greenai_nexus/apps/api/model_router/privacy, greenai_nexus/apps/api/chat_engine.py and PII_Guardrail/app; hot swap and kv cache in all four repos.
- Why it matters: Claim 14 claims this mode, and the doc relies on it to cut latency. It depends on the classifier (NF-005) and the appliance (NF-008), which do not exist either.
- Suggested change for doc authors: Mark the streaming mode, early pinning and speculative staging as planned. Optionally show the running class and the early lock in Figure 11, which shows only the staging box today.
- Severity: Medium      - Related: NF-005, NF-008, NF-015, NF-013
- XR: Figure 11 (PDF page 11), box 252 "staging on 200" → NF-023
- XR: Page 37, ¶[0132], Line 3 (Figure 11: streaming early-pinning signal and speculative staging to manager 252; the drawing labels only "STAGING ON 200", VI-032); Page 38, ¶[0136], Line 2 (Figure 15: release or reassignment of an allocation staged for a displaced model) → NF-023
- XR: Page 46, Claim 14, Line 7 (as above); Page 50, Claim 50, Line 6 (once dispatch is locked to interface 110, the model is staged while assembly continues: weights unwrapped, key-value pages pre-allocated, transport session opened) → NF-023
- Team decision (19 Dec 2026): Not in our product. Passages are not classified while they arrive, and no model is pre-loaded early. The document must change: remove the streaming mode, including from Figure 11.

## Batch 7 (pages 31–35)

### NF-024 | Page 30, ¶[0107], Line 7 | 7.8 Hierarchical allocation ledger (Figure 12)
- Theme: Admission control & budgets
- Doc says: The admission controller keeps one strongly consistent ledger with four tiers: institution, department or school, role (faculty, researcher, student, administrator, leader) and individual. Each tier has a hard ceiling, an optional soft-quota alert (for example at 80 per cent, sent through governance interface 190), a priority class for queueing and a reset schedule (daily, weekly, monthly or per academic term) (continues on Page 31, Line 1). The allocation left for a user is the smallest headroom across the four tiers: Arem = min(Ainst, Adept, Arole, Aprin) (Page 31, Line 2). Claim 42 claims the four-tier ledger (Page 49, Line 6).
- Code reality: Not found in this form. Coins move down the organisation tree ahead of time: an admin grants coins from a node to a child node or to an account, and an account grant goes straight into that user's wallet (greenai_nexus/apps/api/database.py:3168-3184; migrations/011_node_credit_budgets.sql:1-3). When a request comes in, the hold checks only that one wallet (greenai_nexus/apps/api/billing/wallet.py:375-413). No node pool, department or role is checked or charged at request time, so there is no min() across tiers. There is no role tier (roles are free-text names on nodes; VI-004), no priority class (there is no queue; NF-009), and no reset schedule per tier (paid plan coins expire at the end of their plan period, wallet.py:218). What exists instead is in VI-026. Searched: min(, node_credit, allocation, department, role, quota, priority_class, reset in greenai_nexus/apps/api/billing, included, database.py and server.py.
- Why it matters: Claim 42 claims this ledger. Today a department or role ceiling cannot stop one user's spending; only the user's own balance can.
- Suggested change for doc authors: Mark the four-tier ledger as planned, or describe the current model (coins handed down the tree in advance, then one wallet per user) as an embodiment.
- Severity: Medium      - Related: VI-026, NF-009, VI-010, VI-013
- XR: Figure 12 (PDF page 12): institution, department, role and principal tree, "soft-quota watermark, alert only" and "hard ceiling, pre-dispatch, enforced" (labels match the text) → NF-024
- XR: Page 37, ¶[0133], Line 4 (Figure 12 restated; adds the reconciliation feed from telemetry reporter 256, which the drawing does not label, VI-032) → NF-024
- XR: Page 45, Claim 6, Line 10 and Claim 7, Line 15 (allocation tied to the role of the requesting principal; there is no role tier, and the hold checks one user's wallet) → NF-024
- XR: Page 49, Claim 42, Line 6 (as above; adds a periodic reset and an optional soft-quota alert per tier, see VI-026); Page 49, Claim 44, Line 8 (allocation updated from measured accelerator use) → NF-024
- Team decision (19 Dec 2026): Not in our product. Budgets are GreenAI coins per user; there are no institution, department or role budget levels. The document must change: describe the coin wallet and the free-use limits (see VI-026).

### NF-025 | Page 33, ¶[0116], Table 6, Line 5 | 7.9 Table 6, audit record fields
- Theme: Audit & cryptography
- Doc says: Each audit record holds seven field groups (Lines 6-12): request_uuid and utc_ts (time synced to the HSM); principal_hash and role_id (pseudonymised user, department, roles); retrieval_summary (candidate count, entitled count, excluded passage ids and deny codes, never passage text); context_classification (class, encoder confidence, rule-trigger bitmask, fail-closed flag); routing_and_egress_proof (NIC 110 or NIC 120, target model, egress guard 125 attestation); admission_accounting (estimated cost, remaining allocation, outcome admit, substitute or defer, actual use); chain_hash and hsm_sig (signature by HSM key 246).
- Code reality: No single audit record per request exists (NF-010). Checked field by field against the per-request rows Nexus does keep. Partly found: (1) request id and time: the usage row has the provider's generation id and a database time (greenai_nexus/apps/api/migrations/001_initial.sql:41-49; 008_credit_dashboard.sql:7); the legal service makes its own request id (greenai_legal/retrieval_api/retrieval_service.py:356-357), but the two are not linked, and the time is the server clock, not an HSM. (2) principal: rows hold the plain user id (001_initial.sql:43; 058_intelligent_router.sql:64), not a pseudonym; role and node are on the user record, not on the row. (5) routing: the model used is stored (model_usage.model, 001_initial.sql:45; router_decisions primary_model and served_model, 058_intelligent_router.sql:80, :85, written only when the router is on); there is no interface field and no egress attestation. (6) admission: the coin hold keeps the estimate, its status and the coins settled (migrations/066_coins.sql:42-57), the usage row keeps the coins debited (081_billing_correctness.sql:11), unpaid costs are kept as losses (066_coins.sql:66-74), and whether Auto used a lighter option is in the hold's estimate (billing/estimate.py:538-543). The remaining allocation and a "defer" outcome are not stored. Missing: (3) retrieval_summary: no candidate or exclusion counts, since nothing is excluded (NF-003); the legal log keeps result_count, but also the full query and, by default, the returned passages (retrieval_service.py:361-381; VI-022); (4) context_classification: none (NF-005); (7) chain_hash and hsm_sig: none (NF-013, NF-014). Also, unlike "without raw text", the usage row stores the user's message text (migrations/053_turn_level_history_and_usage.sql:4). E-moot's append-only audit table keeps actor, event, details and IP address, not these fields (E-moot/backend/app/modules/audit/models.py:46-57). Searched: request_uuid, principal_hash, retrieval_summary, classification, egress, chain_hash, hsm_sig in all four repos.
- Why it matters: Table 6 is what would let an auditor check each request. Four of the seven groups have a partial match today (id and time, user, model used, coin accounting); the retrieval, classification and signature groups are missing.
- Suggested change for doc authors: Mark the Table 6 record as planned, or list the fields stored today (usage row, router decision, coin hold).
- Severity: Medium      - Related: NF-013, NF-010, NF-005, VI-022
- XR: Page 47, Claim 20, Line 4 (each per-passage decision, classification, interface, egress check and admission outcome recorded; four of the seven Table 6 groups are partly stored today) → NF-025

## Batch 8 (pages 36–40)

### NF-026 | Page 38, ¶[0137], Line 6 | 8.1 Best-mode hardware and software configuration
- Theme: Hardware / deployment
- Doc says: The preferred setup for a large university, serving thousands of users at once (Page 38, Lines 5-8 and Page 39, Lines 1-2): gateway 100 as a 2U security-hardened rack server with two x86-64 or ARM64 processors, 128 GB ECC RAM, a TPM 2.0 module 106 and two separate dual-port 10 GbE cards (NIC 110 on internal VLAN 14, NIC 120 on the DMZ link 16), running containerised microservices in kernel network namespaces with an eBPF egress guard 125; appliance 200 with four 80 GB accelerators 210a-210d on a peer-to-peer fabric 212, a FIPS 140-3 PCIe HSM 240, an NVMe RAID-10 store 220 holding encrypted collections 222, model weights 224 and hybrid HNSW and BM25 indexes 226, a 25 GbE or 10 GbE internal-only interface 230, and three open-weight models (large 258a, medium 258b, compact 258c) kept loaded; directory store 300 as a replicated LDAP and attribute-based policy engine synced by SAML 2.0 or OIDC; external services 400a (frontier tier) and 400b (economy tier).
- Code reality: The product is software only. Two items match: the services do run as containers (greenai_nexus/infra/docker/compose.yml:5-181), and a BM25 keyword index exists (NF-017). Not found: every hardware item (rack server, processors, ECC RAM, TPM, 10/25 GbE cards, VLAN, DMZ link, accelerators, fabric, HSM, NVMe RAID-10, interface 230; NF-001, NF-008, NF-014); kernel namespaces and the eBPF egress guard (NF-007); the HNSW vector index (NF-017); loaded open-weight answer models (all answers come from outside models through OpenRouter, greenai_nexus/apps/api/chat_engine.py:26; NF-008); the LDAP directory with SAML or OIDC (NF-011). Today's deployment, as stated by the team: rented servers at Hostinger and E2E cloud; the only GPU in use is on the E2E server, for the legal reranker (greenai_legal/qwen_reranker/compose.reranker.yaml:21-23); the PII service runs on the same E2E server but uses only the CPU (PII_Guardrail/requirements.txt:3; PII_Guardrail/app/engine.py:40). The doc names no model products, so there is no model-name mismatch. The "thousands of users at once" figure was not checked (Unverified). Searched: tpm, ebpf, bpf, vlan, raid, nvme, fips, hnsw, gbe, ecc in greenai_nexus, greenai_legal, PII_Guardrail and E-moot/backend: no real hit (the only match, "raid" inside "afraid", is unrelated).
- Why it matters: The best-mode section should describe how the invention is actually carried out. What it describes is a planned on-premises build; the product today runs as containers on rented servers and uses outside AI models. The legal weight of this is out of scope.
- Suggested change for doc authors: Keep this as a planned embodiment, and add today's setup (containers on rented servers, outside models through OpenRouter, a self-hosted ranking model and PII model on a GPU server) as an embodiment too.
- Severity: Medium      - Related: NF-001, NF-007, NF-008, NF-014, NF-011, NF-017
- Team decision (19 Dec 2026): Under development – on-premises version. This hardware list describes the on-premises version (see NF-001). Authors: keep it, and add today's hosted setup as a second version: the product on rented servers, outside AI models, and our own ranking and personal-data models on a GPU server.

### NF-027 | Page 40, ¶[0143], Line 4 | 8.2 Example 5, embargoed past examination papers
- Theme: Retrieval & entitlement
- Doc says: Past exam papers carry embargo times in the past and are open to students; this year's drafts carry future embargo rules limited to faculty examiners. Per-passage rules admit the released papers and leave out the drafts, and access switches by itself at the release time without re-indexing: the policy epoch counter clears the affected entries of cache 136, so no index rebuild and no break in live inference is needed. Figure 8 (¶[0129], Page 36, Line 4) also calls the exam bank "embargoed".
- Code reality: Not found. No passage carries a release time or embargo rule (NF-019: no abac_predicate field), no rule is checked per passage (NF-003), and there is no policy epoch or entitlement cache 136. There is no exam-revision workflow either (VI-028). The only time-based access is for whole workspaces: a paid workspace allocation has a start and an end instant in India time, with the statuses upcoming, active and ended (greenai_nexus/apps/api/workspace_access.py:1-7, :19, :40-47; migrations/070). That opens or closes a whole workspace for an organisation unit, not single documents. Searched: embargo, valid_from, valid_until, release_at, available_from, publish_at, not_before, epoch in all four repos; the only hits are invoice and order validity dates (greenai_nexus/apps/api/billing/deals.py:398; migrations/072_institution_billing.sql:18), payment dates (billing/bank.py:75) and time arithmetic.
- Why it matters: Time-based release is a mechanism of its own, not just a metadata field. Today single documents cannot be released at a set time; only a whole workspace can be opened or closed by date.
- Suggested change for doc authors: Mark time-based passage release as planned, or present it as a future embodiment of the attribute rule in Table 4.
- Severity: Medium      - Related: NF-019, NF-003, VI-006, VI-028
- Team decision (19 Dec 2026): Not in our product. Single documents are not released at a set time; only a whole workspace can be opened or closed by date. The document must change: remove or reword Example 5.

## Batch 9 (pages 41–45)

No new NF entries: every feature on these pages was already filed. XR lines were added under NF-001, NF-003, NF-004, NF-005, NF-006, NF-007, NF-008, NF-009, NF-010, NF-012, NF-013, NF-014, NF-019, NF-021, NF-022, NF-024.

## Batch 10 (pages 46–50)

No new NF entries: every feature in Claims 9-52 was already filed (Claim 52 sits on Page 51, Line 1). XR lines were added under NF-001, NF-002, NF-003, NF-004, NF-005, NF-006, NF-007, NF-008, NF-009, NF-010, NF-011, NF-012, NF-013, NF-014, NF-015, NF-016, NF-017, NF-018, NF-019, NF-021, NF-022, NF-023, NF-024, NF-025.

## Batch 11 (pages 51–52)

No new NF entries: Claim 53 (Page 51, Line 2) and the abstract (Page 52, Line 3) describe only features already filed. XR lines were added under NF-001, NF-003, NF-005, NF-006, NF-007, NF-008, NF-009 and NF-014.
- Claim 53 (switching to a smaller model, or fewer requests at once, when the accelerators run hot or draw too much power): checked again in all four repos. Nothing reads temperature or power. Details are in the NF-009 XR.
- Abstract, word count: the body (Page 52, Line 3) has 133 words, and the title (Line 2) has 11 more, so 144 in all. Numerals such as "(100)" count as words. The plan names 150 words as the usual Indian practice; whether the abstract complies is for the patent agent.
- Abstract, content: every element is also in the body and the claims. Its numerals 10, 14, 16, 100, 110, 120, 130, 140, 150, 200, 210, 220 and 240 match Table 3 (Page 14). It names two of the three core ideas, passage-level entitlement and classification-driven routing, and leaves out pre-dispatch admission control. Saying less than the body is not a defect, so nothing was filed.
- Signature block (Page 52, Lines 5-11): the placeholders were already merged into VI-001 in Batch 1.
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

The team decided on each High entry; the decision is the last line of the entry ("Team decision"). It replaces any earlier "Suggested change" on the same entry. Statuses:
- **Build**: the team will build it; the document keeps it as part of the invention. It stays "not implemented" in this review until the code exists and is checked.
- **Build, on-premises version**: applies when the product is installed on an institution's own servers and hardware; the document keeps it.
- **Not planned**: the document must change; the change is described under the VI entry named in the decision.

Decided: NF-001, NF-007, NF-014 (Build, on-premises version); NF-006, NF-008 (Build); NF-003, NF-005, NF-009 (Not planned). Medium and Low entries are not decided yet.

## Team decisions: new labels and Medium, part 1 (19 December 2026)

At the user's request the NF labels were renamed, so the manager sees clearly what we build and what is not ours:
- **Under development** (was "Build"): we will build it; the document keeps it as part of the invention. This review still counts it as not implemented until the code exists and is checked; then it is marked "Built (checked)".
- **Under development – on-premises version** (was "Build, on-premises version"): built for institutions that install the product on their own servers and hardware.
- **Not in our product** (was "Not planned"): not a feature of our app; the document must change, as the named VI entry says.

The High decision lines above were renamed to these labels. Medium, part 1 decided: NF-017 (Under development); NF-026 (Under development – on-premises version); NF-004, NF-018, NF-019, NF-021, NF-022, NF-023, NF-024, NF-027 (Not in our product). Medium, part 2 (NF-010, NF-011, NF-012, NF-013, NF-015, NF-016, NF-020, NF-025) and the Low entries are not decided yet.
