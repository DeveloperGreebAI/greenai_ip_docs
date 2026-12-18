# 03 — Batches 9–11 (pages 41–52): examples, metrics, claims, consolidation

Read `00_master_plan.md` first. The path shortcuts are as in 01: `N/` = greenai_nexus/apps/api, `L/` = greenai_legal, `P/` = PII_Guardrail, `E/` = E-moot/backend/app.

**Claims method (applies to batches 9–11):** for every claim, write one XR line mapping it to existing NF/VI IDs:
`- XR: Page 46, Claim 9 → NF-0xx, VI-0yy`
Check the code again only for **claim-only details**, listed below, that no earlier page described. Those get new entries.
- **Severity:** claims 1–6 are independent, so a missing core element is High. Dependent claims 7–53 are Medium.

---
## Batch 9 — Pages 41–45 · ¶[0145]–[0148], Table 7, Claims 1–8

**Read:** Examples 7–9 ¶145–147, 8.3 ¶148 with Table 7 (performance), 9 CLAIMS page 42–45: claims 1–6 (independent), 7–8.

**Examples 7–9:**
- **7. Compositional escalation from individually unrestricted passages.**
  - XR to the classifier anchor. Is there any aggregate or compositional logic in `P/app/main.py` or `N/model_router/privacy/`?
- **8. Legacy passage with no provenance metadata.**
  - Is a missing-metadata default handled in `L/retrieval_api/retrieval_service.py` payload handling? Grep `provenance|missing|default`.
- **9. Classifier uncertainty resolved fail-closed.**
  - Compare with `N/model_router/config/flags.py`: `PII_FAIL_MODE`, which defaults to open, and `PII_GUARD`, which defaults to off.
  - Cite the lines. Likely a VI (Wrong/contradicts or Partial) unless the deployment config flips the defaults: check `greenai_nexus/.env.example` and `infra/docker/compose.yml`.

**Table 7, illustrative metrics.** Each row is Unverified unless a test or benchmark measures it:

| Row | Where to look | Grep |
|---|---|---|
| Entitlement under 20 ms per candidate | `greenai_nexus/tests/`, `L/tests/` | `latency\|elapsed\|perf_counter\|\bms\b` |
| Classification under 50 ms for about 4,000 tokens | `P/scripts/load_test.py`, `P/tests/` | `latency\|p50\|p95` |
| Combined added latency | — | — |
| No non-entitled passage | tests asserting passage-level denial | `deny\|forbidden\|not entitled` in tests |
| No NIC 120 transmission | tests for egress | — |
| No silent overspend | `greenai_nexus/tests/` billing tests | `reserve\|insufficient\|overspend` |
| Ex-post verifiability | audit tests | `audit` |

- If a load-test result file exists, cite it. Otherwise file one VI (Unverified, Medium) for the table, listing the rows that have no evidence.

**Claims 1–6:** split each claim into its elements, the "comprising" items. Map each element to an anchor ID, or mark it "implemented", citing `file:line`. One XR line per claim, with the element-level notes kept short.

**Claims 7–8:**
- 7: estimate plus admission (XR to admission control).
- 8: directory store roles and passage ACLs (XR to identity and entitlement).

---
## Batch 10 — Pages 46–50 · Claims 9–52 (dependent)

Mostly XR lines. The table lists **claim-only details** to check now, and when each is new, add an entry:

