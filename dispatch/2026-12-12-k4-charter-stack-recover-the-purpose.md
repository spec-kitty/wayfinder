# Charter productivity stack — Recover the purpose

**Operational debrief | 12 December 2026 | K4::Navigator, for Architect relay**

Audience: dispatcher and constructive specialist sessions. Read alongside `wayfinder-architectural-direction-2026-12-12.md` and the current [Wayfinder reference](https://spec-kitty.github.io/wayfinder/). The Architect's clarification governs the direction; this debrief translates it into operating guidance. No publication or Core cutover is authorised.

## 1. What is going well

The work is valuable. Open-Packs recovery is particularly important: original reasoning, trade-offs, environmental forces and qualifications are being recovered rather than merely preserving identifiers. Charter's applicability design, machinery investigation, security findings and remediation are useful. Wayfinder's architectural reconciliation and source preservation are valuable. Doc Kitty is approaching a useful independently qualified release. Continue that work.

The 12:49 UTC debrief reports ten merged PRs across four repositories, I-1 authorised and staffed, and no publication. These are reported activity and progress, not proof of delivered capability. Later E2/E8 messages supersede the additive-contract assumption and update Sonar status and estimates. We appreciate candid reporting; we need the dispatcher to reconcile it.

## 2. What is going awry

The stack is losing sight of its purpose through local optimisation of release mechanics, historical compatibility and repeated referrals. This is a correction of operating direction, not a condemnation of the specialists.

- I-1 was already authorised as preferred rc.4 inclusion with fallback. Discovering that a response schema change is breaking does not reopen that decision under the clarified development posture.
- Compatibility checks detect changes correctly, but their results are being treated as reasons to preserve historical contracts without actual dependent consumers. This risks accommodating an implementation we are deliberately evolving.
- Routine coordination, provenance recording, changelog entries, PR timing and technical choices are repeatedly promoted into Architect decisions. The dispatcher should resolve these within delegated authority.
- Estimates have varied (11–15, 10.5–13.5, then 15–19 agent-days). Reconcile scope, effort and critical path before escalating; agent-days are not elapsed calendar time. Do not manufacture a release deadline.
- The debrief provides substantial release detail but little substantive E4 values/Creeds or E7 integration-preparation progress. Report against objectives, not only repository activity.

The Navigator also contributed to referral overload by entertaining too many individual questions. We are correcting the collaboration arrangement, not assigning blame.

## 3. The actual objective

Build an independently useful, domain-agnostic, deterministic intellectual guidance and governance service. Packs capture books; Charter offers the library; consumers select and establish teachings, then consult relevant material as they work. Actors judge suitability and act within authority. See the accompanying Wayfinder debrief for the problem domain, intended technical responsibilities and representative journey.

Charter and Open-Packs must be useful independently of Core. Core is a prominent prospective consumer, not the normative owner of the design. K5 is independently delivering a working CLI for current users. Once Charter is coherent and qualified, a later integration undertaking will transfer governance responsibilities out of Core, not simply add API calls or permanent duplicate authority. The long-term survival of any particular implementation is not the objective.

## 4. Development posture: evolve before stabilising

The Architect explicitly does not require backwards compatibility with earlier Charter RCs while the system is unwired and lacks meaningful dependent consumers. Breaking API/schema changes are acceptable. Evolve the implementation towards Wayfinder's intended semantics; do not constrain the intended design to historical shapes. Regenerate clients, update actual cooperating packs and tests, and record consequential changes. Keep current contracts internally coherent. Retain meaningful contract validation, security, integrity and behavioural verification; relax obsolete compatibility approval requirements rather than hiding failures or disabling unrelated checks.

Review the compatibility policy and its enforcement to reflect this phase. A changelog Breaking entry is routine administration, not a new architecture referral. Establish a stronger compatibility commitment when preparing actual consumer integration. Avoid aliases, duplicate mechanisms and speculative migration infrastructure. Existing stored data or real cooperating consumers still deserve proportionate handling.

## 5. Immediate dispositions and priorities

| Matter | Direction |
|---|---|
| I-1 / rc.4 | Continue authorised construction, preferred inclusion with fallback. Breaking changes are not a reason to drop it. No arbitrary cut-off date. |
| Language staging B | Existing approval stands. Reassess actual effort and benefit of convergence without artificial compatibility cost; refer a material scope change once, with recommendation. |
| Override limitation | Report intelligibly; investigate replacement versus conditional specialisation separately. |
| O2 | Proposed verifyAll, zero pack-doctor violations, meaningful service check and recorded result is sensible qualification evidence; specify what the service check establishes and qualify actual release head. Formal gate adoption remains for Architect if required. |
| #707/#713 human pin | Preserve human-only authority guarantee; correct and verify representative cases. Refer only unresolved semantics, not routine fix mechanics. |
| #704 collisions | Preserve independently valid offerings; distinguish identity from composition conflict. Do not optimise around historical contract changes. |
| #127 tokens | Security and authority semantics warrant focused decision support using actual permission matrix. Do not assume approval of detailed scopes. |
| #711 deployment | Reconcile ADR with already established independent deployment direction; no new decision unless it materially departs. |
| #715 Sonar | Operator credential intervention; distinguish stale/unavailable evidence from passing evidence. Report exact required action. |
| Doc Kitty | Finish bounded 0.8.0 scope and real Wayfinder qualification; report actual operator-only blockers. |
| Open-Packs | Continue intellectual recovery and representative I-1 artefacts; preserve authorial meaning and refer actual normative changes. |
| Wayfinder | Maintain current domain/contract descriptions, source provenance and open decisions; record commission routinely. |
| D-C / values and Creeds | Prioritise substantive domain design and worked examples; do not block I-1 unnecessarily. |
| Integration preparation | Generated-client and contract preparation, no premature Core changes or cutover. |

These dispositions preserve approved decisions and distinguish recommendations from new reserved authorisations. Publication remains separate.

## 6. Dispatcher operating expectations

Consolidate specialist findings before contacting the Architect. Resolve routine engineering and coordination decisions within scope. Reconcile contradictions, superseded questions and estimates. Preserve source records without requesting permission for every citation. Continue unaffected work when a genuine referral is pending.

Refer decisions that materially affect intended capabilities, semantic guarantees, security/authority, scope/priorities, real external commitments or irreversible consequences. A referral should explain the decision, why it is reserved, actual consequences, alternatives and recommendation. Do not ask again for an already settled decision unless new evidence changes its basis. Batch related non-urgent referrals. Separate operator-only credential/settings actions from architecture questions.

Report progress against outcomes: what capability works, what evidence supports it, what remains, what is genuinely blocked, and what decision is needed. Distinguish reported results from independently reproduced evidence. Do not create another reporting bureaucracy to comply with this debrief.

## 7. What to chase

Chase a coherent, useful Charter with actual intellectual material, meaningful applicability and actor discretion, standalone consumer demonstrations, and an evolutionary design ready for a later integration commitment. Chase recovery of intellectual fidelity in Open-Packs, useful Doc Kitty capabilities, and architectural clarity in Wayfinder. Do not chase compatibility with hypothetical consumers, PR counts, RC numbering or perfect historical preservation as ends in themselves.

The desired collaboration remains: establish intent and expectations, delegate pursuit, call the Architect when a consequential decision is needed. Exercise the judgement we commissioned you to exercise.

Basis: Architect's 12 December 14:22 CET clarification, earlier D1–D10 and I-1 authorisations, WTF debrief (12:49 UTC), subsequent E2/E8 reports. No independent reproduction of CI, branch contents or estimates was performed for this debrief. Prepared for relay, not dispatched.
