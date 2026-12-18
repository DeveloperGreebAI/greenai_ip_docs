# Drawings (extracted from Concept_A_Drawings_Figures_1_to_15.pdf)

How made (Batch 0, 18 December 2026): Docker Desktop was paused and the host has no PDF tools, so the text was
read with a standard-library script (ReportLab PDF, base-14 fonts, ASCII85+Flate streams), lines grouped by y
position. Only the text labels and numerals are here; boxes, lines and arrows are not. No `figs/page_NN.png`
images were made. `pdf2md.py` (PyMuPDF, via Docker) is kept in this folder to make the images later.

**Figure map:** PDF page N shows FIG. N, for N = 1..15 (each sheet: "Sheet N of 15", footer "N/15").
Every sheet header names the applicant as "GREENAI SERVICES PRIVATE LIMITED".

## PDF page 1

GREENAI SERVICES PRIVATE LIMITED   Sheet 1 of 15
FIG. 1
Institutional computing installation  10
12  PREMISES BOUNDARY   OUTSIDE 12
500
BRANDED PORTAL
16
14
EXTERNAL NETWORK
INTERNAL PREMISES NETWORK
120
100  GATEWAY
110
FIRST INTERFACE
400a
EXTERNAL MODEL
120
SECOND INTERFACE
400b
EXTERNAL MODEL
300
DIRECTORY STORE
200  INFERENCE APPLIANCE
210   220   240
ACCELERATORS   STORE   HSM
Drawings to accompany the complete specification   1/15

## PDF page 2

GREENAI SERVICES PRIVATE LIMITED   Sheet 2 of 15
FIG. 2
Gateway appliance  100
100
102   104   106
PROCESSOR   ISOLATED MEMORY   CRYPTO MODULE
110  FIRST INTERFACE   120  SECOND INTERFACE
120a   120b
125
110a   110b
EGRESS GUARD
130
RETRIEVAL STAGE
135
CONTEXT ASSEMBLER
140
CLASSIFIER
150
ROUTER
160
ADMISSION CONTROLLER
170   180   190
AUDIT LOG   MONITORING   GOVERNANCE I/F
Drawings to accompany the complete specification   2/15

## PDF page 3

GREENAI SERVICES PRIVATE LIMITED   Sheet 3 of 15
FIG. 3
On-premises inference appliance  200
200
212  HIGH-BANDWIDTH FABRIC
210a   210b   210c   210d
258a   258b   258c
LARGE   MEDIUM   COMPACT
250  CONTROLLER
230
INTERNAL-ONLY NIC
252
RUNTIME / HOT-SWAP
253
KV NAMESPACE
260
THERMAL / POWER
254
EGRESS VERIFIER
256
TELEMETRY REPORTER
240  HSM
220  NON-VOLATILE STORE
242
ROOT KEY
222
KNOWLEDGE COLLECTIONS   244
mTLS CERTIFICATES
224
246
ENCRYPTED WEIGHTS
AUDIT SIGNING KEY
248
226
MODEL DECRYPTION KEYS
VECTOR / LEXICAL INDEX
Drawings to accompany the complete specification   3/15

## PDF page 4

GREENAI SERVICES PRIVATE LIMITED   Sheet 4 of 15
FIG. 4
Method of servicing an inference request
410
Receive authenticated request
at gateway 100
420
Retrieve candidates from 220
Evaluate entitlement per passage
Exclude non-entitled
430
Assemble context from
entitled passages only
440
Classify assembled context
classifier 140
450
Select venue and interface
Inhibit 120 if restricted
460
Pre-dispatch admission
controller 160
470
Dispatch, execute, return
Reconcile telemetry
Drawings to accompany the complete specification   4/15

## PDF page 5

GREENAI SERVICES PRIVATE LIMITED   Sheet 5 of 15
FIG. 5
Entitlement-bound retrieval and context assembly
510
Hybrid shortlist into buffer 133
pinned pages; address space
disjoint from dispatchers 153, 154
520
Entitlement of each passage
against directory 300 or cache 136
refill
fail closed
530
Discard and zeroise
every non-entitled passage
before any assembly
540
Transfer entitled passages
only, to assembler 135
550
Re-rank, deduplicate, truncate
into context buffer 137
Drawings to accompany the complete specification   5/15

## PDF page 6

GREENAI SERVICES PRIVATE LIMITED   Sheet 6 of 15
FIG. 6
Classification and interface-constrained routing
610
Ingest assembled context from buffer 137
144
142
RULE AND PROVENANCE
ENCODER
ENGINE
620 / 146
FAIL-CLOSED DECISION GATE
630
classification?
restricted or   unrestricted
uncertain
640
660
Bind to interface 110
Clearance record into
appliance 200
kernel verification map
then interface 120
to service 400, or 200
650
Inhibit interface 120
inhibitor 155
egress guard 125
Drawings to accompany the complete specification   6/15

## PDF page 7

