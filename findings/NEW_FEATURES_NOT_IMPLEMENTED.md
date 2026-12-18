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

### NF-002 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Doc says: "A single institution-branded portal exposing approved artificial intelligence applications and multiple model families."
- Code reality: A portal exists, but it carries the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36, help.html:25). There is no setting for an institution's own name, logo or colours. Only workspaces and workspace groups can have a logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3; database.py:771-813). Multiple model families are offered through OpenRouter, which matches the doc. Searched: brand, logo, white label, theme colour, custom domain in greenai_nexus/apps.
- Why it matters: Minor. A buyer reading the doc may expect the portal to show their own brand.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: VI-005
