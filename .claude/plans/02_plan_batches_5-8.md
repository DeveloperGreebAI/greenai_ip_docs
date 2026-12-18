# 02 — Batches 5–8 (pages 21–40)

Read `00_master_plan.md` first. The path shortcuts are as in 01: `N/` = greenai_nexus/apps/api, `L/` = greenai_legal, `P/` = PII_Guardrail, `E/` = E-moot/backend/app.
When a feature already has an anchor entry from batches 2–4, add an **XR line**, plus a new entry only for new detail.

---
## Batch 5 — Pages 21–25 · ¶[0076]–[0090], Table 4 (Figs 5, 8, 9, 10, 11)

**Read:** 7.5 retrieval and context assembly ¶76–86 with Table 4 (passage metadata), then 7.6 classifier ¶87–90.

**Retrieval (7.5):**

| Doc claim (¶) | Verify in | Grep |
|---|---|---|
| Hybrid ANN dense plus lexical index search engine 132 (¶77) | `L/sparse_bm25_retrieve.py`, `L/retrieval_api/retrieval_service.py` | `dense\|vector\|ann\|hnsw\|hybrid\|rrf\|fusion\|bm25\|sparse` |
| Shortlist buffer 133, fixed size (¶77, ¶83–85) | `L/retrieval_api/retrieval_service.py` | `CANDIDATE_COUNT\|FINAL_TOP_K\|top_k\|limit` |
| Bounded iterative refill, exclusion ratio (¶78–79) | legal and nexus | `refill\|exclusion\|ratio\|retry\|max_rounds` |
| Reranking, if mentioned | `L/qwen3_legal_reranker.py`, `L/reranker_service.py` | `rerank\|Qwen3` |
| Table 4 passage metadata: UUID, collection id, ACL grants and denies, boolean policy expression, sensitivity tags, monotonic version, SHA-256 digest, provenance enum (¶80) | Qdrant payload fields in `L/retrieval_api/retrieval_service.py` (`LLM_PAYLOAD_FIELDS`), `L/routed_sparse_retrieve.py` | `chunk_id\|payload\|sha256\|version\|provenance\|sensitivity\|acl` |
| Per-passage entitlement evaluator 134, deny by default, fail-closed on directory error (¶81–82) | `N/workspace_access.py`, `N/retrieval.py`, `L/.../retrieval_service.py` (API key, court filter) | `deny\|entitle\|allow\|permission\|403` |
| Separate candidate and context buffers, no non-entitled text reaches the model (¶83–85) | `N/retrieval.py` `format_llm_context` | `format_llm_context\|context` |
| Fig 8 example: a student query with 10 candidates | `figs/` against code behaviour | — |

- Check each Table 4 field one by one. Write one VI or NF entry for the table that lists the fields found and missing, not eight entries.
- If the docs mention dense vectors but the code does not query them (`docs/rag-architecture.md` is only a pointer), cite the code line that shows sparse-only search.

**Classifier (7.6):**

| Doc claim (¶) | Verify in | Grep |
|---|---|---|
| Classifies the assembled context, not the prompt (¶87) | `N/model_router/privacy/__init__.py`, `privacy/detect.py`, `hooks/presend.py` | `role\|user\|system\|retriev\|context` |
| Fig 9 contrast scenario (¶88) | — | — |
| Hybrid dual path: encoder model 142 plus deterministic rule engine 144 (¶89) | `P/app/engine.py` (ONNX encoder); a rule engine? | `regex\|re\.compile\|rule\|pattern` in `P/app/` |
| Compositional, non-disjunctive determination (¶90) | `P/app/main.py` `apply_profile` | `combine\|aggregate\|composit` |

---
## Batch 6 — Pages 26–30 · ¶[0091]–[0106], Table 5 (Figs 6, 11, 7, 12)

**Read:** ¶91–92 and Table 5 (taxonomy), ¶93–95 (streaming and early pinning), 7.7 routing and egress ¶96–100, then 7.8 cost estimation ¶101–106 (formula, Kmem).

- **Table 5 labels:** RESTRICTED_EXAMINATION, _PII, _RESEARCH, _ADMIN, _COMPOSITIONAL, _FAIL_CLOSED, and UNRESTRICTED.
  - Grep all repos for `RESTRICTED_|UNRESTRICTED|EXAMINATION|clearance`.
  - Compare them with PII_Guardrail's 27 PII entity labels: grep `P/` for `labels|id2label`; `docs/USAGE.md` gives the list.
  - Expect NF for the taxonomy, plus VI saying that the real labels are PII entity types, not sensitivity classes.
- **"Permitted with clearance token" (Table 5):** grep `clearance|token` in `N/model_router/`.
- **Streaming incremental classification and early pinning (¶93–95):** grep `stream|incremental|pin|early` in `N/model_router/privacy/` and `P/app/`.
- **Router 150 (¶96), multi-layer egress inhibition, kernel-space decision (¶97–99), TLS/SNI handling (¶98):**
  - Grep `sni|tls|egress|allowlist|iptables|nft|ebpf` across `infra/` and all repos.
  - Note the only TLS-related code: `N/model_router/privacy/client.py` certificate pinning (`PII_CERT_SHA256`).
- **No-spillover fail-closed rule, no fallback to external (¶100).** Compare with backup models and stall failover:
  - `N/billing/afford.py`, `greenai_nexus/tests/test_auto_stall_failover.py`, `N/model_router/selection/policy.py` (sovereign disables Auto).
  - Grep `fallback|failover|backup_model|spill`.
