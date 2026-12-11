---
title: OCDD in practice
description: Six illustrative applications of OCDD from a typo correction to a regulated release, how Wayfinder's own undertakings were run, and a critical challenge of the methodology.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [untangled-kitty, ocdd, methodology, scenarios, critical-review, candidate]
audience:
  - profile: architect
    guidance_text: The critical challenge and the open questions are for you. Nothing here alters the definition or the principles; what would alter them is referred.
  - profile: kitty-maintainer
    guidance_text: The six scenarios show how much coordination and record an undertaking plausibly needs. They prescribe no procedure for your component.
  - profile: software-engineer
    guidance_text: Scenario 4 shows where explicit behavioural guarantees and test-first work fit, and what manufacturing a test history would lose.
  - profile: innocent-bystander
    guidance_text: Start with scenario 1 and scenario 5. The same approach asks for very little in one and a great deal in the other.
related:
  - context/methodology
  - context/architect-direction-2026-12-11-ocdd
  - context/design-debrief-2026-12-11-ocdd
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/design-debrief-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-08-purpose-before-proxy
  - operations/ways-of-working
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/untangled-kitty-reconciliation
---

# OCDD in practice

Objective & Collaboration-Driven Development (OCDD) is meant to fit a
five-minute correction and a regulated release alike. This page shows what
that looks like in six cases, describes how Wayfinder's own undertakings have
been run, and then challenges the methodology.

The definition, the seven principles and the relation to other approaches are
on [the methodology page](./methodology.md). They are not restated here.

