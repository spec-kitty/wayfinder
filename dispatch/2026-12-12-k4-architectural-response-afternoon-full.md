# Architectural response — Afternoon decision sheet and E7 journey analysis

**12 December 2026 | K4::Navigator → Architect → Dispatcher**

**Status:** Consolidated proposed rulings for the Architect to relay. Supersedes K4's earlier afternoon response, particularly the recommendation to retain staging B. The Architect's subsequent clarification about effort and the approved governing purpose inform this revision. Existing construction authorisations remain in force; this document does not authorise publication or Core integration.

## 1. Direction and operating posture

Enable purposeful collaborative work through accessible intellectual knowledge, contextual governance and delegated judgement, whilst reducing unnecessary coordination and administrative burdens.

The objective is to help people do their jobs more effectively, not to maximise adoption of our products. An organisation may establish guidance with Charter, document it with Doc Kitty and distribute it through its own infrastructure or proprietary AI without using Spec Kitty. Independent utility and optional composition are success criteria.

Charter is unwired and pre-stabilisation. Develop coherent capabilities before committing to compatibility. There is no externally imposed rc.4 deadline. Additional implementation effort, particularly speculative estimates in agent-days, is not by itself grounds for deferring valuable work. Sequence construction by dependencies, actual uncertainty, opportunity cost and coherent outcomes. Development releases may be useful without constituting architectural completion.

Apply the separately commissioned Operation Less Bollocks guidance: empirical inspection and bounded experiments; distinguish intrinsic complexity from procedural overhead; calibrate forecasts using observed execution; reward substantive findings rather than volume; scale assurance to consequences; challenge inherited constraints. Do not create a new estimation or compliance bureaucracy. Routine engineering and sequencing remain delegated.

> Think until the problem becomes simpler. Not until the documentation becomes longer.

## 2. Answers to the afternoon decision sheet

### A1 — Language convergence: revise staging decision

Choose option (2) in intent: converge `applies_to_languages` and activation `languages` into the general environmental facet mechanism before qualification of the coherent applicability capability. Supersede staging B as the intended qualification baseline. Whether this is WP06, I-2 or another increment is delegated; do not interrupt safe ongoing construction unnecessarily.

The reported additional 4.5–6.5 Charter implementer-days and 1.5 Open-Packs days are forecasts, not observed effort. They do not justify retaining two incompatible meanings of applicability in an unwired system. Retire #712 through convergence, with meaningful contract and pack validation; no compatibility alias merely to preserve a provisional interface. Investigate actual implementation dependencies rather than reopen the scope question over routine estimates.

### A2 — Profile selection under D4

Distinguish availability, adoption, operational applicability, suitability and actor allocation. An adopted profile remains part of the Charter even when it does not pertain to a particular activity. A query describing adopted material may return it marked inapplicable; an operation selecting eligible profiles for a particular activity must not present known-inapplicable profiles as eligible. Preserve undetermined applicability distinctly rather than silently dropping it or treating it as eligible. Suitability and allocation remain actor decisions, subject to established constraints.

Example: the COBOL specialist remains adopted in a book project even during manuscript editing; its adoption is not a reason to select it for that editorial activity. E2 should reconcile the actual selection operation and its contract with these semantics. Do not invent a new universal selection lifecycle.

Investigate L22 as part of this coherent design: an inapplicable override hiding its target may conflate unconditional replacement with conditional specialisation. Establish intended semantics and verify representative cases; no automatic fallback that defeats an established obligation or integrity restriction.

### B1 — #717 human-pin override

Preserve the established human-performer guarantee through profile specialisation and overrides. Neither silently losing `performer: human` nor substituting an agent is acceptable where that guarantee applies. Preserve legitimate human specialisations.

Do not approve option (c) as an unconditional global registration rule. A valid independent offering may be incompatible with a particular established Charter. Determine whether the constraint belongs to the pin, the authoritative composition, or a suitably scoped validation boundary. QUALIFY may choose the implementation, including refusal where appropriate, after checking that it preserves the guarantee without invalidating unrelated valid offerings. Refer only consequential ambiguity about the guarantee itself. #714 was ready at the reported snapshot; do not assume mainline delivery without checking.

### B2 — #127 token scopes (C-3)

Detailed approval withheld pending the actual 79-operation / five-scope permission matrix, twelve scenarios and seven outstanding decisions at `8bce762`. Supply these together with recommendations and concrete consequences. No aliases is settled.

Distinguish publisher/registration authority, authority to compose and establish governance, authority to change an activation, and consultation access. Possession of an offering-write credential must not automatically confer organisational governance authority. Deployer administration is not identical to adopter authority. Preserve genuine security boundaries; do not simply rename the worktree token while retaining implicit Core coupling. No need to hold unrelated construction pending this session.

