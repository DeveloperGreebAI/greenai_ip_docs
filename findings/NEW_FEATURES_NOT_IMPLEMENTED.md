# New features not implemented (NF)

Features the IP specification describes that are not in the code. Entry format: `.claude/plans/00_master_plan.md`, section 5.

## Batch 1 (pages 1–5)

### NF-001 | Page 2, ¶[0002], Line 3 | 1 Field of the invention
- Theme: Hardware / deployment
- Doc says: The invention is a "hardware-anchored managed artificial intelligence operating environment". ¶[0003] item (iii) adds an on-premises inference appliance with hardware accelerators and a hardware security module (HSM), and routing across separate physical internal and external network interfaces.
- Code reality: No hardware layer found. The product runs as software containers on Docker (greenai_nexus/infra/docker/compose.yml:5-181). The team hosts it on rented servers, not on the institution's premises: Hostinger runs greenai_nexus, PII_Guardrail and E-moot, and E2E cloud runs greenai_legal, including its GPU reranker (stated by the team on 18 December 2026; hosting is not visible in the code). Its networks are Docker virtual networks, not physical interfaces: the API joins "frontend" (internet access) and "backend" (internal: true) (compose.yml:94, :183-186). Every model answer comes from one external cloud service, OpenRouter (greenai_nexus/apps/api/chat_engine.py:26, :282; included/privacy.py:58). The only GPU use is the legal reranker (greenai_legal/qwen_reranker/compose.reranker.yaml:21-23), which ranks search results and does not write answers. No HSM, inference appliance or local model runtime was found. Searched: hardware, appliance, on-prem, operating system, hsm, accelerator, gpu, nvidia, vllm, ollama, llama.cpp, tgi, triton in greenai_nexus, greenai_legal, PII_Guardrail and E-moot. The only "on_premises" hit is a sales enquiry option (greenai_nexus/apps/api/billing/inquiries.py:41).
- Why it matters: Independent claims 2 to 6 rest on hardware: a gateway appliance, an inference appliance, an installation with two network interfaces, and accelerators. None of it exists today, so the doc describes a product that has not been built yet. The doc also promises that restricted data never leaves the premises. Today the data sits on outside hosting servers, and prompts go to outside AI providers.
- Suggested change for doc authors: State clearly that the hardware is a planned embodiment, or add the current software-only deployment as an embodiment. Specific parts (appliance 200, interfaces 110 and 120, HSM 240) get their own entries in later batches.
- Severity: High
- XR: Page 2, ¶[0003], Line 4 (item iii) → NF-001
- XR: Page 15, ¶[0052], Line 4 (gateway 100, inference appliance 200, directory store 300 and portal 500 all inside premises boundary 12) → NF-001
- XR: Page 15, ¶[0054], Line 6 (adds: an institutional firewall sends all AI requests to the gateway over the internal network. Today users reach the hosted portal over the internet; such a firewall would be the institution's, not part of the product) → NF-001

### NF-002 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Doc says: "A single institution-branded portal exposing approved artificial intelligence applications and multiple model families."
- Code reality: A portal exists, but it carries the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36, help.html:25). There is no setting for an institution's own name, logo or colours. Only workspaces and workspace groups can have a logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3; database.py:771-813). Multiple model families are offered through OpenRouter, which matches the doc. Searched: brand, logo, white label, theme colour, custom domain in greenai_nexus/apps.
- Why it matters: Minor. A buyer reading the doc may expect the portal to show their own brand.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: VI-005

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

### NF-004 | Page 9, ¶[0040], Line 12 | 5.2 First technical contribution
- Theme: Retrieval & entitlement
- Doc says: A denied passage is zeroised in a "shortlist buffer 133" before anything is written to the "context buffer 137". The two buffers live in processes with separate address spaces; buffer 133 uses pinned pages that never go to swap; the overwrite is ordered by a compiler barrier (continues on Page 10, Line 1).
- Code reality: Not found. There is no denial step, so nothing is zeroised. The legal service keeps candidates in ordinary Python lists in one process (greenai_legal/retrieval_api/retrieval_service.py:268-300). Nexus builds the prompt text from returned chunks with string formatting (greenai_nexus/apps/api/retrieval.py:161; chat_engine.py:669-678). Searched: zeroi, memset, mlock, pinned, swap, compiler barrier in all four repos.
- Why it matters: The doc presents this memory handling as a technical effect it relies on. It depends on NF-003, which also does not exist.
- Suggested change for doc authors: Mark as a planned embodiment, or remove the memory-management details until they are built.
- Severity: Medium      - Related: NF-003
- XR: Page 9, Table 2, row "Entitlement granularity", Line 4 (memory overwritten in shortlist buffer 133) → NF-004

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

### NF-010 | Page 6, ¶[0025], Line 7 | 3 Objects of the invention
- Theme: Audit & cryptography
- Doc says: An auditor should be able to prove, from the record alone, that no restricted assembled context was ever sent on the external interface.
- Code reality: Not found. The audit table exists (greenai_nexus/apps/api/migrations/001_initial.sql:53-61), but it records admin actions such as user created, user imported and coins allocated (greenai_nexus/apps/api/database.py:534, :576, :1301, :3256; accounts/service.py:289; billing/store.py:35). No record holds a classification, a chosen interface or a clearance decision per request. Chat history and usage rows exist, but they do not say whether data was restricted. The legal service logs each query to its own audit log (greenai_legal/retrieval_api/retrieval_service.py:361-381), but not who asked. Searched: audit_events inserts in greenai_nexus/apps/api.
- Why it matters: Without such a record, nobody can show after the fact that restricted data stayed inside.
- Suggested change for doc authors: Mark the egress audit record as planned, or describe the audit records that exist today.
- Severity: Medium      - Related: NF-006, VI-011
- XR: Page 11, ¶[0043], Line 1 (auditor shows from the signed chain that no restricted context left on interface 120) → NF-010

