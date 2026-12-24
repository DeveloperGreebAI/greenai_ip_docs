# Fix list
## Start here
This tab tells you how to correct two files so that they describe GreenAI’s product as it is today: the Word file “GreenAI_Nexus_Concept_A_Complete_Specification” and the drawings PDF “Concept_A_Drawings_Figures_1_to_15”. You need nothing else. Read “The product today” first, because every item refers to it. Then work through the three groups: 12 items to remove, 46 to change and 9 to add, 67 in all.
Work on a copy of both files. Use the paragraph numbers, claim numbers and figure numbers as they are now throughout. Renumber paragraphs, claims, figures and reference numerals only once, at the end. The title and the main claims (Claims 1 to 6) must be agreed between your patent agent and GreenAI before the edits that depend on them are final. Those items say so. If you prefer to work from the top of the file, use the table “Find by place” near the end: it lists every paragraph, table, claim and figure with the items that touch it.
## The product today
### What GreenAI Nexus is
GreenAI Nexus is an online service that gives an institution, such as a university, one portal for AI chat. People sign in, choose a workspace and ask questions, and an AI model answers with numbered sources.
It runs today on servers GreenAI rents from outside hosting companies: the hosted version. A version installed on the institution’s own servers, with its own AI model, is planned: the on-premises version.
### What happens to one question
1. Sign-in: the platform issues a signed session and re-reads the account on every request.
2. Workspace and coin check: the user picks a workspace they may open; the platform checks that access and that the user has GreenAI coins.
3. Masking (optional): personal data the user typed may be replaced by placeholders, that is masked, before the text goes to an outside provider.
4. Model choice: the user’s pick or, in Auto, the platform’s.
5. Search: the whole workspace is searched. A ranking model that GreenAI runs orders the passages and the best 20 are kept. No passage is checked one by one.
6. Hold: the platform estimates the most the answer can cost and holds that many coins.
7. Answer: the question and numbered sources go to the model; the answer is streamed to the user.
8. Charge: the hold is settled against the real cost.
### Words used in the items
Workspace: an area for one subject, with its own instructions, models, tools and library. The legal workspace searches public Indian law; a custom workspace searches documents loaded for one institution. Whoever can open a workspace can search all of it.
Organisation tree: the institution, then sub-administrators, custom roles it names itself, and users; each position is a node. It decides which workspaces, models, tools and coins a node gets. A child inherits and may only narrow.
GreenAI coins: the unit that pays for AI use. Each user has a wallet. Administrators can pass coins down the tree; a request is checked only against the user’s own wallet.
Free use: a free allowance with a weekly and a five-hour limit for each person, under monthly budgets. The Super Admin, the platform’s top administrator, switches it on.
Auto: a setting in which the platform picks the cheapest model strong enough for the question.
Standard mode: an outside AI provider answers, through an outside AI gateway. Sovereign mode: question, retrieved text and answer stay on a model GreenAI runs on its own server, chosen by the user or set by the administrator for a workspace. It is under development; today it only switches Auto off.
Personal account: an individual who signs up alone, outside any institution; its chats are private.

TABLE: Topic | In the product today | Being built, stays in the document | Not in the product, comes out of the document
ROW: Access | Per workspace, through the organisation tree | Institution’s own login; its own name and logo | Rules for single passages; wiping passages from memory; release at a set time
ROW: Where it runs | Outside providers; Auto | Sovereign mode; the on-premises version and its hardware | Classifying retrieved text; seven classes; live classification
ROW: Search | Keyword search, ranking, best 20, numbered sources | Meaning-based search; near-duplicate removal; token limit | Repeat search; passage labels; intake from the institution’s systems
ROW: Budget | Coin hold and settlement; free use | Monitoring figures | Role or department budgets; accelerator units; waiting queue
ROW: Records | A record of each chat for administrators | Signed, hash-chained records; where each chat ran | Records of passage decisions and classes
ROW: Other | Optional masking of personal data; personal accounts; web search, images, speech, video, slides |  | 