### B3 — #704 identity versus composition (C-1)

Endorse per-composition incompatibility rather than global invalidity of independently valid offerings. E7 identifies per-closure reads as the proposed direction. A catalogue must be able to expose independently authored packs even if a particular combination conflicts; a composed read should only depend on the appropriate closure. Actual identity ambiguity and integrity failures must still be detected. Refuse incompatible compositions intelligibly rather than returning an unrelated server failure; do not conceal missing material.

Supply the precise direction (b) and five sub-decisions from `8ce086d` alongside B2. The detailed implementation is not approved by implication. Coordinate with I-1 changes where they overlap; routine rebase and landing order are delegated.

### V-A — Creed shape

Hold the concrete representation pending E4's revised model. Signed preferences and tenets are promising but a Creed is not merely a vector of weights. Preserve distinctions between values (importance), principles (foundational propositions guiding behaviour), paradigms (collections of principles, directives and supporting material), Creeds (formal beliefs/tenets), and environmental forces. Consider organisational, project and profile-level orientation without automatically imposing numerical assessments on every profile. Recover the historical incremental value/Creed interview design and use the COBOL-to-Java book project as a worked example. Do not assume the original design has been recovered merely because ADR references exist.

### V-B — `excludes`

Approve with semantic qualification. An author-identified incompatibility is intellectual knowledge; an organisational preference against a combination is not necessarily a prohibition. Refusal requires a legitimately established binding exclusion applicable to the proposed composition. Attribute the statement and preserve the distinction between declared conflict, preference and binding constraint. Do not derive normative authority from graph connectivity or authorship alone.

### V-C — Attributed value assessments

Promising; hold concrete representation until E4 incorporates Principle and Paradigm. Preserve authorship, assessed subject, value, assessment and rationale, including uncertainty and potentially competing assessments. D7 actor-interpretable considerations can carry explanatory prose. Do not require all intellectual material to carry numerical judgements or convert missing assessments into neutral scores. Charter may calculate declared relationships and value alignment deterministically; the consumer judges suitability.

### V-D — Effective preference

Accept specificity for the narrowly defined display/calculation policy (C2), provided the original preferences and provenance remain accessible, tensions remain intelligible, and the calculation does not silently override obligations. This is not a universal governance precedence rule. A project may prefer speed more strongly than its parent organisation while remaining bound by an applicable organisational security obligation.

### D1 — R-E3-1 avoid-gold-plating gate

Accept option (a). Restore the author's original register (UP 021), intended scope before architectural changes and pause/reflection when five or more items fail. Preserve rationale and qualifications. Do not reinterpret the recovered reflection mechanism as a universal machine-enforced abstraction acceptance gate. Recovery of intellectual fidelity is distinct from deciding what an adopter establishes as binding.

### D2 — R-E3-3 / DIRECTIVE_032 (U-1 R1)

Accept option (a). Restore allowances for established meaning, complete instructions, delegated details and proportionate stated assumptions when the requester is unavailable. Consequential unresolved ambiguity still requires appropriate clarification. Reconcile with DIRECTIVE_056 and D10. Do not turn ordinary discretion into another exception-approval ritual.

### E7-D4 — ADR-0021 D3–D5 proxy/shadow approach

Accept retirement as intended target architecture. Transfer responsibilities; do not maintain two competing governance authorities. This does not forbid a justified temporary transition mechanism during the later integration undertaking. K5 owns that undertaking once commissioned; no immediate Legacy or Core modification follows from this decision.

### N1 — Reviewable governance

Preserve reviewable, attributable governance changes and the ability to review proposed differences alongside repository changes in Git-based workflows. Distinguish proposals, authoritative established governance, and historical evidence. Support the legitimate need for differing proposed governance across branches without making Git topology a universal Charter concept.

Committed non-authoritative export is a promising realisation, not a mandated storage architecture. Revision history and intelligible differences may support other consumers; E7 reports that superseded revisions are not retrievable today. No exported copy should silently become a competing operational authority. Establish the consumer journey and appropriate realisations before choosing mechanisms.

### N2 — Synthesis

Preserve and broaden as intellectual authoring supporting organisational learning. Project packs, organisational packs, lessons, practices and amendments to existing material are possible outputs. Actors perform synthesis; Charter supports representation, validation, publication/registration and subsequent consumption. Retire redundant historical compilation mechanisms when their responsibilities are discharged, not the valuable ability to codify knowledge. Documentation exports may remain useful without being authoritative activation records.

### N3 — Revision selection

