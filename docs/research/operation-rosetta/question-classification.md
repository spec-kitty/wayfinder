---
title: "Operation Rosetta - classification of the 50 questions"
description: Triage aid for historical research - a classification of each of the 50 Operation Rosetta questions by kind, with the basis for each and the design conversation it feeds.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 16
  label: "Classification of the 50 questions"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Added on 2026-12-01, after the investigation closed, as a triage aid for the Architect and an adviser. It ratifies no answer and does not replace the catalogue in section 7 of the synthesis.
> The page heading was added; the text below it is the triage as prepared. It
> is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# Operation Rosetta - classification of the 50 questions

## How to read this table

This table classifies the fifty questions of synthesis §7 in their original order. It removes none of them. The full wording stays in the evidence archive.

Each question has exactly one class. "Answered" means an existing decision or direction appears to answer it; this table cites that source and ratifies nothing. Where only part of an answer exists, the question is not classed as Answered and the basis says which part is given. "Charter ADR" is a decision record of the Charter repository; a dagger (†) means "Accepted, superseded in part". "Wayfinder ADR" is a decision record of Wayfinder. Statements about the Java Charter service come from its documents, contracts and source; nobody ran it.

Classes: **Answered** / **Implementation or migration** / **Premature** / **Out of scope** / **Manifestation of a broader concern** / **Unresolved choice**.

## Classification of the fifty questions

