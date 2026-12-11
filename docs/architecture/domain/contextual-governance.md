---
title: Governance of the operational context
description: How governance from several contexts bears on the operational context, six things it keeps apart, and how Charter, organisation and coordination divide the work.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, governance, charter, authority, scopes, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The quoted direction is yours. The table of what governance meets in Wayfinder, the worked example and the critical review are readings to check, and the open questions are for you.
  - profile: kitty-maintainer
    guidance_text: Figure 2 is not a resolver design. Nothing here says how scopes are combined, and no existing Charter mechanism is assessed.
  - profile: software-engineer
    guidance_text: Read the six things kept apart. Being able to do something, being told how to do it and being entitled to decide it are different things, and a mechanism that blocks is a fourth.
  - profile: innocent-bystander
    guidance_text: Rules and advice reach more than the person doing a job. They also bear on what may be attempted, how it is organised and what happens to the result.
related:
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/charter-domain
  - architecture/domain/charter-collaboration
  - architecture/domain/organisational-domain
  - architecture/domain/behavioural-influence
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/untangled-kitty-reconciliation
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission; its section 2, Governance and authority, is the established direction this page states.
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The first commission of 11 December, whose section 5 this page elaborates.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The debrief whose section 3 and Figures 1 and 2 this page elaborates.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material. Desiderata D-03 and D-11, invariant I-07 and journeys UJ-10 and UJ-12 are cited from it by identifier.
---

# Governance of the operational context

Applicable governance bears on everything in the operational context: what
may be pursued, how the pursuit is organised, what a piece of work is
expected to meet, who performs it under which guidance, how it is carried out
and what becomes of its results. It may derive from organisational, project,
repository, undertaking, coordination and work contexts, not solely from the
guidance handed to an actor in a profile.

*View: domain decomposition.*

Standing: **Direction, 11 December 2026** for what the
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#governance-and-authority)
states under "Governance and authority". **Architect's direction
(2026-12-11)** where the
[first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#5-operational-context-and-governance)
(section 5) or the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
(section 3; Figures 1 and 2) is quoted. Everything else is marked
**Candidate**, **Proposed here** or **Open**, as defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
The debrief was written by an adviser. Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).
Desiderata (D-nn), candidate invariants (I-nn) and journey criteria
(AC-nn.m) are **agreed design direction and candidate criteria (acceptance
material, 11 December 2026)**, cited by identifier from the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds their wording; they are "not blanket ratification of
implementation consequences". A D-number so marked is a desideratum; the
entries on [open decisions](../../plans/open-decisions.md) share the form
and are called open decisions here.

Below, "commission, section *n*" means the first commission. This page adds
no responsibility to any domain and moves none. The
[Charter domain](./charter-domain.md), the
[organisational domain](./organisational-domain.md) and
[operational coordination](./operational-coordination.md) keep what their own
pages give them.

## The direction

**Direction, 11 December 2026** (reconciliation commission, section 2):
"Governance may derive from organisational, project, repository, undertaking,
coordination and work contexts, not solely actor profiles. Distinguish
guidance, obligations, decision authority, delegated discretion, technical
permission and mechanical enforcement. Organisational and coordination
domains collaborate on accountability and authority; UK-57, UK-60 and UK-64
remain open."

The first commission and the debrief say the same from the other side:
"Applicable governance is not restricted to the guidance supplied to
individual actors." (commission, section 5) "Applicable Charter governs the
entire operational context, not merely individual profiles." (debrief,
executive finding)

The operational context is the set of semantic levels drawn in Figure 1 of
the debrief and described on
[undertakings and coordination](./undertakings-and-coordination.md): Project,
Objective, Undertaking, operational coordination and its arrangements, Work
Package, actor, Execution Attempt and Results. The figure's caption reads:
"Governance applies to every relevant subject, including undertaking and
direct invocation; selected edges shown for legibility. Organisation supplies
decision rights. No class hierarchy implied."

Two desiderata state what this is for
([acceptance material, section 3](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)),
and they pull against each other on purpose:

| Desideratum | Intended benefit | What it says here |
|---|---|---|
| D-11 Contextual governance | "Expectations and decision authority remain applicable to the undertaking." | Two things are to stay applicable, not one: expectations and decision authority. And the subject is the undertaking. Governance that fits the organisation in general and not this pursuit does not meet it. |
| D-03 Operational autonomy | "Participants retain discretion within legitimate constraints." | Discretion is a quality to preserve, not what is left over once the rules are counted. Its bound is "legitimate" constraints: a constraint with no authority behind it does not narrow it. |

Read together: governance is to bear on every relevant subject and still
leave participants room to judge. Delegated discretion, the fourth of the
six things below, is where D-03 lands. Neither desideratum says how much of
either, or who judges.

Two cautions carry over. These are semantic levels, "not compulsory records,
phases or one-to-one containment relationships" (debrief, section 1). And "Do
not infer a service from a box in a diagram" (debrief, section 13): a
governance edge in a figure says that governance bears on a subject, not that
something calls something.

## Six things kept apart

The six are the direction's list, in its order. The glosses, the examples and
the last column are a reading, **proposed here**. None of the six implies
another, and one situation usually involves several.

