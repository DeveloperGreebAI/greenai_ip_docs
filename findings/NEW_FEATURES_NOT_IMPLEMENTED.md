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
- XR: Page 16, ¶[0056], Line 2 (all parts inside premises boundary 12 give an "architectural sovereignty guarantee") → NF-001
- XR: Page 16, ¶[0057], Line 4 (gateway 100 as a dedicated rack-mounted appliance, or a hardware-isolated virtual appliance, with processor 102 and memory 104 split into isolated execution domains) → NF-001
- XR: Page 24, ¶[0089], Line 6 (encoder 142 on the gateway processor complex 102 or a dedicated gateway neural processing unit; adds: the self-hosted PII model runs on our rented E2E cloud server, which has a GPU (stated by the team, 19 December 2026), but the code uses only the CPU: the CPU-only onnxruntime package (PII_Guardrail/requirements.txt:3), CPUExecutionProvider (PII_Guardrail/app/engine.py:40) and no GPU request in PII_Guardrail/docker-compose.yml, unlike the reranker, which does request the GPU (greenai_legal/qwen_reranker/compose.reranker.yaml:20-23)) → NF-001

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
- XR: Page 17, ¶[0060], Line 2 (stage 130) → NF-003
- XR: Page 18, ¶[0062], Line 1 (passage-level entitlement metadata stored, immutable, with each passage) → NF-003
- XR: Page 19, ¶[0069], Line 8 and Page 20, Line 1 (adds: step 420 checks each passage with evaluator 134 against directory store 300 or cache 136, and logs each exclusion to audit writer 170. Today the legal search is sent the query only, and all returned passages go into the prompt, greenai_nexus/apps/api/server.py:2268-2315) → NF-003
- XR: Page 22, ¶[0081], Line 12 and ¶[0082], Line 13 (adds: evaluator 134 with cache 136 keyed by principal, role-set hash, passage id and policy epoch; deny-overrides for the ACL; ABAC predicate; deny when the directory cannot be reached. None found: searched entitle, deny, abac, policy_epoch, cache in greenai_legal and greenai_nexus/apps/api); Page 23, ¶[0084], Line 3 (concurrent checks over the shortlist); Page 23, ¶[0086], Line 5 to Page 24, Line 1, and Figure 8 (PDF page 8) (adds: the student exam example. The legal collections hold public Indian law only, acts_india, legal_corpus_v1 and legal_corpus_v2, greenai_legal/legal_query_router.py:159-171; a student and a faculty member in the same workspace get the same passages. Figure 8 matches the text: 3 of 10 passages removed, 7 kept); Figure 10 (PDF page 10), boxes 134, 136, 300 → NF-003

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

