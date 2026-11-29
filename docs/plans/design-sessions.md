---
title: Design session agenda
description: Discussion questions for the Architect and Kira's strategic design sessions, from what a Mission is to context boundaries. Choices to expose, not gates.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, design-sessions, agenda, candidate]
sidebar:
  order: 3
related:
  - ref: context/strategic-domain-proposal
    note: The proposal the questions are drawn from; section 8 names the opening question.
  - ref: context/strategic-domain-design-brief
    note: Item 6 asks for this agenda and names the session topics.
  - plans/open-decisions
  - plans/elaboration-inputs
  - plans/strategic-design-conflicts
  - architecture/domain-decomposition
  - architecture/domain-language
  - architecture/contexts/mission-coordination
  - context/glossary
---

# Design session agenda

> **"What exactly is a Mission, independently of the system that coordinates it?"**
>
> The Architect's opening question for the first session
> ([proposal](../context/strategic-domain-proposal.md), section 8).

> [!NOTE]
> **Perspective: intended architecture, proposed.** A concise list of questions
> for the design sessions the Architect and Kira will hold. These questions
> **expose design choices. They are not gates, not a backlog**, and no option is
> recommended. Nothing has to be answered before anything else. The first session
> is fixed by the Architect; **no order beyond the first session is fixed**. The
> later sessions are listed in the order the
> [assignment](../context/strategic-domain-design-brief.md) names them. The page
> is `draft` until approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## The sessions at a glance