| Kept apart | What it is | Example: a protected main branch | Not to be read as |
|---|---|---|---|
| Guidance | What is advised or recommended: how work is best done here. | "Keep changes small and reviewable." | An obligation. Ignoring advice may be poor judgement without being a breach. |
| Obligation | What binds: an expectation that must be met because binding governance and legitimate authority say so. | "Nothing reaches main unreviewed." | Something that enforces itself, or that names who may waive it. |
| Decision authority | Standing to decide a matter: who may approve, waive, accept a risk or change an objective. Held, not produced. | Whoever the organisation entrusts with repository governance decides whether the rule may be waived. | Competence, assignment or the ability to act. |
| Delegated discretion | Latitude, entrusted within limits, to choose how to proceed without referring each choice. | The reviewer judges how deep a review this change needs. | Authority beyond its limits. Discretion is bounded by whoever delegated it and by what binds. |
| Technical permission | Being able to do something in a system: holding the credentials, the access, the button. | The release account can push to main. | Authority. "Technical permission is not legitimate authority." |
| Mechanical enforcement | A mechanism that makes an obligation hold, or refuses what breaches it. | Branch protection refuses an unreviewed merge. | The obligation itself, or the authority behind it. A mechanism can be absent, misconfigured or bypassed while the obligation stands. |

```mermaid
flowchart LR
    G["Guidance"] -.->|"informs"| J["Judgement within<br/>delegated discretion"]
    O["Obligation"] -->|"bounds"| J
    A["Decision authority"] -->|"delegates"| J
    A -->|"may waive or change"| O
    M["Mechanical enforcement"] -.->|"may realise"| O
    P["Technical permission"] -.->|"makes possible,<br/>authorises nothing"| X["Action"]
    J --> X
```

*Proposed here; not a source figure. Meanings, not components or steps. A
dashed edge is one that may be absent: guidance may not be consulted,
enforcement may not exist, and permission may be held by someone who is not
entitled to act.*

