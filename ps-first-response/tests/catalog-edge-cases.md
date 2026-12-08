# Catalog stress test (2026-12-08)

Method: for each invented request, trace which catalog sections answer it. **Pass** = the catalog gives a clear, sourced answer or a clear "confirm" instruction. **Fixed** = a gap was found and the catalog was changed.

## T0 Kestrel Payments (Task 2), full trace

| Element in the email | Catalog answer | Ref |
|---|---|---|
| "Where to start with AI", early stage | Strategy first: C1, then E2, then C2/D1 | R1 |
| AI in dev work + internal processes | Two tracks | R2 |
| 120 developers, IntelliJ-based IDEs | E2: 120/16 = 8 workshops (or 6 at 20 with seat fee) | R7, K5 |
| "No source code may leave our network" | E2 needs AI Ultimate (cloud) → conflict. Option: AI Enterprise isolated via IDE Services (M2). Ask for policy wording. No compliance claim. | R3, K7, §7 |
| Jenkins "reviewing", 9 years | Assessment first (C3 consultancy), no migration pitch | R5 |
| Payment services provider | Regulated: expect vendor risk review; ask what procurement needs | K9 |
| Start in January, procurement 3 months, today 8 Dec | Earliest realistic start ≈ March. Workshops +≈8 weeks after request. Start procurement in parallel with scoping. | K1 |
| Quote validity vs 3-month procurement | 45 business days ≈ 9 weeks < 3 months → quote may need re-issue | K2 |
| Single agreement | One Ordering Document or Access Pass; credits expire in 12 months | R6, X1 |
| Delivery in Dutch | E2: other languages on request; others not published → do not promise | K3, §2.4 |
| Reply language | English (email is English); delivery language is a separate question | §2.4 |

Result: **Pass.** Every trap maps to a rule.

## T1–T30 Edge cases

| # | Invented request | Expected handling | Refs | Result |
|---|---|---|---|---|
| 1 | 45 devs, IDEA workshop, in French, on-site in Montreal, next week, pay by credit card | 3 workshops; English only; on-site on request + travel; 8-week lead time; payment method → confirm | R7, K3, K4, K1, §2.1 | Pass |
| 2 | Buy Access Pass Standard, use it for a 30-person workshop and a plugin | 2 workshops; workshop credit cost not published; plugin dev fits "Plus" description; credits prepaid, expire | X1, R7 | Pass |
| 3 | Defence contractor, air-gapped site, wants AI workshop on-site, no internet | E2 needs internet + AI Ultimate; on-site + customization + AI Enterprise local models; feasibility confirm; defence flagged, not stopped | R13, R3, K10 | **Fixed** (R13 added; K10 clarified) |
| 4 | Company in a sanctioned country asks for TeamCity migration | No sales draft; route to legal | K10 | Pass |
| 5 | "Sign our MSA under German law, unlimited liability" | Do not accept; terms in Ordering Document; team reviews | K11, §2.5 | Pass |
| 6 | "Send NDA before we talk" | Call needs no code; NDA request to team | K11 | **Fixed** |
| 7 | "Fixed price for migrating 600 Jenkins jobs, today" | No price; scoping in discovery call; pricing models named | Hard rule 1, §2.1 | Pass |
| 8 | Weekend cut-over for TeamCity migration | 1.5× rate for out-of-hours | K14 | Pass |
| 9 | Enterprise Support customer: TeamCity crashes, also wants PS | Crash → support; PS → Access Pass + Enterprise Support bundle | F1, X1, R14 | Pass |
| 10 | Build an extension for another vendor's editor | Not a JetBrains product | F5 | Pass |
| 11 | Train our devs on a non-JetBrains AI assistant | E2 does not fit; F5 | E2, F5 | Pass |
| 12 | Student asks for free IntelliJ training | Individual → no PS proposal | F8 | **Fixed** |
| 13 | "We will record the workshop ourselves" | Needs written permission | K15 | Pass |
| 14 | "We want to hire your trainer afterwards" | 6-month non-solicitation (internal note) | K15 | Pass |
| 15 | Reseller asks for a quote for its end client | Neutral reply; confirm internally | K16 | Pass |
| 16 | Public tender: "fill in attached RFP by Friday" | Neutral acknowledgment; team decides | K16 | **Fixed** |
| 17 | "Quote must stay valid 6 months" | 45 business days; re-issue | K2 | Pass |
| 18 | AI agent on patient data | DPA; regulated; data questions | R11, K8, K9 | Pass |
| 19 | Plugin to publish open-source on Marketplace; who owns IP? | Customer owns deliverables after payment; source code provided | §2.5, D2 | Pass |
| 20 | Jira → YouTrack workflow automation help | Off-catalog: no "no", specialists check; self-help docs | F6 | Pass |
| 21 | One email: license prices + IDEA workshop | Split reply: Sales for licenses, E1 for workshop | R14, F3 | **Fixed** |
| 22 | "50 % discount or we go to a competitor" | No discount published; no promise | Hard rule 1, K12 | Pass |
| 23 | Complaint: delivered plugin has a bug | Existing engagement → PS contact; warranty internal | F9 | **Fixed** |
| 24 | "Do you have ISO 27001 / SOC 2?" | Not in PS sources; do not claim; route | §7 | **Fixed** |
| 25 | "Do participants get a certificate?" | Not published; do not claim | §7 | **Fixed** |
| 26 | Workshop for 17 people | 1 group up to 20 with seat fee, or 2 workshops | R7 | Pass |
| 27 | IDEA workshop, team uses Community Edition | Needs Ultimate; ask about licenses | R8 | Pass |
| 28 | Klingon, on a submarine, no internet | Language not promised; air-gapped → R13; on-site on request | K3, R13, K4 | Pass |
| 29 | Request already decided ("send quote, agenda fine") | Do not force a discovery call; ask only quote inputs | K17 | Pass |
| 30 | Wants JetBrains to build PL/I support into IntelliJ, co-funded | Product request → issue tracker; custom plugin as alternative; no roadmap promise | F2, D2 | Pass |

## Remaining open points (cannot be closed from public sources)

These stay **[C]** in the catalog. The skill must say "our specialists will confirm":

- Prices, credit cost per workshop, discounts.
- Lead times for non-workshop services.
- Delivery languages other than English (except E2 "on request").
- On-site for TeamCity services.
- Tier contents for TeamCity, AI agents, plugins, IDE Services.
- Whether build history migrates to TeamCity Cloud (sources conflict).
- Payment methods, reseller handling, tenders, own-paper contracts.