| # | Question, shortened | Class | Basis | Feeds |
|---|---|---|---|---|
| 1 | Is pack level a closed three-value precedence class, or is "any tier added later" still intended? | Unresolved choice | Part given: Charter ADR-0053 d1 (Accepted) says "no new pack level is added". Charter ADR-0012† d8 (Accepted) still speaks of "any tier added later" and is not marked superseded on that point (synthesis §3.5 A1). | C4 |
| 2 | Does `org` mean an organisation's governance and an accountable party, or any registered non-default pack and an ordering? | Manifestation of a broader concern | Folds into C4 (what a level stands for). Charter ADR-0053 d1 (Accepted) uses the second reading; glossary and guides use the first (A5). The "accountable party" half touches the organisational intelligence capability, which is not designed now. | C4, C6 |
| 3 | Is the asymmetry intended between a same-level copy and a later-level copy of a preset or artifact id? | Manifestation of a broader concern | Folds into C4 (one composition model or several rules). The rulings involved are recorded only in a draft rules page (A3; R1 F9). | C4 |
| 4 | For two peer organisations on one project, is refusal until a joint pack settles the intended answer? | Unresolved choice | No document read states the case; R1 derived it on paper from the rules and composed no fixture (R1 F10). | C4 |
| 5 | Does `parent_pack` keep a meaning distinct from `depends_on`; what replaces Core's `extends:` chain? | Manifestation of a broader concern | Folds into C4. Charter ADR-0048 d5 (Accepted) and its amendment of 2026-11-06 read differently (A2). The `extends:` half is a migration matter. | C4 |
| 6 | Where does the information in `org_name`, `interview_defaults` and `governance_policies` live? | Implementation or migration | The fields exist only in a Core file that the Charter contract retired (Charter ADR-0031, amendment 2026-11-11). No record states a destination (R9 F2). | none |
| 7 | Is "mandatory" a property of guidance (cannot be removed) or of work (a transition cannot be taken)? | Unresolved choice | Part given: Charter ADR-0031 (Accepted) decides the first; Charter ADR-0050 and ADR-0054 (Accepted) decide guards on transitions. No contract read links the two (synthesis §3.2 L5). | C3 |
| 8 | What does directive `enforcement` mean next to the required floor; does "locked implies required" hold? | Unresolved choice | Two uses of "required" are not reconciled in any document read (A19). Charter ADR-0012† d7 (Accepted) and the draft logical model differ on locked and required (A4). | C3, C4 |
| 9 | Is "a value-based preference never displaces a mandatory obligation" an intended principle? | Manifestation of a broader concern | Folds into C8 (where informing ends and deciding begins). Part given: Charter ADR-0028 (Accepted), "values make trade-offs visible but never decide them"; handbook brief, section 3.3 (guidance, not ratified). No document states the rule in these words (R8 F5). | C8 |
| 10 | Is removal by a derived pack intended to be built? | Answered | Charter ADR-0030 (Accepted 2026-10-26) decides removal; the rules page marks it "Ruled, not built" (R1 F8). Building it is implementation. Appears answered; not ratified here. | C4 |
| 11 | Is a Mission's lifecycle the step list of its type, a declared lifecycle, or both; whose is a domain lifecycle? | Unresolved choice | Part given: Charter ADR-0050 d18 (Accepted) decides two levels, the step machine of the type and a lifecycle per work package (R3 §5). The first design session asks what a Mission is. | C1 |
| 12 | Does `submachine.per` stay `work_package` only; may a submachine be a mission type? | Premature | Waits on the semantics of Mission composition and child Missions (Wayfinder open decision D-06; companion session 6). Part given: Charter ADR-0053 d19 (Accepted) fixes `per: work_package`. | C1 |
| 13 | Which is the authority for the work-package lifecycle: the pack artifact, Core's code or the Events enum? | Answered | Appears answered within Charter by ADR-0050 d1 and d2 (Accepted): Charter owns the declaration, the client runs it. Ruling C-25 (Architect's response on the strategic design, section 3) is consistent at the semantic level and establishes no ownership. The three copies are observed implementation (R3 F3). Appears answered; not ratified here. | C2 |
| 14 | Is the closed `builtin:` guard list in the Charter contract intended? | Unresolved choice | The contract fixes six client-side ids (R3 F4). Wayfinder's candidate INV-01 is draft and not ratified. No decision read states the intent. | C2 |
| 15 | Do RACI, audit steps, `step_type` and step-level decisions return as declared concepts; is typed transition evidence a Charter concept? | Unresolved choice | Part given: Charter ADR-0044† (Accepted; decisions 3 to 6 superseded in part by ADR-0050, which gives dropped machine behaviour a declared home) names `step_type` among the dropped fields; R3 reports RACI, audit steps and step-level decisions among them (R3 D7; not named in the ADR text). Typed evidence is absent from the schemas read (L3). Evidence validity is open under Wayfinder D-08. | C2, C3 |
| 16 | Is a step with no `role` the intended reading for `specify`, `plan` and `tasks`? | Manifestation of a broader concern | Folds into C6 (what naming a role says). Charter ADR-0032 (Accepted): steps name roles. The pack content and Core differ (R3 D6). Although classed as a manifestation, it is carried as its own numbered open question (C6 question 2). | C6 |
| 17 | When governance changes while a Mission is in flight, is "seen at the next step" intended; does Core's template freeze survive? | Unresolved choice | Part given: Charter ADR-0033 d4 and ADR-0011† (Accepted) give one live charter per project. No document read states the consequence for a Mission in flight (R4 F3). Wayfinder D-07 is open. The freeze half concerns the legacy implementation. | C5 |
| 18 | Does a Mission event or status row cite the governance that applied, by version labels or content identity? | Unresolved choice | A draft page and the contract name different carriers (A7). It is the Charter repository's own open question 10 (R4 Q3). | C5 |
| 19 | Is recoverability of a past resolution a requirement, or is identification enough? | Unresolved choice | The contract offers digests that identify and do not recover (R4 F21, F34). No requirement was found either way. | C5 |
| 20 | Do Charter ADR-0033 d7 and the lockfile of ADR-0005 d3 still stand? | Unresolved choice | Charter ADR-0033 d7 and ADR-0005 d3 are Accepted and not marked superseded on these points; whether they remain the intent, given what R4 D2 and D3 report, is not stated in anything read. | C5 |
| 21 | Which copy of the activation is the authority in a lane worktree or with uncommitted edits? | Implementation or migration | The behaviour was observed in Core's Python charter (R4 F4, F5). Charter ADR-0033 d1 to d3 (Accepted) name the local file. A Core ADR names the service after the cutover (A6); the two are not reconciled. | C5 |
| 22 | Which schema authority binds open-packs content before the cutover; which reader defines "expressible today"? | Implementation or migration | A pre-cutover compatibility matter. Charter ADR-0015 (Accepted) names the Charter repository as canonical for structure. | none |
| 23 | Is the seam the 11-symbol API, the facade set or the generated client? | Implementation or migration | A cutover matter (Charter ADR-0010, ADR-0021, Accepted; A13). | none |
| 24 | What holds the Python and Java vocabularies together until the last switch? | Implementation or migration | A cutover matter (Charter ADR-0055 D3, Accepted; R5 F6). | none |
| 25 | Is the pack composer in scope for 5.0, and which surface does it consume? | Premature | Waits on the semantic boundaries of the logical responsibilities and on packaging (Wayfinder D-11, "decided after the logical design"). Wayfinder is silent on the composer (synthesis §5). | none |
| 26 | Are `refines`, `instantiates`, `rejects` and `applies` meant to have computed meaning? | Implementation or migration | Contract detail of one component. Wayfinder ADR-0001 (Accepted): component repositories keep authority over their own contracts and design. Evidence: R2 F2, A10. | none |
| 27 | Is a generic `enhances` merge intended; one relation for both merge rules? | Implementation or migration | Contract detail of one component. Part given: Charter ADR-0050 d22, ADR-0066 and ADR-0078 d5 (Accepted) state the two rules (A9). | none |
| 28 | Which reconciliation rule is intended; is Core's enforcement lattice part of the semantics? | Implementation or migration | Part given: Charter ADR-0045 (Accepted) states that a reconciler reaches both sides. The difference is between the service source (not run) and Core (A18). The lattice exists in Core only (R8 F5). | C8 |
| 29 | Is a `requires` cycle refused or tolerated; is slot replacement across orientation intended? | Implementation or migration | A difference between the service source (not run) and Core (R2 F8, F9). Contract detail of one component. | none |
| 30 | Is "bias" the same concept as "ethos"; what may a ranking do? | Unresolved choice | Charter ADR-0014† D-1 and D-3 (Accepted) and the active conceptual model read differently (A11). No record draws the line for a ranking (R8 Q3). | C8 |
| 31 | Where does the creed live relative to a pack; does its prose part ship independently of the numeric gate? | Premature | Waits on what creed and ethos are. No representation is decided; the logical model calls the shape "candidate, undecided" (L12). Charter ADR-0014† d7: nothing creed-related gates the cutover. | C8 |
| 32 | Does a tension reach the participant in every action context; is "deactivate one side" a resolution? | Manifestation of a broader concern | Folds into C8 (what reaches the person at the point of work). Part given: Charter ADR-0045 (Accepted) decides what is served and a closed resolution vocabulary (R8 F4, F5). Serving is not the same as reaching a participant. | C8 |
| 33 | May a reconciler state a fixed resolution order? | Manifestation of a broader concern | Folds into C8 (framing a trade-off against settling it). Evidence: R8 F6. | C8 |
| 34 | What tells a participant which of two contexts applies to a bare word; does `applies_to` stay advisory? | Unresolved choice | Part given: Charter ADR-0049 d14 (Accepted) makes `applies_to` advisory. Choosing the context for a piece of work is undecided (R7 F4, F6). | C7 |
| 35 | Is vocabulary meant to reach an agent's prompt, and through which read? | Manifestation of a broader concern | Folds into C8 (what reaches the person or agent at the point of work). Charter ADR-0018 (Accepted) and Core's behaviour differ (A12). | C7, C8 |
| 36 | Is a glossary context the home of descriptive knowledge in general; is term-level provenance meant to be absent? | Unresolved choice | Part given: Charter ADR-0049 d5 (Accepted) dropped term-level provenance and confidence. No kind for other descriptive knowledge was found (L6). | C7 |
| 37 | Are the Charter `operator`, the CLI "operator" and "Human in Charge" one concept or three; do two authority vocabularies match? | Unresolved choice | No mapping was found (R9 F3, F8). Wayfinder keeps the senses of "authority" open (C-08; companion 5.5). | C6 |
| 38 | Are rules about how an organisation works distinguishable from rules about the work; is the `collaboration` block part of resolution? | Out of scope | Standing direction: the future organisational intelligence capability is not designed now. Evidence stays in R9 F5 and F7. | none |
| 39 | Is the routing catalog governance for work or organisational policy that Charter serves? | Out of scope | Standing direction: the future organisational intelligence capability is not designed now. Charter ADR-0080 (Accepted) decides the kind and an advisory recommendation. | none |
| 40 | Is rich context meant to be tied to action names; are the `spec` key and git topology core concerns? | Implementation or migration | Observed in Core's Python charter and runtime (R6 F3). The legacy release is out of scope here. An implementation does not determine the intended model. | C8 |
| 41 | Is the lineage pass-through limited on purpose to an ancestor's `requires` and `scope`? | Implementation or migration | Contract detail of one component (Charter ADR-0059 D2.4, Accepted; R2 F5). | none |
| 42 | Do edges carry explicit provenance, or positional provenance only? | Implementation or migration | A schema difference between the Charter contract and Core (L17; R2 F10). | none |
| 43 | Is it accepted that four words each name both a relation and a non-edge field? | Implementation or migration | Naming inside one component's contract. Charter ADR-0064 d11 (Accepted) decides which fields mint no edge. | none |
| 44 | `product.md` says "Not hosted" and Charter ADR-0034 decides a hosted option: which stands? | Answered | Charter ADR-0034 (Accepted 2026-10-26) decides local and hosted options. `product.md` is not a decision record (A14). Appears answered; not ratified here. | none |
| 45 | Is the taboo list meant to be scoped by context? | Manifestation of a broader concern | Folds into C7 (meaning depends on context). Charter ADR-0049 (Accepted) holds `avoid` on a term. | C7 |
| 46 | Is the charter repository's own glossary meant to stay outside the pack glossary mechanism? | Unresolved choice | Part given: Charter ADR-0049 d15 (Accepted): the repository's own docs glossary (Charter ADR-0029, Accepted) "is not a pack glossary and is out of scope here" (R7 F9). The part "or to become a glossary context" stays unanswered. Carried as a note in C7, not as a numbered open question. | C7 |
| 47 | Is whole-context override the long-term composition rule for vocabulary? | Unresolved choice | Part given: Charter ADR-0049 d13 (Accepted), as amended 2026-11-14 by ADR-0076 d1 and d2: a context overrides across levels whole, "as every artifact does". The "long-term, or a per-term rule" part is not answered. Carried as a note in C7, not as a numbered open question. | C7 |
| 48 | Where does Mission-local vocabulary live once Core's learning pipeline is retired? | Premature | Waits on what belongs to a Mission (companion 1.5) and on C7. Charter ADR-0049 d17 labels the retirement "post-cutover core work". | C7 |
| 49 | Is the glossary's "Guideline" (highest precedence) a concept of the Charter model? | Manifestation of a broader concern | Folds into C8 (informing against deciding). The glossary entry has no status line (A17). | C8 |
| 50 | Which of the four candidate distinctions does "the artifact's author sets integrity" express? | Manifestation of a broader concern | Folds into C6 (senses of authority). The four distinctions are candidate and are not defined (Architect's closeout, section 2). | C6 |

## Tally by class

| Class | Count | Questions |
|---|---|---|
| Answered (appears answered; not ratified here) | 3 | 10, 13, 44 |
| Implementation or migration | 13 | 6, 21, 22, 23, 24, 26, 27, 28, 29, 40, 41, 42, 43 |
| Premature | 4 | 12, 25, 31, 48 |
| Out of scope | 2 | 38, 39 |
| Manifestation of a broader concern | 11 | 2, 3, 5, 9, 16, 32, 33, 35, 45, 49, 50 |
| Unresolved choice | 17 | 1, 4, 7, 8, 11, 14, 15, 17, 18, 19, 20, 30, 34, 36, 37, 46, 47 |
| Total | 50 | |

Thirty-six questions feed one of the eight conversations (C1 to C8) as an open question, as an instance of one, or as context. Fourteen feed none.