Standing: OCDD as the name and principal methodology of Wayfinder, with its
working definition, is **Approved direction (Architect, 2026-12-11)**
([supplementary commission](./architect-direction-2026-12-11-ocdd.md#1-architectural-and-methodological-decision),
sections 1 and 2). That is not approval of this page, which is a draft. The
six scenario titles and the nine considerations of the challenge are the
**Architect's direction (2026-12-11)**. The detail of each scenario, the
account of Wayfinder's practice and every assessment in the challenge are
**proposed here** unless a source is quoted.

The Architect's direction gives the test the scenarios are read by
([supplementary commission](./architect-direction-2026-12-11-ocdd.md#9-representative-application-scenarios),
section 9):

> The relevant question is not whether a particular practice was followed, but whether its application contributes to the intended outcome and preserves the applicable guarantees.

## Six scenarios

> [!NOTE]
> **Illustrations, not procedures.** The six cases show differing
> coordination needs. They are not prescribed procedures, not a lifecycle,
> not acceptance scenarios, and are not added to the
> [register](../architecture/acceptance-scenarios.md). The rows of each table
> are the same so that the cases can be compared. They are not mandatory
> fields, documents or records. The governance named in each case is what
> would *plausibly* apply. No existing Charter content, release process or
> repository is described or assessed.

How to read the rows:

| Row | What it holds |
|---|---|
| Governance | What plausibly applies, kept apart as **advice** (a recommendation), **obligation** (a binding expectation) and **enforcement** (something that imposes a consequence). The [methodology debrief](./design-debrief-2026-12-11-ocdd.md), section 01, asks for the three to be distinguished. |
| Arrangement | One of the illustrative arrangements A to D of the [commission](./architect-direction-2026-12-11-untangled-kitty.md#6-alternative-coordination-arrangements), section 6, described on [undertakings and coordination](../architecture/domain/undertakings-and-coordination.md). They are "illustrative combinations of independently varying concerns", not four modes. |
| Principles | Which of the seven principles the case shows most clearly. Every principle applies to every case to some degree. |

### 1. Direct editorial correction

Source: [commission](./architect-direction-2026-12-11-untangled-kitty.md#11-proportionate-coordination-and-traceability)
section 11 and the [design debrief](./design-debrief-2026-12-11-untangled-kitty.md)
section 7.

| | |
|---|---|
| Objective | Five or six typographical errors in a corpus of Markdown files are corrected, and nothing else changes. |
| Undertaking | The operator's request and the actor's taking it on. It needs no name and no record of its own. |
| Governance | *Advice:* the house style. *Obligation:* change only what was asked; keep the meaning; changes reach the main line the way the repository requires. *Enforcement:* whatever the repository already enforces, for example a protected branch or a build check. Nothing is added for this work. |
| Arrangement | **A, direct invocation.** One request, one actor, one bounded package. "No heavyweight specification, planning or Mission scaffolding is inherently necessary." More coordination would cost more than the errors do. |
| Work Packages and actors | One Work Package, one editor with a suitable profile. The debrief: "a prompt containing file, intent, profile, expected result and applicable constraints may suffice." |
| Decisions and authority | The editor decides spelling and punctuation. Whether an odd word is an error or a term of art is the author's or the operator's to say. |
| What is recorded | What ordinary execution leaves: who asked, who did it, the change itself, the report. "Do not manufacture half a phone book of administrative evidence." |
| What could go wrong | A "typo" is a deliberate spelling or a component-owned term. A correction changes meaning. The errors turn out to be one symptom of a terminology problem across the corpus, which is a different objective and is referred, not quietly taken on. The attempt is interrupted half-way: the package is still the same package when someone resumes it. |
| Principles | Proportionately coordinated; objective-driven; evidence-informed in its lightest form. |

### 2. Collaborative writing

Source: commission sections 6B, 12 and 13; design debrief sections 5 (Figure 4),
8 and 9.

| | |
|---|---|
| Objective | A piece of writing that argues a stated position, is supported by evidence and is fit to publish. |
| Undertaking | The committed writing effort. Its identity does not change when the operator adds a reviewer or a second round. |
| Governance | *Advice:* a structured-writing approach, if one exists, may be recommended. *Obligation:* evidence standards for the claims made; attribution; who may approve publication. *Enforcement:* possibly none beyond review by the person who approves. |
| Arrangement | **B, human-led coordination.** The operator invokes researchers, asks for synthesis, commissions an editorial pass and obtains a consistency review "without first defining a reusable Mission Type". The operator holds the relationships between the pieces because the route is not known in advance and the operator has the purpose in mind. |
| Work Packages and actors | Research to corroborate, research for counterpoints, research for alternatives; synthesis and drafting; editorial pass; layout; consistency review. Figure 4 notes that "actual package count and iteration are contextual". Each has one responsible actor. |
| Decisions and authority | A researcher has authority to establish a research conclusion. The operator, or whoever commissioned the piece, has authority over the objective. "A finding does not automatically authorise a change of objective. A referral is not approval." |
| What is recorded | The findings with their sources; the draft; review findings; any decision to change the thesis, with who made it and on what evidence. |
| What could go wrong | A researcher finds the original hypothesis unsupported. That finding is kept, and the change of direction goes to whoever may decide it. Two researchers reach contradictory conclusions and both are valid. Synthesis starts from findings that later become unavailable or are revised: it depended on the findings, not on the research package being finished. Review asks for a rewrite and the undertaking ends without a publishable piece. |
| Principles | Contract-first (each researcher's question, evidential standard and expected result); actor-centric; evidence-informed. |

### 3. Autonomous architectural investigation

Source: commission sections 6C and 10; design debrief sections 3, 4 and 7
(Figure 8); methodology debrief section 02, "Example: architectural research".

| | |
|---|---|
| Objective | Establish whether a stated architectural hypothesis is supported, contradicted or undecidable on the available evidence. The objective is the answer, not a confirmation. |
| Undertaking | The commissioned investigation. No recipe is chosen beforehand. |
| Governance | *Advice:* methods of challenge such as independent investigations for and against. *Obligation:* evidence discipline; the limits of the delegation; read-only access where that was set; no decision on the commissioner's behalf. *Enforcement:* access limits, where the environment provides them. "Autonomous does not mean ungoverned." |
| Arrangement | **C, autonomous coordination.** A coordinating agent receives "an objective, applicable governance and delegated authority" and decides which specialists to invoke and how to decompose the work. "The complete execution graph need not be known before execution commences." This is proportionate when the route cannot be known until the first findings are in. |
| Work Packages and actors | Decided as knowledge emerges: for example evidence gathering, a counter-reading, a synthesis, a separate review. The coordinator keeps "the objective, relevant context, allocation decisions, dependencies, progression and synthesis"; specialist sessions do bounded work. |
| Decisions and authority | The coordinator decides decomposition, method and sequence. It does not decide what follows from the answer. "The technical ability to spawn a specialist does not establish authority to delegate arbitrary work or commission additional objectives." |
| What is recorded | The commission; each specialist's brief and report; what was read and what was run; disagreements between reports; the review and what was done about it; what could not be checked. |
| What could go wrong | A specialist's report is incomplete or misleading and the coordinator builds on it. Context is lost at handover. The synthesis states a finding more strongly than its source does. The coordinator widens the question because it can. The hypothesis is unsupported, which is a result. The investigation cannot decide, which is also a result and is reported as such. |
| Principles | Objective-driven; actor-centric (discretion over the manner of fulfilment); contextually governed. |

### 4. Software development with behavioural guarantees

Source: [supplementary commission](./architect-direction-2026-12-11-ocdd.md#4-relationship-to-other-development-approaches)
section 4; methodology debrief section 02; the engineering directive
[Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md#engineering-practices).

| | |
|---|---|
| Objective | A change in behaviour that users rely on, with stated guarantees that hold at a collaboration boundary, for example what a caller may expect when an operation is refused. |
| Undertaking | The committed change, through however many attempts and review rounds it takes. |
| Governance | *Advice:* test-first development "where it provides useful feedback, design discovery or defect reproduction". *Obligation:* the stated guarantees are verified; the actual sequence of work is reported honestly; existing integrity protections and mandatory checks stay in force. *Enforcement:* the checks the repository already requires before a change lands. A recommendation is not turned into an obligation by being written down. |
| Arrangement | **B, C or D**, by need. A specification is warranted here because the guarantees are a contract with others and ambiguity is costly. Behavioural examples state the guarantees. The decomposition may still be left to the implementer. |
| Work Packages and actors | A package that states the guarantees as examples and acceptance criteria; implementation packages; a review. Concerns guide attention; acceptance criteria state verifiable conditions. "Not every concern should be converted into a deterministic acceptance criterion." |
| Decisions and authority | The implementer decides design within the guarantees. Changing a guarantee is not an implementation decision; it belongs to whoever owns the contract. |
| What is recorded | The guarantees and their examples; tests that would fail if a guarantee were broken; the change; the honest account of how it was developed. |
| What could go wrong | Tests are written afterwards and the history arranged to look test-first. The debrief names this: preserve "the purpose of the practice rather than manufacturing red/green history". The purpose of test-first work is feedback and design discovery; an arranged history has the trace and neither benefit. Tests assert incidental structure and break under a behaviour-preserving change. A guarantee proves unachievable and is silently weakened instead of referred. Coverage rises while the meaningful negative cases are missing. |
| Principles | Contract-first; evidence-informed; OCDD employing spec-driven, behaviour-driven and test-driven practice where each contributes. |

### 5. Regulated release

Source: methodology debrief section 01, "Proportionate formalisation"; design
debrief section 3; commission section 5. The example is invented and
describes no release process of this ecosystem.
[Section 11](./architect-direction-2026-12-11-ocdd.md#11-scope-and-coordination-with-the-primary-commission)
of the supplementary commission says it does not authorise "Changes to
existing release or recovery guarantees".

| | |
|---|---|
| Objective | A specific version is released to its users, having met the assessments that the applicable regulation and the organisation require. |
| Undertaking | The release effort for that version. It may end without a release. |
| Governance | *Advice:* little. *Obligation:* the prescribed assessments, in the prescribed form, by people or parties with the required standing; separation between the one who produces and the one who assesses, where required; a named authoriser. *Enforcement:* the release cannot proceed without the recorded authorisation, by whatever mechanism the organisation has. Here governance may *require* a particular recipe. |
| Arrangement | **D, recipe-driven coordination**, with little discretion over which assessments happen and real discretion over how each assessor reaches a judgement. The structure is proportionate because the cost of a wrong release falls on others and because an outside party must be able to see what was done. |
| Work Packages and actors | One package per prescribed assessment, each allocated to an actor entitled to make it; a package assembling the evidence; the authorisation itself, which is a decision and not a task to complete. |
| Decisions and authority | Charter may say what kind of authority a release needs. The organisation says who holds it. "Technical permission is not legitimate authority": being able to press the button is not being entitled to. An assessor decides the assessment; the authoriser decides the release; neither decides for the other. |
| What is recorded | The durable record the regulation asks for: each assessment, its assessor, its evidence, its result; the authorisation, its author, its scope and its date. This is the one case of the six in which a specific record is itself an obligation. |
| What could go wrong | An assessment fails, and the release does not happen; the undertaking has ended without fulfilment and the record is still correct. An assessment is recorded as done without having been done in substance: the practice was "followed" and the guarantee was not preserved. The authoriser is unavailable and someone with the technical means proceeds. The evidence assessed is not the version released. The recipe is followed where it no longer fits and nobody is entitled to adapt it. |
| Principles | Contextually governed; contract-first; evidence-informed. Proportionate coordination, shown from the heavy end. |

### 6. Repeated collaboration formalised into a recipe

Source: [commission](./architect-direction-2026-12-11-untangled-kitty.md#7-mission-types-as-reusable-coordination-knowledge)
section 7; design debrief section 5 (Figure 5).

| | |
|---|---|
| Objective | Two, in order. First, each writing undertaking's own objective (scenario 2, several times). Later, a separate one: a reusable approach to structured writing that others can select and adapt. |
| Undertaking | The earlier writing undertakings stay what they were. Codifying the approach is a new undertaking, small or large. |
| Governance | *Advice:* once codified, the recipe is at first a recommendation. *Obligation:* only if someone with authority over ways of working makes it one, for a stated context. *Enforcement:* none follows from the recipe existing. |
| Arrangement | The earlier undertakings were **B**. The codification is typically **A** or **B**: someone who was there writes down the collaboration logic. Later writing undertakings may be **D**, informed by the recipe. No "mandatory recipe-authoring lifecycle or organisational learning service" is implied. |
| Work Packages and actors | Reflection on what worked, where and why; drafting the recipe; a check by someone who was not part of the original runs. |
| Decisions and authority | The operator may decide to reuse an approach in their own work. Making it available to others, recommending it or requiring it are separate decisions, and belong to whoever governs ways of working in that context. |
| What is recorded | The recipe: "useful collaboration logic, conditions, rationale and discretion", not "one historical execution trace". With it, the conditions under which it was found useful and where it was not tried. |
| What could go wrong | The recipe copies the sequence of one run and loses the reasons. It is applied to a piece of writing it does not fit. It becomes required by habit: "Repetition alone does not establish effectiveness or normative authority." The earlier runs succeeded for reasons that had nothing to do with the arrangement. Reflection finds the arrangement was not what helped, and the right outcome is no recipe. |
| Principles | Evolutionary; evidence-informed; proportionately coordinated. |

### Comparison

| Scenario | Arrangement | Recipe? | Durable record needed | Who decides |
|---|---|---|---|---|
| 1. Editorial correction | A, direct invocation | No | What ordinary execution leaves | The editor, on spelling; the author or operator on anything that touches meaning |
| 2. Collaborative writing | B, human-led | No; one may be recommended | Findings with sources; consequential decisions and who made them | Researchers, on their conclusions; the operator or commissioner on the objective |
| 3. Autonomous investigation | C, autonomous | No | Commission, briefs, reports, review, limits | The coordinator, on method and decomposition; the commissioner on what follows |
| 4. Software with guarantees | B, C or D by need | Optional | Guarantees, verification of them, honest development account | The implementer, on design; the contract's owner on the guarantees |
| 5. Regulated release | D, recipe-driven | Required by governance | Prescribed: assessments and authorisation | Assessors, on assessments; the legitimate authoriser on release |
| 6. Practice codified | A or B, then D for later work | It is the result | The recipe with its conditions and rationale | The operator, on own reuse; whoever governs ways of working on recommending or requiring it |

The table is a summary of six illustrations. It is not a rule for choosing an
arrangement, and the arrangements are not mutually exclusive: an undertaking
"may acquire additional coordination as its needs become apparent" (commission
section 6).

## Applying OCDD to Wayfinder itself

The supplementary commission says "The development of Wayfinder is itself an
application of OCDD" (section 3B) and asks that OCDD be applied to this
undertaking (section 11). This section describes how Wayfinder's undertakings
have in fact been run, in OCDD's terms.

> [!IMPORTANT]
> **A living case study, not validation.** The commission forbids claiming
> that Wayfinder's application "constitutes empirical validation of the
> methodology's general effectiveness". Nothing below shows that OCDD works
> better than anything else, or that it works in general. The earlier
> undertakings were not run *as* OCDD: the name was approved on 11 December
> 2026, and the records before that date do not use it. Reading them in OCDD
> terms is a retrospective description, **proposed here**, and this account
> is written by a participant in the undertaking it describes.

### The earlier undertakings

| Undertaking | Record | How it was run |
|---|---|---|
| Operation Cartography, 7 December | [changelog](../changelog/2026-12-07-domain-architecture.md) | A commission and design handover from the Architect; a first draft; a clarification from the Architect after the draft was reported; four further pages. |
| Operation Independent Lives, from 7 December | [dossier](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md) | A commission; a [common brief](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/researcher-common-brief.md) to every researcher; work-package reports written separately; a synthesis; an [adversarial review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/adversarial-review.md); a [corrections register](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/corrections.md). |
| Operation Crime Scene, 8 December | [changelog](../changelog/2026-12-08-operation-crime-scene.md) | Two research streams, each with a review; a synthesis revised after review; a corrections register. |
| Purpose before proxy, 8 December | [changelog](../changelog/2026-12-08-purpose-before-proxy.md) | A directive recorded and adopted in guidance. "Reviewed by the landing agent alone, not by an independent squad: the change is small and its checks pass." |

In OCDD's terms:

| Principle | What the record shows |
|---|---|
| Objective-driven | Each undertaking began with a commission from the Architect that states what is wanted and what is not. The commissions are kept as source records, in the giver's words. |
| Contract-first | The commissions set boundaries as well as aims: read-only research, no ratification, no implementation. The researchers' common brief set the evidential standard and the expected result, and left the route to each researcher. |
| Contextually governed | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) reserves approval to the Architect. The ratified [ways of working](../operations/ways-of-working.md) apply to people and agents alike. They present challenge methods as "available practices, not required steps". |
| Actor-centric | The Architect directs and decides. A coordinating session decomposes and synthesises. Specialist sessions write or review. The ways of working name the delegated decision: "A commissioned agent choosing suitable research methods." |
| Proportionately coordinated | A research dossier had several researchers and a separate reviewer. A four-link change had one agent and said so. |
| Evidence-informed | Statements are labelled as observation, interpretation or hypothesis. Reports are "kept as written" and corrected by note. Disagreements between reports "are evidence and are kept". |
| Evolutionary | Definitions are refined with their earlier wording left in place and dated. |

### Where it did not go smoothly

These are from the record. They are the more useful half of the case study.

- **The synthesis overstated its sources.** The review of the Independent
  Lives synthesis found that "Three statements it relies on are wrong or
  unconfirmed at the baseline", and that a statement its source had labelled
  an interpretation had been upgraded to an observation. The synthesis was
  revised; the reports beneath it were corrected by note with the original
  words left standing. Without the review, the errors would have reached the
  Architect as findings.
- **A recommendation built on a hypothesis it said not to formalise.** The
  same review (finding M6) found the synthesis ranking first a proposal that
  rested on what it elsewhere called a hypothesis.
- **"Independent" review was less independent than first written.** The
  Charter Cartography changelog records that its reviewer "was an agent
  commissioned by the same session, with the same model and the same
  archive", and calls it "a separate reading, not an independent one in any
  stronger sense"
  ([changelog](../changelog/2026-12-08-charter-cartography.md)). A later
  entry records that "The Crime Scene reviews are no longer called
  independent"
  ([changelog](../changelog/2026-12-09-organisational-domain.md)). The
  wording was corrected after the fact, in line with the directive: "Do not
  describe delegated review as independent without explaining its actual
  independence."
- **Some things could not be checked.** A separate investigation's findings
  reached Independent Lives only as a paraphrase relayed by their writer,
  which "A reader cannot check". The directive's text "could not be compared
  with the original, which is not in the repository" when it was first
  recorded.
- **Results wait for one decision maker.** The Independent Lives dossier
  "awaits review by the Architect"; the Crime Scene dossier "has not been
  reviewed by the Architect".

### This undertaking: Operation Untangled Kitty

| OCDD term | In this undertaking |
|---|---|
| Objective | Set by the Architect's [commission](./architect-direction-2026-12-11-untangled-kitty.md#1-objective): "a coherent, discoverable and critically reviewed architectural reference". The [supplement](./architect-direction-2026-12-11-ocdd.md) adds the methodology documentation. |
| Contract | The commissions' boundaries: documentation and design, "not an implementation commission"; no new mandatory mechanisms; Operation Hidden Treasure not started; historical records not rewritten. |
| Governance | ADR-0001 and the ways of working. Every page of the undertaking is a draft, and no approval is recorded by an agent on its own initiative. |
| Coordination | A coordinating session; several writers working in parallel from one common brief, each responsible for named pages; one owner for the reconciliation edits to existing pages. No recipe was selected; the arrangement resembles the one used for the earlier undertakings. |
| Evidence | The commissions and the two debriefs are kept as source records. Statements carry marks that keep approved direction, the Architect's direction, the Architect's unverified reports, candidates and proposals apart. |
| Decisions | Consequential questions are collected for the Architect on the [reconciliation page](../architecture/domain/untangled-kitty-reconciliation.md). They are referred, not taken. |

What did not go smoothly, as far as is known at the time of writing:

- **The contract arrived incomplete.** The primary commission reached the
  session "cut off in the first sentence of section 14". Its later sections,
  which may have held deliverables, review requirements and boundaries, were
  not received. The work proceeded on the sections received, the debrief and
  the supplement's section 11. Whether it should have waited is a fair
  question (see the [challenge](#4-can-explicit-contracts-support-independent-actors)).
- **Material the commission names is not in the repository.** The Switchyard
  findings, the full user journeys and the full desiderata and invariants are
  available here only as the debrief's summaries.
- **Parallel writing has a cost.** Each writer read the same two commissions
  and two debriefs. Pages link to sibling pages that did not yet exist while
  they were written. Consistency between pages depends on a later
  reconciliation pass.
- **This page was written before the undertaking's pages were reviewed.** The
  [changelog](../changelog/README.md) entry for the undertaking is where the
  review that took place, and how independent it was, is recorded.

## Critical challenge

The supplementary commission asks for "proportionate critical review" under
nine considerations and says "Preserve substantive counterexamples,
limitations and disagreements"
([section 10](./architect-direction-2026-12-11-ocdd.md#10-critical-challenge)).
It also sets the limit of this section:

> The Architect has approved the name and principal methodological direction. Consequential changes to that direction should be referred rather than silently introduced.

So this section challenges and refers. It changes neither the definition nor
the principles. Every assessment is **proposed here**, by a participant, and
has not itself been independently reviewed. No external literature was
surveyed; the debrief calls its own comparisons "working descriptions of
emphasis, not exhaustive definitions or externally researched claims".

### 1. Does OCDD make meaningful distinctions from existing approaches?

**What holds.** OCDD does not claim to replace the approaches it names; it
claims to organise their use. Two things in it are not the focus of the five
approaches it is compared with: it treats human, agent and deterministic
participants in one vocabulary of role, profile, authority and permission, and
it separates the committed pursuit of an objective from the arrangement that
coordinates it.

**What is weak.** Each principle taken alone is a familiar idea. The debrief's
last comparison row says OCDD "Can employ all the above practices". An
approach that can employ everything excludes little, and an approach that
excludes little is hard to distinguish and hard to get wrong. The sources say
what OCDD is *not* in terms of form (no checklist, no gate, no lifecycle) more
clearly than they say what conduct would be contrary to it.

**Counterexample.** A team that writes a full specification for every change,
including typo corrections, can say that in its context ambiguity always
warrants it. Nothing in the definition says it is mistaken.

**For the Architect.** Whether to state what is contrary to OCDD. Candidates,
all drawn from the sources: work with no stated objective; equal ceremony
regardless of need; technical permission treated as authority; a practice
followed for its trace and not its benefit; a finding treated as a change of
objective.

### 2. Are the principles intelligible enough to guide practical decisions?

**What holds.** The debrief's "practical meaning" column and the six scenarios
give the principles concrete edges. Several source sentences settle real
cases: "A referral is not approval", "Technical permission is not legitimate
authority".

**What is weak.** The principles are adjectives, and the decisive one,
"proportionately", names no measure. The sources give factors: "ambiguity,
risk or coordination complexity" for specification; "coordination overhead,
feedback latency, execution duration, interference and integration cost" for
package size; the ways of working add "uncertainty, consequences, complexity
and the cost of being wrong" for scrutiny. They do not say how the factors
are weighed or who weighs them. Two competent actors can reach opposite
conclusions and each call theirs proportionate.

**Counterexample.** The typo correction that turns out to be a terminology
change. Before the work, direct invocation was proportionate. Afterwards it
was not. The principle is clearer in hindsight than in advance.

**For the Architect.** Whose judgement of proportion prevails when actors
disagree. A reading, proposed here: it is a decision like any other, and
belongs to whoever holds authority over the undertaking unless governance
says otherwise. The sources do not say this.

### 3. Is the balance between actor discretion and governance coherent?

**What holds.** In statement, yes. Discretion is over "the manner of
fulfilment"; governance sets what binds. "Discretion is not absence of
governance." The split of Charter (what is expected, what kind of authority is
needed), organisation (who holds it) and coordination (allocating work) gives
each side a home.

**What is weak.** Three things.

- *The line between manner and outcome is not always sharp.* Test-first
  development is manner when it is advice and part of the outcome when a
  guarantee depends on it. A decomposition chosen by a coordinator shapes what
  is delivered.
- *Discretion depends on knowing what binds.* An actor can only use discretion
  safely if it can tell advice from obligation. That distinction is direction
  for the Charter domain and is not yet something an actor can look up.
- *In Wayfinder the balance is tilted.* The commission for this undertaking
  contains about twenty "Do not" sentences. They are legitimate boundaries.
  They also leave agents little discretion beyond method and wording, and
  reserve every consequential decision to one person.

**Counterexample.** An agent told to "exercise contextual judgement" and given
a long list of constraints will, reasonably, spend its judgement on satisfying the
constraints.

**For the Architect.** Whether Wayfinder's own allocation, in which agents
hold almost no delegated decision authority, is a fair demonstration of an
approach whose definition names "delegated decision authority". It may be the
right local allocation; the ways of working say it "is not an ecosystem-wide
rule". But Wayfinder then demonstrates referral far more than delegation.

### 4. Can explicit contracts support independent actors?

**What holds.** Where a commission stated objective, evidential standard,
resources, authority and expected result, independent researchers produced
reports that could be compared and reviewed. The contract made disagreement
between them usable.

**What is weak.** Contracts are incomplete, and the sources say little about
what happens then.

- The primary commission of this undertaking arrived truncated. The actors
  proceeded on judgement. A contract-first approach has no stated answer to
  "the contract is visibly incomplete": pause, proceed within the known part,
  or refer.
- The debrief includes "failure semantics" in contract-first. The commissions
  in Wayfinder state boundaries carefully and rarely say what an actor should
  do when the work cannot be done as asked.
- A contract is explicit to those who can read it. The contracts between
  Wayfinder and the other initiatives are not in this repository.
- The commission lists "Incomplete or misleading specialist reports" among the
  costs of the dispatcher arrangement. A contract states what is expected; it
  does not show that what came back meets it. The Independent Lives synthesis
  is the example.
- An agent given a commission cannot negotiate it and rarely declines it. In
  that case "contract" may overstate what is a one-sided instruction.

**For the Architect.** Whether OCDD should say what an actor does with an
incomplete or contradictory contract, and whether a "collaboration contract"
presumes that the receiving party can question or refuse it. Any minimum
content for a contract would have to avoid becoming the mandatory fields the
commission rules out.

### 5. When does additional specification or coordination become necessary?

**What holds.** The sources name the triggers: ambiguity, risk and
coordination complexity; a requirement of governance; needs that "become
apparent" during the work. They also say adding coordination should not
require "restarting the undertaking, duplicating records or changing the
identity of already established work".

**What is weak.** The triggers describe conditions and do not help an actor
notice them in time. Under-coordination is usually discovered through a
failure. The sources also speak only of adding coordination. They do not
discuss removing it when an undertaking turns out simpler than expected, and
structure once added tends to stay.

Signals that more is needed, **proposed here** as prompts for judgement and
not as a checklist: a second actor needs something the first has not
finished; a result would be costly or impossible to undo; someone outside the
undertaking must be able to rely on what was done; the actors disagree about
what the objective means; the same question has been asked twice.

**For the Architect.** Whether who may decide to escalate or reduce
coordination during an undertaking needs stating, or follows from authority
over the undertaking.

### 6. Is OCDD at risk of becoming an overly broad umbrella term?

**Yes, and the risk is real.** The definition covers "purposeful development";
the commission extends the principles to "other purposeful undertakings". The
six scenarios run from a spelling correction to a regulated release. A term
that covers all of these can be attached to any outcome: a success shows the
approach working, and a failure shows it was not applied proportionately.

**What limits it.** The commission forbids the claims that usually accompany
an umbrella term: novelty, exclusive ownership, empirical superiority. OCDD is
presented as an organising philosophy for one ecosystem, with software as its
"principal proving ground".

**Counterexample.** Scenario 1 has one requester and one actor. What is
collaboration-driven about it is thin; what makes it an instance of OCDD is
mostly that nothing heavier was imposed.

**For the Architect.** The same as under consideration 1. Stating what is
contrary to OCDD is the plainest protection against the term meaning
everything.

### 7. Do Wayfinder's actual ways of working contradict any stated principle?

No flat contradiction was found. Several tensions were.

| Principle or term | Tension in Wayfinder's practice |
|---|---|
| Heterogeneous actors | The actors in the record are one Architect, an adviser, and agent sessions of one kind. Reviewers have been agents commissioned by the same session, a fact the record first described as independence and later corrected. |
| Delegated decision authority | Agents hold authority over method and little else. See consideration 3. |
| Shared objectives | Objectives are set by the Architect and received by the others. "Shared" in the sense of commonly understood, yes; in the sense of jointly formed, the record does not show it. |
| Proportionately coordinated | No cost of coordination is recorded for any undertaking, so proportion has been judged and not checked. This undertaking's own apparatus, a common brief of hard rules, six kinds of mark and a page set written in parallel, is substantial for two short debriefs. It may be warranted. Nobody has assessed it. |
| Evidence-informed, "assess outcomes" | Corrections are kept carefully. Assessment of whether an undertaking fulfilled its objective is not recorded: the research dossiers await the Architect's review. |
| Evolutionary, "learn from practice" | The same arrangement, a commission, parallel specialists, a separate review and corrections by note, has now been used at least four times. No record reflects on whether it is effective or under what conditions. It is repeated practice of exactly the kind the debrief says does not establish effectiveness. |
| Living demonstration | Much of the collaboration the commission lists in section 3B, the design discussions and the other initiatives, happens outside this repository. Wayfinder records the commissions that result. The demonstration is partial. |

**For the Architect.** Whether the recurring arrangement should be reflected
on before it is used again, and whether "heterogeneous" and "shared" are meant
in the strong sense.

### 8. Can collaboration overhead outweigh its benefits?

**Yes.** The commission says so itself: "Handover loss", "Repeated contextual
grounding", "Additional latency and computational expenditure", "Coordination
complexity", "Incomplete or misleading specialist reports". The benefit of the
dispatcher arrangement is the Architect's report, which the commission records
"as experiential evidence rather than a universal empirical finding".

**What is weak.** OCDD has no way to tell, for a given undertaking, whether
the overhead was worth it. The costs are not recorded and the alternative is
never run. There is also a cost the sources do not list: the methodology's own
vocabulary. Marks, scenario forms and distinctions kept apart are themselves
administrative work, and can be produced to show that the methodology was
applied.

**Counterexample.** A single capable actor with the whole context might have
written a more consistent page set than parallel writers reconciled
afterwards. Wayfinder cannot say, because it did not try.

**For the Architect.** Whether any light record of what an undertaking cost
is wanted, so that "proportionate" can be examined afterwards. That would be
new record-keeping and must be weighed against "Do not manufacture
administrative work solely to demonstrate that administrative requirements
were satisfied."

### 9. Does the approach accommodate unsuccessful outcomes and uncertainty?

**What holds.** This is the best-supported consideration at the level of
meaning. The sources separate termination from fulfilment, an unsuccessful
attempt from an abandoned package, and a finding from a decision. The research
example ends: "If the hypothesis is unsupported, preserve that finding". The
convergence of Legacy and the successor design is kept as a hypothesis that
may fail.

**What is weak.** The living demonstration has no example. No undertaking in
Wayfinder's record ended without fulfilment, no commission was declined and no
approach was reflected on and dropped. Every recorded difficulty is an error
found and corrected inside an undertaking that then delivered. That may be
luck, the short span of the record, or a habit of always delivering something.

The uncertainty about OCDD itself is also unaddressed. The sources say what
may not be claimed for it. They do not say what observation would lead the
Architect to revise or withdraw it.

**For the Architect.** Whether to state, even roughly, what would count as
evidence against OCDD as Wayfinder's principal methodology.

### Further challenges

All four are **proposed here**.

- **Self-assessment.** OCDD is being documented, illustrated and challenged by
  actors working under it, commissioned by the authority that approved it.
  This page is an example. A challenge from someone with no stake in the
  undertaking has not been made.
- **The name.** "Development" sits in the name of an approach said to apply to
  "other purposeful undertakings", and two of the six scenarios, editing and
  release, are not development in the usual sense. The name is approved; this
  is noted, not reopened.
- **Dual purpose.** A repository that is also a demonstration has a reason to
  record what demonstrates well. The discipline of keeping corrections visible
  works against that, and so far the record includes its own errors. The risk
  remains, and section 3B's list of collaboration to capture could itself
  become record production for show.
- **Purpose before proxy and OCDD.** The engineering directive of 8 December
  already states, with authority, much of what OCDD says about practices and
  their purpose. How the two relate, as directive and as methodology, is not
  stated in either.

## Open questions

Gathered from the challenge. Each is **Open** and is for the Architect; final
identifiers are assigned on the
[reconciliation page](../architecture/domain/untangled-kitty-reconciliation.md).

1. Should Wayfinder state what conduct is contrary to OCDD, so that the term
   excludes something (considerations 1 and 6)?
2. Whose judgement of proportion prevails when actors disagree, and who may
   add or remove coordination during an undertaking (considerations 2 and 5)?
3. What should an actor do with an incomplete or contradictory contract, and
   does a collaboration contract presume the receiver can question or refuse
   it (consideration 4)?
4. Are "heterogeneous actors", "shared objectives" and "delegated decision
   authority" meant in a strong sense that Wayfinder's own practice does not
   yet show (considerations 3 and 7)?
5. Should the arrangement Wayfinder keeps reusing be reflected on, and
   possibly codified or dropped, before it is treated as the way things are
   done (consideration 7; scenario 6)?
6. Is any record of what coordination cost wanted (consideration 8)?
7. What would count as evidence against OCDD as the principal methodology
   (consideration 9)?
8. How do OCDD and the directive Purpose before proxy relate?
9. Is a challenge of OCDD by someone outside the undertaking wanted?

## Traceability

| Part of this page | Rests on |
|---|---|
| Lead and test quoted | [Supplementary commission](./architect-direction-2026-12-11-ocdd.md) section 9 |
| Scenario 1 | [Commission](./architect-direction-2026-12-11-untangled-kitty.md) sections 6A and 11; [design debrief](./design-debrief-2026-12-11-untangled-kitty.md) sections 4 and 7 |
| Scenario 2 | Commission sections 6B, 12 and 13; design debrief sections 5 (Figure 4), 8 and 9 (Figure 11) |
| Scenario 3 | Commission sections 6C and 10; design debrief sections 3, 4 and 7 (Figure 8); [methodology debrief](./design-debrief-2026-12-11-ocdd.md) section 02 |
| Scenario 4 | Supplementary commission section 4; methodology debrief section 02; commission section 8; [Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md) |
| Scenario 5 | Methodology debrief section 01; design debrief section 3; commission section 5; supplementary commission section 11 |
| Scenario 6 | Commission section 7; design debrief section 5 (Figure 5); methodology debrief section 02 |
| Form of the scenarios | [Cross-domain scenarios](../architecture/domain/scenarios.md); design debrief section 12, "Include failure and uncertainty, not merely happy paths" |
| Applying OCDD to Wayfinder | Supplementary commission sections 3B and 11; methodology debrief sections 03 to 05; [ways of working](../operations/ways-of-working.md); [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md); changelog entries of [7](../changelog/2026-12-07-domain-architecture.md), [8](../changelog/2026-12-08-operation-crime-scene.md), [8](../changelog/2026-12-08-charter-cartography.md), [8](../changelog/2026-12-08-purpose-before-proxy.md), [9](../changelog/2026-12-09-independent-lives-write-up.md) and [9](../changelog/2026-12-09-organisational-domain.md) December; the Independent Lives [dossier](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md), [review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/adversarial-review.md) and [corrections](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/corrections.md) |
| Critical challenge | Supplementary commission section 10; methodology debrief section 05, "Critical review"; commission section 10 for the costs of the dispatcher arrangement |
| Definition and principles | Not restated here; see [the methodology page](./methodology.md) |
