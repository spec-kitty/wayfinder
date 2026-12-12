---
title: "Wayfarer, page 6: assessment of existing realisations"
description: "Charter, Open Packs and Core as a prospective consumer, each assessed against the intended collaborations of page 5 and not against one another: retain, adapt, compose, extract, replace, introduce or retire, with the guarantees that must survive."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, evolutionary-assessment]
related:
  - research/wayfarer-charter-open-packs
  - research/hidden-treasure
  - research/first-assembly
  - handbook/evolutionary-assessment
  - handbook/failure-patterns
---

# Wayfarer, page 6: assessment of existing realisations

> [!NOTE]
> **Evidence-based advice by one agent session; it authorises nothing.**
> Existing mechanisms keep their operational authority until an
> authorised transition
> ([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).
> A verdict says how an existing thing relates to the intended
> collaborations of [page 5](./5-intended-collaborations.md). It is not an
> instruction to its maintainers. Nothing was run.

> **Amended after the specialists replied.** See [page 9](./9-specialists-replies.md): rows A-23, A-24, B-16 and B-17 are added, B-1 changes from retain to adapt, and section 5 gains evidence from both specialists.

## How the assessment was made

- **Against the intended design only.** Each row asks: which collaboration
  (K-1 to K-7) or guarantee (WG-1 to WG-10) of page 5 does this serve, and
  how well? Charter is not measured by how well it fits Core, and Core is
  not measured by how well it fits Charter.
- **Verdicts** are the seven of the
  [evolutionary assessment](../../handbook/evolutionary-assessment.md):
  retain, adapt, compose, extract, replace, introduce, retire. *Retire*
  always names the guarantee that must survive and where it would then
  live.
- **Evidence** is cited by the identifiers of [page 1](./1-baseline-and-implications.md)
  (C-, P-) and [page 4](./4-alignment-with-peer-findings.md) (N-), with
  the same limits: Charter at `914d0e6`, Open Packs at `f3349a7`; most
  rows about Charter rest on its contract and decision records, not its
  sources. Rows about Core rest on
  [Hidden Treasure](../hidden-treasure/existing-capabilities-governance-and-events.md)
  at Core `b7b31eceeb` and on the relayed Charter triage at Core
  `c38b45f`; Core was not read here. They are *dated* and second-hand.
- **Both directions were looked for.** The commission asks for evidence
  against the Architect's concerns as well as for them. Section 5 gathers
  it.

## 1. Charter

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| A-1 | The published contract and its discipline: closed schemas, stated compatibility rules, two contracts versioned apart, a revision and a fingerprint on every effective read, conditional reads | K-3, K-6; WG-4, WG-9 | **Retain** | The nearest existing material for a referable answer. Its standing as *the* intended contract is the Architect's to settle (D-A) |
| A-2 | Two resource trees: what a pack says, and what holds under an activation | K-1, K-3 | **Retain** | It is the distinction between offered and in force, kept in the interface |
| A-3 | Resolution with each item's pack, level, state and reason, a skipped report and tensions that never refuse | K-3; WG-4 | **Retain**; adapt below | The diagnostic side of the answer is already the strongest part (page 1, section 4) |
| A-4 | The question keyed by Mission Type and action (C-4) | K-3 | **Adapt** | The question is addressed by the work's circumstances; a recipe step becomes one of them. The existing read is the special case and need not be withdrawn |
| A-5 | The item of the answer without force (C-6, C-7) | K-3; WG-4 | **Adapt** | Carry the force adopted here and who made it so; keep `required` and `policy` as the separate facts they are |
| A-6 | The cascade that records a suggestion's target as selected; an unmet requirement that is silent (N-1) | K-3; WG-5 | **Adapt** | An item says why it is in the answer. The existing reason and relation vocabulary can carry it |
| A-7 | The three ordered levels and the merge (C-9) | K-3, K-4 | **Retain** as one realisation | Valid where contexts are layered. The answer should name the contexts it considered. Not a universal rule (the reference; First Assembly) |
| A-8 | The activation write: one act, no decider (C-10, C-11) | K-2; WG-2, WG-3 | **Adapt** | Record a stated decider and basis. Do not model the organisation |
| A-9 | The dry run of a write (C-11) | K-2 | **Compose** | With the tension read it is most of a candidate preview (W-3) |
| A-10 | One Active Charter per project, no narrower activation (C-9, C-13) | K-3, K-4 | **Retain for now** | The reference leaves activation per context to solution design. Revisit when an Undertaking's own terms need a home |
| A-11 | Live update with a pin that is not honoured and is dropped (C-12, N-3) | K-5; WG-7 | **Adapt** | Charter's own ADR-0085 names the gap. A hold that cannot be kept is told to whoever set it (W-7) |
| A-12 | Change signals: fingerprint, ETag, affected activations on a registration (C-15) | K-5; WG-8 | **Retain**; **introduce** a change description | A change can be noticed. *What* changed, and whose decision, is not said (W-5) |
| A-13 | Whether an earlier reference can be resolved (C-12) | K-6; WG-9 | **Introduce**, minimally | Only the honest answer to W-4. No reconstruction mechanism is chosen, by direction |
| A-14 | The standalone pack checker (C-17) | K-1 | **Retain** | Independent utility for authors, already separate from the service |
| A-15 | Prompt rendering kept apart from the neutral answer; profile selection; model recommendation (C-14) | K-7 | **Retain**; **extract** at the level of the contract only | The separation the reference asks for is present. A client that wants only the answer should be able to take only that (page 2, Q-9 b) |
| A-16 | The daemon per worktree started by Core, as the recorded design (N-5) | K-3, K-7 | **Retire as a requirement**; retain as one arrangement | A consumer's start-up arrangement inside the provider's design. The guarantee that must survive: an answer is available where the work is, including offline. Any arrangement that gives it serves |
| A-17 | Fixed names from one tool in the packs contract: six `builtin:` guards, skills that expand to that tool's command line (C-18) | K-1, K-7 | **Extract** | These are a consumer's mechanisms named in the provider's contract. What must survive: a recipe can name a check and a consumer can bind it. Which checks exist is the consumer's or the content's to say |
| A-18 | `languages` as the one structured applicability filter (C-10, N-4) | K-3 | **Adapt** | A special case of stated circumstances (W-1), specific to software |
| A-19 | One unreadable pack makes the whole offering unreadable (C-19) | K-3 | **Adapt** | "Could not answer" should be as narrow as the fault. A question that does not touch the bad pack can still be answered, and the answer can say what it did not consider |
| A-20 | Values, creeds and impact annotations: decided, unbuilt (C-16) | K-2 | **No verdict** | No collaboration on page 5 needed them. Not a reason to build or to withdraw |
| A-21 | A conformance corpus that used Core's CLI as its oracle | — | **Retire** (Charter has already superseded it) | Measuring the provider by a consumer's behaviour is the thing the commission warns against. Charter's own records moved first (survey: ADR-0055, ADR-0059) |
| A-22 | Charter's status text and glossary that contradict its accepted records (C-2, C-13) | K-1 | **Adapt** | Documentation drift, recorded by the triage |

**Interpretation.** Of twenty-two rows, eight are retained as they are and
nothing is replaced. The adaptations cluster in two places: what the
question may state (A-4, A-18) and what the answer says of each item (A-5,
A-6). Three rows (A-16, A-17, A-21) are places where a consumer's
mechanism reached into the provider. Charter has already dealt with one
of them itself.

## 2. Open Packs

This section concerns Open Packs as a realisation of R1 and R2. Whether
its content has been preserved through its reorganisations is the Open
Packs specialist's question and is not assessed here.

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| B-1 | The body of practices as plain, licensed, readable files with generated pages (P-9) | K-1; WG-1 | **Retain** | Independent utility as material exists today |
| B-2 | Content digests and source references per pack (P-2, P-11) | K-6; WG-9 | **Retain** | A witness for a revision that does not depend on any service (First Assembly: retain) |
| B-3 | `enforcement` as declared: `required` on 50 of 63 directives (P-3, P-4) | K-1, K-3 | **Adapt** | It is the author's statement of designed adherence (R1). It should say what the author means, and should not be read as force (R5) |
| B-4 | Applicability as prose `scope` and as edges from recipes and actions only (P-6, N-4, N-7) | K-1, K-3 | **Adapt** | A practice states the circumstances it is written for in a form both a reader and a resolver can use |
| B-5 | No carrier for a preference, or for the kind of statement (N-7) | K-1 | **Introduce** | Both reviews found the absence. The reference distinguishes practice, rule, guideline and preference; the form does not |
| B-6 | A practice that declares its own precedence (P-5) | K-4 | **Adapt** | Precedence is stated at adoption (W-2). The sentence stays as advice to adopters |
| B-7 | Presets, with must-have items (P-3; page 1, section 5.2) | K-2 | **Retain**; adapt their meaning | The existing place where adoption states force. A `default` that means "everything" (P-4) is the case to adapt |
| B-8 | Recipes, guards and lifecycles inside the `foundation` pack beside its rules (P-7) | K-2 | **Extract**, in content | So that a Charter can adopt rules without recipes. No change to the model (page 2, Q-6 d) |
| B-9 | Material specific to one tool's workflow inside `foundation`: 71 of 279 files, as relayed (N-8) | K-1 | **Extract**, subject to the specialist's review | "Foundation" then means what it says. The count was not checked here |
| B-10 | Mission Types that presume a software repository | K-2 | **Retain** as recipes for software | A recipe is specific by nature. What is missing is any recipe for other work (P-8) |
| B-11 | A project's own contributor governance kept as a pack beside the public ones (P-10) | K-2 | **Retain** | It is a worked example of an organisation's own layer. Worth describing as one |
| B-12 | A local schema check that repeats the checker's rules | — | **Retire** when the checker can be called | Open Packs' own roadmap says so (survey). The guarantee that survives: content is checked against the form before it is offered |
| B-13 | The two repositories pinned to each other's unreleased commits (P-11) | — | **Adapt** | A paired, named release. Already planned in Charter (its M3) |
| B-14 | Nothing for work outside software (P-8, N-9) | K-1, K-2 | **Introduce** one real case | Evidence of generality in place of argument |
| B-15 | A page per pack, none per selected Charter | K-1 | **Compose** | The same rendering applied to a selection (page 2, Q-10 c) |

**Interpretation.** Six of these fifteen (B-3, B-4, B-6, B-8, B-9, B-11)
are improvements to content that need no change to the form or to
Charter. That matches the commission's request to "identify opportunities
for improving content quality without waiting for changes to the offering
mechanism".

## 3. Core, as a prospective consumer

Core is assessed as one consumer in the sense of K-7: what it would
legitimately need, what it would supply, and which of its present
mechanisms carry a guarantee that must survive. **All rows are dated and
second-hand.** Core keeps full operational authority for everything it
does today; nothing here proposes a change to the Legacy line.

| | Existing thing in Core | In the intended collaboration it is | Verdict | What must survive |
|---|---|---|---|---|
| X-1 | Its own in-tree resolution of guidance, the live engine today | A consumer-side reproduction of R6 | **Retire, after an authorised transfer**; until then it is the operational authority | An answer where the work is, offline; refusal when governance cannot be read; an answer narrowed to the step |
| X-2 | Its activation ledger in project files | The operational record of what is in force (R5), today | **Retire as authority, after an authorised transfer**; a local copy may remain | Recovery, comparison and offline use, which the reference already gives a copy (**Decided**) |
| X-3 | A pin and digest on the built-in content it ships | A witness for a revision | **Retain** | The moment of an answer can be witnessed without a service |
| X-4 | The record of a directly invoked operation, which carries a governance reference (First Assembly, `CC-02a`) | The consumer-side keeper of the reference (K-3, K-6) | **Retain** | It is already the right shape: the work's record keeps a reference, not the text |
| X-5 | No governance identity on a Mission's records (ROS) | A missing reference | **Introduce**, on the consumer | K-6 cannot be answered for Mission work without it |
| X-6 | "Everything applies" when nothing was selected (N-2; HT-G) | A default for a context with no activation | **No verdict** | An open policy point in the reference. Not a behaviour to copy into the provider by default |
| X-7 | Lane and state names; behaviour keyed on the literal `software-dev` or `implement` (ROS) | One recipe's lifecycle, held in code | **Adapt, on the consumer** | "A recipe says, for each state, which shared fact it establishes." Not a vocabulary for the provider to adopt |
| X-8 | Its interview, with questions about software | Decision support for K-2, specific to one field | **Adapt, on the consumer**, or supply as content | That a Charter can be established with help. The questions are content |
| X-9 | Its launcher, which starts a service per worktree | A deployment arrangement | **Retain as the consumer's own** | See A-16 |
| X-10 | Its override with a named actor and a reason, which cannot dispense with a required review | A worked example of an exception (K-4) | **Retain** | The reference already cites it as such |

**What must not be carried into Charter**, gathered. Each is a consumer's
mechanism, and in each case a legitimate need lies behind it that can be
met another way.

| A consumer's mechanism | The legitimate need behind it | Met in the intended design by |
|---|---|---|
| The local file as the authority for what is in force | Offline work; recovery | A copy that names its revision (WG-10) |
| A service lifecycle owned by the consumer's launcher | An answer where the work is | Any arrangement that provides it (A-16) |
| The consumer's state names and step names as fixed vocabulary | A recipe the consumer can follow | The recipe states them as content (X-7) |
| Fixed guard names | A recipe can require a check | The recipe names a check; the consumer binds it (A-17) |
| "Activate everything" as the default | A useful start with no decisions | A named, deliberately small starting selection (B-7) |
| The consumer's file layout | Interchange | Content alignment, not file shape; Charter's own record already says this (survey) |
| A second copy of kind and relation vocabularies | Validation near the author | The checker, called by whoever needs it (A-14, B-12) |

## 4. What is introduced

Counted across the three: nothing is replaced. Seven things are
introduced, all small.

1. A statement of circumstances on the question (W-1).
2. Adopted force, with its source, on each item of the answer (W-2).
3. A decider and stated basis on an activation (W-2).
4. A description of what changed (W-5).
5. An honest answer to "what did this reference name?" (W-4).
6. A carrier for the kind of statement a practice is (B-5).
7. A governance reference on the records of coordinated work, on the
   consumer's side (X-5).

And one case, not a mechanism: a Charter for work outside software (B-14).

## 5. Evidence against the working concerns

The commission asks that the Architect's concerns be challenged as well
as supported.

- **That Charter avoided structural complexity.** *Against:* Hidden
  Treasure counted 85 decision records, about 56 of them amended, 118
  recorded divergences from Core's implementation, and one decision
  reversed twice (dated; HT-G). Crime Scene found its doctrine precise at
  the top and imprecise below it. Three rows above (A-16, A-17, A-21) show
  a consumer's assumptions inside the provider's design. *For:* nothing
  here needed replacing, the diagnostic design is coherent, and Charter
  corrected A-21 and its authority records itself. *Not assessed:* the
  sources.
- **That Charter's independence explains its manageability.** Not
  testable from this evidence. It remains the plausible explanation the
  Architect called it.
- **That integration would calcify Core's history into Charter.** *For:*
  A-16 and A-17 already exist, and the worklist's alternative "take the
  published contract as the intended one" would fix them. *Against:*
  Charter's own rule is that its model is canonical and Core aligns later
  through a generated client (page 3, R-3), and Open Packs' rule is to
  align to Charter and not to Core. The stated direction in both
  repositories already runs the right way.
- **That Open Packs has become structurally complex.** *For, in the
  form:* content, digests, manifests, source files, presets, graph shards
  and two layouts for graph data in one collection (survey). *Not
  assessed here:* whether that complexity is unnecessary, and anything
  about intellectual loss. Both are the Open Packs specialist's.
