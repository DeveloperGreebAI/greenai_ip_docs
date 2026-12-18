# 01 — Batch 0 (setup) and batches 1–4 (pages 1–20)

Read `00_master_plan.md` first for the rules, entry formats and themes. Repo paths are relative to `c:\Users\alazo\Desktop\repos`.
`N/` = greenai_nexus/apps/api, `L/` = greenai_legal, `P/` = PII_Guardrail, `E/` = E-moot/backend/app.

---
## Batch 0 — Setup: extract the text (run once)

**0.1 DOCX → `greenai_ip_docs/.claude/extract/spec_pages.md`**
- Use system Python with the standard library only: `py -I <script> <docx> <out.md>`.
- Keep the script in the scratchpad, not in the repo.
- What the script does:
  - Walk `word/document.xml` body children in order (`w:p` and `w:tbl`).
  - Each `w:lastRenderedPageBreak` starts a new page.
  - Write `## Page N`, then numbered lines `L01`, `L02`, …:
    - one line per non-empty paragraph
    - one line per table row, with cells joined by ` | `
  - Keep the `[00NN]` paragraph tags exactly as written.
  - Start each table with `L0x TABLE:` and its caption, if one is present.
- Checks:
  - The last heading is `## Page 52`.
  - `[0001]` is on page 2, `[0077]` on page 21, `[0148]` on page 42.
  - Claim 1 is on page 43, and the Abstract heading on page 51.

**0.2 PDF → `greenai_ip_docs/.claude/extract/drawings.md` and `figs/page_NN.png`**
- The host has no PDF tools, so use Docker (the throwaway `python:3.12-slim` image). The docs are mounted read-only.
- Write the extraction script `pdf2md.py` into `.claude/extract/` first. It uses `fitz`: for each page, write `## PDF page N` and its text, then save `figs/page_NN.png` at 110 dpi. Then run, from Git Bash:
  ```
  MSYS_NO_PATHCONV=1 docker run --rm \
    -v "C:/Users/alazo/Desktop/repos/greenai_ip_docs:/d:ro" \
    -v "C:/Users/alazo/Desktop/repos/greenai_ip_docs/.claude/extract:/out" \
    python:3.12-slim sh -c "pip install -q pymupdf && python /out/pdf2md.py /d/Concept_A_Drawings_Figures_1_to_15.pdf /out"
  ```
- View the figures with the Read tool on the PNGs.
- Note in `drawings.md` which PDF page shows which Figure number.

**0.3 Done when:** both files exist and PROGRESS.md marks Batch 0 Done. Do not edit the DOCX or the PDF.

---
## Batch 1 — Pages 1–5 · Title, ¶[0001]–[0019], Table 1

**Read:** Form 2 header (title, applicant, inventors), 1 Field ¶1–3, 2.1–2.2 ¶4–8, 2.3 prior art ¶9–13, 2.4 deficiencies ¶14–19, and Table 1 (page 5).

**Claims to expect:**
- Placeholders such as `[NAME]`, `[ADDRESS]` and `Nationality: [ ]` → VI, Document defect, Low.
- ¶2 "hardware-anchored managed AI operating system" and ¶3 the problem statement. These are product claims, so check them against code.
- ¶4–8: institutional needs. These describe the market and are Out of scope, unless they claim what the product does.
- ¶9–13 and Table 1: prior art (ComplianceGate arXiv:2606.31163, US 2025/0086310 A1, US 2020/0410116 A1, commercial gateways).
  - Do not check these on the internet. Log one VI, Out of scope, Low: "prior-art citations not checked against code".
- ¶15–19, four "deficiencies": do not file them as features. They are the four problems the invention claims to solve (prompt-only classification, intra-collection leakage, policy-only routing, post-hoc spend). Keep them as a checklist for batches 2–7.

**Greps:**
- In `spec_pages.md`: `\[NAME\]|\[ADDRESS\]|\[FIRM\]|____|\[\s+\]`
- Is "hardware-anchored" or "operating system" backed by code? Search `N/`, `infra/`, `L/`, `P/` for `appliance|hardware|on.?prem|operating system`.
  - Expected: no hardware layer. Then file NF under "Hardware / deployment".