| Claim | Claim-only detail | Grep / where |
|---|---|---|
| 9 | Hybrid index: ANN 132a plus lexical | XR (batch 5) |
| 10 | Short-lived entitlement cache keyed by principal, role-set hash, passage id, version | `cache\|ttl\|lru` in `N/workspace_access.py`, `N/retrieval.py` |
| 11 | Concurrent entitlement over the shortlist only | `gather\|ThreadPool\|concurrent` in `L/`, `N/retrieval.py` |
| 13, 26 | Encoder in parallel with a deterministic provenance or content-pattern engine | XR (batch 5) |
| 14, 50 | Streaming, non-decreasing running classification; model staging while assembly continues | XR (batch 6) |
| 15, 27, 49 | Packet-level inhibition, disjoint network namespaces with no IP forwarding, socket-layer hook 157 | `netns\|ip_forward\|socket\|hook` in `infra/`; Hardware NF |
| 16 | Restricted plus over budget leads to substitution of an on-prem model | XR (batch 7) |
| 17 | Accelerator occupancy from model size, token length and params | XR (batch 6) |
| 18 | Atomic reserve, measured consumption, reconcile | XR (batch 7) |
| 19 | Knowledge collection types: exam papers, rubrics, grant memos, personnel | `exam\|rubric\|grant` all repos; E-moot rubrics are moot-court scoring (`E/modules/`); note if they differ |
| 20, 28 | Audit of each decision, interface, egress check | XR (batch 7) |
| 21 | Multimodal or voice input normalised to text on premises | `N/server.py` media (audio understanding via OpenRouter, off-prem?); `getUserMedia\|whisper\|speech` |
| 22 | Inference wholly in volatile memory | Hardware or runtime NF |
| 23, 30 | mTLS over the first NIC; trusted crypto module 106 | XR (batch 7) |
| 24 | Discard non-entitled candidates | XR (batch 5) |
| 25 | Admission controller can dispatch, substitute or defer | XR (batch 7); is "defer/queue" in code? `defer\|queue` in `N/billing/` |
| 29, 33, 34, 35, 51 | Bonded NICs, GPU/TPU/NPU interconnect, hot-swap, encrypted store with HSM, namespaced KV allocator 253 | XR Hardware NF (batch 4) |
| 31, 32 | Controller reports usage to admission; HSM keys 242–248 | XR (batches 4, 7) |
| 36 | Directory store synced with LDAP/AD/SAML/OIDC | XR (batch 3) |
| 37 | On-prem ingestion pipeline 750 from LMS and research repos | XR (batch 7) |
| 38 | Branded portal with workflows across model families | `N/website/`, `apps/web/public/` logos; XR (batch 7) |
| 39 | Tenant isolation: separate networks, partitions, ledgers | `migrations/004`, `072`; XR |
| 40, 41 | NIC 110 to on-prem appliance; fault means fail-closed to NIC 110 | XR (batches 2, 9) |
| 42 | Ledger institution > department > role > principal | XR (batch 7) |
| 43 | Admission linked to entitled-context classification | XR |
| 44 | Predictive load balancing; deferred requests in an encrypted priority queue | `queue\|priority\|load.?balanc` in `N/`; Caddy LB in `P/deploy/` is not this |
| 45, 46 | Restricted if every passage is restricted; classification on text independent of metadata | XR (batch 5) |
| 47 | Exclusion-ratio measurement and refill | XR (batch 5) |
| 48 | Shortlist in pinned, non-swappable memory | `mlock\|pinned\|swap` all repos |
| 52 | Output-token ceiling derived from the reserved cost, sent with the request | `max_tokens` in `N/billing/afford.py`, `N/chat_engine.py`, `N/billing/estimate.py` (likely partial) |

---
## Batch 11 — Pages 51–52 · Claim 53, Abstract, signature page, then consolidation

**Read:** claim 53 (thermal or power-driven substitution), 10 ABSTRACT, and the closing block ("Dated this ___", "Of [FIRM], Agent for the Applicant", Controller of Patents).

- **Claim 53:** XR to thermal (batches 4 and 7).
- **Abstract:** check that it describes only what the body describes, and that it is within the allowed length. The Indian practice limit is 150 words: count them and report the count as a fact, without judging legal compliance.
  - Each feature in the abstract gets an XR to its anchor.
- **Signature page placeholders** (`______`, `[FIRM]`): VI, Document defect, Low. Merge them with the page 1 placeholder entry as an XR.

**Final consolidation** (append-only, so add new sections and do not rewrite entries):
1. **Duplicates:** if two entries describe the same gap, append under `## Consolidation` → "VI-0xx duplicates NF-0yy; keep NF-0yy". In the artifact, show the duplicate as "Merged into".
2. **Coverage check:**
   - every independent claim 1–6 has at least one XR line
   - every theme in section 5 of the master plan was considered (write "no issues found" where true)
   - all 15 figures were compared
3. **Summary block** at the top of each artifact: totals by severity and by theme, plus a three-sentence plain-English summary for your manager. Example: "Core feature X exists in a simpler form; Y and Z are not built."
4. **Final publish** of both artifacts.
   - In the Google Doc, add the summary as entries under "Document defects" only if it is a defect. Otherwise give the three-sentence summary to the user, who decides whether to paste it at the top of the doc.
   - PROGRESS.md: Batch 11 Done, "Verification complete" with the date.
5. **Hand-off to the user:** the artifact links, the Google Doc link, and a list of the files to commit (`findings/*`, `.claude/plans/*`, `.claude/tools/*`). Do not commit them yourself.

**Done checklist:** entries and XR appended · consolidation section · artifacts republished · Google Doc updated · PROGRESS complete.