- **7.8 pre-dispatch estimate (¶101–106):**
  - **Cost formula with c_pre(M), c_dec(M), T_in, T_out.** Compare with `N/billing/estimate.py` and `N/included/` estimate: are they price-per-token in coins, or GPU-seconds?
  - **Kmem formula (¶104–106).** The doc says the formula itself is not claimed. Check only whether code computes KV memory: grep `kv|layers|head_dim|bprec`.
  - **Output-length prediction T_out:** grep `max_tokens|predict|estimate_output`.

---
## Batch 7 — Pages 31–35 · ¶[0107]–[0126], Table 6 (Figs 12, 15, 13, 1–4)

**Read:**
- 7.8 continued ¶107–113: ledger, atomic reserve, substitution, over-run, thermal, telemetry step 760
- 7.9 crypto and audit ¶114–116 with Table 6
- 7.10 integration ¶117–120
- 7.11 Figs 1–4 descriptions ¶121–126

| Doc claim (¶) | Verify in | Grep |
|---|---|---|
| Four-tier ledger A_rem = min(A_inst, A_dept, A_role, A_prin) (¶107) | `N/migrations/` `010_hierarchical_credit_wallets.sql`, `011_node_credit_budgets.sql`, `020_node_api_allocations.sql`, `066_coins.sql`; `N/billing/wallet.py`; `N/included/budget.py` | `min(\|node_credit\|allocation\|department\|role` |
| Atomic compare-and-reserve (¶108) | `N/billing/wallet.py` `reserve` | `FOR UPDATE\|transaction\|atomic\|SERIALIZABLE` |
| Sovereignty-preserving substitution or deferral when over budget (¶109, Fig 15) | `N/billing/afford.py` (drop web search or switch to a cheaper model) | `substitut\|cheaper\|defer\|queue` |
| Three effects (¶110), over-run handling (¶111) | `N/billing/charging.py`, `included/settle.py` | `overrun\|settle\|refund\|release` |
| Thermal-driven substitution (¶112) | — | `thermal\|temperature\|power` |
| Telemetry reporter, step 760 (¶113) | `N/billing/usage.py`, `reports.py`, `included/meter.py` | `usage\|tokens\|meter` |
| mTLS on internal channels (¶115) | `infra/docker/compose.yml`, `nginx.conf`, all repos | `mtls\|client_cert\|ssl_verify_client\|verify=` |
| Tamper-evident audit log 170 and Table 6 fields: hash chain, signature, per-passage decisions, classification label, interface used (¶116) | migration 001 `audit_events`; `E/modules/audit/models.py`; `L/.../retrieval_service.py` `audit_log` | `prev_hash\|hash_chain\|sign\|hmac\|audit` |
| HSM keys for audit signing (¶114, ¶116) | — | `hsm\|pkcs11\|sign` |
| Fig 13 integration: LMS and repositories 700, ingestion pipeline 750, portal 500 (¶117–118) | `N/retrieval.py`, `L/build_legal_nexus_bundle.sh`, `N/website/` | `ingest\|moodle\|canvas\|lms\|repository` |
| Domain workflows via the portal (¶119): legal, exam, research | `N/emoot.py`, `N/service_api.py`, `N/retrieval.py` (Vidhilab), `E/modules/` | `exam\|research\|workflow` |
| Multi-tenant consortia and non-LLM workloads (¶120) | `migrations/004_organization_hierarchy.sql`, `072_institution_billing.sql` | `tenant\|consortium\|institution` |
| Figs 1–4 described in ¶122–125 | compare the text with `figs/page_NN.png` | — |

- For Table 6, list the fields found and missing in one entry, as for Table 4.
- Stored-credential encryption (Fernet in `N/server.py`) is not the HSM or audit signing. Mention it in "Code reality" so the authors know what does exist.

---
## Batch 8 — Pages 36–40 · ¶[0127]–[0144] (Figs 5–15)

**Read:** ¶127–136 (Figs 5–15 descriptions), 8.1 best-mode hardware ¶137, then 8.2 Examples 1–6 ¶138–144.

- **Figures:**
  - For each figure, compare the ¶ description with the PDF page: same title, same numerals, same steps.
  - A mismatch between text and drawing is a Document defect.
  - Figure content that is not in code is an XR to the anchor NF.
- **8.1 best mode (¶137):** list every concrete item (GPU model, server, NIC speed, HSM, model names and sizes, OS, storage).
  - Check named software against code: model names in `N/model_router/catalog/`, `N/model_router/config/router.toml`; stack in `requirements.txt` and `compose.yml`.
  - Hardware items → one grouped Hardware NF. Named models or software that differ from code → VI.
- **Examples 1–6 (¶139–144):** for each example, write one line: "would the current code behave as described?"
  1. Student legal study query: Vidhilab legal workspace with `N/retrieval.py` and `L/`.
  2. Faculty grant data with a benign prompt (classification of retrieved data).
  3. Researcher budget exhaustion, then substitution or deferral (`N/billing/afford.py`).
  4. Isolation of two labs' data (`N/workspace_access.py`).
  5. Embargoed past exam papers (time-based access): grep `embargo|valid_from|valid_until|release_at`.
  6. Admin personnel data (RESTRICTED_ADMIN).
- File an entry only when behaviour differs. Usually this is an XR to the anchor; add an NF only when the example adds a new mechanism, such as a time embargo.

**Done checklist (each batch):** entries appended · XR lines · artifacts republished · Google Doc updated with the helper (master plan section 6) · PROGRESS updated.
