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

### VI-005 | Page 3, ¶[0007], Line 4 | 2.2 Institutional requirements
- Theme: Identity, portal & integration
- Category: Partial
- Doc says: "A single institution-branded portal."
- Code reality: The portal exists, but it shows the GreenAI Nexus brand in fixed HTML (greenai_nexus/apps/web/public/admin.html:6, auth/login.html:36). Only workspaces and workspace groups can have their own logo (greenai_nexus/apps/api/migrations/023_managed_workspaces.sql:8, 041_group_default_workspaces.sql:3).
- Why it matters: Minor. The portal part is true; the institution-branding part is not.
- Suggested change for doc authors: Reword to "a single portal, which may carry the institution's brand", or mark per-institution branding as planned.
- Severity: Low      - Related: NF-002