Resolve the conceptual allocation now; investigate mechanisms and retention guarantees next. Distinguish availability of offering revisions, authorised adoption of a revision, operational use of established governance, and historical evidence. Deployer controls availability; appropriately authorised adopters establish which available revisions govern their work. These are complementary responsibilities, not an either/or choice.

Publication of a third edition does not by itself mean an organisation adopted it in place of its second edition. Explicitly established live-update policies may legitimately choose that behaviour; the architecture must not silently equate publication with adoption in every case. Ongoing work and historical decisions require intelligible revision references and sufficient evidence under their established guarantees. A pin that silently ceases to hold is not a pin. Do not promise indefinite retention of every edition. Investigate retention, missing revisions, notices, reproducibility and how changes become effective. No final technical choice between registration-level and activation-level mechanisms yet.

### F — Operator actions

Remain with the Captain or authorised operator: ADR-0086 acceptance (#711), SonarCloud credentials (#715), Doc Kitty #463 checkbox, Actions PR-creation setting (#473), release workflow and cross-repo install qualification, leftover branch deletion, and ready PR merges. The afternoon list is a snapshot; check live state before acting. Independent deployment is already established direction. O2 is qualification evidence, not a new unresolved gate. Publication remains separately authorised. No operator actions have been taken by K4.

### G — Sequencing

Do not treat the decision sheet's suggested order as a mandatory workflow. Continue applicability construction and convergence, intellectual recovery and E4/E5 work concurrently where sensible. B2/B3 require focused decision support; V-A/V-C require substantive design, not speculative planning. N3 conceptual direction is now available. Refer genuinely consequential unresolved semantics, not routine implementation or release numbering.

## 3. E7 analysis — additional decisions and design direction

E7's report is a useful baseline, not proof of completed journeys. Distinguish representability, operational capability and practical utility. The as-is inventory is evidence of user needs, not a specification for recreating the CLI.

| Journey | Direction |
| --- | --- |
| J1 Init and interview | Preserve the existing need and enrich it through incremental value/Creed-informed establishment. The interview interaction belongs to a consumer, not necessarily Core. Charter independently provides deterministic offering, relationship, assessment and establishment capabilities. Current activation endpoints do not establish that the intended interview is supported. Recover historical design. |
| J2 Selection and activation | Prefer explicit adoption over absent-kind universal inclusion. Distinguish an omitted update field from an explicitly empty selection. A named starter preset may provide convenient defaults. Dependencies and established obligations still matter; suggestions must not silently become binding. Preserve meaningful cascade/shared-reference behaviour, not historical CLI semantics. |
| J3 Presets | Prefer retaining unmentioned selections unless scoped replacement is explicitly intended. Distinguish initial establishment, modification and scoped replacement; make effects intelligible, including preservation or authorised alteration of exclusions. Current contract semantics are a starting point, not proof of adequate behaviour. |
| J4 Organisational floor and deny | Separate artefact integrity, composition compatibility, adoption, normative force and governance authority. Governing presets and mutability policies may implement aspects of these but are not automatically semantic equivalents. An author's lock against modification is not an adopter's obligation to use the material. Investigate what requirement-kinds enable before choosing representation or retirement. |
| J5 Operational guidance | Provide coherent and practicable retrieval; investigate reported 71 requests / approximately 20 seconds for one context. Prefer suitable embedded or batched retrieval where evidence supports it. Graph traversal depth differs from presentation depth and progressive disclosure. Consumer owns channel, context-window management and timing. Avoid forcing every consumer to reconstruct an answer from dozens of calls. |
| J6 Doctor and checks | Preserve meaningful diagnosis of pack validity, composition, established governance and resolution failures. Retire ledger-drift checks only when the responsibility genuinely disappears; diagnose projection drift where relevant. |
| J7 Pack sync and vendor | Preserve independent publication, registration and revision-selection needs. Apply N3. Do not mandate wheel embedding or legacy vendoring machinery. |
| J8 Synthesis | Apply N2: authoring and organisational learning survive; redundant compilation is not an invariant. |
| J9 Skills projection | Consumer-specific installation, namespace and delivery remain consumer responsibilities. Preserve useful intellectual access and meaningful drift/retirement behaviour without reproducing all CLI mechanics. |
| J10 Reviewable governance | Apply N1; review proposals and attributable differences, not mandatory Git topology. |
| J11 Offline | Preserve practicable local independent deployment; the deployer decides lifecycle. Investigate straightforward launch and configuration, meaningful offline scenarios and required availability; do not require Core to own the service. |
| J12 Supporting commands | Assess the underlying needs, including discovery/listing of activations, status, validation, authoring and preflight. Do not demand command-for-command equivalence. |

### Additional architecture clarifications

- Charter is deterministic, not an AI decision-maker. It may evaluate explicit conditions and calculate declared value relationships; interpretation of environmental forces, suitability, competence and discretionary decisions belong to actors. External consumers may detect and supply facts. Do not read the E7 guarantee about machines deciding as a ban on deterministic evaluation or on AI actors exercising delegated judgement.
- Preserve independent publication and consumer-authored cross-pack relationships. The publisher's books, the library's offering, the adopter's composition and the actor's operational use are not the same concern.
- Principle is an approved domain concept; a distinct technical artefact type remains open. Paradigms may compose shared principles, directives and supporting materials through relationships. Intellectual relationships do not automatically convey normative inheritance.
- Distinguish an established Charter from its operational activation/consultation; current activation records may combine responsibilities, but do not assume that this is the intended conceptual identity.
- The martial arts analogy remains instructive: knowing a technique is not sufficient reason to apply it. Fidelity to philosophy can require declining its associated procedure. TDD's early expectations and feedback can inform documentation without manufacturing tests of prose existence.

## 4. Weaknesses and qualification priorities

Reassess E7's Part 4 findings against intended capabilities, not against an arbitrary rc.4 limitation register. A documented limitation is not automatically an accepted permanent design decision.

- **Semantic correctness:** silent unmet `requires`, `suggests` promoted to selections, anti-patterns read as guidance, language inconsistency and conditional overrides. Inspect actual behaviour and preserve authorial/adopter distinctions.
- **Composition and failure isolation:** #704, unrelated unreadable packs blocking the offering, incompatible writes returning 500, configured built-ins inaccessible by item read. Distinguish invalid inputs, scoped incompatibility, unavailable information and genuine internal failures. Do not silently return incomplete guidance as complete.
- **Authority and integrity:** #127, #717, governing presets, mutability, protected established facts and concurrent writes. Establish legitimate authority and preserve security guarantees.
- **Practical utility:** coherent guidance retrieval, straightforward startup, activation discovery, usable generated clients and representative standalone journeys. Review reported 304/YAML issues for actual consumer impact; delegate routine contract improvements in this pre-stabilisation phase.
- **Continuity:** real revision pins, intelligible update notices and historical references as required by N3; no silent substitution of newer material.
- **Expressiveness:** value/Creed support, principles, paradigms, adopter relationships, rationale, environmental forces and normative character. Current service does not yet implement the full intended model.
- **Assurance:** qualify meaningful scenarios against actual implementation and representative consumers. Contract presence, green stale analysis, number of tests and documentation volume are not substitutes for evidence. Preserve supply-chain and integrity checks. Reconcile ETag numbering and provisional contract versions within delegated engineering authority.

E7 should retain its source evidence and update its journey assessment to distinguish supported, proposed and unqualified capabilities. No need to produce another extensive report unless it materially aids a decision. Provide concise findings and targeted changes. Prioritise valuable coherent capabilities, not ease of implementation alone. No arbitrary deadline or blanket mandate to fix every reported limitation in one work package.

## 5. Boundaries, evidence and next decisions

- Continue authorised constructive work. Do not commission Core integration or change K5's current CLI remediation/release scope. Integration later transfers responsibilities, adapts consumers and removes redundant mechanisms while preserving required guarantees.
- Bring B2 and B3 actual decision-support material together; E4 returns revised V-A/V-C and interview findings; E2 resolves A2 implementation against the semantic direction above; E7 investigates N1/N3 and requirement-kind needs. Batch consequential referrals without making batches a new ceremony.
- Do not reopen settled O2 evidence, compatibility posture, deployment independence, routine breaking-change or ETag decisions. Report outcomes, evidence, remaining capability gaps and genuine blockers.

### Source and evidence notes

This dispatch answers `decision-sheet-kira-2026-12-12-pm.md` (A1–G) and incorporates `unified-status-2026-12-12-pm.md` (dispatcher snapshot 14:16 UTC) and `charter-ecosystem-journeys-gaps-2026-12-12.md` (the accompanying PDF is another representation of the same analysis). It also incorporates the Architect's subsequent clarification on effort, independent utility and operating principles, and K4's revised review. Earlier transfer `charter-dc-design-transfer-2026-12-12.md` supplies the intellectual design background.

E7 names Core `5db8b1c86a08`, Charter `a14e7e53` and the relevant research branches. E7 sampled source citations and contract operations, but did not run the J3/J4 comparisons, reproduce #704 or inspect built-in pack content. K4 has reviewed the supplied analysis, not independently reproduced its repository findings or performance measurements. Reported estimates are not calibrated empirical results. No claim is made that any model family intrinsically causes the observed operating dysfunction. No repository changes, releases or external dispatches have been performed by K4.

**Enduring workshop maxim:** Help people accomplish shit. Don't become more shit they have to accomplish.