| Session | Opening question | Questions | What it informs |
|---|---|---|---|
| [1. What a Mission is](#session-1-what-a-mission-is) | What exactly is a Mission, independently of the system that coordinates it? | 5 | D-06, D-07, D-09, D-10; inputs 1 and 4; the glossary entry "Mission" |
| [2. Lifecycle definitions](#session-2-lifecycle-definitions) | How many lifecycles does a Mission have? | 6 | D-06, D-07, D-08; input 1; work definition |
| [3. Coordination semantics](#session-3-coordination-semantics) | How many values does judging a guard have? | 6 | D-06, D-08, D-09; input 2; INV-05, AS-06 |
| [4. Execution outcomes](#session-4-execution-outcomes) | Must every execution pass through Events? | 5 | D-06, D-07, D-08, D-09; AS-04, AS-08 |
| [5. Authority](#session-5-authority) | Is a person who does the work an execution provider? | 5 | D-08; INV-09, INV-12; inputs 1 and 2 |
| [6. Recursion](#session-6-recursion) | Is delegation one concept or several? | 5 | D-06, D-07; input 4 |
| [7. Context boundaries](#session-7-context-boundaries) | Does "Mission" mean the same in work definition and in work coordination? | 6 | D-07, D-09, D-10; inputs 2 and 3; the canvas |
| [The proposal itself](#questions-the-proposal-raises) | Why is the classification what it is? | 7 | The candidate domain map, the mapping, the canvas, the elaboration model |

45 questions in all. D-02 to D-05, D-11 and D-12 concern Wayfinder itself,
allocation or packaging; these sessions reach them only through session 7.

## How to read it

- **Each question** names a choice, its options in neutral terms, and what
  choosing each option would commit the system to. "Commits to" does not say
  which option is better.
- **Informs** names what an answer would feed: an [open decision][od] (D-nn), an
  [elaboration input][ei] ("input n" is the group for step n), a candidate domain
  of the [decomposition][dd], or a field of the candidate
  [Mission Coordination canvas][mc]. Register entries (INV-nn, AS-nn) are on the
  [invariants][inv] and [acceptance scenarios][as] pages.
- **Words.** The questions use the vocabulary of the founding sources and the
  proposal. Concept names are linked to the [glossary][gl] where it defines them.
  Where a word has several senses, the [domain language][dl] page and the
  [conflicts][cf] page record them; this page does not define anything. Where the
  proposal says "perspectives" for its three views, see conflict [C-01][c01].
- **Sources quoted.** "Dossier 04" is section 04 of the
  [inception dossier][dos]; "Brief" is the [inception brief][brf].
- **Examples to keep in view:** a research study, a book, a conference, a
  kitchen renovation, a dinner for eight, a software increment.

**Provenance.** The questions come from the proposal, the founding sources, the
open decisions and the elaboration inputs. Some were first noticed while
examining a coordination model that a squad drafted on the branch
`claude/wayfinder-coordination-semantics`. That model was reviewed and **not put
forward as a proposal**; it has no pull request. **None of its answers, terms or
rules is carried here**: where it named a stage, a mechanism or a limit, the
question here asks whether such a thing exists at all, in the words of the
founding sources and the proposal. The question of who certifies the guarantees
of a custom mission type, which came from the architecture-recovery
investigation, is not repeated here; [D-08][d08] holds it.

---

## Session 1: What a Mission is

The glossary says: "Mission: The domain object of coordination: an intent
pursued under an applicable Mission definition." Dossier 02 says Spec Kitty lets
"humans and artificial intelligence collaborate towards shared objectives". The
brief requires that other domains, "research, writing, organisational work, and
personal projects, must be expressible". The glossary defines a Mission through
Charter and the engine; the opening question asks for a definition without them
(conflict [C-12][cf]).

**1.1 Is a Mission the intent itself, or an intent pursued under a definition,
and can the intent change while it stays the same Mission?** "Redo the kitchen"
is an intent long before there is a plan. A wedding moves to another year; a
book's scope halves. Dossier 02: "Humans retain authority over objectives".
- *Options:* on what a Mission is, (a) the intent or objective, which exists
  before any definition applies; (b) an intent pursued under a definition, so it
  begins when a definition applies; (c) a construct of the coordination system,
  with "objective" as the concept that stands on its own. A related choice: are
  "intent" and "objective" one concept or two? On change, (i) the intent is fixed
  identity, and a changed intent is a new Mission; (ii) the intent is content,
  changed by a transition; (iii) the intent is changed by revising the definition.
- *Commits to:* (a) a definition applied to a Mission later, and a domain-level
  sense beside the glossary's; (b) the definition as part of a Mission's identity,
  so binding a revision binds identity; (c) "Mission" as a solution term and
  "objective" as the domain term; (i) a history split across Missions; (ii) an
  objective change governed like progression; (iii) intent change tied to
  definition binding.
- *Informs:* [D-07][d07]; [input 1][ei1] (undefined "terminality"); the boundary
  between work definition and work coordination; glossary "Mission".

**1.2 Is "Mission or work package" a property of the work, or of the point of
view?** A chapter is a Mission for its author and a work package of the book.
Dossier 04: "A mission decomposes intent into work packages and tasks". Brief:
recursion "must not require special engine entities for every organisational
level".
- *Options:* (a) two kinds of thing; (b) one kind of thing in two roles; (c) two
  kinds, joined only when a work package delegates to a child Mission.
- *Commits to:* (a) two models, and a rule for each; (b) one progression that
  applies to both alike; (c) the relation lives in delegation, as the glossary's
  "Child Mission" has it.
- *Informs:* [D-06][d06]; [input 1][ei1] ("Progression" is defined for a Mission
  and applied to work packages); work coordination; canvas
  [Owned concepts][mc-own].

**1.3 Is ending a Mission the same as achieving it, can achieving be partial,
and must every Mission end?** A conference is called off. A study ends with "no
effect". Eighty of a hundred participants are recruited. Keeping a garden never
ends. Dossier 08: "Distinguish fulfilment from mere terminality." Dossier 04 puts
terminality in the candidate semantic floor.
- *Options:* on the source of fulfilment, (a) a judgement about the intent, made
  apart from the state reached; (b) a property of the terminal state reached;
  (c) both, the state records it and a judgement may revise it. On its degree,
  (i) fulfilled or unfulfilled; (ii) several terminal states a parent's guard can
  tell apart; (iii) a measure the engine carries. On ending at all, (x) every
  Mission can end, and ongoing work is a series of Missions; (y) a lifecycle may
  have no terminal state; (z) ongoing stewardship is another concept.
- *Commits to:* (a) someone authorised to judge; (b) definitions that declare it;
  (i) a minimal floor; (ii) no engine change and more in each definition; (iii) a
  richer floor that every domain must interpret; (x) a floor that keeps
  "terminality"; (y) a floor without it; (z) a new concept beside Mission.
- *Informs:* [D-06][d06]; work coordination, work definition; canvas
  [Business rules and candidate guarantees][mc-gua].

**1.4 Must the objective be shared?** A personal project has one person. Dossier
02 says "shared objectives"; the brief names "personal projects".
- *Options:* (a) collaboration is intrinsic to every Mission; (b) some Missions
  have one participant; (c) a person and the system that helps them count as
  collaborators.
- *Commits to:* (a) a one-person project is not a Mission; (b) collaborative
  execution is core for some Missions only; (c) an assistant as a participant in
  the domain sense.
- *Informs:* collaborative execution, and its candidate classification as core.

**1.5 What belongs to a Mission: its products, its representations, or only its
record?** A book leaves an artefact; a dinner leaves nothing durable; a study
leaves data, a paper and knowledge. The same Mission may appear as an epic in a
tracker, a folder of files or a board on a wall. Dossier 06: "Mission planning
artefacts are not operational state." Dossier 04: "External tracker mappings do
not define the domain model", and "Keep mission, work package, execution attempt
and session distinct."
- *Options:* on products, (a) part of the Mission; (b) part of work context, and
  the Mission refers to them; (c) a Mission need leave nothing but its record. On
  identity, (i) held by the authoritative record; (ii) held apart from every
  record, and representations map to it; (iii) one representation is designated
  primary.
- *Commits to:* (a) the Mission model holds products; (b) a reference between two
  candidate domains; (c) progress record and product kept fully apart; (i) the
  event record defines what a Mission is; (ii) a separate identity concept;
  (iii) a surface with authority, which INV-04 excludes for Presentation.
- *Informs:* [D-09][d09], [D-10][d10]; [input 1][ei1] (undefined "session",
  "execution attempt"), [input 4][ei4]; work context, work coordination,
  operational awareness; canvas [Explicit exclusions][mc-exc] ("prescribe storage
  mechanisms", "own presentation").

---

## Session 2: Lifecycle definitions

**2.1 How many lifecycles does a Mission have, and does it have exactly one
kind?** Shopping and cooking may follow different steps. A study includes
writing a paper; a conference includes catering. Glossary: "Mission type: A
Charter-defined kind of Mission".
- *Options:* on lifecycles, (a) one for the Mission and one shared by all its work
  packages; (b) one for the Mission and one per work package; (c) one for each
  Mission and each work package, chosen when it is created. On kind, (i) one type,
  and mixed work is a composition of Missions of different types; (ii) one Mission
  may combine types; (iii) type belongs to each work package, not to the Mission.
- *Commits to:* (a) uniform work within a Mission; (b) and (c) a Mission holding
  several definitions, and a binding that covers all of them; (i) recursion
  carries mixed work; (ii) definitions that merge; (iii) several definitions bound
  to one Mission.
- *Informs:* [D-06][d06], [D-07][d07]; work definition; canvas
  [Owned concepts][mc-own] ("lifecycle state"), [Inbound communication][mc-in]
  ("Lifecycle definitions").

**2.2 Where do terminality and fulfilment come from, can a terminal state be
left, and is cancellation an engine concept?** A published chapter is taken out
of print. A cancelled event is revived. Dossier 04: "Exact dependency
satisfaction, cancellation and child fulfilment semantics remain open."
- *Options:* on source, (a) the definition declares which states are terminal and
  what each means for fulfilment; (b) they follow from the shape of the machine
  (no outgoing transitions); (c) the engine fixes a small set of terminal meanings
  and the definition maps onto them. On leaving, (i) terminal is final in the
  floor; (ii) a definition may allow reopening; (iii) reopening is a new Mission
  that refers to the old one. On cancellation, (x) a floor concept; (y) an
  ordinary transition to an unfulfilled terminal state.
- *Commits to:* (a) an engine that reads declarations only; (b) an engine that
  reads structure; (c) an engine-owned vocabulary, which INV-01 forbids only for
  state names; (ii) a fulfilment already used as evidence elsewhere can change,
  so a parent's conclusions must be revisitable; (iii) a relation between
  Missions; (x) one meaning of "cancelled" for every domain; (y) cancellation
  that varies by definition.
- *Informs:* [D-06][d06]; work definition, work coordination; canvas
  [Open design questions][mc-odq] (recovery).

**2.3 Is "state" what a definition declares, or where a Mission is now?** The
glossary's Lifecycle says "State names and phases belong to the definition"; the
canvas owns "lifecycle state" (conflict [C-25][c25]).
- *Options:* (a) the entry a definition declares; (b) the current state of a
  running Mission; (c) both, under two names.
- *Commits to:* (a) the canvas's concept owned by work definition; (b) Mission
  Coordination owning current state, with declared states left to work
  definition; (c) a second glossary term.
- *Informs:* work definition, work coordination; canvas
  [Owned concepts][mc-own]; glossary "Lifecycle".

**2.4 What is bound when a definition revision is bound, and when does a
governance change reach running work?** D-07 asks "Whether a running Mission
keeps the definition revision it started with, and how it moves to a newer one."
A person in charge forbids an asset or adds a stop while Missions are running.
- *Options:* on what is bound, (a) the lifecycle shape only; (b) the whole
  definition, with requirements, assets and policy; (c) lifecycle and
  requirements fixed at the start, while authorisation and policy are judged when
  each request arrives. On a governance change, (i) it applies at once; (ii) it
  applies only when a new definition revision is bound (D-07); (iii) the change
  itself says.
- *Commits to:* (a) assets and policy that change under a running Mission; (b) a
  governance change that reaches running Missions only through a new binding;
  (c) two clocks for one Mission, and Charter keeping every revision still in use;
  (i) rules that can change under a running Mission; (ii) friction that falls on
  the person exercising authority; (iii) a property of each change.
- *Informs:* [D-07][d07], [D-08][d08]; work definition, governance; canvas
  [Open design questions][mc-odq] (definition versioning).

**2.5 Who notices a definition that cannot work?** A lifecycle with no reachable
end; two work packages that each wait for the other.
- *Options:* (a) Charter refuses such a definition; (b) the engine refuses a
  request that cannot lead anywhere; (c) nothing refuses it, and operational
  awareness shows the impediment.
- *Commits to:* (a) a validation capability in Charter; (b) engine knowledge of
  reachability; (c) friction moved to the operator.
- *Informs:* [D-06][d06]; work definition, operational awareness.

**2.6 Where do tasks sit?** Dossier 04 decomposes a Mission into work packages
"and tasks" and gives tasks no semantics. The coordination semantics exclude "a
predetermined hierarchy of projects, epics and tasks". The proposal lists "task"
under work definition.
- *Options:* (a) content of a work package; (b) units with a lifecycle of their
  own, beside Missions and work packages; (c) a presentation term for small work
  packages; (d) something a definition declares, not something a running Mission
  holds.
- *Commits to:* (a) no engine concept; (b) a third kind of unit the engine
  coordinates; (c) tasks out of the domain model; (d) a definition-level concept
  in work definition.
- *Informs:* [D-06][d06]; [input 1][ei1]; work definition, work coordination;
  glossary "Work package".

---

## Session 3: Coordination semantics

**3.1 How many values does judging a guard have?**
- *Options:* (a) satisfied or not satisfied; (b) satisfied, not satisfied, or not
  yet decidable because evidence is absent.
- *Commits to:* (a) a guard that waits for an editor, a running child or an
  unfinished dependency is judged "not satisfied" or not judged at all; (b)
  "absent" told apart from "negative" for every kind of evidence.
- *Informs:* [D-06][d06], [D-08][d08]; work coordination, governance; canvas
  [Open design questions][mc-odq] (guard evaluation boundaries).

**3.2 Is evidence only what a guard is judged on, and what makes it valid, for
how long?** Dossier 05: "The engine identifies required guards, actions and
evidence", three required things. Last week's approval of an older draft; an
ethics approval that lapses.
- *Options:* on its role, (a) evidence exists only as input to guards; (b) a
  transition may require evidence that no guard judges, such as a record that must
  exist. On validity, (i) evidence counts only if tied to the pending request;
  (ii) it counts if it is about the current version of what the guard judges;
  (iii) validity is whatever the definition says.
- *Commits to:* (a) one relation and a simpler engine; (b) "required evidence" as
  a kind of transition requirement of its own; (i) every human decision given
  again per request; (ii) an engine that knows what a guard is "about"; (iii) a
  careless definition lets friction leak.
- *Informs:* [D-08][d08] (evidence validity); [input 2][ei2] (three senses of
  "evidence"); governance, collaborative execution; canvas
  [Inbound communication][mc-in] ("Execution outcomes"),
  [Business rules and candidate guarantees][mc-gua].

**3.3 Between what is a dependency, and who says when it is satisfied?**
"Shopping before cooking." D-06 leaves "dependency satisfaction" open.
- *Options:* on its ends, Missions, work packages, tasks or states. On its
  meaning, (a) a floor concept with a fixed meaning; (b) a guard on the recorded
  progression of another Mission or work package; (c) an ordering at Mission
  level, outside transitions.
- *Commits to:* (a) one meaning of "satisfied" for all domains; (b) relations
  between particular Missions and work packages, made when a Mission is
  decomposed; (c) a concept beside transitions.
- *Informs:* [D-06][d06]; work coordination, work definition (the proposal lists
  "dependency" under work coordination).

**3.4 How many transitions may be pending on one Mission or work package, and
what is the concept called?** The glossary says "Pending transition execution";
the canvas says "pending transition" and "pending execution semantics"; the AS-04
note says "A pending execution".
- *Options:* (a) at most one; (b) several, decided in order; (c) several,
  decided independently. On the name: one of these, or another.
- *Commits to:* (a) an urgent request waits until the one already pending ends;
  (b) and (c) rules for which decision applies to which state.
- *Informs:* [D-08][d08] (concurrency); work coordination; canvas
  [Owned concepts][mc-own]; conflict [C-23][cf].

**3.5 When two people request a transition of the same Mission or work package
in separate copies of the record, what does "decided" mean?** INV-05:
"Coordination semantics do not change with the workspace storage arrangement."
The canvas names "consistent transition decisions" as a candidate guarantee.
- *Options:* (a) one place decides for each Mission or work package; (b) each
  copy decides, and a conflict between decisions is found when the copies meet;
  (c) the property is stated by its result only, and how it is reached is left to
  the storage arrangement.
- *Commits to:* (a) a deciding authority, which the founding direction avoids
  ("does not prescribe a new broker, queue, daemon or scheduler", Dossier 05);
  (b) a decision that can be undone after the fact, or refused late; (c) a
  guarantee whose mechanism is not specified here.
- *Informs:* [D-08][d08], [D-09][d09]; INV-05, AS-06; work coordination, version
  management; canvas [Business rules and candidate guarantees][mc-gua]
  ("consistent transition decisions", "no competing progression authority").

**3.6 What stages does a transition request pass through, and is a transition
one act?**
- *Options:* on stages, (a) a request is made and then decided, with nothing
  between; (b) there is a point at which a request is accepted for consideration,
  distinct from being decided; (c) a request can be stopped by someone before it
  is decided. On atomicity, (i) decision and recording are one atomic act, and
  every required action comes before it; (ii) a definition may ask for work after
  authorisation, such as a notification; (iii) a transition may be partly done.
- *Commits to:* (b) a stage of its own, which the glossary does not name;
  (c) a power someone holds over a pending transition; (ii) actions after the
  decision whose failure does not undo the transition; (iii) states between
  states, while the glossary keeps a pending transition "Distinct from lifecycle
  state".
- *Informs:* [D-06][d06], [D-08][d08] (cancellation, durable requests); work
  coordination; canvas [Open design questions][mc-odq] (transition atomicity,
  pending execution semantics).

---

## Session 4: Execution outcomes

**4.1 Must every execution pass through Events?** The brief says "Execution can
be mediated through Events"; Dossier 05 states it without "can".
- *Options:* (a) always; (b) where the definition requires it; (c) only what
  counts as evidence must be recorded.
- *Commits to:* (a) a person's offline work must be reported to count; (b) the
  definition decides; (c) unrecorded work is invisible to recovery.
- *Informs:* [D-08][d08]; collaborative execution, operational awareness; canvas
  [Outbound communication][mc-out] ("Execution requests").

**4.2 How many kinds of failure are there?** Dossier 05: "Distinguish failed
verification from infrastructure failure."
- *Options:* (a) those two; (b) also an explicit decline ("cannot do this");
  (c) also "unsupported in principle" apart from "unavailable now".
- *Commits to:* (a) a provider that finds, once work is requested, that it cannot
  do it leaves the transition silently pending, which INV-06 forbids; (b) and (c)
  a refusal that can arise after the work was requested.
- *Informs:* [D-08][d08]; AS-08; collaborative execution.

**4.3 After an interruption, what does recovery read, and who decides when an
action cannot safely be repeated?** AS-04: "Pending progression is recovered
from authoritative events after an interruption." A deposit payment may or may
not have gone through.
- *Options:* on what it reads, (a) the event record alone; (b) the record and the
  definition revisions it is bound to; (c) also the workspace. On repetition,
  (i) always a person; (ii) whoever the definition names; (iii) a policy in
  Charter.
- *Commits to:* (a) a record that carries enough of each definition; (b) Charter
  keeping old revisions; (c) recovery that depends on the storage arrangement,
  against AS-06; (i) a human step the definition did not place, against Dossier
  02's "human participation in every operation is not mandatory"; (ii) and (iii)
  every definition with irreversible actions must say.
- *Informs:* [D-07][d07], [D-08][d08] (recovery), [D-09][d09]; INV-12;
  collaborative execution, governance, information persistence; canvas
  [Business rules and candidate guarantees][mc-gua] ("recoverable mission
  state"), [Open design questions][mc-odq] (recovery).

**4.4 What must an outcome contain to count, and what if two reports of one
request differ?** An outcome that says "success" and nothing else.
- *Options:* on content, (a) provenance only: correlation, origin, attribution;
  (b) also what the asset's contract says it reports; (c) whatever the guard asks
  for. On differing reports, (i) the first report counts; (ii) the last counts;
  (iii) both are evidence and the guard decides; (iv) the conflict refuses the
  transition.
- *Commits to:* (a) trust that rests on who reported; (b) report content defined
  by the asset contract; (c) report content defined per guard; (i) to (iv) a
  different meaning of "duplicate delivery" for each.
- *Informs:* [D-08][d08] (evidence validity, duplicate delivery, correlation);
  collaborative execution, work coordination, work definition.

**4.5 Does time belong in coordination?** Deadlines, evidence that expires, a
request pending forever.
- *Options:* (a) in the semantic floor; (b) as guards and policy in
  definitions; (c) as a concern of operational awareness only.
- *Commits to:* (a) an engine clock; (b) a clock as evidence; (c) nothing stops;
  someone notices.
- *Informs:* [D-06][d06], [D-08][d08]; work coordination, operational awareness.

---

## Session 5: Authority

**5.1 Is a person who does the work an execution provider?**
- *Options:* (a) the same request and outcome pattern for a person and for an AI;
  (b) a person's work is reported differently from a tool's; (c) a person's
  judgement (a decision) differs in kind from a person's work.
- *Commits to:* (a) one pattern, so a person's offline work must be reported;
  (b) two reporting paths; (c) two ways of asking for human judgement, to be told
  apart.
- *Informs:* [D-08][d08]; collaborative execution, governance; canvas
  [Inbound communication][mc-in] ("Execution outcomes", "Authorised
  interventions"). The words participant, principal, agent and actor are in
  [P.3](#questions-the-proposal-raises).

**5.2 Where is authority to request checked?**
- *Options:* (a) when the request is made; (b) when it is decided; (c) both.
- *Commits to:* (a) authority as it was then; (b) authority as it is now; (c) two
  checks that can disagree.
- *Informs:* [D-08][d08] (authorisation); governance, work coordination; canvas
  [Decision authority][mc-auth].

**5.3 Who places deliberate friction?** Brief: "Preserve deliberate friction
where judgement, safety, or governance requires a stop."
- *Options:* (a) definitions only, as guards; (b) also fixed categories in the
  engine, such as irreversible side effects; (c) policy in Charter across
  definitions.
- *Commits to:* (a) a careless definition has no stops; (b) a human step fixed by
  the engine; (c) a policy layer above definitions.
- *Informs:* INV-12; [D-08][d08]; governance; canvas
  [Business rules and candidate guarantees][mc-gua].

**5.4 What is an "authorised intervention", and what may it do?** The canvas
lists it as inbound. The proposal's operational awareness names "intervention"
as a concern and "impediment" and "observation" as concepts.
- *Options:* powers it might have: stop a pending request; force a transition;
  attest evidence; override a refusal. On its place: a kind of transition
  request, or a message of its own; a concept of operational awareness, of
  governance, or of both.
- *Commits to:* a record for each power permitted; an override weakens "outcomes
  are evidence, not authority" (INV-09).
- *Informs:* [D-08][d08]; governance, work coordination, operational awareness;
  canvas [Inbound communication][mc-in].

**5.5 Is "authority" one concept or several, and which part of it does the
Mission Engine hold?** The word names the Architect's approval, human authority
over objectives (INV-12), the canvas's "Decision authority" over progression, and
a component's authority over its contracts. The illustrative mapping draws
governance to the Mission Engine as well as to Charter.
- *Options:* (a) one capacity to decide, with several holders; (b) distinct
  concepts with distinct names; on the engine, (i) it only judges guards that
  Charter defines; (ii) it also holds progression authority as a governance
  concern.
- *Commits to:* (a) one model of authority across candidate domains; (b) a name
  for each; (ii) a line between deciding progression and being a governance
  authority, to be drawn on the canvas.
- *Informs:* governance; canvas [Decision authority][mc-auth]; conflict
  [C-08][cf].

---

## Session 6: Recursion

**6.1 Is delegation one concept or several?** A work package delegates
fulfilment to a child Mission (glossary "Child Mission"); work is delegated to a
provider through an execution request; humans hold authority over delegation
(INV-12). The proposal lists delegation under work coordination and under
governance.
- *Options:* (a) one concept with several targets; (b) distinct concepts with
  distinct names; (c) one concept, owned by one candidate domain and used by the
  other.
- *Commits to:* (a) one rule for handing work to a Mission, a provider or an
  authority; (b) several rules and names; (c) a stated owner.
- *Informs:* [D-06][d06]; work coordination, governance; conflict [C-24][cf].

**6.2 Where does delegation to a child sit in a transition?**
- *Options:* (a) an action whose outcome is the child's fulfilment, so the
  parent's transition is pending for the child's whole life; (b) one transition
  creates the child, and a later transition has a guard on the child's
  progression; (c) a relation outside transitions.
- *Commits to:* (a) a long pending transition, which under 3.4(a) also holds back
  every other request on that work package; (b) nothing pending while the child
  runs; (c) a new engine concept.
- *Informs:* [D-06][d06]; work coordination; canvas
  [Open design questions][mc-odq] (recursive delegation).

**6.3 How many parents may a child have, and what governs it?** Two work
packages need the same result. A child study follows a different protocol from
its parent programme.
- *Options:* on parents, (a) one parent, and a shared result is a dependency;
  (b) several parents; (c) none fixed, with lineage recorded separately. On
  governance, (i) its own type and definition revision, chosen at creation;
  (ii) its parent's revision; (iii) the parent's definition says.
- *Commits to:* (a) cycles impossible by construction; (b) and (c) an explicit
  cycle check; (i) parent and child may follow different rules; (ii) a child
  cannot be of another type; (iii) a rule in each definition.
- *Informs:* [D-06][d06] (cycle prevention), [D-07][d07]; work definition, work
  coordination.

**6.4 What passes between a child and its parent when either ends?** Dossier 04
leaves open "how child outcomes become parent evidence". A parent work package or
a whole parent Mission is called off while a child runs.
- *Options:* upward, (a) the child's fulfilment is evidence only, and the
  parent's guards decide; (b) a fulfilled child completes the parent work
  package; (c) an unfulfilled child fails it. Downward, (i) a floor rule: the
  child ends too; (ii) policy; (iii) nothing, and the child runs on as evidence
  for nothing.
- *Commits to:* (a) the parent's definition decides; (b) and (c) authority
  passing upward, which INV-09 forbids for execution outcomes; (i) an engine that
  reaches across Missions; (ii) a policy holder; (iii) orphaned work an operator
  must find.
- *Informs:* [D-06][d06]; work coordination, operational awareness; canvas
  [Inbound communication][mc-in] ("Execution outcomes").

**6.5 Where do restrictions on depth live?** Answer Q-13: restrictions on
hierarchy, as policy, may name Charter as their holder. Dossier 06: "Visible
hierarchy must not limit underlying capability."
- *Options:* (a) depth is the only restriction; (b) other restrictions (breadth,
  type mixing) are policy too; and on surfaces, (i) a surface may show less than
  the model allows; (ii) a surface must show what the model allows.
- *Commits to:* the reach of Charter's policy, and how a surface is kept from
  limiting the model.
- *Informs:* [input 4][ei4] ("visible hierarchy" on no page); governance,
  operational awareness; Presentation.

---

## Session 7: Context boundaries

**7.1 Does "Mission" mean the same in work definition and in work coordination,
and where does "Mission definition" live?** Work definition holds types and
definitions; work coordination holds the running Mission. The canvas says
"Mission instance", which the glossary does not have. The canvas takes lifecycle
definitions as inbound and excludes defining "domain-specific lifecycles".
- *Options:* on "Mission", (a) one term with two models, which makes a context
  boundary; (b) one model shared by both; (c) "Mission instance" as a term of its
  own beside Mission, Mission type and Mission definition. On "Mission
  definition", (i) owned by work definition and read by coordination; (ii) a
  shared kernel; (iii) coordination keeps its own interpretation and translates.
- *Commits to:* (a) a translation where the two meet; (b) a shared model; (c) a
  new glossary entry; (i) coordination conforms to definition; (ii) one model
  changed by both; (iii) a translation layer.
- *Informs:* [D-07][d07]; work definition, work coordination; canvas
  [Owned concepts][mc-own], [Inbound communication][mc-in],
  [Explicit exclusions][mc-exc]; conflict [C-21][cf].

**7.2 Which context owns "evidence" and "outcome"?** Input 2 records three senses
of "evidence" and two of "outcome". The canvas sends "Mission outcomes"; the
glossary's "Outcome" is an execution report. The proposal places evidence in
operational awareness; Mission Coordination evaluates it; collaborative execution
produces it.
- *Options:* for each word, one owning context and a name for each other sense;
  or one shared meaning. For "Mission outcome": the fulfilment verdict, a report,
  or a deliverable. Is an observation evidence?
- *Commits to:* one meaning per context, and a name for every other meaning.
- *Informs:* [input 2][ei2], [input 3][ei3]; work coordination, collaborative
  execution, operational awareness; canvas [Outbound communication][mc-out];
  conflict [C-20][cf].

**7.3 Is the authoritative record part of coordination's model, and is
"progression" a record or an activity?** INV-03 says progression is
authoritative "in the event model"; the canvas has Mission Coordination decide
it. Operational awareness lists "progress".
- *Options:* (a) the record is coordination's own, kept by Events as a mechanism;
  (b) the record is another context's model, which coordination writes to; (c)
  progression is shared. On the words: "progression" and "progress" are one fact
  seen from two domains, or two facts.
- *Commits to:* (b) a contract between two models where a decision crosses it;
  two facts need two names.
- *Informs:* [D-09][d09], [D-10][d10]; [input 3][ei3] ("ledger", "event
  record"); work coordination, operational awareness; message transport;
  conflict [C-09][cf].

**7.4 How many concepts are artefact, asset, deliverable, resource and
reference, and do Harness Adaptation and Charter share a model of assets?** The
glossary defines an asset as a Charter-defined executable definition.
"Deliverable" already means a shippable unit on the logical architecture page.
"Reference" is used as an exemplar, a pointer and source material. The mapping
warns that Harness Adaptation "must not acquire progression authority merely
because it generates instructions".
- *Options:* on the words, (a) one concept per word; (b) some are kinds of others
  (a deliverable is an artefact); (c) an asset belongs to work definition, the
  rest to work context. On assets, (i) one shared model; (ii) adaptation
  translates Charter's model into each harness's model.
- *Commits to:* the owned concepts of work context, and whether an asset crosses
  a boundary; (i) a change in Charter's model reaches every harness; (ii) a
  translation boundary, the "behavioural compiler" of Dossier 06.
- *Informs:* work context, work definition, collaborative execution; conflict
  [C-11][cf].

**7.5 Does Presentation have a model?** Brief: "without creating a competing
domain model". The glossary: a presentation surface "chooses terminology and
visible hierarchy".
- *Options:* (a) no model, it shows readouts; (b) its own vocabulary over a
  neutral readout.
- *Commits to:* (b) a mapping between surface terms and domain terms.
- *Informs:* [D-10][d10]; operational awareness.

**7.6 Is there one language for the ecosystem, or one per context, and what is
"Work context" called?** A word may mean something different inside one
context. The glossary has no way to say "in context X". "Context" itself also
names the `docs/context/` section, a bounded context, an acceptance scenario's
context and an ADR's first section.
- *Options:* on senses, (a) the glossary entry lists each context's sense; (b) the
  canvas states a local sense and the glossary links to it; (c) no contextual
  senses until a collision requires one. On the name, (i) keep "Work context",
  with a qualifier wherever it is used; (ii) rename the candidate domain;
  (iii) qualify the other senses instead.
- *Commits to:* (a) one page holding every sense; (b) meanings in two homes,
  linked; (c) one language for now; (i) to (iii) a naming choice that changes no
  model.
- *Informs:* the canvas field [Owned concepts and ubiquitous language][mc-own];
  the [glossary][gl] and [domain language][dl] pages; work context; the
  [decomposition][dd].

---

## Questions the proposal raises

**P.1 Why is the classification what it is?** Four core, two supporting, four
generic capability. Is "generic capability" a problem-space term or a
solution-space one?
- *Options to test:* operational awareness as core, if seeing collaborators work
  is itself valuable (Dossier 06, "Joyful Observability"); work context as core, if
  context is what makes delegation work; version management as other than generic,
  since keeping decisions near code "is intentional" (Dossier 06).
- *Commits to:* where design effort is spent first.
- *Informs:* the [candidate domain map][dd]; conflict [C-22][cf] (domain or
  subdomain).

**P.2 Do governance and work definition share one model in Charter, and how do
guard, policy, constraint and permission relate?** The proposal: "may
legitimately share a coherent model in Charter". It lists guard and policy under
governance (table 3) and constraints and permissions (table 2).
- *Options:* (a) one model; (b) two models in one responsibility; (c) two models
  in two responsibilities. On the words: a guard is a kind of policy, or a peer;
  a permission is an authorisation, or not.
- *Commits to:* whether a policy change and a lifecycle change are the same kind
  of change (see 2.4).
- *Informs:* governance, work definition; conflict [C-08][cf].

**P.3 Who owns "participant" and "assignment"; how does assignment differ from
delegation and an execution request; and what are participant, principal, agent
and actor?** The mapping draws collaborative execution to four responsibilities.
Dossier 04 requires "principal and agent attribution" and defines neither. The
glossary calls an execution provider "A participant that performs delegated
work"; the canvas purpose says "Enable participants to progress".
- *Options:* assignment as (a) a coordination decision; (b) a governance
  decision; (c) a provider's own. The three words assignment, delegation and
  execution request as (i) one relation seen three ways; (ii) three relations:
  choosing who, handing over, the message. On participants, (x) a participant is
  always an actor, human or agent; (y) a participant may be a party that does not
  act, such as a provider; (z) "participant" gives way to "actor" and "execution
  provider". Within each: can a person be an agent, and an AI a principal?
- *Commits to:* the owned concepts of collaborative execution; what attribution
  records, and how authority passes from one to another.
- *Informs:* [D-08][d08] (actor identity); [input 1][ei1]; collaborative
  execution, governance; canvas [Owned concepts][mc-own], where neither
  "participant" nor "assignment" is listed.

**P.4 Are the canvas's owned concepts and six open design questions the right
ones?** The open design questions are transition atomicity (3.6), pending
execution semantics (3.4, 3.6), guard evaluation boundaries (3.1, and whether
something other than the engine may judge a guard and report a verdict),
definition versioning (2.4), recursive delegation (6.2 to 6.4) and recovery
(4.3). Candidates not on the canvas: time (4.5), authority checks (5.2),
well-formed definitions (2.5). A child Mission is a Mission, yet "child mission"
is an owned concept.
- *Options:* for "child mission", (a) the child; (b) the parent-child relation;
  (c) both. Is a child related to its parent only through a delegating work
  package, or also in its own right?
- *Informs:* canvas [Owned concepts][mc-own], [Open design questions][mc-odq];
  glossary "Child Mission".

**P.5 Is the boundary verification enough?** "Introduce an entirely new mission
type without modifying the Mission Engine."
- *Options to add:* a type with a different lifecycle shape; a new kind of
  evidence; a check that the exclusions hold (Harness Adaptation and Events decide
  no transitions). What would an observer see?
- *Informs:* canvas [Boundary verification and observable acceptance][mc-ver];
  AS-01, AS-02; conflict [C-09][cf].

**P.6 Which way does a mapping arrow's contribution run?** The proposal draws
each arrow from a candidate domain to a logical responsibility, and says "Arrows
indicate contributions to addressing a domain, not runtime dependencies or data
ownership." The four generic capability domains have no arrow (conflict
[C-15][cf]).
- *Options:* (a) the responsibility at the head of an arrow contributes to
  addressing the domain at its tail; (b) the arrow states only that the two are
  related, in no direction; (c) another reading the Architect and Kira intend.
- *Commits to:* (a) arrows that point against the direction of contribution;
  (b) an undirected relation drawn with a direction; (c) a caption to restate.
- *Informs:* the [domain-to-responsibility mapping][drm]; the [domain
  language][dl] page, which draws no edge between the two views until this is
  answered.

**P.7 Which way does context design depend on semantics?** The revised
elaboration model draws Domain decomposition to Context boundaries directly, and
also Coordination semantics and Execution and outcomes to Context boundaries.
Which boundaries can be drawn before coordination semantics, and which must wait?
- *Informs:* the [elaboration model](./architectural-elaboration.md); conflict
  [C-03][cf].

[od]: ./open-decisions.md
[d06]: ./open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment
[d07]: ./open-decisions.md#d-07-definition-revision-binding
[d08]: ./open-decisions.md#d-08-transition-request-and-outcome-contract
[d09]: ./open-decisions.md#d-09-ledger-and-artefact-storage
[d10]: ./open-decisions.md#d-10-neutral-state-readout
[ei]: ./elaboration-inputs.md
[ei1]: ./elaboration-inputs.md#1-mission-definition
[ei2]: ./elaboration-inputs.md#2-coordination-semantics
[ei3]: ./elaboration-inputs.md#3-execution-and-outcomes
[ei4]: ./elaboration-inputs.md#4-responsibility-allocation
[cf]: ./strategic-design-conflicts.md
[c01]: ./strategic-design-conflicts.md#c-01-perspective-names-two-different-triples
[c25]: ./strategic-design-conflicts.md#c-25-lifecycle-state-ownership
[dd]: ../architecture/domain-decomposition.md
[dl]: ../architecture/domain-language.md
[drm]: ../architecture/domain-responsibility-mapping.md
[gl]: ../context/glossary.md
[inv]: ../architecture/invariants.md
[as]: ../architecture/acceptance-scenarios.md
[dos]: ../context/inception-dossier.md
[brf]: ../context/inception-brief.md
[mc]: ../architecture/contexts/mission-coordination.md
[mc-in]: ../architecture/contexts/mission-coordination.md#inbound-communication
[mc-out]: ../architecture/contexts/mission-coordination.md#outbound-communication
[mc-own]: ../architecture/contexts/mission-coordination.md#owned-concepts-and-ubiquitous-language
[mc-auth]: ../architecture/contexts/mission-coordination.md#decision-authority
[mc-gua]: ../architecture/contexts/mission-coordination.md#business-rules-and-candidate-guarantees
[mc-exc]: ../architecture/contexts/mission-coordination.md#explicit-exclusions-and-non-responsibilities
[mc-ver]: ../architecture/contexts/mission-coordination.md#boundary-verification-and-observable-acceptance
[mc-odq]: ../architecture/contexts/mission-coordination.md#open-design-questions
