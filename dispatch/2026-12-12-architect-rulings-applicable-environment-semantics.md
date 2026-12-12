---
title: "Architect's rulings: applicable-environment semantics (Operation Enlightened Kitty)"
description: "Verbatim record of the Architect's 12 December 2026 rulings D1 to D4 on conditional obligations, environmental information, undetermined applicability and adoption."
doc_status: draft
updated: 2026-12-12
---

# Architect's rulings: applicable-environment semantics

Recorded verbatim by the dispatcher (DISPATCHER::Wayfinder) as received on 2026-12-12. The text is the Architect's, given after decision support from K4::Navigator.

Operation: Enlightened Kitty
Date: 12 December 2026
Authority: Architect, following decision support from K4::Navigator

## D1 — Conditional obligations

Approved.

Applicability conditions may define the scope of binding obligations.

Distinguish:

- An applicable obligation.
- An inapplicable obligation.
- An obligation whose applicability remains undetermined.
- An authorised exception to an applicable obligation.
- Unauthorised circumvention.

Inapplicability is not an exemption.

Providing accurate information about the current environment does not inherently constitute an attempt to relax governance.

## D2 — Environmental information

Approved.

Combine established and operational environmental information.

Distinguish:

- Refinement of established information.
- Contradiction.
- Unauthorised alteration of established facts or constraints.

Do not impose a universal rule that requester-supplied information may only tighten applicability.

The concrete mechanism for protecting established information remains open. Protected and releasable facets are candidate mechanisms, not approved architectural requirements.

## D3 — Undetermined applicability

Approved.

Preserve uncertainty explicitly.

Do not silently discard potentially applicable obligations when information is insufficient.

Equally, do not automatically treat undetermined applicability as established applicability.

Provide sufficient information for actors to resolve uncertainty or refer decisions where necessary.

Charter remains deterministic. Actor judgement remains external to the service.

## D4 — Adoption and operational applicability

Approved.

Separate established adoption from operational applicability.

An adopted artefact may remain part of an established Charter without pertaining to every activity.

Changing activities need not change the activation.

Use the COBOL analysis, Java implementation and book-writing scenario to demonstrate this distinction.

## Consequences

These rulings establish the semantic direction for E1 D1–D4 and E2-1/E2-2.

Update the relevant Wayfinder problem-domain descriptions, semantic collaboration contracts and candidate solution designs accordingly.

Proceed with implementation preparation.

Do not interpret these rulings as approval of a particular schema, facet grammar, migration mechanism or API change.

Prioritise a coherent applicable-environment increment for possible inclusion in rc.4, as previously instructed.