## Remove
Delete this text. Nothing replaces it. Items are in the order of the document, from page 1 to page 52.
### R-01 · Page 6, ¶[0025] · “No latency penalty” promise and the speed figures
- **Where:** Page 6, ¶[0025]; Page 11, ¶[0046]
- **Now says:** ¶[0025]: “The first is that the isolation and the routing should be obtained without a latency penalty material in relation to the inference that follows.” ¶[0046] and the heading “5.3 Latency characteristics of the additional processing stages”: from “The entitlement evaluation and assembled-context classification stages introduced by the present invention” to “the route as soon as a restricted passage is detected.” (continues on Page 12, Line 1).
- **Do this:** In ¶[0025] delete the first subsidiary object, the sentence quoted above, and begin the next sentence “A subsidiary object is that an auditor…” (the second object is changed in C-06). Delete section 5.3 with its heading and ¶[0046]. The same speed figures in ¶[0084], ¶[0089], ¶[0139] and Claim 50 go with C-21, R-05, R-09 and R-07. Table 7 is in C-34.
- **Why:** The features these figures describe are not in the product, and no test measures the speed of the steps the product does have.
- **Review reference:** VI-012, VI-033
### R-02 · Page 9, ¶[0040] · Wiping denied passages from memory
- **Where:** Page 9, ¶[0040]; Page 23, ¶[0085]
- **Now says:** ¶[0040]: from “A further technical effect follows directly from the ordering of that isolation step” to “of memory management rather than of program logic alone.” ¶[0085]: from “The separation between the candidate shortlist buffer 133 and the model-facing context buffer 137” to the end of the paragraph.
- **Do this:** Delete ¶[0040] and ¶[0085] completely. The same memory wording in the Table 2 row “Entitlement granularity” is replaced in C-09.
- **Why:** The product never removes single passages, so there is nothing to wipe: a whole workspace is searched for everyone who can open it.
- **Review reference:** NF-004, NF-003
### R-03 · Page 10, ¶[0042] · Classifying the assembled text (the second main idea)
- **Where:** Page 10, ¶[0042]; Page 24, ¶[0087]; Page 24, ¶[0088]; Figure 9 (drawings PDF page 9) (delete the whole figure); Page 13, ¶[0049] (delete the bullet “Figure 9 is a comparative routing diagram”); Page 36, ¶[0130] (delete the paragraph for Figure 9)
- **Now says:** ¶[0042]: from “The classification performed upon the assembled context is a second and distinct isolation contribution”. ¶[0087]: from “Referring now to Figure 6, Figure 9 and Figure 11, once the context assembler 135 has constructed the a”. ¶[0088]: from “In the comparative scenario depicted in Figure 9, an authorised faculty principal submits an outwardly”.
- **Do this:** Delete ¶[0042], ¶[0087], ¶[0088], ¶[0130], the Figure 9 bullet in ¶[0049] and Figure 9. Renumber later figures once, at the end. Where ¶[0087] or ¶[0088] name the routing step (Figure 6, Figure 11), the routing wording is in C-20.
- **Why:** Nothing in the product gives the retrieved text a sensitivity class. The only content check reads what the user types, and only to mask personal data.
- **Review reference:** NF-005, VI-007, VI-008
### R-04 · Page 19, ¶[0069] · Per-passage access check at step 420 and 520
- **Where:** Page 19, ¶[0069]; Page 22, ¶[0081]; Page 22, ¶[0082]; Figure 4 (drawings PDF page 4) (box 420); Figure 5 (drawings PDF page 5) (boxes 520 and 530); Figure 10 (drawings PDF page 10) (boxes 134 (evaluator), 136 (cache) and the link to directory 300); Figure 14 (drawings PDF page 14) (messages 1405 and 1406, and the wiping of a denied passage)
- **Now says:** ¶[0069]: from “At step 420 (sequence 1403 to 1406), the retrieval stage 130 queries the non-volatile store 220” to “and the exclusion decision is logged to the audit writer 170.” ¶[0081]: from “At step 520, the per-passage entitlement evaluator 134 iterates over every candidate passage”. ¶[0082]: from “The entitlement evaluator 134 operates strictly under a fail-closed, deny-by-default rule”.
- **Do this:** Delete ¶[0069], ¶[0081] and ¶[0082]. Delete the boxes and messages listed under Where. Keep the search itself (step 510 in Figure 5, the search part of step 420 in Figure 4, messages 1403 and 1404 in Figure 14). Also delete the words “evaluating, for each candidate passage individually, an entitlement” wherever they appear in ¶[0028], ¶[0031], ¶[0032] (see C-02).
- **Why:** Nobody is checked passage by passage. Whoever can open a workspace can search all of it. See “Access” in The product today.
- **Review reference:** NF-003, VI-006, VI-008
### R-05 · Page 20, ¶[0071] · Classifier parts: encoder 142, rule engine 144, gate 146
- **Where:** Page 20, ¶[0071]; Page 24, ¶[0089]; Page 25, ¶[0090]; Page 26, ¶[0091]; Figure 4 (drawings PDF page 4) (box 440 “Classify assembled context”, and messages 1408 and 1409 in Figure 14); Figure 6 (drawings PDF page 6) (boxes 142, 144, the gate “620 / 146” and the decision “630 classification?”); Figure 11 (drawings PDF page 11) (boxes 142, 144, 146); Page 36, ¶[0127] (delete the words on the detection model and rule engine through the fail-closed gate); Page 37, ¶[0132] (delete the words on the classifier parts)
- **Now says:** ¶[0071] (step 440): from “At step 440 (sequence 1408 to 1409), the classifier 140 evaluates the assembled context held in buffer” to the end of the paragraph. ¶[0089]: from “As shown in greater detail in Figure 11, the classifier 140 preferably employs a hybrid dual-path detec” to the end of item 3 (Page 25). ¶[0090]: from “The determination made by the classifier 140 upon the assembled context is not reducible to a disjuncti” to “reach of any arrangement that inspects the tags alone.” ¶[0091]: from “The encoder 142 and the engine 144 are accordingly complementary rather than redundant”.
- **Do this:** Delete ¶[0071] (step 440), ¶[0089], ¶[0090] and ¶[0091] with their numbered lists. Delete box 440 in Figure 4. Delete the classifier boxes in Figures 6 and 11 and the matching words in ¶[0127] and ¶[0132]. The optional personal-data masking step takes their place (see A-04).
- **Why:** There is no sensitivity classifier, rule engine or decision gate. The privacy model finds personal data such as names and phone numbers and masks it; it gives no class and no confidence score.
- **Review reference:** NF-005, NF-021, VI-023, VI-007
### R-06 · Page 21, ¶[0078] · Repeat search to replace removed passages
- **Where:** Page 21, ¶[0078]; Page 21, ¶[0079]; Figure 5 (drawings PDF page 5) (delete the “refill” arrow at step 520); Figure 10 (drawings PDF page 10) (delete the “refill” arrow); Page 35, ¶[0126] (delete the sentence on the refill path and its limits); Page 37, ¶[0131] (delete the words on the refill path back to the search engine); Page 50, Claim 47
- **Now says:** ¶[0078]: from “Because entitlement is evaluated after the shortlist has been fetched rather than before” to “both the recall and the running time of that traversal.” ¶[0079]: from “The retrieval stage 130 therefore performs a bounded iterative refill.” to the end of the paragraph on Page 22, Line 1.
- **Do this:** Delete ¶[0078] and ¶[0079]. Delete the refill arrow from Figures 5 and 10 and the sentences about it in ¶[0126] and ¶[0131]. Delete Claim 47.
- **Why:** The search runs once and keeps the best results. No result is ever removed for access reasons, so nothing needs to be replaced.
- **Review reference:** NF-018, VI-030, NF-003
### R-07 · Page 26, ¶[0093] · Live classification while passages arrive, and early model loading
- **Where:** Page 26, ¶[0093]; Page 27, ¶[0094]; Page 27, ¶[0095]; Figure 11 (drawings PDF page 11) (box 252 “STAGING ON 200”, and any early-lock arrow); Page 38, ¶[0136] (delete the words on freeing budget held for a model that was replaced); Page 46, Claim 14; Page 50, Claim 50
- **Now says:** ¶[0093]: from “Streaming incremental classification embodiment.” to “the instant any” (Page 26, Line 13) and on to the end of the paragraph on Page 27, Line 1. ¶[0094]: from “The interval between early pinning and completion of assembly is further used to prepare the execution”. ¶[0095]: from “Early pinning concerns the route and not the audit record.”
- **Do this:** Delete ¶[0093], ¶[0094] and ¶[0095], the staging box in Figure 11, and the sentence in ¶[0136] about releasing budget held for a replaced model. Delete Claims 14 and 50.
- **Why:** Passages are never classified, so there is no running class to lock early. No model is loaded ahead of time.
- **Review reference:** NF-023, VI-012, VI-032, VI-030
### R-08 · Page 29, ¶[0100] · Waiting queue and deferral
- **Where:** Page 29, ¶[0100]; Page 31, ¶[0109] (third bullet, “Deferral, priority queueing, or refusal (step 750)”: keep only the refusal); Figure 7 (drawings PDF page 7) (box 750: change “defer or decline” to “decline”); Figure 15 (drawings PDF page 15) (delete both “DEFER IF NONE FITS” boxes; replace them with “REFUSE”); Page 49, Claim 44
- **Now says:** ¶[0100]: from “The router 150 also enforces a strict no-spillover fail-closed rule during hardware maintenance or peak congestion” to “through the second network interface 120.” ¶[0109] bullet: “Deferral, priority queueing, or refusal (step 750)”. Claim 44: “queueing deferred requests in a premises-encrypted priority queue”.
- **Do this:** Delete ¶[0100]. In ¶[0109] keep refusal and delete deferral and queueing. Do the same wherever the words “defer”, “deferral”, “deferred” or “priority queue” appear in the places listed in C-10 and C-36. In Claim 44 delete only the queueing part; C-36 lists the rest of that claim.
- **Why:** There is no waiting queue. A request is either sent or refused, with a message saying how many coins are needed.
- **Review reference:** NF-009, VI-010, VI-030
### R-09 · Page 39, ¶[0139] · Examples 1, 2, 7 and 8
- **Where:** Page 39, ¶[0139]; Page 39, ¶[0140]; Page 41, ¶[0145]; Page 41, ¶[0146]
- **Now says:** ¶[0139]: “Example 1 — student legal study query with passage-level leakage prevention.” ¶[0140]: “Example 2 — faculty research query with a benign prompt retrieving restricted grant data.” ¶[0145]: “Example 7 — compositional escalation from individually unrestricted passages.” ¶[0146]: “Example 8 — legacy passage carrying no provenance metadata.”
- **Do this:** Delete these four examples completely. Renumber the remaining examples once, at the end.
- **Why:** Each one depends on a per-passage access check, a sensitivity class, passage tags or a document intake with text recognition. The product has none of them.
- **Review reference:** NF-003, NF-005, NF-012, NF-019, NF-021, NF-022, VI-007
### R-10 · Page 40, ¶[0143] · Time-based release of exam papers (Example 5)
- **Where:** Page 40, ¶[0143]
- **Now says:** From “Example 5 — student examination-preparation session with embargoed past papers.” to “no interruption of live inference is required.”
- **Do this:** Delete ¶[0143] (Example 5). Renumber the later examples once, at the end.
- **Why:** Single documents cannot be released at a set time. Only a whole workspace can be opened or closed by date.
- **Review reference:** NF-027, NF-019, VI-028
### R-11 · Page 46, Claim 8 · Claims that go
- **Where:** Page 46, Claim 8; Page 46, Claim 10; Page 46, Claim 11; Page 46, Claim 13; Page 46, Claim 14; Page 47, Claim 24; Page 47, Claim 26; Page 49, Claim 42; Page 49, Claim 45; Page 50, Claim 46; Page 50, Claim 47; Page 50, Claim 48; Page 50, Claim 50
- **Now says:** Claim 8: “evaluating the entitlement for each candidate passage individually comprises consulting a directory store (300)”. Claim 10: “a short-lived entitlement cache (136)”. Claim 11: “evaluating of the entitlement is performed only upon the candidate passages held in the shortlist buffer (133)”. Claim 13: “determining the classification of the assembled cont”. Claim 24: “configured to hold retrieved candidate passages in an isolated shortlist buffer (133)”. Claim 42: “the remaining allocation is maintained in a hierarchical allocat”. Claim 45 and Claim 46: “determining the classification of the assembled cont”.
- **Do this:** Delete each of these claims. For each remaining claim that depends on a deleted claim, point it to the parent that stays. Claim 14 and Claim 50 go with R-07, Claim 47 with R-06. The deleted claims are: 8 (per-passage rules in the directory), 10 and 11 (access cache, parallel checks), 13 (encoder next to a rule engine), 14 (live classification), 24 (shortlist buffer that drops denied passages), 26 (classifier with encoder and rule engine), 42 (four-level ledger), 45 and 46 (combined passages, passage tags), 47 (repeat search), 48 (pinned memory), 50 (early model loading). Claim wording: to be agreed between your patent agent and GreenAI.
- **Why:** Each of these claims describes a part the product does not have: per-passage checks, classes, a four-level budget ledger, locked memory or early model loading.
- **Review reference:** NF-003, NF-004, NF-005, NF-018, NF-019, NF-021, NF-023, NF-024, VI-006, VI-013, VI-033, VI-034
### R-12 · Figure 8 (drawings PDF page 8) · Figure 8: exam passages blocked for a student
- **Where:** Figure 8 (drawings PDF page 8) (delete the whole figure); Page 13, ¶[0049] (delete the bullet “Figure 8 is a conceptual data-flow diagram”); Page 23, ¶[0086]; Page 36, ¶[0129] (delete the paragraph for Figure 8)
- **Now says:** ¶[0086]: from “Figure 8 concretely illustrates the technical effect of this intra-retrieval data-isolation mechanism.” to “structurally incapable of ever reaching any language model.” (Page 23 to Page 24, Line 1). ¶[0129]: from “Figure 8 (passage-level leakage prevention example): visually traces a student query retrieving ten”.
- **Do this:** Delete ¶[0086], ¶[0129], the Figure 8 bullet in ¶[0049] and the figure itself. Renumber later figures once, at the end.
- **Why:** The figure shows three of ten passages blocked for a student. The product returns the same passages to everyone who can open the workspace.
- **Review reference:** NF-003, NF-004
## Change
Replace or reword this text. Items are in the order of the document. Paste the new text where one is given.
### C-01 · Page 1, Title · Title and abstract
- **Where:** Page 1, Title; Page 52, Abstract
- **Now says:** Title: “GOVERNED INFERENCE GATEWAY WITH PASSAGE-LEVEL ENTITLEMENT-BOUND RETRIEVAL AND CONTEXT-CLASSIFIED INTERFACE ROUTING”. Abstract: “evaluates the requesting principal’s entitlement individually for each candidate passage” and “A classifier (140) determines a classification of the assembled context rather than of the request alone.”
- **Do this:** Mark the words “PASSAGE-LEVEL ENTITLEMENT-BOUND RETRIEVAL” and “CONTEXT-CLASSIFIED INTERFACE ROUTING” in the title, and the two abstract sentences quoted above, as no longer matching the product. Repeat the same change in the title on page 52. In the abstract, the passages about the two network interfaces, the on-premises appliance and the hardware security module stay (on-premises version). The words about “restricted” context sent “solely through the first network interface” need the agreed wording. What is true instead: each workspace is searched as a whole for the people who can open it; a request goes to our own model only when sovereign mode is chosen by the user or set by the administrator for the workspace, and otherwise to an outside AI provider; and a budget in GreenAI coins is checked and held before each answer. Wording: to be agreed between your patent agent and GreenAI, together with the claims.
- **Why:** Per-passage access and automatic classification of the retrieved text are not in the product. They are the two main ideas of the title.
- **Review reference:** NF-003, NF-005, VI-006, VI-007, NF-006, NF-001
### C-02 · Page 2, ¶[0001] · Field, problems solved, objects and summary of aspects
- **Where:** Page 2, ¶[0001]; Page 2, ¶[0003]; Page 6, ¶[0020]; Page 6, ¶[0021]; Page 6, ¶[0022]; Page 6, ¶[0024]; Page 6, ¶[0027]; Page 6, ¶[0028]; Page 7, ¶[0029]; Page 7, ¶[0030]; Page 7, ¶[0031]; Page 8, ¶[0032]; Page 8, ¶[0033]; Page 8, ¶[0034]; Page 8, ¶[0035]; Page 8, ¶[0036]
- **Now says:** ¶[0003] items (i) to (iv), starting “(i) eliminating intra-repository information leakage during retrieval-augmented generation (RAG)”. ¶[0020]: “rather than as a policy asserted in software”. ¶[0021]: from “The invention seeks to evaluate the entitlement of the requesting principal against each candidate passage separately” to “incapable of reaching a language model at all.” ¶[0022]: “A third object follows from the first two.” ¶[0024]: “to admit, downgrade or defer it against the allocation remaining to the principal’s role”. ¶[0028] to ¶[0033]: the six aspects, which repeat Claims 1 to 6.
- **Do this:** Mark these words as no longer matching the product: “passage granularity”, “entitlement … against each candidate passage”, “classification … on the assembled context”, “classification-driven physical network routing”, “allocation remaining to the principal’s role”, “defer”, and “accelerator capacity”. What is true instead: (a) a workspace is searched as a whole for the users who can open it; (b) in sovereign mode (under development) the question, the retrieved text and the answer stay on a model GreenAI runs, and otherwise an outside AI provider answers; (c) the physical separation of network ports and the on-premises appliance belong to the on-premises version, which stays; (d) a budget in GreenAI coins is estimated and held before each answer and settled after it, with no budget per role or department and no waiting queue. In ¶[0020] delete “rather than as a policy asserted in software” unless the sentence is kept for the on-premises version only. ¶[0027] to ¶[0036] repeat the claims, so their wording follows the agreed claims. Wording: to be agreed between your patent agent and GreenAI, together with the claims.
- **Why:** These paragraphs state the first two ideas (per-passage access, classification of the assembled text) and the third idea in terms of accelerators and role budgets. The product has none of these as described.
- **Review reference:** NF-003, NF-005, NF-009, VI-006, VI-007, VI-009, VI-010
### C-03 · Page 2, ¶[0002] · Hosted and on-premises: wording about the premises
- **Where:** Page 2, ¶[0002]; Page 15, ¶[0052]; Page 15, ¶[0053]; Page 15, ¶[0054]; Page 16, ¶[0056]; Page 16, ¶[0057]; Page 34, ¶[0122]; Page 38, ¶[0137] (intro, “deployed as follows”: see A-09)
- **Now says:** ¶[0002]: “a hardware-anchored managed artificial intelligence operating environment”. ¶[0056]: “By physically locating the knowledge store 220, the directory store 300, the gateway appliance 100”. ¶[0052]: “arranged across a physical p”.
- **Do this:** Keep every hardware part. In ¶[0002] replace “a hardware-anchored managed artificial intelligence operating environment” with “a managed artificial intelligence operating environment that may be hosted or installed on the institution’s own premises”. In ¶[0052], ¶[0053], ¶[0056], ¶[0057] and ¶[0122] add at the start of the description of the premises the words “In the on-premises version”. In ¶[0054] the institutional firewall belongs to the institution and to the on-premises version. Add the hosted version: A-02.
- **Why:** The hardware is the on-premises version, which stays. Today the product runs as software on rented servers outside the institution.
- **Review reference:** NF-001, NF-007, NF-008, NF-014, NF-026
### C-04 · Page 3, ¶[0007] · Roles are a tree the institution builds
- **Where:** Page 3, ¶[0007]; Page 15, ¶[0054]
- **Now says:** ¶[0007]: “authoritative role-based access tailored to distinct institutional principals (including faculty, students, researchers, administrators, and institutional leaders)”. ¶[0054]: “categorised by authoritative roles such as faculty, students, researchers, administrators, and institutional leaders”, and “one or more institutional roles”.
- **Do this:** Replace the first quoted phrase and the second quoted phrase with the new text below. In ¶[0054] replace “and one or more institutional roles” with “and a position in the institution’s organisation tree”. Leave “institution-branded portal” as it is: institution branding is under development and stays.
- **New text:** ¶[0007]: “access that follows an organisation tree built by the institution, in which an administrator creates sub-administrators and custom roles that the institution names itself (for example faculty or student), to any depth, with users placed under them”. ¶[0054]: “placed by the institution in an organisation tree of administrators, sub-administrators, custom roles and users”.
- **Why:** The product has no fixed faculty, student or researcher roles. Accounts have three roles only (super admin, admin, user), and the institution names the levels of its own tree.
- **Review reference:** VI-004
### C-05 · Page 4, ¶[0015] · Prior-art comparison, three contributions and distinctions
- **Where:** Page 4, ¶[0015]; Page 4, ¶[0016]; Page 5, ¶[0017]; Page 5, ¶[0018]; Page 5, ¶[0019]; Page 5, Table 1 (rows “Entitlement granularity”, “Target of sensitivity classification”, “Pipeline ordering”, “Resource and budget governance”); Page 9, ¶[0038]; Page 9, ¶[0039]; Page 10, ¶[0041]; Page 11, ¶[0044]; Page 11, ¶[0045]; Page 12, ¶[0047]; Page 12, ¶[0048]
- **Now says:** ¶[0039]: “First technical contribution — intra-retrieval passage-granularity data isolation.” ¶[0041]: “Second technical contribution — assembled-context classification driving physical interface selection.” ¶[0044]: “Third technical contribution — pre-dispatch accelerator admission control.” ¶[0047] items (a) to (d). ¶[0048]: from “The technical consequence of that ordering may be stated directly.”
- **Do this:** Rewrite sections 2.4 and 5.2 to 5.4 around the idea the patent agent and GreenAI agree. What no longer matches: the first contribution (per-passage access), the second (classification of the assembled text), the ordering “retrieve, check each passage, assemble, classify, then route”, and the third as written (accelerator capacity, role allocation, deferral, filtering of cheaper models by class). What is true instead: a workspace is the unit of access; routing follows the chosen mode; the budget is a coin hold and settlement (see C-10). Table 1 cells that quote these ideas follow; Table 2 is in C-09. Table 1 (Page 5) calls “collection-level portal access control” and “classify prompt, route, infer” prior art: today’s product works exactly that way, so the novelty argument has to be rebuilt. In ¶[0045] delete the words on deferral, queue and thermal limits and the filtering by classification. Wording: to be agreed between your patent agent and GreenAI, together with the claims.
- **Why:** The three contributions describe features the product does not have (per-passage check, classifier, accelerator-based admission). Table 1 lists what the product does today as prior art.
- **Review reference:** NF-003, NF-005, NF-009, VI-006, VI-007, VI-008, VI-010
### C-06 · Page 6, ¶[0025] · Audit record: what is stored and what is proved
- **Where:** Page 6, ¶[0025]; Page 10, ¶[0043]; Page 29, ¶[0099]; Page 33, ¶[0114]; Page 33, ¶[0116]; Page 33, Table 6 (rows 6 to 12); Page 37, ¶[0135] (message 1418); Page 42, Table 7 (row “Ex-post verifiability”: see C-34); Page 44, Claim 3; Page 47, Claim 20; Page 48, Claim 28
- **Now says:** ¶[0025]: “no restricted assembled context was ever transmitted upon the external interface”. Table 6 rows “retrieval_summary”, “context_classification”, “admission_accounting”. ¶[0116]: “appends a structured audit record to an”.
- **Do this:** ¶[0025] and ¶[0043]: replace “no restricted assembled context was ever transmitted upon the external interface” with “no sovereign request was ever sent to an outside AI provider”. Keep the tamper-evident, signed, hash-chained records. In Table 6 delete the row “context_classification” and, in “retrieval_summary”, the words “individually entitled count, excluded passage identifiers and deny codes” (keep “identifiers of the passages used, without raw passage text”), and in “admission_accounting” delete “substitute or defer” and write “admit, substitute or refuse”. Add to “routing_and_egress_proof” where the chat ran (standard, or sovereign on GreenAI’s server). Delete the words about passages being excluded from ¶[0099] and ¶[0116]. In Claim 20 delete “each per-passage entitlement decision, assembled-context classification”. In Claims 3 and 28 and ¶[0135] message 1418 delete “class”. Claim wording: to be agreed between your patent agent and GreenAI. In the hosted version the signing key is a server key; in the on-premises version it is held in the hardware security module.
- **Why:** Each chat already leaves a record that administrators see. The product will add where the chat ran, the ids of the passages used and a signed hash chain. It will never record passage denials or classes.
- **Review reference:** NF-010, NF-013, NF-025, NF-003, NF-005, NF-009
### C-07 · Page 6, ¶[0026] · Single sign-on stays; repository connectors and policy epoch go
- **Where:** Page 6, ¶[0026]; Page 15, ¶[0055]; Page 33, ¶[0117]; Page 38, ¶[0137] (bullet on the directory: see C-12); Page 48, Claim 36
- **Now says:** ¶[0026]: “integrates with the identity provider and the knowledge repositories it already operates”. ¶[0055] (Page 16, Line 1): “synchronised with the institution’s master identity provider 600”. ¶[0117]: from “Through standard protocol adapters (LDAPv3, Kerberos or Active Directory, SAML 2.0, OIDC)” to “immediately revoked at passage granularity.”
- **Do this:** Keep the identity provider and single sign-on in ¶[0055] (the synchronisation sentence on Page 16, Line 1): they are under development. The rest of ¶[0055] is in C-12 and C-13. In ¶[0026] delete “and the knowledge repositories it already operates”. In ¶[0117] replace the whole text with the new text below. In Claim 36 delete “and passage entitlements remain authoritative” and keep the sync with the identity provider; claim wording is for your patent agent.
- **New text:** ¶[0117]: “Referring to Figure 13, the institutional computing installation 10 integrates into the institution’s identity estate. Through OpenID Connect and, in a further embodiment, SAML 2.0, a user signs in with the institution’s existing login and is placed in the organisation tree of the directory store 300. The product’s own login remains available as a fallback. In the on-premises version the same sign-in runs against the institution’s own login server.”
- **Why:** Sign-in through the institution’s own login is being built. Connectors to the institution’s document systems are not planned, and there is no policy epoch.
- **Review reference:** NF-011, NF-003, NF-012
### C-08 · Page 6, ¶[0026] · Fail-closed means the chat is refused
- **Where:** Page 6, ¶[0026]; Page 20, ¶[0072]; Page 41, ¶[0147] (Example 9: see C-33); Page 26, Table 5 (row “RESTRICTED_FAIL_CLOSED”: goes with C-23)
- **Now says:** ¶[0026]: “a fail-closed and auditable environment”. ¶[0072]: “(or where classification fails closed due to low confidence or fault)”.
- **Do this:** Keep “fail-closed” in ¶[0026] and add the new sentence after it. Delete the words in ¶[0072] quoted above, which are replaced by C-20.
- **New text:** “In the hosted version, personal-data masking is switched on and set to fail closed: if the masking check cannot run, the chat is refused and nothing is sent to the AI model.”
- **Why:** In production the masking check runs and refuses the chat if it cannot run. It does not move the chat to another server, and there is no classifier confidence to fail on.
- **Review reference:** VI-011, NF-021, NF-005
### C-09 · Page 9, Table 2 · Table 2: position of the invention
- **Where:** Page 9, Table 2
- **Now says:** Rows “Entitlement granularity”, “Target of sensitivity classification”, “Pipeline ordering”, “Sovereignty enforcement mechanism”, “Resource and budget governance”. Row “Pipeline ordering”: “Retrieve candidates, evaluate entitlement per passage, exclude, assemble, classify the assembled context, then select the physical interface.”
- **Do this:** Replace the right-hand cell of each row with the new text. Table 2 answers the columns of Table 1, so its rows follow the idea your patent agent and GreenAI agree in C-05.
- **New text:** Entitlement granularity: “Access is decided for a whole workspace, through the user’s place in the organisation tree; everyone who can open a workspace can search all of it.” Target of sensitivity classification: “Private material is protected by sovereign mode, chosen by the user or set by the administrator for a workspace; personal data in the user’s own words may be masked.” Pipeline ordering: “Check access and coins, optionally mask personal data, choose the model by mode, search the workspace, assemble the context, hold the estimated cost, send, then settle.” Sovereignty enforcement mechanism: “In sovereign mode the request runs only on a model that GreenAI operates (under development). In the on-premises version, two segregated interfaces, 110 facing the premises network 14 and 120 facing the external network 16, with an egress guard 125 on interface 120.” Resource and budget governance: “The most an answer can cost is estimated in GreenAI coins and held on the user’s own wallet before dispatch, then settled against the real cost afterwards.”
- **Why:** The table states the position of the invention against the prior art. Each cell has to say what the product does.
- **Review reference:** VI-006, VI-007, VI-008, VI-009, VI-010, NF-004
### C-10 · Page 11, ¶[0045] · Budget: coins estimated, held and settled
- **Where:** Page 11, ¶[0045]; Page 20, ¶[0073]; Page 21, ¶[0075]; Page 29, ¶[0101]; Page 29, ¶[0102]; Page 30, ¶[0103]; Page 30, ¶[0104]; Page 30, ¶[0106]; Page 31, ¶[0108]; Page 31, ¶[0109]; Page 31, ¶[0110]; Page 32, ¶[0112]; Page 32, ¶[0113]; Page 8, ¶[0033] (aspect 6: wording follows the claim); Page 6, ¶[0028] (aspect 1: the words “deferring the request”)
- **Now says:** ¶[0102]: “At step 710, prior to dispatching an inference request through either interface 110 or 120”, and the relation “Cest(M) = αM × (cpre(M) × Tin + cdec(M) × Tout)”. ¶[0073]: “compares the estimated cost against the remaining hierarchical allocation associated with the role (and department or individual quota)”. ¶[0113]: “At step 760, upon completion of inference execution on the on-premises inference appliance 200”.
- **Do this:** Rewrite ¶[0073], ¶[0075], ¶[0101] to ¶[0104], ¶[0106], ¶[0108] to ¶[0110], ¶[0112] and ¶[0113] to describe the coin estimate, hold and settlement, using the new text. Delete the relation “Cest” with its terms for accelerator memory and queue (the factors β, γ, Kmem, Qdepth) and ¶[0103], ¶[0104] and ¶[0106] which explain them. Delete all words about role allocations, accelerator capacity, telemetry from the appliance, temperature and power (the appliance’s own temperature monitoring in ¶[0066] stays for the on-premises version), thermal substitution in ¶[0112], and deferral (see R-08). Delete the filter of substitutes by classification: the two branches of ¶[0109] become the sovereign and standard paths of the new text (Figure 15 is in C-46).
- **New text:** ¶[0102] replacement: “At step 710, before the request is dispatched, the admission controller 160 estimates the most the answer can cost, in GreenAI coins. The estimate is the price per input token of the chosen model times the estimated number of input tokens, plus the price per output token times the maximum number of answer tokens allowed for the call, plus any fixed fees, converted into coins.” ¶[0108] replacement: “At step 720 the admission controller 160 atomically checks the user’s own coin balance and holds the estimated amount; the user’s wallet is locked during the check, so two requests cannot spend the same coins. Coins may have been passed down the organisation tree in advance, but each request is checked only against that user’s own balance. The top administrator is never charged.” ¶[0109] replacement: “If the estimated cost exceeds the coins the user has, the admission controller steps down according to the mode of the request. Sovereign substitution path (left branch of Figure 15): the request may step down across the models that GreenAI runs on its own server (258a, then 258b, then 258c) and is never sent to an outside AI provider. Standard substitution path (right branch of Figure 15): in Auto mode the controller selects a cheaper outside model (400a or 400b) or a smaller model 258b or 258c, or drops web search; for a model the user chose, the answer is shortened to fit. Refusal (step 750): if even the lowest-cost option exceeds the user’s coins, the request is refused with a message saying how many coins are needed and how many are left. A request is never queued. A second request is refused while an answer is still being written. No silent overspend occurs.” ¶[0113] replacement: “At step 760, after the answer has been streamed, the hold is released and the real cost, as reported by the AI provider, is charged to the user’s wallet. Any part that exceeds the hold and cannot be paid is recorded as a loss.”
- **Why:** A coin version exists and runs on every paid answer: estimate the most it can cost, hold it, settle after. It counts coins, not accelerator use, uses the user’s own wallet, refuses instead of queuing, and has no role allocation.
- **Review reference:** VI-010, VI-025, NF-009, VI-012
### C-11 · Page 14, ¶[0050] · Table 3: numerals
- **Where:** Page 14, ¶[0050]; Page 14, Table 3 (rows for 130, 131–137, 140, 142–146, 150, 160, 180, 300, 700, and the last row 710–760)
- **Now says:** ¶[0050]: “summarises the principal reference numerals utilised across Figures 1 to 15”. Rows: “140 | Assembled-context classifier”, “142–146 | Encoder model, deterministic rule engine, fail-closed gate”, “700 | Institutional knowledge sources (710–740) and ingestion pipeline (750)”, “710–760 | Method steps of Figure 7 (admission control)”.
- **Do this:** Add the rows 110a–110b and 120a–120b (bonded network cards), 132a–132c (meaning-based index, keyword index and combiner) and 212 (accelerator fabric). Delete the rows for 140 and 142–146 and the evaluator and cache in 131–137 (keep 131 to 133, 135, 137). Keep 700 but rename 710–740 and 750 as in C-13 so that no number is used twice: the knowledge sources and the intake box get numbers that do not clash with the steps 710 to 760 of Figure 7; update the text, Figures 7 and 13 and the claims with the new numbers. Renumber figures, paragraphs and claims only once, at the end.
- **Why:** Numbers 710 to 750 are used twice, six numerals are missing, and the deleted parts must leave the table.
- **Review reference:** VI-014, VI-015, NF-012, NF-017
### C-12 · Page 15, ¶[0055] · Directory store is the organisation tree
- **Where:** Page 15, ¶[0055]; Page 14, Table 3 (row “300 | Directory store (roles and passage entitlements)”: delete “and passage entitlements”); Figure 1 (drawings PDF page 1) (box 300: label stays “DIRECTORY STORE”); Figure 13 (drawings PDF page 13) (box 300: no change to the box); Page 38, ¶[0137] (bullet “Directory store 300 and identity integration”); Page 33, ¶[0117] (see C-07)
- **Now says:** ¶[0055]: from “The directory store 300 resides inside the premises boundary 12 and maintains authoritative definitions” to “passage-level entitlements mapped to institutional knowledge collections.” ¶[0137] bullet: from “Directory store 300 and identity integration: a replicated, in-memory indexed LDAP” to “exposing sub-5-millisecond passage entitlement lookups to gateway evaluator 134.”
- **Do this:** Replace the first sentence of ¶[0055] with the new text below. Replace the ¶[0137] bullet (it also continues on Page 39, Line 1) with the second new text. In Table 3 delete “and passage entitlements” from the row for 300.
- **New text:** ¶[0055]: “The directory store 300 is the organisation tree kept by the platform: the institution at the top, then sub-administrators, custom roles and users. For each node it holds which workspaces are switched on, which models and tools are allowed, and how many GreenAI coins the node holds, and these are passed down the tree. A child node inherits the settings of its parent and may only narrow them. An administrator manages only their own branch. In the hosted version the directory store 300 is held by the platform; in the on-premises version it resides inside the premises boundary 12.” ¶[0137] bullet: “Directory store 300 and identity integration: the organisation tree held in a replicated database, synchronised through OpenID Connect or SAML 2.0 with the university’s master identity provider 600.”
- **Why:** The tree already decides which workspaces, models, tools and coins each unit gets. It does not hold attribute rules or per-passage rights, and there is no lookup time to quote.
- **Review reference:** VI-013, NF-003, NF-011
### C-13 · Page 15, ¶[0055] · Document intake: our team prepares and loads the documents
- **Where:** Page 15, ¶[0055]; Page 33, ¶[0118]; Page 37, ¶[0134] (Figure 13 description: replace “feeding secure on-premises ingestion pipeline 750 into store 220” by the sentence below); Page 14, Table 3 (row “700 | Institutional knowledge sources (710–740) and ingestion pipeline (750)”); Figure 13 (drawings PDF page 13) (boxes 700, 710 to 750); Page 49, Claim 37; Page 47, Claim 19
- **Now says:** ¶[0055] (Page 16, Line 1): from “Institutional knowledge collections—encompassing examination papers” to “directly coupled to the internal network 14.” ¶[0118]: from “The secure on-premises ingestion pipeline 750 connects to institutional repositories 700” to “and atomically updates partitions 222 and 226.” Claim 37: the on-premises ingestion pipeline (750).
- **Do this:** Replace the ¶[0055] sentence on ingestion and all of ¶[0118] with the new text below. In Figure 13 delete the arrows from sources 710 to 740 and the box 750 “INGESTION”; draw one arrow “collections prepared and loaded by GreenAI” into store 220. Renumber the clashing numerals 710 to 750 as in C-11. Claim 37 (pipeline 750 from sources 710 to 740, “keeping passage-level entitlement data without stopping live use”) no longer matches. Claim 19 lists collections of “examination papers, grading rubrics” and the roles; see C-37.
- **New text:** ¶[0055] sentence: “Institutional knowledge collections, for example a syllabus or a set of institutional documents, are prepared by GreenAI from the documents the institution provides and are loaded into a search collection used only by that institution’s workspace.” ¶[0118]: “A custom workspace is set up in the same way as the legal workspace. GreenAI takes the documents the institution provides, prepares them, splits them into passages and loads them into a search collection that only that institution’s workspace uses, and the AI answers from it. Users do not upload documents into the collection, and nothing is taken in continuously from the institution’s own systems.” ¶[0134]: “institutional knowledge collections prepared and loaded by GreenAI into store 220”.
- **Why:** There is no always-running pipeline, no connector to the institution’s systems and no text recognition step. The team loads each custom collection by hand.
- **Review reference:** NF-012, VI-014, VI-016
### C-14 · Page 17, ¶[0060] · Who can read chats
- **Where:** Page 17, ¶[0060]
- **Now says:** ¶[0060] item 6: “without gaining access to raw restricted user contexts”.
- **Do this:** Delete the words quoted above and add the new text below in their place. Delete any mention of “sensitivity taxonomy policies” in the same sentence.
- **New text:** “An institution’s administrators can read the chats of the institutional users in their part of the organisation tree, and a user can read the chats of the people who report to them. The chats of personal accounts are private to their owner.”
- **Why:** Administrators can read their users’ chats. The sentence promised the opposite.
- **Review reference:** VI-017, NF-005
### C-15 · Page 17, ¶[0060] · Context assembly as it works today
- **Where:** Page 17, ¶[0060]; Page 20, ¶[0070]; Page 23, ¶[0083]; Figure 5 (drawings PDF page 5) (boxes 540 and 550); Page 35, ¶[0126] (Figure 5 description, step 540 and 550)
- **Now says:** ¶[0083]: from “At step 540, only the passages that individually passed entitlement evaluation are transferred” to “guaranteeing that non-entitled content never enters the buffer 137.” ¶[0070]: “At step 430 (sequence 1407), the context assembler 135 receives solely the surviving entitled passages”.
- **Do this:** Replace ¶[0083] with the new text below. In ¶[0070], ¶[0060] item 2 and ¶[0126] delete “entitled” and “surviving entitled”. In Figure 5 box 540 becomes “Pass the best passages to assembler 135” and box 550 becomes “Re-rank, remove repeats, number the sources”. Near-duplicate removal by cosine similarity and a limit by tokens stay in the text as options under development: use “may”.
- **New text:** “At step 540, the passages returned by the search are transferred to the context assembler 135. At step 550, the context assembler 135 re-orders the passages with a self-hosted ranking model, removes exact repeats (the same passage identifier), keeps a fixed number of the best passages, and labels each as a numbered source with its title, court, case number and a link. It may further remove near-duplicate passages by similarity of their text and may limit the passages by size in tokens. The numbered source markers in the answer are shown to the user as links. If no passages are found, or the search fails, the request continues without sources.”
- **Why:** Assembly exists but without an access check. The ranking is by count (the best 20), not by token budget.
- **Review reference:** VI-021, NF-020, NF-003
### C-16 · Page 17, ¶[0060] · The real order of the steps
- **Where:** Page 17, ¶[0060]; Page 19, ¶[0067]; Page 35, ¶[0125] (Figure 4 description); Figure 4 (drawings PDF page 4) (boxes 420, 430, 440, 450: see the figure items)
- **Now says:** ¶[0060]: “executes six tightly coupled functional subsystems in a strict, mandatory pipeline sequence”. ¶[0067]: the list of steps 410 to 470. Table 2 (Page 9, Line 6): “Retrieve candidates, evaluate entitlement per passage, exclude, assemble, classify the assembled context, then select the physical interface.”
- **Do this:** Wherever the document gives the order of the steps, replace it with the new text. Delete the entitlement evaluation from subsystem 1 and delete subsystem 3 (classifier 140) in the list in ¶[0060]; move the router (subsystem 4) before the retrieval stage, and renumber the list. Table 2 is in C-09; ¶[0036], ¶[0047] and ¶[0048] follow C-05.
- **New text:** “The steps run in this order: the gateway checks the user’s access to the workspace and the user’s GreenAI coins (step 410); personal data in what the user typed may be masked; the model is chosen according to the mode of the request, either a model that GreenAI runs (sovereign mode, under development) or a model of an outside AI provider (step 450); the workspace is searched (steps 420 and 510) and the passages are assembled with numbered sources (steps 540 and 550); the estimated cost is held in GreenAI coins (step 460); the request is sent to the model and the answer is streamed to the user (step 470); and the hold is settled against the real cost.”
- **Why:** The product checks access and coins first, masks personal data in the user’s own words, searches, holds coins after the model is chosen, sends to the model, then settles.
- **Review reference:** VI-008, NF-003, NF-005
### C-17 · Page 18, ¶[0063] · Hardware security module, or an equivalent key store
- **Where:** Page 18, ¶[0063]; Page 14, Table 3 (row 240 “Hardware security module (HSM)”); Page 48, Claim 30; Page 48, Claim 32
- **Now says:** ¶[0063]: “The hardware security module 240 (for example, a FIPS 140-3 Level 3 certified PCIe HSM card or dedicate”.
- **Do this:** Keep the hardware security module for the on-premises version. At its first mention in ¶[0063] and in Table 3 write “a hardware security module or an equivalent key store, so that a software or cloud key store also fits”. In the same way allow the equivalent in Claims 30 and 32. Claim 3 names the module and is covered in C-35. In the hosted version the keys are server settings, not a module.
- **New text:** “a hardware security module 240 or an equivalent key store (for example a software or cloud key store)”
- **Why:** The product has no hardware security module today. The on-premises version will use one, and an equivalent key store must also fit.
- **Review reference:** NF-014, NF-013
### C-18 · Page 18, ¶[0064] · Cache pages per user; move ¶[0065]
- **Where:** Page 18, ¶[0064]; Page 18, ¶[0065]; Figure 3 (drawings PDF page 3) (box 253 “KV NAMESPACE”: keep; no scrubbing is drawn); Page 35, ¶[0124] (last sentence of the Figure 3 description); Page 50, Claim 51
- **Now says:** ¶[0065]: “and the policy epoch current at the time of the entitlement determination” and “and a page is overwritten before it is returned to the paged allocator”. ¶[0124]: “the namespace key and the scrubbing of a page prior to its return to that allocator being indicated.”
- **Do this:** Move ¶[0065] after the three bullets that follow it (or after the bullet for 252), so that the three modules directly follow ¶[0064]. In ¶[0065] delete “the role set under which the request was authorised, and the policy epoch current at the time of the entitlement determination”, change “keyed by the requesting principal” to “keyed by a per-user cache key”, change “a page is overwritten before it is returned” to “a page may be overwritten before it is returned”, and delete “complementing the isolation established upstream within the buffers 133 and 137 of the gateway appliance 100”. In ¶[0124] delete the words quoted above. Claim 51 follows; claim wording is for your patent agent.
- **New text:** “A namespaced allocator 253 of the manager 252 therefore allocates key-value cache pages for a request within a namespace keyed by a per-user cache key, so that cached text is reused only between requests of the same user, and cache sharing may also be switched off.”
- **Why:** Under development: each request to GreenAI’s own model server will carry a per-user cache key. Wiping every page before reuse is not a standard option, so it can only be “may”.
- **Review reference:** NF-015, VI-019, VI-030, NF-004
### C-19 · Page 19, ¶[0068] · How sign-in works today
- **Where:** Page 19, ¶[0068]; Figure 4 (drawings PDF page 4) (box 410 label “Receive authenticated request at gateway 100”: no change needed); Figure 14 (drawings PDF page 14) (messages 1401 and 1402: no change to the drawing); Page 47, Claim 21
- **Now says:** ¶[0068]: “a multimodal or voice input normalised to text prior to request formation” and “validates the principal’s cryptographically signed identity assertion carrying a principal identifier, an authoritative role set, and a department identifier, and assigns a unique request correlation identifier.” Claim 21: voice or multimodal input turned into text “within the premises prior to retrieving candidate passages”.
- **Do this:** Replace the sentence quoted from ¶[0068] and the words about voice input with the new text below. In Claim 21 the voice step no longer matches: uploaded audio goes to the AI model as audio. Claim wording: to be agreed between your patent agent and GreenAI.
- **New text:** “After sign-in the platform issues a signed session that carries the user, their role and their place in the organisation tree, and the gateway appliance 100 checks that signature and reads the user’s account again on every request. Where the institution’s own login is used (an embodiment under development), the session is issued after that login succeeds. An uploaded audio file is passed to the model as audio.”
- **Why:** The product signs a session, not a role set. It has one role per account and gives requests no correlation number of their own. Audio is not turned into text first.
- **Review reference:** VI-018, NF-011, VI-004
### C-20 · Page 20, ¶[0072] · Routing follows the mode, not a class
- **Where:** Page 20, ¶[0072]; Page 20, ¶[0074]; Page 27, ¶[0096]; Page 36, ¶[0127] (Figure 6 description); Page 37, ¶[0132] (Figure 11 description); Figure 6 (drawings PDF page 6) (boxes 610 to 660); Figure 11 (drawings PDF page 11) (boxes 151 to 157)
- **Now says:** ¶[0072]: from “At step 450 (sequence 1410), the router 150 determines the eligible execution domain” to “(in addition to on-premises models if preferred by cost or latency policy).” ¶[0096]: from “Continuing with Figure 6 and Figure 11, the router 150 receives the assembled context buffer 137” to “lower in cost than external pricing.” (Page 28, Line 1). ¶[0074]: “upon admission, the router dispatches the inference request”.
- **Do this:** Replace ¶[0072] and ¶[0096] with the new text. In ¶[0074] delete the words “and the clearance token” if present and keep the rest. Redraw Figure 6: step 610 “Ingest the request and its mode”; step 630 asks “mode? standard or sovereign”; step 640 “Bind to interface 110, appliance 200” for sovereign; step 650 “Inhibit interface 120, inhibitor 155, egress guard 125” (on-premises version); step 660 “interface 120 to service 400” for standard. Delete boxes 142, 144, “620 / 146” and the words “Clearance record into kernel verification map”. Make ¶[0127] and ¶[0132] match.
- **New text:** ¶[0072]: “At step 450 (sequence 1410), the router 150 determines the execution domain and network interface in dependence on the mode of the request. Where sovereign mode applies, chosen by the user for a question or set by an administrator for a whole workspace, the router restricts the candidate model pool to the model that GreenAI runs on its own server (in the on-premises version, to models executing on the inference appliance 200 reachable via the first network interface 110) and no part of the request, the retrieved text, any files or the answer is sent to an external language model service 400. If that model is unavailable the request is refused. Where the mode is standard, the router may use an external language model service 400, in the hosted version through an outside AI gateway.” ¶[0096]: “Continuing with Figure 6 and Figure 11, the router 150 receives the request together with its mode at intake 151. A destination selector 152 inspects the mode (step 630). When the mode is sovereign, the selector 152 routes the request exclusively to an internal dispatcher 153 (step 640) and, in the on-premises version, activates an egress inhibitor 155 blocking the external path (step 650). Only when the mode is standard does the selector 152 dispatch the request via an external dispatcher 154 through the second network interface 120 to an approved external language model service 400 (step 660).”
- **Why:** The product has no classifier. Today “sovereign” is only a workspace setting; the model GreenAI runs on its own server is under development, and the physical separation belongs to the on-premises version.
- **Review reference:** NF-006, NF-005, NF-007, VI-009, NF-022
### C-21 · Page 21, ¶[0076] · Search: today’s pipeline and the example shortlist
- **Where:** Page 21, ¶[0076]; Page 21, ¶[0077]; Page 23, ¶[0084]
- **Now says:** ¶[0076]: “so that raw user queries never leave the premises during retrieval”. ¶[0077]: “for example, K equal to 25 to 50 initial candidates”. ¶[0084]: from “The evaluations performed at step 520 are directed only to the bounded shortlist” to “occurs at any time.”
- **Do this:** In ¶[0076] delete the words quoted above and add the first new sentence. In ¶[0077] change “25 to 50” to “25 to 100”. Replace all of ¶[0084] with the second new text. Keep the meaning-based plus keyword search (dense and BM25, 131, 132a to 132c): it is under development.
- **New text:** ¶[0076] sentence: “In the hosted version the search service runs on GreenAI’s own server and receives the question as the user typed it; only the copy sent to the AI model is masked. In the on-premises version the search runs inside the institution.” ¶[0084]: “In a preferred embodiment the shortlist comprises 25 to 100 candidate passages, after which the passages are re-ranked and the best 20 are passed on to the language model.”
- **Why:** The legal search receives the original question and keeps 100 candidates before ranking, then passes the top 20 to the AI model. Meaning-based search is being added next to the keyword search.
- **Review reference:** VI-022, VI-020, NF-017, VI-012
### C-22 · Page 22, Table 4 · Table 4: passage fields
- **Where:** Page 22, Table 4 (rows 3 to 11); Page 22, ¶[0080]; Page 18, ¶[0062]; Page 33, ¶[0115] (delete “a periodic Merkle-tree check of stored passages”); Page 48, Claim 35
- **Now says:** ¶[0080]: “an immutable structured metadata header”. Table 4 rows: “entitlement_acl”, “abac_predicate”, “sensitivity_hint”, “policy_epoch”, “content_hash”, “retention_class”. ¶[0062]: access labels stored with each passage.
- **Do this:** In Table 4 keep the rows “passage_id” and “collection_id and document_id”. Delete the six rows listed above and add one row “legal details”. In ¶[0080] change “immutable structured metadata header” to “structured metadata header”, and delete the words about access labels in ¶[0062]. In Claim 35 delete “passage content hashes”. Claim wording: to be agreed between your patent agent and GreenAI.
- **New text:** Row: “legal details | Text | Title, court, case number and source link of the document the passage comes from, shown to the user with each numbered source”.
- **Why:** Passages carry an id, a collection and legal details. They carry no access list, rule, sensitivity tag, version counter, hash or retention class.
- **Review reference:** NF-019, NF-003, VI-006
### C-23 · Page 26, ¶[0092] · Table 5: two modes replace seven classes
- **Where:** Page 26, ¶[0092]; Page 26, Table 5; Page 46, Claim 12
- **Now says:** ¶[0092]: “Table 5 defines an illustrative multi-class sensitivity taxonomy employed by the classifier 140”. Table 5 rows “RESTRICTED_EXAMINATION” to “UNRESTRICTED”.
- **Do this:** Replace ¶[0092] and all of Table 5 with the new text. Delete the row RESTRICTED_PII and the other six rows, and the “clearance token” column entries. Claim 12 follows: claim wording is for your patent agent.
- **New text:** ¶[0092]: “Table 5 defines the two modes that decide where a request is executed.” Table 5 columns “Mode | Chosen by | Where the request runs”. Row 1: “Standard | the default | an outside AI provider reached through an outside AI gateway; personal data may be masked first”. Row 2: “Sovereign | the user for a question, or the administrator for a whole workspace | a model that GreenAI runs on its own server (an embodiment under development): the question, the retrieved text, any files and the answer stay there, nothing is sent to an outside AI provider, and the request is refused if that model is unavailable”.
- **Why:** There are no sensitivity classes. The mode decides where a request goes.
- **Review reference:** NF-022, NF-005, NF-006, VI-024
### C-24 · Page 28, ¶[0097] · Egress guard text and claims that name a class or a clearance token
- **Where:** Page 28, ¶[0097] (item 3, “cryptographic clearance tokens”); Page 28, ¶[0098] (second form, “clearance-map verification upon an affirmative unrestricted verdict”); Page 46, Claim 12; Page 46, Claim 15; Page 48, Claim 27; Page 49, Claim 40; Page 49, Claim 41; Page 50, Claim 49
- **Now says:** Claim 12: “a taxonomy comprising a restricted classification and an unrestricted classification”. Claim 27: “a cryptographic clearance token attesting an unrestricted assembled-context classification” (Page 48, Line 1). Claim 40: “a benign request that retrieves at least one restricted entitled passage”. Claim 41: “any classification uncertainty or classifier fault defaults fail-closed”. Claim 49: “writing, only upon determination of an unrestricted classification, a clearance record”.
- **Do this:** In ¶[0097] to ¶[0099] keep the four egress layers, which belong to the on-premises version, but delete the words that make them depend on a class: “restricted”, “unrestricted verdict” and the clearance token and clearance record. Claim 12 (restricted and unrestricted taxonomy) no longer matches: the product has two modes, standard and sovereign. Claim 15 (network-namespace isolation, socket binding, kernel egress guard) stays for the on-premises version; delete only the link to a classification. Claim 27 (two interfaces, guard passing only payloads with a clearance token): keep interfaces and guard, delete the clearance token and the classification. Claim 40: delete the clause on a benign request and a restricted passage. Claim 41 (classifier fault goes to the first interface): no longer matches; a masking fault refuses the chat. Claim 49: keep the hook at the socket layer for the on-premises version; delete “restricted classification” and the clearance record that depends on an unrestricted class. Claim wording: to be agreed between your patent agent and GreenAI.
- **Why:** The product has no class. The egress guard, namespaces and socket hook belong to the on-premises version, which stays.
- **Review reference:** NF-022, NF-007, NF-005, VI-009, VI-011
### C-25 · Page 30, ¶[0107] · Four-level ledger replaced by the coin wallet and free-use limits
- **Where:** Page 30, ¶[0107]; Figure 12 (drawings PDF page 12) (redraw as a coin wallet: see the item text); Page 37, ¶[0133] (Figure 12 description); Page 13, ¶[0049] (Figure 12 bullet: “hierarchical allocation ledger”)
- **Now says:** ¶[0107]: from “As illustrated in Figure 12, the admission controller 160 maintains a strongly consistent hierarchical allocation ledger” to “Arem = min(Ainst, Adept, Arole, Aprin)” (Page 31, Line 2).
- **Do this:** Replace ¶[0107] and the relation Arem with the new text. In Figure 12 delete the boxes “INSTITUTION ALLOCATION”, “DEPARTMENT”, “ROLE” and the “soft-quota” and “hard ceiling” labels; draw: user wallet, “hold (reserve)”, “settle (debit real cost)”, and for free use the boxes “monthly platform budget”, “personal-accounts budget”, “weekly limit”, “5-hour limit”, “80% alert”. Make ¶[0133] and the ¶[0049] bullet match.
- **New text:** “As illustrated in Figure 12, the admission controller 160 keeps a wallet of GreenAI coins for each user. Paid use is limited only by the user’s own coins, which an administrator may have passed down the organisation tree in advance and which expire at the end of the plan period. Free use is limited in a different way: the admission controller takes the tighter of a monthly platform budget, a monthly budget for personal accounts that sits inside the platform budget, and, for each person, a weekly limit and a limit for each five-hour session. The week restarts every Monday at midnight India time and the budgets restart every month. When the monthly platform budget, or the personal-accounts budget, reaches 80 per cent, an alert is sent to the Super Admin, or to the alert recipients the Super Admin has set. There are no institution, department or role levels.”
- **Why:** Budgets are GreenAI coins per user. Free use has its own limits. Coins can be given down the tree, yet a request is checked only against the user’s own wallet.
- **Review reference:** NF-024, VI-026, VI-010
### C-26 · Page 32, ¶[0111] · Answer-length cap comes from the coin hold
- **Where:** Page 32, ¶[0111]; Figure 7 (drawings PDF page 7) (step 740: the label “Derive output-token ceiling” stays; its source changes); Page 51, Claim 52
- **Now says:** ¶[0111]: from “Because the output generation length Tout entering the estimate is a prediction” to “prevented rather than recovered from.”
- **Do this:** Replace ¶[0111] with the new text. Claim 52 follows: replace the memory-based ceiling by a cost-based one. Claim wording: to be agreed between your patent agent and GreenAI.
- **New text:** “Every call to an AI model carries a maximum answer length sized from the coins held, or from the free budget left, so that the hold normally covers the whole cost. If the user’s coins do not cover the full length, the length is lowered to what the coins pay and the request is refused only below a minimum useful length. The user is told when an answer was shortened. The cap is enforced by the AI provider, and because the size of the question is only estimated, the real cost can pass the hold; the difference is taken from the user’s free coins or recorded as a loss.”
- **Why:** A cap on answer length is sent with every call and the hold covers exactly that length. It comes from coins or dollars, not accelerator memory, and it is not a strict upper bound.
- **Review reference:** VI-027, VI-010
### C-27 · Page 34, ¶[0119] · Workflows are workspaces the institution sets up
- **Where:** Page 34, ¶[0119]; Page 49, Claim 38
- **Now says:** ¶[0119]: from “the installation delivers structured domain workflows aligned with real institutional tasks” to “spanning multiple approved model families.” Claim 38: “presenting approved teaching, research, and administrative workflows”.
- **Do this:** Replace the first sentence of ¶[0119] with the new text below. The second sentence (faculty workshops, pilots, roll-outs) is a business process: ask your patent agent whether it stays. Claim 38 follows the new text; claim wording is for your patent agent.
- **New text:** “Through the single institution-branded portal 500, the installation delivers workflows as workspaces. An administrator creates a workspace with its own instructions, starter prompts, models and tools, and switches it on for chosen parts of the organisation tree. Built-in workspaces today are legal research and a moot court practice workspace. Other workflows, for example curriculum planning, literature synthesis, grant drafting or administrative policy drafting, are examples of workspaces an institution may set up, spanning multiple approved model families.”
- **Why:** Only legal research and the moot court ship built in. The other workflows are prompts an administrator writes.
- **Review reference:** VI-028
### C-28 · Page 34, ¶[0120] · Several institutions on one hosted system
- **Where:** Page 34, ¶[0120]; Figure 13 (drawings PDF page 13) (draw one dashed boundary around each institution’s node, in addition to the installation boundary, and label it “INSTITUTION”); Page 37, ¶[0134] (the words “multi-tenant institutional units”: the drawing now shows them); Page 49, Claim 39; Page 13, ¶[0049] (Figure 13 bullet: keep “multi-tenant boundaries”)
- **Now says:** ¶[0120]: from “In alternative embodiments, the gateway appliance 100 and inference appliance 200 support multi-tenant deployments” to “and independent hierarchical allocation ledgers).” and the sentences on non-language-model workloads that follow it. Claim 39: tenants isolated by dedicated network boundaries, separated knowledge and keys.
- **Do this:** Replace the first sentence of ¶[0120] with the first new text below. Delete the last words “while preserving the technical guarantees of passage-granularity isolation, assembled-context classification, dual-interface physical routing, and pre-dispatch accelerator admission control” and the words on voice or images “normalised into text or structured embeddings on premises prior to retrieval and classification”. Claim 39 no longer matches the hosted system and stays only for the on-premises version; claim wording is for your patent agent.
- **New text:** “In the hosted version several institutions share one system. Each is a top-level node of the organisation tree with its own plans, GreenAI coins and workspaces, and its administrators see only their own institution. The institutions share the servers and one database. In the on-premises version, and in alternative embodiments, each tenant has its own premises boundary: distinct internal VLANs on first interface 110, cryptographically separated tenant knowledge partitions and key namespaces, and independent allocation ledgers.”
- **Why:** Today tenants are separated by records in one database, not by network, keys or documents. Full separation comes with the on-premises version.
- **Review reference:** VI-029, VI-016, NF-001
### C-29 · Page 38, ¶[0137] · Outside AI services
- **Where:** Page 38, ¶[0137]
- **Now says:** ¶[0137] bullet: from “External language model services 400: approved institutional enterprise endpoints” to “for affirmatively cleared unrestricted contexts.”
- **Do this:** Replace the bullet with the new text. Delete “reachable exclusively via NIC 120 for affirmatively cleared unrestricted contexts”.
- **New text:** “External language model services 400: AI providers reached through an outside AI gateway, which passes requests on to many providers. Free use asks the gateway on every call to use only providers that do not keep or train on the data; the same rule is being added to paid chat. In the on-premises version the external services are reachable through NIC 120 only.”
- **Why:** Free use already sends the no-keep, no-train rule on every call, and paid chat is getting it. There is no clearance step.
- **Review reference:** VI-031, NF-006, NF-007, NF-005
### C-30 · Page 40, ¶[0141] · Example 3: a user runs low on coins
- **Where:** Page 40, ¶[0141]; Figure 7 (drawings PDF page 7) (see C-41)
- **Now says:** From “Example 3 — researcher budget exhaustion and sovereignty-preserving model substitution or deferral.” to “could not produce egress on NIC 120.”
- **Do this:** Replace the whole paragraph with the new text.
- **New text:** “Example 3 — a user runs low on GreenAI coins. A researcher asks a question when her coin balance is too low for the model she chose. In Auto mode the admission controller picks a cheaper model or drops web search. If she chose the model herself, the answer is shortened to fit her coins. If even the shortest useful answer cannot be paid, the request is refused with a message saying how many coins are needed and how many are left. The request is not queued, and no coins are taken beyond what the hold covers.”
- **Why:** With too few coins the product steps down in Auto mode, shortens a manual answer, or refuses. It never queues.
- **Review reference:** NF-009, VI-010, VI-027
### C-31 · Page 40, ¶[0142] · Example 4: two laboratories kept apart
- **Where:** Page 40, ¶[0142]
- **Now says:** From “Example 4 — originating laboratory experimental data isolation.” to the end of the paragraph (Page 40, Line 3).
- **Do this:** Replace the whole paragraph with the new text.
- **New text:** “Example 4 — two laboratories kept apart. Two research laboratories in the same institution each have their own workspace, and each workspace searches a separate search service that holds only that laboratory’s data. A user who can open only one of the workspaces receives results from that laboratory’s search service alone. One shared index cannot be divided by laboratory, and the same question gives the same results to everyone who can open a workspace.”
- **Why:** Two laboratories can be kept apart only by giving each its own workspace and search service. Results are the same for everyone in a workspace.
- **Review reference:** VI-006
### C-32 · Page 40, ¶[0144] · Example 6: personnel data in a sovereign workspace
- **Where:** Page 40, ¶[0144]
- **Now says:** From “Example 6 — administrative policy query involving confidential personnel data.” to “from the same arrangement without separate configuration.” (continues on Page 41, Line 1).
- **Do this:** Replace the whole example with the new text.
- **New text:** “Example 6 — administrative policy query involving confidential personnel data. The administrator of an institution’s human-resources workspace has set sovereign mode for the whole workspace. A member of the human-resources group asks about leave and disciplinary precedents. Because the workspace is in sovereign mode, the question, the retrieved passages and the answer stay on the model that GreenAI runs on its own server, and nothing is sent to an outside AI provider (an embodiment under development). A user in a standard workspace who types names or identity numbers may have them masked before the text goes to an outside provider.”
- **Why:** Private records are protected by choosing sovereign mode, not by an automatic class or a per-passage rule.
- **Review reference:** VI-024, NF-006, NF-005, NF-003
### C-33 · Page 41, ¶[0147] · Example 9: a masking fault is refused
- **Where:** Page 41, ¶[0147]
- **Now says:** From “Example 9 — classifier uncertainty resolved fail-closed.” to “cannot produce transmission on NIC 120.”
- **Do this:** Replace the whole paragraph with the new text.
- **New text:** “Example 9 — a masking fault resolved by refusal. Personal-data masking is switched on and set to fail closed. The masking service cannot be reached when a request arrives. The chat is refused and nothing is sent to the AI model.”
- **Why:** With the masking check set to fail closed, a fault refuses the chat. It does not move the request to another server.
- **Review reference:** VI-011, NF-021
### C-34 · Page 42, ¶[0148] · Table 7: design targets, not measurements
- **Where:** Page 42, ¶[0148]; Page 42, Table 7 (rows 1 to 7)
- **Now says:** Table 7 rows: “Passage-level entitlement evaluation latency”, “Assembled-context classification latency”, “Combined added latency of the stages introduced by the invention”, “Intra-collection passage isolation”.
- **Do this:** Delete the first four rows (per-passage check time, classification time, combined delay, passage isolation). Keep rows 5 to 7 (no transmission on NIC 120, no silent overspend, proof after the fact). Label the table “illustrative design targets, not measurements” in ¶[0148] and in its heading. In the row “Ex-post verifiability” write “sovereign request” for “restricted assembled context” and “passed to an outside AI provider” for “crossed NIC 120”; in the row on external interface egress write “sovereign request” for “restricted context”.
- **New text:** ¶[0148]: “Table 7 summarises illustrative design targets. They are not measurements, and they may vary with models, corpus sizes and institutional deployment scales.”
- **Why:** Only the budget row has any test behind it. The other rows describe features that are not built or not measured.
- **Review reference:** VI-033, VI-012, NF-016
### C-35 · Page 43, Claim 1 · Independent claims 1 to 6
- **Where:** Page 43, Claim 1; Page 43, Claim 2; Page 44, Claim 3; Page 44, Claim 4; Page 45, Claim 5; Page 45, Claim 6
- **Now says:** Claim 1: “evaluating, for each candidate passage individually, an entitlement” and “determining (440, 620), by a classifier (140) of the gateway appliance (100), a classification of the assembled context”. Claim 6: “units of capacity of the inference accelerators (210)”.
- **Do this:** Claims 1, 2, 4 and 5 all need per-passage access and a classification of the assembled context: these words no longer match. Claim 3 needs an inference appliance that runs requests “whose assembled context bears a restricted classification”: that part no longer matches, the appliance and the hardware security module stay in the on-premises version. Claim 6 compares an estimate with “a remaining allocation associated with a role” in “units of capacity of the inference accelerators”, reserves it, substitutes “or deferring”: replace the unit by a resource cost such as credits, drop the role and the deferral. What is true instead is listed in C-02. Claim wording: to be agreed between your patent agent and GreenAI.
- **Why:** No independent claim describes today’s product. Claim 6 as worded would also exclude the coin hold the product uses.
- **Review reference:** NF-003, NF-005, NF-008, NF-009, NF-014, VI-006, VI-007, VI-010
### C-36 · Page 45, Claim 7 · Claims on the budget
- **Where:** Page 45, Claim 7; Page 46, Claim 16; Page 47, Claim 17; Page 47, Claim 18; Page 47, Claim 25; Page 49, Claim 43; Page 49, Claim 44; Page 51, Claim 53
- **Now says:** Claim 7: “substituting a language model of lower resource cost and deferring the request”. Claim 17: “estimating the resource cost prior to dispatch comprises computi”. Claim 44: “queueing deferred requests in a premises-encrypted priority queue”. Claim 25: “an admission controller (160) config”.
- **Do this:** Claims 7 and 25: delete “defer” and “deferring”, and the role of the requesting principal in Claim 25. Claim 16 and Claim 43: the step down limited to “on-premises models” for a “restricted classification” no longer matches; wording is for your patent agent. Claim 17: replace the model size, key-value memory footprint and queue depth by the price per token times the input tokens and the maximum answer tokens (the coin estimate). Claim 18: replace “measured accelerator use” by the cost reported by the AI provider, and the “remaining allocation” by the user’s coins. Claim 44: delete the queue, keep the allocation updated from actual use, in coins. Claim 53 (temperature or power) stays with the on-premises version and follows Claim 6. Claim wording: to be agreed between your patent agent and GreenAI.
- **Why:** The product has no queue and no role allocation. The estimate is a price in coins.
- **Review reference:** NF-009, VI-010, VI-025, NF-024, NF-008
### C-37 · Page 46, Claim 9 · Other claims that need a small change
- **Where:** Page 46, Claim 9; Page 47, Claim 19; Page 47, Claim 22; Page 48, Claim 28; Page 49, Claim 38
- **Now says:** Claim 9: “and discarding and zeroising any non-entitled candidate passage from the shortlist buffer (133)”. Claim 19: “examination papers, grading rubrics” and the roles “faculty, student, researcher, administrator, and institutional leader” (Page 47, Line 3). Claim 22: “the network interface (230) of the inference appliance (200)”. Claim 28: “entitlement-decision statistics”.
- **Do this:** Claim 9: keep the hybrid index with a vector index and a keyword index (under development); delete the shortlist buffer 133 and the discarding and zeroising. Claim 19: the examples of collections and the roles no longer match; collections are prepared by GreenAI for an institution’s workspace, and roles are the tree of C-04. Claim 22: write “a network interface (230)” instead of “the network interface (230)”; the claim stays with the on-premises version. Claim 28: delete “entitlement-decision statistics”; keep the monitoring engine 180, which is under development. Claim 38 follows C-27. Claim wording: to be agreed between your patent agent and GreenAI.
- **Why:** Each of these names a part or an example that does not exist, or refers to something not introduced earlier.
- **Review reference:** NF-003, NF-004, NF-012, NF-016, NF-017, VI-004, VI-028, VI-034
### C-38 · Figure 2 (drawings PDF page 2) · Figure 2: gateway appliance
- **Where:** Figure 2 (drawings PDF page 2); Page 35, ¶[0123]
- **Now says:** ¶[0123]: “Figure 2 (gateway appliance architecture): illustrates the internal hardware and functional components”.
- **Do this:** In Figure 2 delete box 140 “CLASSIFIER” and rename box 130 from “RETRIEVAL STAGE” if its name contains “entitlement”. Keep 135, 150, 160, 170, 180, 190. Delete the classifier from the list in ¶[0123].
- **Why:** There is no classifier.
- **Review reference:** NF-005
### C-39 · Figure 4 (drawings PDF page 4) · Figure 4: method steps
- **Where:** Figure 4 (drawings PDF page 4); Page 35, ¶[0125]; Page 13, ¶[0049] (Figure 4 bullet)
- **Now says:** ¶[0125]: “Figure 4 (overall servicing method flow diagram): traces the primary sequential stages of servicing an”.
- **Do this:** Redraw the boxes, and move box 450 so that it comes before box 420 (arrows are renumbered at the end): 410 “Receive authenticated request at gateway 100” (no change); 420 “Retrieve candidates from 220” (delete the lines “Evaluate entitlement per passage” and “Exclude non-entitled”); 430 “Assemble context from the passages” (delete “entitled passages only”); delete box 440; 450 “Select venue and interface by mode; inhibit 120 if sovereign”; 460 “Coin hold (admission controller 160)”; 470 “Dispatch, execute, return. Settle the hold”. Make ¶[0125] match.
- **Why:** The figure shows steps the product does not have: per-passage check and classification.
- **Review reference:** VI-008, NF-003, NF-005
### C-40 · Figure 5 (drawings PDF page 5) · Figure 5: retrieval and assembly
- **Where:** Figure 5 (drawings PDF page 5); Page 35, ¶[0126]; Page 13, ¶[0049] (Figure 5 bullet: delete “entitlement-bound”)
- **Now says:** ¶[0126]: “Figure 5 (entitlement-bound retrieval and context assembly flow): expands steps 420 and 430 of Figure 4”.
- **Do this:** Retitle the figure “Retrieval and context assembly”. Box 510: “Hybrid shortlist into buffer 133” (delete “pinned pages; address space disjoint from dispatchers 153, 154”). Delete boxes 520 and 530 and the labels “refill” and “fail closed”. Box 540: “Pass the best passages to assembler 135”. Box 550: “Re-rank, remove repeats, number the sources, into context buffer 137”. Make ¶[0126] and the ¶[0049] bullet match.
- **Why:** No passage is checked or removed one by one. The search runs once and the best passages go to assembly.
- **Review reference:** NF-003, NF-004, NF-018, NF-020, VI-021, VI-030
### C-41 · Figure 7 (drawings PDF page 7) · Figure 7: admission control
- **Where:** Figure 7 (drawings PDF page 7); Page 36, ¶[0128]
- **Now says:** ¶[0128]: “Figure 7 (pre-dispatch admission control flow): expands step 460 of Figure 4: estimating physical accelerator occupancy”.
- **Do this:** Box 710: “Estimate the most the answer can cost: model price, input tokens, maximum answer tokens” (delete “tier, tokens, KV footprint, queue”). Box 720: “Test cost against the user’s coins” (delete “hierarchical allocation” and box 260 “temp / power”). Box 730: “If over: Auto picks a cheaper model; a chosen model gets a shorter answer”. Box 740: “Reserve and admit; derive output-token ceiling”. Box 750: “If none fits: refuse”. Box 760: “Settle the hold against the real cost reported by the AI provider” (delete box 256 “telemetry”). Make ¶[0128] match, and delete “predicted output length”.
- **Why:** The figure shows accelerator inputs, a role allocation and deferral. The product holds and settles coins.
- **Review reference:** VI-025, VI-032, NF-009, VI-010, VI-027
### C-42 · Figure 10 (drawings PDF page 10) · Figure 10: retrieval stage
- **Where:** Figure 10 (drawings PDF page 10); Page 37, ¶[0131]
- **Now says:** ¶[0131]: “Figure 10 (internal retrieval stage schematic): shows the granular data path inside retrieval stage 130”.
- **Do this:** Delete boxes 134 “EVALUATOR”, 136 “CACHE” and 300 “DIRECTORY”, and the “refill” arrow. Keep 131, 132, 132a, 132b, 132c, 133, 135 and 137. Delete from ¶[0131] the words on the evaluator, the cache, the policy epoch, the directory sync, the separate memory spaces and the overwrite of a refused passage.
- **Why:** The stage has no per-passage evaluator, access cache or policy counter. Meaning-based plus keyword search stays (under development).
- **Review reference:** NF-003, NF-004, NF-018, VI-032, NF-017
### C-43 · Figure 11 (drawings PDF page 11) · Figure 11: router and egress inhibition
- **Where:** Figure 11 (drawings PDF page 11); Page 37, ¶[0132]
- **Now says:** ¶[0132]: “Figure 11 (classifier, streaming early-termination, router and egress inhibitor interaction)”.
- **Do this:** Retitle “Router 150 and egress inhibition”. Delete the box 140 “CLASSIFIER” with 142, 144, 146, and box 252 “STAGING ON 200”. Keep 150, 151, 152, 153, 154, 155, 157, 125, 110 and 120 (on-premises version). Make ¶[0132] match: delete the words on classifier parts, streaming early-termination, early locking and model staging.
- **Why:** The classifier and the streaming mode are not in the product. The router and the egress guard stay for the on-premises version.
- **Review reference:** NF-005, NF-021, NF-023, VI-032
### C-44 · Figure 13 (drawings PDF page 13) · Figure 13: integration around the installation
- **Where:** Figure 13 (drawings PDF page 13); Page 37, ¶[0134]
- **Now says:** ¶[0134]: “Figure 13 (enterprise system context and integration diagram): illustrates the broader institutional ecosystem”.
- **Do this:** Draw one dashed boundary around each institution’s node and label it “INSTITUTION”. Delete box 750 “INGESTION” and the boxes 710 to 740; draw one box “GREENAI loads collections” with an arrow into store 220. Keep 600, 500, 300, 220, 100, 170 and the auditor. Make ¶[0134] match.
- **Why:** Institutions share one hosted system, each with its own node. GreenAI loads the collections.
- **Review reference:** VI-016, VI-029, NF-012
### C-45 · Figure 14 (drawings PDF page 14) · Figure 14: message sequence
- **Where:** Figure 14 (drawings PDF page 14); Page 37, ¶[0135]
- **Now says:** ¶[0135]: “Figure 14 (end-to-end request lifecycle sequence diagram): maps the chronological message exchanges across seven vertical lifelines”.
- **Do this:** Delete messages 1405 (per-passage query) and 1406 (allow or deny, passage wiped), 1408 (classification) and 1409 (binding of the tag). Move message 1410 so that it comes before message 1403. Relabel: 1407 “assembly of the context in the buffer 137”; 1410 “selection of the interface by mode”; 1411 “estimation of the coin cost”; 1412 “hold, substitution or refusal”; 1413 “dispatch in sovereign mode (mutual TLS on interface 110 in the on-premises version)”; 1414 “dispatch in standard mode under TLS on interface 120” (delete the clearance token); 1417 “settlement of the hold”. Keep 1401 to 1404, 1415, 1416, 1418. Delete the words in ¶[0135] on the restricted and unrestricted branches and make the list of messages match; the broken-line messages 1411 and 1412 stay broken.
- **Why:** The sequence shows per-passage checks and classification, which are not in the product.
- **Review reference:** NF-003, NF-005, VI-008, NF-007
### C-46 · Figure 15 (drawings PDF page 15) · Figure 15: stepping down to a cheaper model
- **Where:** Figure 15 (drawings PDF page 15); Page 38, ¶[0136]; Page 31, ¶[0109] (second and third bullets: match the figure)
- **Now says:** ¶[0136]: “Figure 15 (sovereignty-preserving multi-model substitution diagram): details the branching substitution hierarchy”. ¶[0109], right-branch bullet: “co-resident on-premises models 258b and 258c”.
- **Do this:** Retitle “Substitution by mode”. Change “RESTRICTED CONTEXT” to “SOVEREIGN MODE” and “UNRESTRICTED CONTEXT” to “STANDARD MODE”. Change the top question to “Estimated cost exceeds the user’s coins?”. Delete box 260 “THERMAL / POWER” from this figure and replace both “DEFER IF NONE FITS” boxes by “REFUSE IF NONE FITS”. In the right branch add 258b so that the figure and ¶[0109] agree (400a, 400b, 258b, 258c). Delete from ¶[0136] the words on thermal headroom, on deferral and on freeing a budget held for a replaced model. In both branches use “may” for steps down across models that GreenAI runs, which are under development.
- **Why:** Budgets are GreenAI coins with no waiting queue and no role allocations. The branches follow the mode, not a class.
- **Review reference:** VI-030, NF-009, VI-010, NF-005, NF-023
## Add
The product has this today and the document has no text about it. Add the new text where the item says.
### A-01 · Page 3, ¶[0007] · Personal accounts and who can read chats
- **Where:** Page 3, ¶[0007] (put the new paragraph after ¶[0007]); Page 15, ¶[0054]
- **Put it after:** ¶[0007], last words: “subscription deployments, and custom domain assistants.”
- **Do this:** Add the new paragraph. It is the other half of C-14, which tells the reader what administrators can read.
- **New text:** “Besides institutional users, the platform serves personal (individual) accounts. A person creates a personal account by signing up with an email address, and has their own wallet of GreenAI coins, welcome coins and plans. Personal accounts sit under their own top-level node of the organisation tree, apart from any institution, and they are private to their owner: administrators and managers of an institution cannot read their chats. The Super Admin of the platform can open a personal account’s chat only under a short, time-limited exceptional access that needs a written reason, and every chat opened that way is recorded in the audit log.”
- **Why:** The document never mentions personal accounts. They are a real kind of user with their own privacy rules.
- **Review reference:** VI-017
### A-02 · Page 15, ¶[0051] · The hosted version
- **Where:** Page 15, ¶[0051] (put the new paragraph after ¶[0051])
- **Put it after:** ¶[0051], last words: “may be combined unless expressly mutually exclusive.”
- **Do this:** Add the new section 7.0 with the new paragraphs. Keep every on-premises paragraph that follows.
- **New text:** “The product may be run in two ways. In the hosted version, the application, the database and the supporting services run on servers rented by GreenAI from outside hosting companies, and users reach the portal over the internet. The platform runs on one hosting provider’s servers. The legal search service and the personal-data detection service run on a rented cloud server with a graphics processor, and when the personal-data check is on, each user message travels from the platform’s server to that server to be masked, and each legal search question goes there too. Answers are written by AI models of outside providers reached through an outside AI gateway, or, in sovereign mode (an embodiment under development), by a model that GreenAI runs on its own server. The only graphics processor in use ranks search results and does not write answers. In the on-premises version, described below, the whole product, including the AI model, is installed on the institution’s own servers.”
- **Why:** The document describes only the on-premises installation. Today’s product is the hosted version.
- **Review reference:** NF-001, NF-026
### A-03 · Page 15, ¶[0054] · Other apps and the one-minute sign-in token
- **Where:** Page 15, ¶[0054]
- **Put it after:** ¶[0054], last words: “into the gateway appliance 100 via the internal premises network 14.”
- **Do this:** Add the new paragraph after ¶[0054]. Describe the kind of app, not its name.
- **New text:** “Trusted institutional applications, for example a moot court practice application, may use the same governed service through an internal interface of the gateway appliance 100, which answers a question for a user under the same account, coin and model rules as the portal 500, and saves no chat history. A signed-in user may also move from the portal to such an application with a signed token that is valid for one minute and can be used once; the application checks it and starts its own session. Use of the application is charged in GreenAI coins and shown on the user’s usage page. The internal interface is not reachable from the public web server.”
- **Why:** Two more ways in are built: an internal interface for trusted apps and a one-minute sign-in token. The document says all use goes through the portal.
- **Review reference:** VI-039
### A-04 · Page 24, ¶[0087] · Optional personal-data masking
- **Where:** Page 24, ¶[0087] (put the new section in place of the text removed in R-03 and R-05; rename heading 7.6)
- **Put it after:** the heading “7.6 Assembled-context classification engine and fail-closed gating (Figures 6, 9 and 11)”, which you rename 7.6 Routing by mode and personal-data masking
- **Do this:** Add the new paragraphs under the renamed heading. This takes the place of the classifier text that is removed.
- **New text:** “Before a request is sent to an outside AI provider, the platform may mask personal data in what the user typed. A personal-data detection model that GreenAI runs on its own server finds 27 kinds of personal data: person name, phone number, email, postal address, date of birth, date, amount of money, bank account number, IFSC code, UPI ID, payment card number, Aadhaar, PAN, voter ID, ration card, passport, driving licence, vehicle registration, national ID, tax ID, customer ID, employee ID, patient ID, secrets (one-time password, password or PIN), username, web link and IP address. Each item found is replaced by a placeholder, the request is sent to the same model as before, and the real values are put back into the answer shown to the user. By default names, dates, amounts of money, web links and IP addresses are left as written. The check reads only what the user types, not retrieved text, answers or files. It does not give the text a sensitivity class and it does not choose where the request goes.”
- **Why:** The only content check in the product masks personal data. The document describes it nowhere, and the classifier text that stood here is removed.
- **Review reference:** VI-023, VI-024, VI-007
### A-05 · Page 31, ¶[0109] · The Auto model chooser
- **Where:** Page 31, ¶[0109] (put the new paragraph after the list that ends the paragraph); Page 5, Table 1 (row “Resource and budget governance”: do not change the cell; your patent agent words the difference from complexity-based routing)
- **Put it after:** ¶[0109], last bullet, last words: “No silent overspend occurs.”
- **Do this:** Add the new paragraph. Table 1 lists “Complexity-based routing to smaller models” as earlier work by others: your patent agent should word this paragraph so that what is new is clear. Describe the analysing service and the gateway in general terms, as below.
- **New text:** “In an Auto mode, an outside service that analyses each question reads the message and estimates what it needs. The platform’s own code then selects the model: the cheapest model that clears a quality floor for that task, with fallbacks including models from other makers. If the analysing service is unavailable, a built-in rule-based estimate is used, so a chat is never blocked. Each decision is recorded. In a further embodiment a workspace uses the outside AI gateway’s own automatic model chooser instead. Auto mode is a setting; it is switched off for a workspace in sovereign mode.”
- **Why:** Auto is one of the product’s main features and is built. The document describes only budget-driven substitution.
- **Review reference:** VI-035
### A-06 · Page 32, ¶[0113] · Free use with weekly and 5-hour limits
- **Where:** Page 32, ¶[0113] (put the new paragraph at the end of section 7.8)
- **Put it after:** ¶[0113], last words: “re-dispatch estimates continuously improve in accuracy.” (if you have already reworded ¶[0113], put it after that paragraph)
- **Do this:** Add the new paragraph. Leave exact amounts out, as they change. The limits of free use are also in the new text of C-25.
- **New text:** “The platform also offers free use, switched on by the Super Admin. Each person has a free allowance with a weekly limit and a limit for each five-hour session, under a monthly platform budget. Each free call is held before it is sent and settled afterwards, in the money cost of the model, without using GreenAI coins. When a monthly budget reaches 80 per cent an alert is sent. Checks against misuse flag several accounts on one device or network and refuse throw-away email addresses for personal accounts. Free calls go only to AI providers that do not keep or train on the data, and a free call is refused if no provider accepts that rule.”
- **Why:** Free use is built and is a main part of the offer. The document has budgets for institutions, departments and roles only.
- **Review reference:** VI-036, VI-026
### A-07 · Page 34, ¶[0119] · Legal-only check in a legal workspace
- **Where:** Page 34, ¶[0119] (put the new sentence at the end of ¶[0119])
- **Put it after:** ¶[0119], last words: “need never revert to unmonitored consumer accounts.”
- **Do this:** Add the new sentence. It is an optional feature, built and switched off by default.
- **New text:** “A subject workspace (legal research today) may check that each question is on its subject: an outside service that analyses each question reads it, ordinary conversation passes without a call, and the result is either only recorded or, in an enforcing setting, a question that is off the subject is refused before any model is called.”
- **Why:** This check is built but switched off by default. The document has no content check other than the classifier and personal-data handling.
- **Review reference:** VI-037
### A-08 · Page 34, ¶[0119] · Other tools offered through the portal
- **Where:** Page 34, ¶[0119] (put the new sentence at the end of ¶[0119], after the sentence of A-07)
- **Put it after:** ¶[0119], last words: “need never revert to unmonitored consumer accounts.”
- **Do this:** Add the new sentence.
- **New text:** “Besides answering questions from institutional sources, the portal offers web search added to an answer, questions about an uploaded document, reading an image, and the making of images, speech, video and slides, each charged in GreenAI coins under the same account and budget rules.”
- **Why:** These tools are built and offered today. The document mentions images and speech only as inputs.
- **Review reference:** VI-038
### A-09 · Page 38, ¶[0137] · Best mode: add today’s hosted setup
- **Where:** Page 38, ¶[0137] (put the new paragraph after the last bullet of section 8.1)
- **Put it after:** ¶[0137], last bullet, last words: “for affirmatively cleared unrestricted contexts.” (if you have already reworded the bullet, put it after that bullet)
- **Do this:** Add the new paragraph after the last bullet of section 8.1. The list above it stays as the on-premises version; add the words “Best mode, on-premises version:” before ¶[0137].
- **New text:** “Best mode, hosted version: the platform and the search service run as containerised services on rented servers at two hosting providers. The legal search service uses one graphics processor to rank search results with a self-hosted ranking model, and runs a keyword search index. The personal-data detection model runs on the same server using its ordinary processors only. Answers come from AI models of outside providers through an outside AI gateway. No hardware security module is used; keys are held as server settings.”
- **Why:** The best-mode section describes only the planned on-premises build. The hosted setup is how the product runs today.
- **Review reference:** NF-026, NF-001
## Keep, do not remove
These features are described in the document, are not built yet, and stay. Do not delete them. Where a Remove or Change item touches one of them, it says exactly which words go.
- Sovereign mode on a model that GreenAI runs, and our own model server (NF-006, NF-008). Write “may”, not “is”.
- The on-premises version with its hardware: gateway appliance, inference appliance, separate network ports 110 and 120, egress guard 125, accelerators, best-mode hardware list (NF-001, NF-007, NF-026).
- A hardware security module, or an equivalent key store (NF-014).
- Meaning-based search beside keyword search, with parts 131 and 132a to 132c (NF-017, VI-020).
- Near-duplicate removal and a limit of passages by tokens (NF-020).
- Sign-in through the institution’s own login (NF-011).
- The institution’s own name and logo on the portal, “institution-branded portal” (NF-002, VI-005).
- Signed, hash-chained audit records and the auditor’s proof, written for sovereign requests (NF-010, NF-013).
- The audit record fields of Table 6 that remain (NF-025).
- Monitoring engine 180 and its figures (NF-016).
- A cache kept separate for each user on the model server, written with “may” (NF-015).
- The no-keep, no-train rule for paid chat as well as free use (VI-031).
- Appliance temperature and power monitoring and the thermal step-down in ¶[0066], ¶[0112] and Claim 53 (NF-008).
- Claims 23, 29, 31, 33 and 34 (mutual TLS, bonded network cards, usage reporting, accelerators and model tiers): they describe the on-premises hardware and stay (NF-001, NF-007, NF-008, NF-014).
## Find by place
Work through the file from top to bottom. Each row lists every item that touches that place.
TABLE: Place | Section | Items
ROW: Page 1, Title | Form 2 header | C-01
ROW: Page 2, ¶[0001] | 1. FIELD OF THE INVENTION | C-02
ROW: Page 2, ¶[0002] | 1. FIELD OF THE INVENTION | C-03
ROW: Page 2, ¶[0003] | 1. FIELD OF THE INVENTION | C-02
ROW: Page 3, ¶[0007] | 2.2 Institutional requirements for a managed artificial... | A-01, C-04
ROW: Page 4, ¶[0015] | 2.4 Technical deficiencies of the prior art | C-05
ROW: Page 4, ¶[0016] | 2.4 Technical deficiencies of the prior art | C-05
ROW: Page 5, ¶[0017] | 2.4 Technical deficiencies of the prior art | C-05
ROW: Page 5, ¶[0018] | 2.4 Technical deficiencies of the prior art | C-05
ROW: Page 5, ¶[0019] | 2.4 Technical deficiencies of the prior art | C-05
ROW: Page 5, Table 1 | 2.4 Technical deficiencies of the prior art | A-05, C-05
ROW: Page 6, ¶[0020] | 3. OBJECTS OF THE INVENTION | C-02
ROW: Page 6, ¶[0021] | 3. OBJECTS OF THE INVENTION | C-02
ROW: Page 6, ¶[0022] | 3. OBJECTS OF THE INVENTION | C-02
ROW: Page 6, ¶[0024] | 3. OBJECTS OF THE INVENTION | C-02
ROW: Page 6, ¶[0025] | 3. OBJECTS OF THE INVENTION | C-06, R-01
ROW: Page 6, ¶[0026] | 3. OBJECTS OF THE INVENTION | C-07, C-08
ROW: Page 6, ¶[0027] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 6, ¶[0028] | 4. SUMMARY OF THE INVENTION | C-02, C-10
ROW: Page 7, ¶[0029] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 7, ¶[0030] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 7, ¶[0031] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 8, ¶[0032] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 8, ¶[0033] | 4. SUMMARY OF THE INVENTION | C-02, C-10
ROW: Page 8, ¶[0034] | 4. SUMMARY OF THE INVENTION | C-02
ROW: Page 8, ¶[0035] | 5.1 Overview of the inventive architecture | C-02
ROW: Page 8, ¶[0036] | 5.1 Overview of the inventive architecture | C-02
ROW: Page 9, Table 2 | 5.1 Overview of the inventive architecture | C-09
ROW: Page 9, ¶[0038] | 5.2 Core technical contributions and the technical... | C-05
ROW: Page 9, ¶[0039] | 5.2 Core technical contributions and the technical... | C-05
ROW: Page 9, ¶[0040] | 5.2 Core technical contributions and the technical... | R-02
ROW: Page 10, ¶[0041] | 5.2 Core technical contributions and the technical... | C-05
ROW: Page 10, ¶[0042] | 5.2 Core technical contributions and the technical... | R-03
ROW: Page 10, ¶[0043] | 5.2 Core technical contributions and the technical... | C-06
ROW: Page 11, ¶[0044] | 5.2 Core technical contributions and the technical... | C-05
ROW: Page 11, ¶[0045] | 5.2 Core technical contributions and the technical... | C-05, C-10
ROW: Page 11, ¶[0046] | 5.3 Latency characteristics of the additional processing... | R-01
ROW: Page 12, ¶[0047] | 5.4 Distinctions over the systems described in... | C-05
ROW: Page 12, ¶[0048] | 5.4 Distinctions over the systems described in... | C-05
ROW: Page 13, ¶[0049] | 6. BRIEF DESCRIPTION OF THE DRAWINGS | C-25, C-28, C-39, C-40, R-03, R-12
ROW: Page 14, ¶[0050] | 6. BRIEF DESCRIPTION OF THE DRAWINGS | C-11
ROW: Page 14, Table 3 | 6. BRIEF DESCRIPTION OF THE DRAWINGS | C-11, C-12, C-13, C-17
ROW: Page 15, ¶[0051] | 7. DETAILED DESCRIPTION OF THE INVENTION AND... | A-02
ROW: Page 15, ¶[0052] | 7.1 Overview of the institutional computing installation | C-03
ROW: Page 15, ¶[0053] | 7.1 Overview of the institutional computing installation | C-03
ROW: Page 15, ¶[0054] | 7.1 Overview of the institutional computing installation | A-01, A-03, C-03, C-04
ROW: Page 15, ¶[0055] | 7.1 Overview of the institutional computing installation | C-07, C-12, C-13
ROW: Page 16, ¶[0056] | 7.1 Overview of the institutional computing installation | C-03
ROW: Page 16, ¶[0057] | 7.2 Gateway appliance hardware and functional architecture | C-03
ROW: Page 17, ¶[0060] | 7.2 Gateway appliance hardware and functional architecture | C-14, C-15, C-16
ROW: Page 18, ¶[0062] | 7.3 On-premises inference appliance hardware and security... | C-22
ROW: Page 18, ¶[0063] | 7.3 On-premises inference appliance hardware and security... | C-17
ROW: Page 18, ¶[0064] | 7.3 On-premises inference appliance hardware and security... | C-18
ROW: Page 18, ¶[0065] | 7.3 On-premises inference appliance hardware and security... | C-18
ROW: Page 19, ¶[0067] | 7.4 End-to-end request servicing method and lifecycle | C-16
ROW: Page 19, ¶[0068] | 7.4 End-to-end request servicing method and lifecycle | C-19
ROW: Page 19, ¶[0069] | 7.4 End-to-end request servicing method and lifecycle | R-04
ROW: Page 20, ¶[0070] | 7.4 End-to-end request servicing method and lifecycle | C-15
ROW: Page 20, ¶[0071] | 7.4 End-to-end request servicing method and lifecycle | R-05
ROW: Page 20, ¶[0072] | 7.4 End-to-end request servicing method and lifecycle | C-08, C-20
ROW: Page 20, ¶[0073] | 7.4 End-to-end request servicing method and lifecycle | C-10
ROW: Page 20, ¶[0074] | 7.4 End-to-end request servicing method and lifecycle | C-20
ROW: Page 21, ¶[0075] | 7.4 End-to-end request servicing method and lifecycle | C-10
ROW: Page 21, ¶[0076] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-21
ROW: Page 21, ¶[0077] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-21
ROW: Page 21, ¶[0078] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-06
ROW: Page 21, ¶[0079] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-06
ROW: Page 22, ¶[0080] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-22
ROW: Page 22, Table 4 | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-22
ROW: Page 22, ¶[0081] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-04
ROW: Page 22, ¶[0082] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-04
ROW: Page 23, ¶[0083] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-15
ROW: Page 23, ¶[0084] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | C-21
ROW: Page 23, ¶[0085] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-02
ROW: Page 23, ¶[0086] | 7.5 Passage-granularity entitlement-bound retrieval and context assembly | R-12
ROW: Page 24, ¶[0087] | 7.6 Assembled-context classification engine and fail-closed gating | A-04, R-03
ROW: Page 24, ¶[0088] | 7.6 Assembled-context classification engine and fail-closed gating | R-03
ROW: Page 24, ¶[0089] | 7.6 Assembled-context classification engine and fail-closed gating | R-05
ROW: Page 25, ¶[0090] | 7.6 Assembled-context classification engine and fail-closed gating | R-05
ROW: Page 26, ¶[0091] | 7.6 Assembled-context classification engine and fail-closed gating | R-05
ROW: Page 26, ¶[0092] | 7.6 Assembled-context classification engine and fail-closed gating | C-23
ROW: Page 26, Table 5 | 7.6 Assembled-context classification engine and fail-closed gating | C-08, C-23
ROW: Page 26, ¶[0093] | 7.6 Assembled-context classification engine and fail-closed gating | R-07
ROW: Page 27, ¶[0094] | 7.6 Assembled-context classification engine and fail-closed gating | R-07
ROW: Page 27, ¶[0095] | 7.6 Assembled-context classification engine and fail-closed gating | R-07
ROW: Page 27, ¶[0096] | 7.7 Classification-driven physical routing and multi-layer egress... | C-20
ROW: Page 28, ¶[0097] | 7.7 Classification-driven physical routing and multi-layer egress... | C-24
ROW: Page 28, ¶[0098] | 7.7 Classification-driven physical routing and multi-layer egress... | C-24
ROW: Page 29, ¶[0099] | 7.7 Classification-driven physical routing and multi-layer egress... | C-06
ROW: Page 29, ¶[0100] | 7.7 Classification-driven physical routing and multi-layer egress... | R-08
ROW: Page 29, ¶[0101] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 29, ¶[0102] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 30, ¶[0103] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 30, ¶[0104] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 30, ¶[0106] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 30, ¶[0107] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-25
ROW: Page 31, ¶[0108] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 31, ¶[0109] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | A-05, C-10, C-46, R-08
ROW: Page 31, ¶[0110] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 32, ¶[0111] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-26
ROW: Page 32, ¶[0112] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | C-10
ROW: Page 32, ¶[0113] | 7.8 Pre-dispatch resource cost estimation, hierarchical admission... | A-06, C-10
ROW: Page 33, ¶[0114] | 7.9 Cryptographic trust, HSM integration and tamper-evident... | C-06
ROW: Page 33, ¶[0115] | 7.9 Cryptographic trust, HSM integration and tamper-evident... | C-22
ROW: Page 33, ¶[0116] | 7.9 Cryptographic trust, HSM integration and tamper-evident... | C-06
ROW: Page 33, Table 6 | 7.9 Cryptographic trust, HSM integration and tamper-evident... | C-06
ROW: Page 33, ¶[0117] | 7.10 Institutional integration, workflows, multi-tenancy and generalised... | C-07, C-12
ROW: Page 33, ¶[0118] | 7.10 Institutional integration, workflows, multi-tenancy and generalised... | C-13
ROW: Page 34, ¶[0119] | 7.10 Institutional integration, workflows, multi-tenancy and generalised... | A-07, A-08, C-27
ROW: Page 34, ¶[0120] | 7.10 Institutional integration, workflows, multi-tenancy and generalised... | C-28
ROW: Page 34, ¶[0122] | 7.11 Detailed description of the drawings | C-03
ROW: Page 35, ¶[0123] | 7.11 Detailed description of the drawings | C-38
ROW: Page 35, ¶[0124] | 7.11 Detailed description of the drawings | C-18
ROW: Page 35, ¶[0125] | 7.11 Detailed description of the drawings | C-16, C-39
ROW: Page 35, ¶[0126] | 7.11 Detailed description of the drawings | C-15, C-40, R-06
ROW: Page 36, ¶[0127] | 7.11 Detailed description of the drawings | C-20, R-05
ROW: Page 36, ¶[0128] | 7.11 Detailed description of the drawings | C-41
ROW: Page 36, ¶[0129] | 7.11 Detailed description of the drawings | R-12
ROW: Page 36, ¶[0130] | 7.11 Detailed description of the drawings | R-03
ROW: Page 37, ¶[0131] | 7.11 Detailed description of the drawings | C-42, R-06
ROW: Page 37, ¶[0132] | 7.11 Detailed description of the drawings | C-20, C-43, R-05
ROW: Page 37, ¶[0133] | 7.11 Detailed description of the drawings | C-25
ROW: Page 37, ¶[0134] | 7.11 Detailed description of the drawings | C-13, C-28, C-44
ROW: Page 37, ¶[0135] | 7.11 Detailed description of the drawings | C-06, C-45
ROW: Page 38, ¶[0136] | 7.11 Detailed description of the drawings | C-46, R-07
ROW: Page 38, ¶[0137] | 8.1 Best mode hardware and software deployment... | A-09, C-03, C-07, C-12, C-29
ROW: Page 39, ¶[0139] | 8.2 Worked operational examples | R-09
ROW: Page 39, ¶[0140] | 8.2 Worked operational examples | R-09
ROW: Page 40, ¶[0141] | 8.2 Worked operational examples | C-30
ROW: Page 40, ¶[0142] | 8.2 Worked operational examples | C-31
ROW: Page 40, ¶[0143] | 8.2 Worked operational examples | R-10
ROW: Page 40, ¶[0144] | 8.2 Worked operational examples | C-32
ROW: Page 41, ¶[0145] | 8.2 Worked operational examples | R-09
ROW: Page 41, ¶[0146] | 8.2 Worked operational examples | R-09
ROW: Page 41, ¶[0147] | 8.2 Worked operational examples | C-08, C-33
ROW: Page 42, ¶[0148] | 8.3 Illustrative performance and verification characteristics | C-34
ROW: Page 42, Table 7 | 8.3 Illustrative performance and verification characteristics | C-06, C-34
ROW: Page 43, Claim 1 | 9 CLAIMS | C-35
ROW: Page 43, Claim 2 | 9 CLAIMS | C-35
ROW: Page 44, Claim 3 | 9 CLAIMS | C-06, C-35
ROW: Page 44, Claim 4 | 9 CLAIMS | C-35
ROW: Page 45, Claim 5 | 9 CLAIMS | C-35
ROW: Page 45, Claim 6 | 9 CLAIMS | C-35
ROW: Page 45, Claim 7 | 9 CLAIMS | C-36
ROW: Page 46, Claim 8 | 9 CLAIMS | R-11
ROW: Page 46, Claim 9 | 9 CLAIMS | C-37
ROW: Page 46, Claim 10 | 9 CLAIMS | R-11
ROW: Page 46, Claim 11 | 9 CLAIMS | R-11
ROW: Page 46, Claim 12 | 9 CLAIMS | C-23, C-24
ROW: Page 46, Claim 13 | 9 CLAIMS | R-11
ROW: Page 46, Claim 14 | 9 CLAIMS | R-07, R-11
ROW: Page 46, Claim 15 | 9 CLAIMS | C-24
ROW: Page 46, Claim 16 | 9 CLAIMS | C-36
ROW: Page 47, Claim 17 | 9 CLAIMS | C-36
ROW: Page 47, Claim 18 | 9 CLAIMS | C-36
ROW: Page 47, Claim 19 | 9 CLAIMS | C-13, C-37
ROW: Page 47, Claim 20 | 9 CLAIMS | C-06
ROW: Page 47, Claim 21 | 9 CLAIMS | C-19
ROW: Page 47, Claim 22 | 9 CLAIMS | C-37
ROW: Page 47, Claim 24 | 9 CLAIMS | R-11
ROW: Page 47, Claim 25 | 9 CLAIMS | C-36
ROW: Page 47, Claim 26 | 9 CLAIMS | R-11
ROW: Page 48, Claim 27 | 9 CLAIMS | C-24
ROW: Page 48, Claim 28 | 9 CLAIMS | C-06, C-37
ROW: Page 48, Claim 30 | 9 CLAIMS | C-17
ROW: Page 48, Claim 32 | 9 CLAIMS | C-17
ROW: Page 48, Claim 35 | 9 CLAIMS | C-22
ROW: Page 48, Claim 36 | 9 CLAIMS | C-07
ROW: Page 49, Claim 37 | 9 CLAIMS | C-13
ROW: Page 49, Claim 38 | 9 CLAIMS | C-27, C-37
ROW: Page 49, Claim 39 | 9 CLAIMS | C-28
ROW: Page 49, Claim 40 | 9 CLAIMS | C-24
ROW: Page 49, Claim 41 | 9 CLAIMS | C-24
ROW: Page 49, Claim 42 | 9 CLAIMS | R-11
ROW: Page 49, Claim 43 | 9 CLAIMS | C-36
ROW: Page 49, Claim 44 | 9 CLAIMS | C-36, R-08
ROW: Page 49, Claim 45 | 9 CLAIMS | R-11
ROW: Page 50, Claim 46 | 9 CLAIMS | R-11
ROW: Page 50, Claim 47 | 9 CLAIMS | R-06, R-11
ROW: Page 50, Claim 48 | 9 CLAIMS | R-11
ROW: Page 50, Claim 49 | 9 CLAIMS | C-24
ROW: Page 50, Claim 50 | 9 CLAIMS | R-07, R-11
ROW: Page 50, Claim 51 | 9 CLAIMS | C-18
ROW: Page 51, Claim 52 | 9 CLAIMS | C-26
ROW: Page 51, Claim 53 | 9 CLAIMS | C-36
ROW: Page 52, Abstract | 10 ABSTRACT | C-01
ROW: Figure 1 (drawings PDF page 1) | Drawings, sheet 1 | C-12
ROW: Figure 2 (drawings PDF page 2) | Drawings, sheet 2 | C-38
ROW: Figure 3 (drawings PDF page 3) | Drawings, sheet 3 | C-18
ROW: Figure 4 (drawings PDF page 4) | Drawings, sheet 4 | C-16, C-19, C-39, R-04, R-05
ROW: Figure 5 (drawings PDF page 5) | Drawings, sheet 5 | C-15, C-40, R-04, R-06
ROW: Figure 6 (drawings PDF page 6) | Drawings, sheet 6 | C-20, R-05
ROW: Figure 7 (drawings PDF page 7) | Drawings, sheet 7 | C-26, C-30, C-41, R-08
ROW: Figure 8 (drawings PDF page 8) | Drawings, sheet 8 | R-12
ROW: Figure 9 (drawings PDF page 9) | Drawings, sheet 9 | R-03
ROW: Figure 10 (drawings PDF page 10) | Drawings, sheet 10 | C-42, R-04, R-06
ROW: Figure 11 (drawings PDF page 11) | Drawings, sheet 11 | C-20, C-43, R-05, R-07
ROW: Figure 12 (drawings PDF page 12) | Drawings, sheet 12 | C-25
ROW: Figure 13 (drawings PDF page 13) | Drawings, sheet 13 | C-12, C-13, C-28, C-44
ROW: Figure 14 (drawings PDF page 14) | Drawings, sheet 14 | C-19, C-45, R-04
ROW: Figure 15 (drawings PDF page 15) | Drawings, sheet 15 | C-46, R-08
## Places that need no edit
These places were named in the review, and nothing in them has to change, because they describe the on-premises version, which stays.
- ¶[0023] and ¶[0061] (Page 6 and Page 17): the inference appliance with accelerators, hardware security module and internal-only interface.
- ¶[0058] and ¶[0059] (Page 16): bonded network cards, separate routing and the egress guard on interface 120.
- ¶[0066] (Page 19): temperature and power monitoring of the accelerators.
- Claims 23, 29, 31, 33 and 34: mutual TLS, bonded network cards, usage reporting, accelerators and model tiers.
## For your patent agent
These three points are for your patent agent. They are not part of the corrections above.
- VI-001: Form 2 on Page 1 and the signature block on Page 52 still contain blanks: the applicant’s address, the inventor’s name, address and nationality, and the agent’s name, firm, date and patent office.
- VI-002: The specification cites earlier patents and papers (ComplianceGate, US 2025/0086310 A1, US 2020/0410116 A1 and others) in ¶[0010] to ¶[0014] and Table 1. Please have the agent confirm each number, author, date and grant status.
- VI-003: The specification never names the product. Please have the agent decide which product and release it is meant to cover; the patent text itself does not need a product name.