The fifth row is the candidate invariant I-07: "Technical capability does
not confer legitimate authority." Its wording is wider than the row.
*Capability* covers more than permission in a system: it includes being
able to spawn a specialist, to reach a destination, or simply being
competent. *Confer* says the inference fails in one direction only: authority
may come with capability and never from it. I-07 is a semantic distinction
and not a contract. It says what must not be inferred; it does not say who
checks, or what follows when someone acts on capability alone
([placement and lifetimes](./placement-and-lifetimes.md#candidate-invariants-i-01-to-i-08)).

The six meet the existing pages as follows. Guidance and obligation are the
Charter domain's "Desirability" and "Obligation", with
[expected adherence and proportionate enforcement](./charter-domain.md#proportionate-enforcement).
Decision authority and its delegation are the
[organisational domain](./organisational-domain.md#collaboration-guarantees)'s.
Mechanical enforcement is the [Guard](./behavioural-influence.md) and the
[external controls](./charter-domain.md#external-controls). Technical
permission has no domain: the organisational domain excludes it, and which
domain, if any, establishes it is open
([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).

## What governance may influence

The first column is the commission's list (section 5), in its words. The
second gives the debrief's own illustration where it has one (section 3,
unless another section is named). The third says which subject of Figure 1
the item corresponds to and whether the figure draws an edge to it. The
fourth is a reading, **proposed here**, of where the item meets what
Wayfinder already describes.

| Governance may influence | The sources' illustration | In Figure 1 | Where it meets Wayfinder |
|---|---|---|---|
| "Which objectives may legitimately be pursued." | None given. Related: "A finding does not automatically authorise a change of objective." (commission, section 12) | Objective; edge drawn | [Strategic coordination](./strategic-coordination.md) holds Objectives; Charter "holds no Goals, Objectives or priorities". Governance here limits or informs the choice. It does not make it. |
| "Which coordination arrangements are appropriate or permitted." | "A typo correction may permit direct invocation; an unfamiliar defect may allow dispatcher discretion". | Operational coordination; edge drawn. Direct invocation is covered by the caption, with no edge of its own | Recommendation against obligation. The earlier policy on hierarchy, held by Charter as governance ([coordination semantics](../coordination-semantics.md#recursive-composition)), is one case. |
| "Which Mission Types are available, recommended or required." | "a structured writing recipe may be recommended". A Mission Type is "optional unless governance requires it" (debrief, section 2). | Mission Type; edge drawn | Available: an element of a [Charter Offering](./charter-domain.md#offering-selection-and-activation). Recommended or required: recommendation against obligation. |
| "How reusable recipes may be selected, composed and adapted." | "Select / adapt under Charter" (debrief, Figure 5). | Mission Type | Establishment-time and operational selection, both "decision support" ([Charter domain](./charter-domain.md#offering-selection-and-activation)). |
| "Which deliberation, review and authorisation practices apply." | "a regulated release may require specific assessments and authorisations". | Operational coordination; Result | "Charter may prescribe required approval practices without owning the identity of the authority holder" ([Charter domain](./charter-domain.md#collaboration-and-decision-boundaries)). A [Guard](./behavioural-influence.md) may condition whether an action is permitted. |
| "Work Package expectations and constraints." | For typo corrections, a prompt with "file, intent, profile, expected result and applicable constraints may suffice" (debrief, section 7). | Work Package; edge drawn | Applicable guidance with expected adherence (X-16 on the [Charter domain](./charter-domain.md#outgoing-events-and-notifications)). |
| "Role-specific and profile-specific guidance." | "General principles need not be duplicated in every profile. Profile guidance cannot override binding constraints by prompt order." | Actor / role / profile / authority; edge drawn | A [Guide](./behavioural-influence.md), mostly. "Roles as requested by reusable work definitions", and per-profile creeds ([Charter domain](./charter-domain.md#values-and-creeds)). |
| "Execution safeguards and verification." | None given. | Execution Attempt; edge drawn | [Signal and Guard](./behavioural-influence.md); [external controls](./charter-domain.md#external-controls); meaningful verification. |
| "Assessment, incorporation, publication and disposition of results." | "result assessment or publication"; the regulated release again. | Result; edge drawn | Expected adherence and the candidate [enforcement responses](./charter-domain.md#proportionate-enforcement). Acceptance, incorporation and retirement stay distinct ([work packages and execution](./work-packages-and-execution.md)). |

Three remarks on the table.

- **Nine items, not a closed list.** The commission says governance "may
  influence" these. The debrief gives a shorter list of seven that merges
  some of them. Neither says the list is complete.
- **Influence is not one thing.** For any row, governance may inform, point,
  indicate or enforce, which is the
  [behavioural influence](./behavioural-influence.md) lens. The debrief's four
  examples run from permission ("may permit") through discretion ("may
  allow") and recommendation ("may be recommended") to requirement ("may
  require"). **Proposed here** as a reading: the four examples are chosen to
  show that range, not to classify kinds of work.
- **"Applicable Charter" and "applicable governance".** Figure 1 labels the
  governing node "Applicable Charter"; the commission's section 5 speaks of
  "applicable governance". Existing pages already note governance that no
  Charter content defines, such as branch protection configured by hand
  ([DA-17](./questions.md#da-17-the-two-meanings-of-guard)), and guarantees
  provided outside Charter
  ([DA-29](./questions.md#da-29-guarantees-provided-outside-charter)).
  Whether the two phrases name the same thing is **Open** ([UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance); see the
  [critical review](#critical-review)).

## Scopes that contribute

**Direction, 11 December 2026:** governance may derive from organisational,
project, repository, undertaking, coordination and work contexts. The first
commission listed "Organisational, project, repository, undertaking and
role-specific scopes" (section 5), and the debrief's Figure 2 draws four
scopes, with project and repository in one box and "Role / profile" as the
last. Profiles still carry specialist guidance; the direction adds that they
are not the only or principal source of governance.

```mermaid
flowchart TD
    ORG["Organisation"]
    PRJ["Project"]
    REP["Repository"]
    UN["Undertaking"]
    CO["Coordination"]
    WK["Work"]
    R["What applies here,<br/>and how strongly"]
    RP["Role or profile:<br/>specialist guidance"]
    X["Coordination, work and execution"]

    ORG --> R
    PRJ --> R
    REP --> R
    UN --> R
    CO --> R
    WK --> R
    R --> X
    RP -.->|"carries some of it"| X
```

*Proposed here, from the direction's list; the debrief's Figure 2 ("Scope
composition, not rigid inheritance or last-writer-wins") has four scopes and
three outputs. Semantic contributions, not components: "What applies here" is
what a participant ends up knowing applies, not a resolver, a store or a
document. The top row is not an order of precedence. A role or profile is
drawn as a carrier, since the direction says governance does not derive
solely from it.*

| Context | What it contributes (reading, **proposed here**, except where quoted) | Already in Wayfinder | Open |
|---|---|---|---|
| Organisation | General governance (Figure 2: "general governance"). | "different organisational levels specify guidelines, mandatory practices and remaining freedom of choice" ([Charter domain](./charter-domain.md#purpose-and-scope)); organisational creeds and values. This is governance *stated at* organisational scope, which is Charter content. It is not the [organisational domain](./organisational-domain.md), which supplies decision authority. | Scopes outside the organisation, such as law, contract or a client ([UK-61](./untangled-kitty-reconciliation.md#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope)). |
| Project | Governance for a body of work and its products (Figure 2: "contextual governance"). | The Active Charter, which the existing service records once per project. | Whether a narrower context has its own activation ([DA-22](./questions.md#da-22-selection-activation-and-their-cardinality)). |
| Repository | Governance attached to where work is kept: its protection rules, its contributing guide, "organisational and repository values". | Branch protection configured by hand ([DA-17](./questions.md#da-17-the-two-meanings-of-guard)). | The direction lists project and repository separately. Whether repository is a scope of the domain or a term of one realisation is open ([UK-61](./untangled-kitty-reconciliation.md#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope)). |
| Undertaking | The approach chosen for this pursuit and the expectations set for it (Figure 2: "approach and expectations"). | See [undertaking as a scope](#undertaking-as-a-scope). | [UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance). |
| Coordination | What governance says of the arrangement itself: which arrangements are permitted or recommended, which recipes are available, what review or authorisation the coordination must include. | The policy on hierarchy, held by Charter as governance ([coordination semantics](../coordination-semantics.md#recursive-composition)). | An arrangement governance does not permit ([UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit)). |
| Work | Expectations and constraints on a particular piece of work, whatever coordinates it. | "Work Package expectations and constraints" (first commission, section 5); applicable guidance with expected adherence (X-16). | What binds a directly invoked actor ([UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)). |
| Role, profile | Specialist guidance for a part played or a kind of actor (Figure 2: "specialist guidance"). | The service's action context of "mission, step, role"; per-profile creeds; a profile's "ethos". | Role and profile are distinct ("Actor identity versus reusable profile", "Role versus responsibility scope"; first commission, section 8): a binding expectation attached to a role differs in force from advice carried in a profile. |

### What is not presumed, and what is said

"Do not presume a rigid inheritance hierarchy or a last-writer-wins override
mechanism." (commission, section 5)

| | |
|---|---|
| **Not presumed** | That the scopes form a chain in which each inherits from the one above. That a narrower or later scope replaces a wider or earlier one. That the order in which guidance reaches an actor decides which guidance prevails. |
| **Said by the sources** | "General principles need not be duplicated in every profile." "Profile guidance cannot override binding constraints by prompt order." "Recommendations, requirements and enforcement remain distinct." (debrief, section 3) |
| **Not said by the sources** | How two contributions that disagree are reconciled. Whether a narrower scope may ever relax a wider one, and on whose authority. Whether composition is something done once, each time, or by the participant reading. |

The two positive statements have a plain consequence, **Candidate**: whether
guidance binds is a property of the guidance and of the authority behind it,
not of where it sits among the scopes or in a prompt. A profile cannot make
a binding constraint advisory by restating it more weakly or later.

How composition resolves a disagreement is **Open** ([UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes)), and this page
proposes no rule. What existing pages already say bears on it and agrees with the
direction as far as it goes:

- The Architect's clarification of 2026-12-01, as
  [coordination semantics](../coordination-semantics.md#recursive-composition)
  records it: a hierarchy of Charter packs "expresses tiered governance,
  practices and constraints"; it need not mirror the organisation's
  hierarchy; and "No required organisational graph, fixed depth, precedence
  algorithm or runtime integration is to be inferred."
  A pack hierarchy is then one way of tiering governance. It is not thereby
  the rule by which the scopes of Figure 2 compose.
- The Charter domain lists as a responsibility, **proposed** there: "Let
  governance be composed from several sources without the sources having to
  know each other" ([responsibilities](./charter-domain.md#responsibilities)).
- "technical protection rules and legitimate authority remain binding"
  (direction, 8 December), and the working assumption that "binding
  governance prevails over preference"
  ([DA-26](./questions.md#da-26-exclusivity-and-values-against-obligations);
  [scenario 9](./charter-scenarios.md#9-a-binding-restriction-that-overrides-a-desirable-approach)).
  This is about binding against preferred, not about one scope against
  another.
- Where an adherence level belongs, and who may waive an obligation, are
  already open
  ([DA-27](./questions.md#da-27-waiving-obligations-and-recording-deviations)).
- Evidence, not intended architecture: the composition material reports
  of the existing service: "The same id at a nearer level, or an `overrides`
  relationship, replaces one inherited artifact. This is allowed only when
  the target's integrity level is `open`"
  ([five ways to adapt an offering](../../plans/charter-composition/interview-insights.md#five-ways-to-adapt-an-offering),
  at `spec-kitty-charter@5999af1`). That is a nearer-scope override that a
  binding marker can refuse. It is cited as one existing mechanism. Whether
  it satisfies the direction is for later capability assessment and is not
  assessed here.

## The Charter Cartography distinctions, preserved

The commission asks that six distinctions "established through Charter
Cartography" be preserved. Each is already in Wayfinder. The table says
where, in which words, and what the view of the whole operational context
adds. Where the words differ, the difference is terminological unless noted,
and no page is changed here.

| Distinction (commission, section 5) | Where Wayfinder defines it | Existing words | What the operational-context view adds |
|---|---|---|---|
| "Available governance material and deliberately selected governance." | [Offering, selection and activation](./charter-domain.md#offering-selection-and-activation); [glossary](../../context/glossary.md#charter-and-its-content) | Charter Offering; a Charter (selected and identified); activation. Three terms, where the commission's pair has two. | It applies to recipes as well as to rules: a Mission Type may be available without being selected, recommended or required. |
| "Contextual applicability and general availability." | [Glossary](../../context/glossary.md#enforcement-and-adherence), Contextual applicability; [Charter domain](./charter-domain.md#offering-selection-and-activation) | The glossary sets applicability against *desirability*; the [handbook](../../handbook/distinctions.md) sets it against *compliance*; the service chain quoted on the Charter domain page has "Availability, adoption and applicability are distinct". | The pairing with availability is closest to the service chain's wording. All three contrasts hold together; none replaces another. The context now includes the undertaking and its arrangement, not only mission, step and role. |
| "Recommendations and binding expectations." | [Glossary](../../context/glossary.md#enforcement-and-adherence), Obligation and Desirability; [practice expressiveness](./charter-domain.md#practice-expressiveness) | "Obligation"; "Prescribed or recommended conduct"; expected adherence. Existing pages say *obligation* where the commission says *binding expectation*, and the debrief says *requirements*. | "Expectation" alone is used for both kinds (as in "Charter establishes applicable expectations"), so a page should say "binding" when it means it. The range available, recommended, required applies to arrangements and recipes. |
| "Guidance and enforcement." | [Proportionate enforcement](./charter-domain.md#proportionate-enforcement); [guides, signposts, signals and guards](./behavioural-influence.md); [glossary](../../context/glossary.md#enforcement-and-adherence), the four layers | Guide against Guard; declared governance, interpreted governance, technical enforcement and observed conduct; Charter *expresses* enforcement and others enforce ([DA-24](./questions.md#da-24-does-charter-determine-enforcement), assumed meanwhile). | Nothing new in meaning. Enforcement may sit at any level of the context: on an arrangement, a Work Package, an Execution Attempt or a result. |
| "Decision support and decision authority." | [Offering, selection and activation](./charter-domain.md#offering-selection-and-activation); [attention and decisions](./charter-collaboration.md#attention-and-decisions); [handbook](../../handbook/distinctions.md), guidance and judgement | "These are decision-support capabilities, not a prescribed algorithm or automatic authorisation." | A recipe is decision support for whoever coordinates. Following a recipe, or a recommendation to use one, authorises nothing. |
| "Technical permission and legitimate authorisation." | [Organisational domain](./organisational-domain.md#collaboration-guarantees); [proportionate enforcement](./charter-domain.md#proportionate-enforcement); [INV-13](../invariants.md#inv-13-distribution-confers-no-authority) | "Technical permission does not confer legitimate authority" (commission of 8 December); "Technical capability does not confer delegated authority"; "legitimate decision authority" (9 December). The candidate invariant I-07 is "Technical capability does not confer legitimate authority." | The commission of 11 December says *authorisation* where earlier sources say *authority*. **Proposed here** as a reading: authority is standing to decide; an authorisation is a particular exercise of it. Being able to spawn a specialist is a new instance: it "does not establish authority to delegate arbitrary work or commission additional objectives" (commission, section 10). |

## Three responsibilities, kept apart

**Architect's direction (2026-12-11)**, commission section 5:

"Charter establishes applicable expectations and may describe the kind of
authority required for a decision.

The organisational domain establishes actual decision rights, delegated
authority, responsibility scopes and reserved decisions.

Operational coordination allocates work and accommodates the consequences of
authorised decisions.

Do not relocate all these responsibilities into Charter merely because they
influence actor behaviour."

The debrief (section 3) says the same more briefly: "Charter establishes
applicable expectations and required kinds of authority. Organisation
establishes actual holders, delegated scope, reserved decisions and
escalation. Coordination allocates work and accommodates authorised
decisions. Technical permission is not legitimate authority."

| | Establishes | Does not establish | Its page |
|---|---|---|---|
| **Charter** | Which expectations apply here, how strongly they bind, and the *kind* of authority a decision requires. | Who holds that authority. Whether the work complied. What the work is or who does it. | [Charter domain](./charter-domain.md) |
| **Organisational domain** | Who actually holds a decision right, the scope and limits of any delegation, which decisions are reserved, and where to refer or escalate. | The ways of working. The allocation of individual pieces of work. Technical access permissions. | [Organisational domain](./organisational-domain.md) |
| **Operational coordination** | How work is allocated, offered or taken up within the undertaking, and how the undertaking proceeds once an authorised decision has been made. | What applies. Who may decide. The decision itself, unless the coordinating actor holds the authority for it. | [Operational coordination](./operational-coordination.md); [undertakings and coordination](./undertakings-and-coordination.md) |

The same division was given on 9 December, with a fourth line that is not
withdrawn: "Collaborative execution concerns actors undertaking and
performing that work"
([organisational domain](./organisational-domain.md#boundaries)). The
earlier text says Charter *expresses* applicable expectations where the
commission says *establishes*; **proposed here** as a reading, no change of
meaning: Charter establishes *which* expectations apply, and the authority
behind one remains that of whoever adopted the governance
(open decision [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)).

### Where organisation and coordination meet

**Direction, 11 December 2026:** "Organisational and coordination domains
collaborate on accountability and authority." The table above keeps their
answers apart; it does not make them independent. Coordination cannot
allocate work responsibly without knowing who may decide, and the
organisational domain cannot say who answers for work it does not see
allocated. The direction also asks that responsibility, accountability,
allocation, participation, decision authority and actual attempts be
distinguished, and observes that joint work, two-person controls and offered
work challenge a universal single-responsible-individual assumption.

Three questions on this collaboration are **Open** and are not answered here:

- Who answers for an Undertaking as a whole, and whether delegating
  coordination or work moves that answerability
  ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)).
- How governance fails, and how what was made binding may be relaxed: conflict
  between scopes, a constraint never conveyed, an unpermitted arrangement, an
  unanswered referral, delegation beyond authority
  ([UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation)).
- Whether responsibility for a Work Package may be held jointly, and how work
  that is offered and taken, or noticed and done, is described before anyone
  holds it
  ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)).

"Autonomous does not mean ungoverned." (debrief, section 3) A coordinating
agent that decides how to decompose work and whom to invoke does so under
the same applicable governance and within its delegated authority (commission,
section 6, arrangement C). The organisational domain page carries the
matching statement from the other side: "Technical permission, competency,
assignment and operational autonomy do not independently confer legitimate
decision authority."

### Referring a decision, and waiting

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** Journey
[UJ-10](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-10--asynchronous-decision-referral)
is where, in the source's words, the earlier work on authority, Charter and
organisational accountability "intersect". Its intent: "Obtain a decision
without requiring unnecessary interruption of unrelated work." The criteria
are in the source; what they add to the three responsibilities is this.

| Criterion | What it distinguishes | Which of the three answers it |
|---|---|---|
| AC-10.1 "The decision required, its scope and relevant context are intelligible." | A referral that can be decided from one that cannot. | Whoever refers: coordination, or the actor. |
| AC-10.2 "Applicable decision authority can be established." | Knowing that a decision is needed from knowing whose it is. | The organisational domain says who; Charter may say what kind. |
| AC-10.3 "A request for information is distinguishable from a request for authorisation." | Asking to be told from asking to be permitted. | Both may go to the same person. Only the second waits on a decision, and an answer to the first authorises nothing. |
| AC-10.4 "Pending authorisation does not constitute approval." | Having asked from having been answered. | No one's silence answers it. |
| AC-10.5 "Unaffected activities may continue." | Work the decision touches from work it does not. | Coordination, presumably; the source does not say who judges what is unaffected. |
| AC-10.6 "Material changes to the decision context trigger appropriate reassessment of applicability." | A decision from its continuing fitness. | Not said. It is I-06 applied to a decision. |

Readings, **proposed here**:

- **The information request is the commoner case and the lighter one.** In
  the regulated release below, "who holds release authority here?" is a
  request for information, put to the organisational domain. "May the
  release be published?" is a request for authorisation, put to the holder.
  Treating the first as the second makes every question a gate. Treating
  the second as the first lets an answer stand in for a decision.
- **Three states of a needed decision, not two.** Not asked, pending, and
  given. AC-10.4 keeps pending apart from given. The organisational domain
  already keeps "not established" apart from "no one"; pending is a further
  case, where the holder is known and has not spoken.
- **Waiting is bounded in what it stops.** AC-10.5 means a referral is not a
  halt of the undertaking. It does not license continuing the very work the
  decision is about.

What stays **Open**: what follows when no answer comes, and whether work
done meanwhile on the old basis counts
([UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral));
who owes the reassessment of AC-10.6
([UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation)).
The decision itself, and its provenance, are on
[decisions and operational history](./decisions-and-operational-history.md#decisions).

### When expectations change during the work

Journey
[UJ-12](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-12--changing-expectations-during-ongoing-work)
has a contributor, a "Charter authority" and a coordinator. Its intent:
"Adapt to changed ways of working or governance without unnecessary
reconstruction of completed work." The source says it "exercises our
assurance compatibility, validity, applicability and durability
distinctions".

| Criterion | Reading (**proposed here**) |
|---|---|
| AC-12.1 "Participants can establish which expectations apply." | The base case of this page, asked at a moment when the answer has just changed. It implies that a participant can tell the expectations of then from those of now. |
| AC-12.2 "Historical evidence remains distinguishable from current assurance applicability." | I-06. Evidence gathered under the earlier expectations is still evidence of what it showed. Whether it assures anything under the new ones is a separate judgement. |
| AC-12.3 "Changed expectations do not automatically invalidate unrelated work." | A change of governance has a scope. Work it does not touch is not reopened by it. |
| AC-12.4 "Necessary reassessment is proportionate to the affected guarantees." | Reassessment follows the guarantees that changed, not the amount of work that exists. |
| AC-12.5 "Legitimate decisions concerning continued work, adaptation or exceptions remain possible." | Someone with authority may decide to continue as before, to adapt, or to grant an exception. The change does not decide for them. |

Three points for this page:

- **UJ-12 is about the expectations changing, not the Objective.** A change
  of Objective is the researcher's case on
  [decisions and operational history](./decisions-and-operational-history.md#decisions).
  The two can occur together and are different events with different
  authorities.
- **An exception is a decision, with an authority.** AC-12.5 names
  "exceptions" beside continuing and adapting. That is the nearest the
  acceptance material comes to derogation. It says that an exception must
  be possible and legitimate. It does not say who may grant one, or whether
  a narrower scope may relax what a wider one bound
  ([UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes),
  UK-60).
- **"Charter authority" is the source's phrase.** It predates the six
  distinctions. Read under the direction, it is whoever holds decision
  authority over the expectations in question, which the organisational
  domain establishes. Charter states expectations and the kind of authority
  that may change them; it does not itself hold authority
  (open decision [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)).

The earlier Charter scenarios cover a governance revision during an ongoing
undertaking; UJ-12 adds the criteria of proportion and of evidence against
applicability.

### One case through all three

The debrief gives one sentence: "a regulated release may require specific
assessments and authorisations". The elaboration below is illustrative,
**proposed here**, to show the split. It prescribes no steps, records or
states. A related existing scenario is
[trunk-based integration with controlled release authorisation](./charter-scenarios.md#2-trunk-based-integration-with-controlled-release-authorisation).

A team prepares a release of software used in a regulated setting. Work is
coordinated by an agent with delegated authority to organise the
undertaking.

| Question that arises | Who answers | The answer, in this case |
|---|---|---|
| Does anything special apply to this release? | Charter | Yes. For releases of this kind a safety assessment is required before publication, and publication requires release authorisation. Both are binding, not recommended. |
| What kind of authority may give that authorisation? | Charter | Release authority. The expectation names the kind and no person. |
| Who holds release authority here, and does the coordinating agent's delegation cover it? | Organisational domain | A named quality lead holds it. The decision is reserved to a human, so the agent's delegation does not cover it. Referral goes to the quality lead. |
| Who performs the assessment, and when? | Operational coordination | The coordinating agent allocates the assessment as a Work Package to a suitable assessor, and arranges that publication waits for the decision. |
| May the release be published? | The holder of release authority | The quality lead decides, with the assessment in hand. The referral is not the approval. |
| What happens next? | Operational coordination | It accommodates the decision: publication proceeds, or rework is allocated, or the undertaking ends without publication. |

What the case shows:

- The actor that can technically publish, because it holds the credentials,
  is not thereby authorised to. "Technical permission is not legitimate
  authority."
- The assessor's competence makes the assessment worth having. It does not
  make the release decision the assessor's.
- If nobody can say who holds release authority, that is "not established",
  which the organisational domain keeps distinct from "no one" and from
  permission. Coordination can refer the question; it cannot answer it by
  proceeding.
- None of the three needs to be software. The expectation may be a page, the
  decision right a line in a responsibility matrix, the allocation a
  message.

The commission's own example of a decision, a researcher who finds the
original hypothesis unsupported, follows the same split: Charter may say
that a change of objective requires a certain kind of authority; the
organisational domain says who holds it; coordination refers the finding and
adapts the undertaking to the decision. It is set out on
[decisions and operational history](./decisions-and-operational-history.md).

## Direct invocation is governed too

Governance is not a property of any one coordination arrangement.
**Direction, 11 December 2026:** Mission and Governed Operation are useful
names for recognisable arrangements, not an exhaustive or necessarily
mutually exclusive partition, and characteristics such as planning depth, orchestration and
administrative formality vary independently. Figure 1's caption names
direct invocation among the subjects to which governance applies.

- **The same expectations bear on the same work, however it is coordinated.**
  An expectation whose subject is the work bears on it whether the work was
  invoked directly, allocated by a person, dispatched by an agent or taken
  from a recipe. The debrief lists "contextual governance constraining recipe
  and direct invocation" among its new candidate scenarios (section 12).
- **Governance may bear on the choice of arrangement itself.** "A typo
  correction may permit direct invocation"; for other work, governance may
  recommend or require more coordination, review or authorisation.
- **The lightest arrangement has the least room to carry governance.** In
  direct invocation there may be nothing between the request and the actor
  but a prompt. How the actor comes to know what binds is taken up in the
  critical review.

Work carried out under an arrangement that governance does not permit for it
does not thereby become some other arrangement. What follows, and how it is
noticed, is **Open**
([UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit);
[UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation)).

### Undertaking as a scope

Figure 2 has "Undertaking: approach and expectations" as a contributing
scope, and the direction lists the undertaking context. An Undertaking is the
pursuit of an Objective within an established scope, independent of the
arrangement that coordinates it (**Decision (Architect)** and **Direction,
11 December 2026**;
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking);
[undertakings and coordination](./undertakings-and-coordination.md)).

**Candidate**, from the figure's label: the undertaking contributes the
approach chosen for this pursuit (for example a selected and adapted recipe,
or the operator's stated way of going about it) and the expectations set for
this pursuit in particular (for example what must be reviewed before the
result is used).

**Open** ([UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance)):

- Who states undertaking-level expectations: whoever commits to the
  undertaking, whoever coordinates it, or an authority holder.
- Whether they are Charter content (a contextual activation or operational
  selection at undertaking scope) or coordination content (part of how this
  undertaking is organised), or some of each.
- Whether an undertaking-level expectation can bind, and on what authority,
  or only select and specialise within what wider scopes already allow.
- What happens to them when the coordination arrangement changes. Added
  coordination structure need not change the Undertaking's identity
  (Direction, 11 December 2026); whether expectations stated under one
  arrangement carry to the next is not said.

## Critical review

Readings and risks, **proposed here** unless marked **Open**. None is a
finding about any existing implementation.

- **"Resolved applicable guidance" invites a resolver.** Figure 2 has one
  box in the middle with four arrows in and three out, and the figure on
  this page has one with six. It reads easily as a
  component that merges four inputs. The sources do not say that. A person
  who has read the organisation's rules, the repository's contributing guide
  and the request in front of them has resolved applicable guidance. The
  figure also says "guidance" for something that includes binding
  constraints; Wayfinder's "applicable guidance" already covers both
  ([observations and obligations](./charter-collaboration.md#observations-and-obligations)).
- **Is the undertaking's "approach and expectations" governance at all?**
  It may equally be read as the commission or contract of the work: what was
  asked for and how it was agreed to go about it. If so it is not a scope of
  governance beside the organisation's, but the thing governance applies
  *to*. The difference matters when the two disagree: a request cannot waive
  a binding constraint merely by asking for something else. **Open**
  ([UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance)).
- **Proportionality.** A typo fix should not need machinery to find out what
  applies. The debrief's answer is that "a prompt containing file, intent,
  profile, expected result and applicable constraints may suffice" (section
  7), and the Charter domain is meant to be useful "to a person with no
  tooling at all". That places the burden on whoever writes
  the prompt. Who is responsible for a binding constraint that was left out
  of it (the requester, the actor, or whoever maintains the profile) is
  **Open** ([UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)).
- **"Applicable Charter" against "applicable governance".** If every
  applicable expectation is Charter content, then guards and guarantees set
  up outside any Charter content are either not governance or are unstated
  Charter. If not, Figure 1's node is narrower than the commission's
  sentence. DA-17 and DA-29 already hold the pieces; the new direction makes
  the question sharper. **Open** ([UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance)).
- **Nine influences read as nine features.** The list says where governance
  *may* bear. It does not say that each needs a carrier, an annotation or a
  check. The caution of the commission of 8 December applies: "Do not infer
  that every artefact requires every possible annotation."
- **Governance of objectives sits close to strategic coordination.** "Which
  objectives may legitimately be pursued" is partly a matter of ways of
  working (Charter may guide how to choose) and partly a matter of authority
  (who may commit to what, which is the organisational domain's). It should
  not be read as Charter holding or approving Objectives.
- **Scopes are not authorities.** That guidance is stated at organisational
  scope says where it is meant to apply. It does not say who had the
  standing to state it. The first is Charter's concern, the second the
  organisational domain's, and Figure 2 shows only the first.
- **Role and profile are drawn as one scope in Figure 2.** A role is a part
  played in the work; a profile is reusable specialist guidance loaded by an
  actor. A binding expectation attached to a role (the reviewer must be
  independent) and advice carried in a profile are different in force and in
  who may change them.
- **Six distinctions read as six records.** The six things kept apart are
  meanings. Nothing in the direction asks that each be represented, labelled
  or checked for every piece of work. In most work a participant tells them
  apart by reading, as a person does who knows that a contributing guide
  advises and branch protection refuses.
- **Failure and uncertainty are thin in the sources.** The acceptance
  material covers two cases: a decision that is pending (UJ-10) and
  expectations that change (UJ-12). Neither it nor the commissions says
  what a participant does when contributions conflict and nothing says which
  prevails, or when it cannot tell whether a scope has contributed anything.
  The existing contract for
  [contextual guidance resolution](./charter-collaboration.md#contextual-guidance-resolution)
  leaves the same case open.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes) | Composition: when contributions from different scopes disagree, what decides? Relaxation: may a narrower scope relax what a wider one made binding, and on whose authority? Related: [DA-27](./questions.md#da-27-waiving-obligations-and-recording-deviations). |
| [UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance) | Undertaking scope: who states undertaking-level approach and expectations, and what kind of content are they? Related: [DA-22](./questions.md#da-22-selection-activation-and-their-cardinality). |
| [UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance) | Applicable Charter or applicable governance: is all applicable governance Charter content? Related: [DA-17](./questions.md#da-17-the-two-meanings-of-guard), [DA-29](./questions.md#da-29-guarantees-provided-outside-charter). |
| [UK-61](./untangled-kitty-reconciliation.md#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope) | Scopes outside the organisation; whether repository is a scope of the domain. The earlier form, whether project and repository are one scope or two, was asked under [UK-07](./untangled-kitty-reconciliation.md#uk-07-goal-and-project); the direction now lists them separately. |
| [UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor) | Direct invocation: how does a directly invoked actor come to know what binds, and who answers for a constraint that was not supplied? |
| [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit) | What follows when work is invoked through an arrangement that governance does not permit for it? |
| [UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation) | Authority and authorisation: is the reading on this page the intended one? Related: [DA-28](./questions.md#da-28-continuity-of-authorisation). |
| [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking) | Who answers for an Undertaking, and whether delegation moves that answerability. |
| [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation) | Governance failure paths and derogation, taken together. |
| [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work) | Jointly held and self-selected work. |
Existing questions this page relies on and does not reopen:
[DA-24](./questions.md#da-24-does-charter-determine-enforcement),
[DA-26](./questions.md#da-26-exclusivity-and-values-against-obligations),
[DA-12](./questions.md#da-12-binding-roles-to-role-holders) and
open decision [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter).

## Traceability

- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2, "Governance and authority": the contexts, the six distinctions and the collaboration of the organisational and coordination domains.
- How this changed: the page was first written from the first commission, which listed role-specific scopes beside the others and introduced Governed Operation as "direct invocation of work under applicable governance". The reconciliation commission widened the contexts, added the six distinctions and set Mission and Governed Operation as non-exclusive names. The earlier wording is in the source records and the [reconciliation register](./untangled-kitty-reconciliation.md#governance-and-collaboration).
- [First commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty.md), section 5 (operational context and governance); also sections 4, 6, 8, 10 and 12 where quoted.
- [Design debrief of 2026-12-11](../../context/design-debrief-2026-12-11-untangled-kitty.md): executive finding; section 1 and Figure 1 (governance edges and caption); section 2 (Mission Type "optional unless governance requires it"); section 3 and Figure 2; sections 5, 7, 12 and 13 where quoted.
- [Acceptance material of 2026-12-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md): D-03 and D-11 (section 3); I-06 and I-07 (section 4); UJ-10 and UJ-12 (section 5). Standing: agreed design direction and candidate criteria. The page first cited I-07 in the debrief's short form, because the full material was not held.
- [Commission of 2026-12-08](../../context/architect-direction-2026-12-08-charter-cartography.md), section 6: the distinctions the commission of 11 December asks to preserve.
- [Debrief of 2026-12-09](../../context/architect-direction-2026-12-09-organisational-domain.md): the earlier statement of the division between Charter, the organisational domain, operational coordination and collaborative execution.
- [Charter domain](./charter-domain.md), [Charter's collaboration contracts](./charter-collaboration.md) and [Charter scenarios](./charter-scenarios.md): offering, selection and activation; proportionate enforcement; external controls; scenarios 2 and 9.
- [Organisational and accountability domain](./organisational-domain.md): boundaries and collaboration guarantees.
- [Guides, signposts, signals and guards](./behavioural-influence.md): the four kinds of influence.
- [Coordination semantics](../coordination-semantics.md#recursive-composition): the clarification of 2026-12-01 on pack hierarchy and the absence of a precedence algorithm.
- Evidence, not intended architecture: [interview insights](../../plans/charter-composition/interview-insights.md#five-ways-to-adapt-an-offering) of the composition material, citing `spec-kitty-charter@5999af1` and `spec-kitty-open-packs@88c38e6`.