GREENAI SERVICES PRIVATE LIMITED   Sheet 7 of 15
FIG. 7
Pre-dispatch admission control  (step 460)
710
Estimate accelerator occupancy
tier, tokens, KV footprint, queue
720
260
Test cost against remaining
temp /
hierarchical allocation
power
730
If over: substitute a lower-cost
model inside the permitted venue
740
Reserve and admit
Derive output-token ceiling
750
If none fits: defer or decline
760
Reconcile reservation against
256
measured consumption   telemetry
Drawings to accompany the complete specification   7/15

## PDF page 8

GREENAI SERVICES PRIVATE LIMITED   Sheet 8 of 15
FIG. 8
Passage-level exclusion of examination material
STUDENT QUERY
role: student
133  SHORTLIST
P1   P2   P3   P4   P5
P6   P7   P8   P9   P10
134
ENTITLEMENT EVALUATOR
blocks and wipes P2, P6, P9
137
CONTEXT BUFFER
P1, P3, P4, P5, P7, P8, P10 only
Drawings to accompany the complete specification   8/15

## PDF page 9

GREENAI SERVICES PRIVATE LIMITED   Sheet 9 of 15
FIG. 9
Prompt-only routing contrasted with assembled-context routing
Same benign faculty prompt
Retrieves unpublished grant memorandum
PROMPT-ONLY   ASSEMBLED CONTEXT
Classify the prompt   137
result: unrestricted   ASSEMBLED CONTEXT
Classifier on buffer 137
Restricted memorandum
restricted research
rides in the context
across network 16
155 inhibits 120
guard 125 drops egress
400
dispatch on 110 only
EXTERNAL SERVICE
200
ON-PREMISES APPLIANCE
inside boundary 12
Drawings to accompany the complete specification   9/15

## PDF page 10

GREENAI SERVICES PRIVATE LIMITED   Sheet 10 of 15
FIG. 10
Retrieval stage  130
130
131
QUERY EMBEDDING GENERATOR
132  HYBRID SEARCH
132a   132b
VECTOR INDEX   LEXICAL INDEX
refill
132c
COMBINER
133
SHORTLIST BUFFER
136
CACHE
134
EVALUATOR
300
DIRECTORY
135   137
ASSEMBLER   CONTEXT BUFFER
Drawings to accompany the complete specification   10/15

## PDF page 11

GREENAI SERVICES PRIVATE LIMITED   Sheet 11 of 15
FIG. 11
Classifier 140, router 150 and egress inhibition
140  CLASSIFIER   150  ROUTER
151
142
ENCODER   INTAKE
152
144
DESTINATION SELECTOR
RULE / METADATA
146
FAIL-CLOSED GATE
154
EXTERNAL DISPATCHER
153
INTERNAL DISPATCHER
157
SOCKET HOOK
110
FIRST INTERFACE
155
EGRESS INHIBITOR
125
EGRESS GUARD
252
STAGING ON 200
120
SECOND INTERFACE
Drawings to accompany the complete specification   11/15

## PDF page 12

GREENAI SERVICES PRIVATE LIMITED   Sheet 12 of 15
FIG. 12
Hierarchical allocation ledger  —  controller 160
INSTITUTION ALLOCATION
root
DEPARTMENT   DEPARTMENT
ROLE
ROLE   ROLE
PRINCIPAL   PRINCIPAL
soft-quota watermark   hard ceiling
alert only   pre-dispatch, enforced
states: reserve, then debit
reset timer
atomic
Drawings to accompany the complete specification   12/15

## PDF page 13

GREENAI SERVICES PRIVATE LIMITED   Sheet 13 of 15
FIG. 13
Institutional integration around installation  10
10  INSTALLATION
600
IDENTITY
500
PROVIDER
PORTAL
sync
300   220
DIRECTORY   STORE
700  
SOURCES
710
LMS
720
RESEARCH
730
100
ADMIN
GATEWAY
740
EXAMS
AUDITOR
verifies
170
HSM signature
AUDIT STORE
750
INGESTION
Drawings to accompany the complete specification   13/15

## PDF page 14

GREENAI SERVICES PRIVATE LIMITED   Sheet 14 of 15
FIG. 14
Request lifecycle, messages 1401 to 1418
500   100   300   220   200   400   170
Portal   Gateway   Directory   Store   Appliance   External   Audit
1401
1402
1403
1404
1405
1406
1407
1408
1409
1410
1411
1412
1413
1414
1415
1416
1417
1418
Drawings to accompany the complete specification   14/15

## PDF page 15

GREENAI SERVICES PRIVATE LIMITED   Sheet 15 of 15
FIG. 15
Sovereignty-preserving substitution  —  controller 160
Estimated cost exceeds
remaining allocation?
RESTRICTED CONTEXT   UNRESTRICTED CONTEXT
258a   400a
LARGE, on premises   FRONTIER TIER
258b   400b
MEDIUM, on premises   ECONOMY TIER
258c   258c
COMPACT, on premises   or local compact
DEFER
DEFER
IF NONE FITS
IF NONE FITS
260
THERMAL / POWER
Drawings to accompany the complete specification   15/15