### NF-011 | Page 6, ¶[0026], Line 8 | 3 Objects of the invention
- Theme: Identity, portal & integration
- Doc says: The environment "integrates with the identity provider and the knowledge repositories" the institution already runs.
- Code reality: Not found. No LDAP, Active Directory, SAML or OpenID Connect sign-in in any repo, and no connector to existing repositories such as SharePoint, Google Drive, Moodle, Confluence or OneDrive. Accounts are local to Nexus. The one sign-in link between products is Nexus's own token for E-moot (JWT HS256, greenai_nexus/apps/api/emoot.py:10, :62; E-moot/backend/app/integrations/nexus/entry_token.py:4), which is not an institutional identity provider. Knowledge comes only from search services set on a workspace (greenai_nexus/apps/api/database.py:1844-1846). Searched: ldap, saml, oidc, openid, active directory, sharepoint, moodle, google drive, confluence, onedrive in greenai_nexus/apps, greenai_legal, PII_Guardrail and E-moot/backend.
- Why it matters: Institutions will expect single sign-on with their own accounts. The doc's role and directory claims (aspect 4) also depend on it.
- Suggested change for doc authors: Mark identity-provider and repository integration as planned. Batch 3 (¶[0054]-[0055]) adds the details.
- Severity: Medium
- XR: Page 16, ¶[0055], Line 1 (adds: identity provider 600 named as LDAP, Active Directory, SAML 2.0 or OpenID Connect, synced to directory store 300; sources 700: learning management system 710, research repositories 720, administrative databases 730, exam archives 740. Searched again for ldap, saml, oidc, openid, oauth, active directory, scim, keycloak: the only OAuth is E-moot's Google Meet sign-in for meetings, E-moot/backend/app/integrations/google_meet/token_provider.py:1) → NF-011
- XR: Page 19, ¶[0068], Line 7 (step 410 sign-in against identity provider 600; see VI-018) → NF-011

## Batch 3 (pages 11–15)

### NF-012 | Page 16, ¶[0055], Line 1 | 7.1 Overview of the installation
- Theme: Retrieval & entitlement
- Doc says: Knowledge collections (exam papers, rubrics, syllabi, research data, HR files, policies) are taken in from the institution's sources 700 through "a secure on-premises ingestion pipeline 750" into store 220 on the inference appliance. (¶[0055] starts on Page 15, Line 7.)
- Code reality: Not found. No repo has code that takes in documents, splits them into passages or writes them to the search index. The legal service only reads a Qdrant collection that is already loaded: there is no ingest, upsert or create_collection call in greenai_legal/retrieval_api/retrieval_service.py or the retrieval scripts. Its deploy bundle leaves out data, snapshots and Qdrant storage on purpose (greenai_legal/build_legal_nexus_bundle.sh:7-21). Nexus does not take in documents either: a workspace only stores the address of an outside search service (greenai_nexus/apps/api/database.py:1844-1847, :1877-1885). How the legal corpus was loaded is not in these repos. Hosting is off premises (E2E cloud for greenai_legal, stated by the team). Searched: ingest, upsert, create_collection, snapshot, chunk, embed in greenai_legal and greenai_nexus/apps/api.
- Why it matters: The per-passage access labels the doc relies on (NF-003) would have to be attached when documents are taken in. With no pipeline in the code, nothing creates them.
- Suggested change for doc authors: Mark the ingestion pipeline as planned, or describe how the corpus is loaded today.
- Severity: Medium      - Related: NF-003, NF-011, NF-008
- XR: Page 22, ¶[0080], Line 2 (each passage is taken in by pipeline 750 as its own unit with an immutable metadata header; see NF-019) → NF-012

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

## Batch 4 (pages 16–20)

### NF-014 | Page 18, ¶[0063], Line 2 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Hardware / deployment
- Doc says: A hardware security module 240 (for example a FIPS 140-3 Level 3 card) keeps, inside hardware, a root key 242, mutual-TLS keys and certificates 244 for every internal session with the gateway, an audit-log signing key 246, and keys 248 that unlock the encrypted model weights 224 and the encrypted knowledge partition 222. The gateway has its own crypto module 106, a TPM 2.0 chip or HSM link holding its mutual-TLS key (¶[0057], Page 16, Line 4). The store 220 is encrypted at rest (¶[0062], Page 18, Line 1). Claim 3 names the HSM (Page 44, Line 7).
- Code reality: Not found. No HSM, TPM, PKCS#11 or key-management service in any repo (searched hsm, pkcs11, fips, kms, tpm in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend: no real hits). Keys are secrets in environment variables: API keys that admins enter are encrypted with Fernet, using a key made from CREDENTIAL_ENCRYPTION_KEY (greenai_nexus/apps/api/server.py:501-506; greenai_nexus/.env.example:3-5), and session cookies are signed with SESSION_SECRET (server.py:1816-1830). No mutual TLS between services: Nexus calls the legal search with an API key (server.py:2268-2281; greenai_legal/retrieval_api/retrieval_service.py:351), and the PII client can pin the PII server's certificate, which checks the server only, not the client (greenai_nexus/apps/api/model_router/privacy/client.py:5, :96-100). There are no model weights to encrypt (NF-008). Encryption at rest of the search index or database: none set in the code; whether the hosting disks are encrypted is not visible (Unverified).
- Why it matters: Claim 3 requires the HSM, and the doc's signed audit receipts, encrypted model weights and encrypted knowledge store all depend on it.
- Suggested change for doc authors: Mark the HSM, the gateway crypto module and the key set 242–248 as a planned hardware embodiment. Optionally describe today's software key handling as a simpler embodiment.
- Severity: High      - Related: NF-008, NF-013, NF-001

### NF-015 | Page 18, ¶[0065], Line 4 | 7.3 On-premises inference appliance (Figure 3)
- Theme: Hardware / deployment
- Doc says: A namespaced allocator 253 gives each restricted request key-value cache pages in accelerator memory under a key made of the principal, their role set and the policy epoch. Pages are never shared across keys, and each page is overwritten before reuse, so no trace of one person's restricted context reaches another person's request. Claim 51 claims it (Page 50, Line 7).
- Code reality: Not found. There is no local model runtime, so there is no key-value cache to manage: every answer comes from OpenRouter (greenai_nexus/apps/api/chat_engine.py:26, :282). Searched: hot swap, kv cache, paged attention, continuous batching, namespace in greenai_nexus/apps, greenai_legal, PII_Guardrail and E-moot/backend: none.
- Why it matters: This is the doc's answer to leakage between users inside shared accelerator memory. It is a separate dependent claim (Claim 51).
- Suggested change for doc authors: Mark as a planned embodiment of the inference appliance.
- Severity: Medium      - Related: NF-008, NF-004

### NF-016 | Page 17, ¶[0060], Line 7 | 7.2 Gateway appliance (Figure 2), stage 6
- Theme: Audit & cryptography
- Doc says: A monitoring instrumentation engine 180 records operational latency, throughput, cache hit ratios and accelerator queue metrics. Claim 28 includes it (Page 48, Line 2).
- Code reality: Not found. No metrics system in any repo (searched prometheus, opentelemetry, otel, statsd, /metrics, cache_hit, hit_ratio in greenai_nexus/apps/api, greenai_nexus/infra, greenai_legal, PII_Guardrail/app and E-moot/backend/app: none). Some timings exist but are not a monitoring engine: router decision rows keep the latency of the Jev routing call (greenai_nexus/apps/api/migrations/058_intelligent_router.sql:75; 060_router_topic_checks.sql:25), a chat keeps its start time to manage its deadline (server.py:1875; chat_engine.py:258-265), and the PII service times each call (PII_Guardrail/app/main.py:243-253). No throughput, cache-hit or accelerator-queue figures.
- Why it matters: The doc's latency targets (VI-012) and its accelerator-aware admission both need these measurements.
- Suggested change for doc authors: Mark the monitoring engine as planned, or describe the timings that are stored today.
- Severity: Medium      - Related: VI-012, NF-009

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

### NF-018 | Page 21, ¶[0079], Line 6 | 7.5 Retrieval, bounded iterative refill
- Theme: Retrieval & entitlement
- Doc says: When the entitlement check removes too many candidates, the search runs again at a greater depth, in proportion to the share removed, until enough allowed passages are found or a depth or time limit is reached (continues on Page 22, Line 1). Figures 5 and 10 show this "refill" loop.
- Code reality: Not found. The legal service runs one search per collection with a fixed limit (CANDIDATE_COUNT, default 100; greenai_legal/retrieval_api/retrieval_service.py:33, :270-283), keeps the top 100 after deduplication (:300) and returns the top 20 after reranking (:34, :317). There is no second pass and no exclusion ratio, because no passage is ever removed for access (NF-003). Searched: refill, exclusion, ratio, retry, max_rounds, fetch_depth in greenai_legal and greenai_nexus/apps/api.
- Why it matters: The refill is how the doc keeps answers good for users with limited rights. It depends on the per-passage check (NF-003), which does not exist either.
- Suggested change for doc authors: Mark the bounded refill as a planned embodiment.
- Severity: Medium      - Related: NF-003
- XR: Figure 5 (PDF page 5), step 520 "refill" → NF-018
- XR: Figure 10 (PDF page 10), "refill" arrow → NF-018

### NF-019 | Page 22, ¶[0080], Table 4, Line 3 | 7.5 Table 4, passage metadata schema
- Theme: Retrieval & entitlement
- Doc says: Every stored passage carries an immutable metadata header with eight fields: passage_id (UUID), collection_id and document_id, entitlement_acl (grants and explicit denies), abac_predicate (policy rule such as role, department and embargo date), sensitivity_hint (for example EXAM_BANK, HR_PII), policy_epoch (version counter), content_hash (SHA-256) and retention_class (Lines 4-11).
- Code reality: Checked field by field against the code that reads passages (the stored data itself is not in the repos). Found: (1) passage id: deduplication uses payload chunk_id or the Qdrant point id (greenai_legal/routed_sparse_retrieve.py:36-38); whether it is a UUID cannot be told from the code. (2) Collection and document: the collection is the Qdrant collection name (acts_india, legal_corpus_v1, legal_corpus_v2; greenai_legal/legal_query_router.py:159-171), and the document is described by title, act number, case number and source URL (greenai_legal/retrieval_api/retrieval_service.py:56-95, :104-107); there is no separate document_id field. Missing: entitlement_acl, abac_predicate, sensitivity_hint, policy_epoch, content_hash and retention_class. None is read or written anywhere. The only filter fields are court and court_type, which narrow the topic, not access (retrieval_service.py:135-150, :262). Searched: acl, abac, entitle, sensitivity, policy_epoch, sha256, content_hash, retention, embargo in greenai_legal and greenai_nexus/apps/api; the only content_hash is for the model catalogue (greenai_nexus/apps/api/model_router/catalog/snapshot.py:81).
- Why it matters: Six of the eight fields are missing, including every access and sensitivity field. These are what per-passage entitlement (NF-003) and the classifier's provenance signal (NF-021) would read.
- Suggested change for doc authors: Mark the schema as planned, or describe the fields that exist today (passage id, collection, legal metadata).
- Severity: Medium      - Related: NF-003, NF-012, NF-021

### NF-020 | Page 23, ¶[0083], Line 2 | 7.5 Context assembly, step 550
- Theme: Retrieval & entitlement
- Doc says: Assembler 135 removes near-duplicate passages "via cosine-similarity thresholding" and truncates the passages "to fit the target token budget (for example, 4,000 to 16,000 context tokens)".
- Code reality: Not found in this form. Deduplication removes only exact repeats with the same chunk_id or point id (greenai_legal/routed_sparse_retrieve.py:36-54, called at greenai_legal/retrieval_api/retrieval_service.py:297); near-duplicates with different ids stay. Passages are cut by count, not by tokens: the top 20 in the legal service (retrieval_service.py:34, :317), then the workspace limit in Nexus (greenai_nexus/apps/api/chat_engine.py:665-666). No token count is taken. Searched: cosine, similarity, near_dup, token_budget, max_context, tiktoken in greenai_legal and greenai_nexus/apps/api.
- Why it matters: These are concrete steps of the claimed assembly. A count limit can overfill or underuse the model's context when passages differ in length.
- Suggested change for doc authors: Describe deduplication and the limit as they are (exact repeats, fixed count), or mark the cosine and token-budget steps as planned.
- Severity: Medium      - Related: VI-021, VI-008
- XR: Figure 5 (PDF page 5), step 550 → NF-020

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

## Batch 6 (pages 26–30)

### NF-022 | Page 26, ¶[0092], Table 5, Line 4 | 7.6 Table 5, sensitivity taxonomy and routing permissions
- Theme: Classification & PII
- Doc says: Table 5 (Lines 5-12) defines seven classification labels and maps each to a network interface: RESTRICTED_EXAMINATION, RESTRICTED_PII, RESTRICTED_RESEARCH, RESTRICTED_ADMIN, RESTRICTED_COMPOSITIONAL and RESTRICTED_FAIL_CLOSED may use the first NIC 110 only, with NIC 120 "hard inhibited"; UNRESTRICTED may use NIC 120 or NIC 110, "permitted with clearance token". Claim 12 claims a taxonomy with restricted and unrestricted classes (Page 46, Line 5).
- Code reality: Not found. None of the seven labels appears in any repo (searched RESTRICTED_, UNRESTRICTED, EXAMINATION, clearance, sensitivity in greenai_nexus/apps, greenai_nexus/infra, greenai_legal, PII_Guardrail and E-moot/backend). The only "restricted" flags are unrelated: a switch on a model allow-list (greenai_nexus/apps/api/database.py:3089-3094) and the Google Meet access type in E-moot (E-moot/backend/app/constants/meet.py:37). No request is given a class, and no class picks an interface: there is one route, to OpenRouter (NF-006). There is no clearance token (NF-007). The nearest real label set is the PII Guardrail's 27 personal-data types, which are not sensitivity classes (see VI-024).
- Why it matters: The taxonomy is how the doc turns a classification into a routing rule, and Claim 12 claims it. Without it, the doc's examples (exam papers, research data, HR files) have nothing to map to.
- Suggested change for doc authors: Mark the taxonomy as planned, or present it clearly as an example that an institution would configure.
- Severity: Medium      - Related: NF-005, NF-006, NF-007, VI-024

### NF-023 | Page 26, ¶[0093], Line 13 | 7.6 Streaming classification, early pinning and speculative staging (Figure 11)
- Theme: Classification & PII
- Doc says: In a streaming mode, the classifier keeps a running class that can only go up as passages arrive. As soon as one passage makes the context restricted, the route is locked to the first interface 110, the appliance connection pool is warmed, and later deep-scan passes are skipped (continues on Page 27, Line 1). While assembly finishes, the gateway tells hot-swap manager 252 to stage the model: unwrap the weights under key 248, pin them in accelerator memory, pre-allocate key-value cache pages and open the mutual-TLS session; the staging is released if the request is not sent or a smaller model is substituted (¶[0094], Page 27, Line 2). The router acts on the binary result at once; engine 144 resolves the Table 5 subclass later and writes it to the audit record before the record is sealed (¶[0095], Page 27, Line 3). Claim 14 claims the streaming mode (Page 46, Line 7).
- Code reality: Not found. Passages are not classified at all (NF-005), so there is nothing to stream, lock or stage. The PII check runs once over the user turns, before retrieval (greenai_nexus/apps/api/server.py:2170-2179; model_router/privacy/protect.py:142). The only "streaming" in the privacy code puts real values back into the answer while it streams to the user (greenai_nexus/apps/api/model_router/privacy/restore.py:1; protect.py:67-68), and the only "pinning" is of the PII server's certificate (model_router/privacy/client.py:5, :96-100); neither is this feature. There is no appliance, model weights, hot-swap manager or key-value cache to stage (NF-008, NF-014, NF-015), and no audit record that is sealed (NF-013). Figure 11 shows box 252 "staging on 200", but no running class or early lock. Searched: stream, incremental, pin, early, monoton, lattice, stage, warm, prewarm, speculat in greenai_nexus/apps/api/model_router/privacy, greenai_nexus/apps/api/chat_engine.py and PII_Guardrail/app; hot swap and kv cache in all four repos.
- Why it matters: Claim 14 claims this mode, and the doc relies on it to cut latency. It depends on the classifier (NF-005) and the appliance (NF-008), which do not exist either.
- Suggested change for doc authors: Mark the streaming mode, early pinning and speculative staging as planned. Optionally show the running class and the early lock in Figure 11, which shows only the staging box today.
- Severity: Medium      - Related: NF-005, NF-008, NF-015, NF-013
- XR: Figure 11 (PDF page 11), box 252 "staging on 200" → NF-023