### NF-011 | Page 6, ¶[0026], Line 8 | 3 Objects of the invention
- Theme: Identity, portal & integration
- Doc says: The environment "integrates with the identity provider and the knowledge repositories" the institution already runs.
- Code reality: Not found. No LDAP, Active Directory, SAML or OpenID Connect sign-in in any repo, and no connector to existing repositories such as SharePoint, Google Drive, Moodle, Confluence or OneDrive. Accounts are local to Nexus. The one sign-in link between products is Nexus's own token for E-moot (JWT HS256, greenai_nexus/apps/api/emoot.py:10, :62; E-moot/backend/app/integrations/nexus/entry_token.py:4), which is not an institutional identity provider. Knowledge comes only from search services set on a workspace (greenai_nexus/apps/api/database.py:1844-1846). Searched: ldap, saml, oidc, openid, active directory, sharepoint, moodle, google drive, confluence, onedrive in greenai_nexus/apps, greenai_legal, PII_Guardrail and E-moot/backend.
- Why it matters: Institutions will expect single sign-on with their own accounts. The doc's role and directory claims (aspect 4) also depend on it.
- Suggested change for doc authors: Mark identity-provider and repository integration as planned. Batch 3 (¶[0054]-[0055]) adds the details.
- Severity: Medium
- XR: Page 16, ¶[0055], Line 1 (adds: identity provider 600 named as LDAP, Active Directory, SAML 2.0 or OpenID Connect, synced to directory store 300; sources 700: learning management system 710, research repositories 720, administrative databases 730, exam archives 740. Searched again for ldap, saml, oidc, openid, oauth, active directory, scim, keycloak: the only OAuth is E-moot's Google Meet sign-in for meetings, E-moot/backend/app/integrations/google_meet/token_provider.py:1) → NF-011

## Batch 3 (pages 11–15)

### NF-012 | Page 16, ¶[0055], Line 1 | 7.1 Overview of the installation
- Theme: Retrieval & entitlement
- Doc says: Knowledge collections (exam papers, rubrics, syllabi, research data, HR files, policies) are taken in from the institution's sources 700 through "a secure on-premises ingestion pipeline 750" into store 220 on the inference appliance. (¶[0055] starts on Page 15, Line 7.)
- Code reality: Not found. No repo has code that takes in documents, splits them into passages or writes them to the search index. The legal service only reads a Qdrant collection that is already loaded: there is no ingest, upsert or create_collection call in greenai_legal/retrieval_api/retrieval_service.py or the retrieval scripts. Its deploy bundle leaves out data, snapshots and Qdrant storage on purpose (greenai_legal/build_legal_nexus_bundle.sh:7-21). Nexus does not take in documents either: a workspace only stores the address of an outside search service (greenai_nexus/apps/api/database.py:1844-1847, :1877-1885). How the legal corpus was loaded is not in these repos. Hosting is off premises (E2E cloud for greenai_legal, stated by the team). Searched: ingest, upsert, create_collection, snapshot, chunk, embed in greenai_legal and greenai_nexus/apps/api.
- Why it matters: The per-passage access labels the doc relies on (NF-003) would have to be attached when documents are taken in. With no pipeline in the code, nothing creates them.
- Suggested change for doc authors: Mark the ingestion pipeline as planned, or describe how the corpus is loaded today.
- Severity: Medium      - Related: NF-003, NF-011, NF-008

### NF-013 | Page 11, ¶[0043], Line 1 | 5.2 Effects of interface segregation
- Theme: Audit & cryptography
- Doc says: Each entitlement decision, classification, interface choice and egress-guard attestation is written to "the hash-chained audit log 170" and signed with audit key 246 held in the HSM 240, so an auditor can check the signed chain alone.
- Code reality: Not found. No audit log in any repo is hash-chained or signed. The Nexus audit_events table is a plain table: id, actor, event type, target, metadata, time (greenai_nexus/apps/api/migrations/001_initial.sql:53-61). The legal service writes audit lines as JSON to the container log (greenai_legal/retrieval_api/retrieval_service.py:170-178). The nearest feature is in E-moot: its audit table is append-only, because the database takes away update, delete and truncate rights (E-moot/backend/migrations/versions/20261020_0003_identity_tables.py:318-330). That stops changes, but there is no chain or signature an outsider could check. There is no HSM (NF-008). Searched: prev_hash, hash_chain, chain_hash, previous_hash, entry_hash, and sign or hmac near audit, in all four repos.
- Why it matters: The doc's "verifiability" effect, and the auditor in Figure 13, rely on a signed chain. Without it, an auditor has to trust the operator's database.
- Suggested change for doc authors: Mark the hash-chained, signed log as planned. The E-moot append-only table could be described as a simpler embodiment.
- Severity: Medium      - Related: NF-010, NF-008