- Product naming: does the doc ever name "GreenAI Nexus"? Search `spec_pages.md` for `Nexus|GreenAI`. If there is no link between the doc and the product, file VI, Ambiguous, Low.

**Done checklist:** findings appended · artifacts republished · Google Doc updated · PROGRESS updated.

---
## Batch 2 — Pages 6–10 · ¶[0020]–[0043], Table 2

**Read:** 3 Objects ¶20–26, 4 Summary ¶27–34 (aspects 1–6 and the computer-readable medium), 5.1 overview ¶35–37 with Table 2, and 5.2 contributions 1–2 ¶38–43.

This batch creates the **anchor entries** for the core features. Later batches cross-reference them instead of repeating them.

| Doc feature (¶) | Where to verify | Grep |
|---|---|---|
| Data sovereignty enforced (¶20) | `N/model_router/selection/policy.py`, `N/chat_engine.py` | `data_mode\|sovereign\|OPENROUTER_CHAT_URL` |
| Knowledge isolation in a shared installation (¶21) | `N/workspace_access.py`, migrations 056 and 070 | `workspace_access\|narrow\|inherit` |
| Assembled-context classification (¶22, ¶36, ¶41–42) | `N/model_router/privacy/__init__.py`, `hooks/presend.py`; `P/app/engine.py` | `user turn\|role.*user\|retriev\|detect` |
| On-prem inference appliance (¶23, aspect 3 ¶30) | all repos | `vllm\|ollama\|llama.?cpp\|tgi\|triton\|local model` |
| Pre-dispatch accelerator governance (¶24, aspect 6 ¶33) | `N/billing/afford.py`, `wallet.py`, `estimate.py` | `reserve\|estimate\|afford` |
| Fail-closed and auditable (¶26) | `N/model_router/config/flags.py`; migration 001 | `PII_FAIL_MODE\|fail.?closed\|audit_events` |
| Aspect 1 method (¶28): retrieve, per-passage entitlement, assemble, classify, route, inhibit NIC | request path in `N/server.py` → `N/retrieval.py` → privacy → `chat_engine.py` | `def .*chat\|retrieve\|presend` |
| Aspect 2 gateway with two NICs (¶29), aspect 4 installation (¶31) | `infra/docker/compose.yml` (networks) | `networks:\|network_mode` |
| Aspect 5 routing by context classification (¶32) | `N/model_router/` | `classif\|label\|route` |
| Table 2 "Position of present invention" (5 rows) | compare each row with the anchors above | — |
| Contribution 1 passage-level isolation (¶39–40) | `L/retrieval_api/retrieval_service.py`; `N/retrieval.py` | `acl\|entitle\|permission\|allowed_roles\|filter` |
| Contribution 2 classification drives physical interface (¶41–43) | `N/chat_engine.py`, compose networks | `egress\|interface\|nic` |

**Rules for this batch:**
- File each aspect's missing core part as High NF.
- Where something similar exists, add a VI (Partial) that says what exists. Examples: workspace-level access instead of passage-level; PII detection on user turns only.
- Check the wiring: the router package docstring may say "nothing in Nexus calls this package until WP7". Confirm with a grep for callers in `N/server.py`, `N/chat_engine.py` and `N/main.py`.

---
## Batch 3 — Pages 11–15 · ¶[0044]–[0055], Table 3

**Read:** contribution 3 ¶44–45, 5.3 latency ¶46, 5.4 distinctions ¶47–48, 6 drawings list ¶49, numeral index Table 3 ¶50, and 7.1 installation ¶51–55 (Figs 1, 13).

**Claims and checks:**
- **¶44–45, accelerator admission and occupancy.** Code reserves money (coins), not GPU or KV memory.
  - Grep `N/billing/`, `N/included/` for `reserve|hold|settle|gpu|accelerat|kv`.
  - Likely result: VI Partial plus NF. Cross-link both to the Batch 2 anchor.
- **¶46, latency claims.** Look for benchmarks in `greenai_nexus/tests/`, `L/tests/`, `P/scripts/load_test.py` and `infra/docker/compose.load.yml`.
  - Grep `latency|p95|benchmark|perf_counter|elapsed|\bms\b`. If nothing measures the stated values, the entry is Unverified.
- **¶47–48, ordering argument** (entitle → assemble → classify → route). Record it as an XR to the anchors. Add a VI only if the code order contradicts it, for example PII checked before retrieval.
- **¶49, drawings list.** Compare the 15 titles with `drawings.md`. Any missing or misnumbered figure is a Document defect.
- **Table 3, numeral index** (an internal check). Every numeral used in the text should be listed, and the reverse.
  - Spot-check 110, 120, 130, 133, 135, 137, 140, 150, 160, 170, 200, 210, 240, 250, 252, 260, 300, 400, 500.
- **¶52–55:**
  - **Dual-homed network** (¶53) → Hardware NF.
  - **Roles faculty, students, researchers, administrators** (¶54). Nexus roles are `super_admin|admin|user` (`migrations/001_initial.sql`). Institutional roles were added in 003 and removed in 016; E-moot roles are in `E/constants/roles.py`. Likely result: VI, Outdated or Wrong.
  - **Directory store and identity provider LDAP/AD/SAML/OIDC** (¶54–55).
    - Grep all repos for `ldap|saml|oidc|openid|oauth|active.?directory|sso`.
    - The known SSO-like path is the E-moot HS256 entry token: `N/emoot.py`, `E/integrations/nexus/entry_token.py`.

---
## Batch 4 — Pages 16–20 · ¶[0056]–[0075] (Figs 2, 3, 4, 14)

**Read:**
- 7.1 end ¶56
- 7.2 gateway appliance ¶57–60, including the six functional stages
- 7.3 inference appliance ¶61–66
- 7.4 end-to-end method, steps 410–470, ¶67–75

**7.2 gateway (Fig 2):**
- **Dedicated appliance, bonded NIC (¶58), kernel or hardware egress guard on NIC 120 (¶59)** → Hardware NF.
  - Grep for `ebpf|nftables|iptables|tc filter|egress` in `infra/` and all repos.
- **¶60, six functional stages:** map each stage to a code module, or "not found". Take the stage names and numerals from ¶60 itself. Likely candidates are retrieval 130, classifier 140, router 150, admission 160 and audit 170, but confirm them.

**7.3 inference appliance (Fig 3):**
- **¶62, store partitions:** knowledge partition 222, encrypted model weights 224, retrieval index (take its numeral from ¶62).
- **¶63, HSM FIPS 140-3:** grep `hsm|pkcs11|fips|kms|tpm`.
- **¶64–65, controller, hot-swap, namespaced KV cache:** grep `hot.?swap|kv.?cache|namespace`.
- **¶66, thermal and power:** grep `nvml|nvidia-smi|thermal|power`.
  - The only GPU use is `L/qwen_reranker/compose.reranker.yaml`. Note it, but it is not an inference appliance.
- Expected result: Hardware NF entries. Group them into a few entries, one per subsystem, not one per sentence.

**7.4 method (Figs 4 and 14), steps 410–470.** Trace the real chat path and cite each hop with `file:line`:
- **410 portal authentication:** session cookie in `N/server.py` (HMAC `SESSION_SECRET`) and `N/main.py`.
- **420 retrieval:** `N/retrieval.py` (`post_json`, `format_llm_context`) → `L/retrieval_api/retrieval_service.py` `/v1/retrieve`.
- **430 assembly:** `format_llm_context`.
- **440 classification:** `N/model_router/hooks/presend.py` and `privacy/`. Is retrieved text classified? `privacy/__init__.py` says user turns only.
- **450 routing:** `N/chat_engine.py` (OpenRouter only?).
- **460 admission:** `N/billing/afford.py`, `wallet.reserve`. ¶75 says this step is optional; record that.
- **470 dispatch, then settle:** `N/billing/charging.py`.
- **Audit:** where is an audit record written per request? Grep `audit_events` inserts in `N/`.

Write one VI (Partial or Wrong) for any step whose order or behaviour differs from the doc. Compare the Fig 4 and Fig 14 boxes in `figs/` with these steps.

**Done checklist (each batch):** entries appended under `## Batch N (pages a–b)` in both files · XR lines added · both artifacts rebuilt and republished · Google Doc updated with the helper (master plan section 6) · PROGRESS row Done with counts, date, next IDs and versions.
