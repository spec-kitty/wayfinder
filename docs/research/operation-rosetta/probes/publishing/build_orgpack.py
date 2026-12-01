#!/usr/bin/env python3
"""Generate the fictional 'Meridian Press' org Charter Pack (CLI/Core shape).

Usage: python3 build_orgpack.py <dest-dir>
Everything is written under <dest-dir>; nothing else is touched.
"""
import sys
import textwrap
from pathlib import Path

dest = Path(sys.argv[1])


def w(rel: str, body: str) -> None:
    p = dest / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(body).lstrip("\n"))


# ---------------------------------------------------------------- descriptor
w("pack.yaml", """
pack_id: 01M9PVBL1SH1NGPR0BE0000001
pack_version: 0.1.0
name: meridian-press
pack_level: org
pack_drg: drg/fragment.yaml
""")
# ---------------------------------------------------------------- org charter
w("org-charter.yaml", """
schema_version: "2"
org_name: meridian-press
required_directives:
  - LIBEL_REVIEW_BEFORE_PUBLICATION
  - RIGHTS_CLEARANCE_REQUIRED
required_tactics: []
required_paradigms: []
required_styleguides: []
required_toolguides: []
required_procedures:
  - libel-read
required_agent_profiles:
  - legal-reviewer-lena
required_mission_step_contracts: []
required_glossary_packs:
  - legal-lexicon
governance_policies: []
activations: []
""")

# ---------------------------------------------------------------- directives
w("directives/libel-review-before-publication.directive.yaml", """
schema_version: "1.0"
id: LIBEL_REVIEW_BEFORE_PUBLICATION
title: Libel review before publication
intent: |
  No title, article or issue is released to the printer or to any public channel
  before a qualified legal reviewer has read it for defamation and recorded a
  written clearance. This is a legal obligation of the press, not an editorial
  preference: schedule pressure, commercial opportunity and editorial conviction
  never displace it.
enforcement: required
scope: Every manuscript, article, cover copy and marketing excerpt that names or identifies a living person or an organisation.
integrity_rules:
  - A libel read is performed by the legal reviewer role, never by the editor who acquired or edited the text.
  - Publication does not proceed while a libel query is open.
validation_criteria:
  - A signed libel-read report exists and post-dates the last substantive text change.
""")
w("directives/rights-clearance-required.directive.yaml", """
schema_version: "1.0"
id: RIGHTS_CLEARANCE_REQUIRED
title: Rights clearance required for third-party material
intent: |
  Every quotation beyond fair dealing, every image, table, epigraph and lyric
  owned by a third party carries a recorded permission (clearance) before the
  text goes to typesetting.
enforcement: required
scope: All third-party material in any Meridian Press publication.
""")
w("directives/house-style-consistency.directive.yaml", """
schema_version: "1.0"
id: HOUSE_STYLE_CONSISTENCY
title: House style consistency
intent: |
  Readers of the list should meet one consistent house style: spelling,
  punctuation, capitalisation, numerals and citation form follow the Meridian
  house styleguide across every title and issue.
enforcement: lenient-adherence
scope: Copy-editing and proofreading of every title and issue.
explicit_allowances:
  - A deliberate departure the author has confirmed, recorded on the title's style sheet.
""")
w("directives/preserve-author-voice.directive.yaml", """
schema_version: "1.0"
id: PRESERVE_AUTHOR_VOICE
title: Preserve the author's voice
intent: |
  The author's diction, rhythm and deliberate idiosyncrasy are the work. An
  editor changes them only with the author's agreement; a change made silently
  for uniformity is a defect.
enforcement: lenient-adherence
scope: Developmental editing, copy-editing and proofreading.
explicit_allowances:
  - Mechanical house-style changes (spelling variant, numerals, citation form) need no author agreement.
""")
w("directives/reconcile-style-and-voice.directive.yaml", """
schema_version: "1.0"
id: RECONCILE_STYLE_AND_VOICE
title: Reconciling house style and author voice
intent: |
  House style consistency and preservation of author voice are both valid and
  both active; they compete on the same copy-editing decision. Mechanical
  matters (spelling variant, numerals, citation form) follow house style.
  Matters of diction, rhythm, dialect and deliberate non-standard usage follow
  the author. Where a change is in doubt the editor raises an author query and
  records the decision on the style sheet rather than changing silently.
enforcement: lenient-adherence
scope: Any copy-editing decision where HOUSE_STYLE_CONSISTENCY and PRESERVE_AUTHOR_VOICE point in different directions.
explicit_allowances:
  - For a mechanical item the editor applies house style without a written trade-off.
""")
w("directives/embargo-discipline.directive.yaml", """
schema_version: "1.0"
id: EMBARGO_DISCIPLINE
title: Embargo discipline
intent: |
  Review copies, press releases and journal articles under embargo are not
  disclosed before the embargo date. Optional guidance: a project activates it
  when it handles embargoed material.
enforcement: advisory
""")

# ---------------------------------------------------------------- tactics
w("tactics/query-dont-rewrite.tactic.yaml", """
schema_version: "1.0"
id: query-dont-rewrite
name: Query, don't rewrite
purpose: Use when a passage seems wrong but may be intentional; protects the author's voice.
steps:
  - title: Mark the passage
    description: Flag the passage without altering it.
  - title: Raise an author query
    description: State what puzzled you and offer at most one suggested alternative.
  - title: Record the answer
    description: Enter the author's decision on the style sheet.
""")
w("tactics/mechanical-style-pass.tactic.yaml", """
schema_version: "1.0"
id: mechanical-style-pass
name: Mechanical style pass
purpose: Use to bring spelling, numerals, punctuation and citations into house style in one bounded pass.
steps:
  - title: Apply the house style sheet
    description: Change only items the styleguide lists as mechanical.
  - title: Log exceptions
    description: Record every deliberate departure on the title's style sheet.
""")

# ---------------------------------------------------------------- procedures
w("procedures/libel-read.procedure.yaml", """
schema_version: "1.0"
id: libel-read
name: Libel read
purpose: Establish, before publication, whether the text exposes the press to a defamation claim.
entry_condition: The text is editorially final (after copy-edit, before release to the printer).
exit_condition: A signed libel-read report records clearance, or lists required changes that have been made and re-read.
steps:
  - title: Identify identifiable persons and organisations
  - title: Classify each statement as fact, opinion or allegation
  - title: Check the evidence held for each factual allegation
  - title: Record queries and required changes
  - title: Sign the libel-read report
""")
w("procedures/rights-clearance.procedure.yaml", """
schema_version: "1.0"
id: rights-clearance
name: Rights clearance
purpose: Obtain and record permission for every item of third-party material.
entry_condition: A manuscript is accepted for publication.
exit_condition: Every item on the permissions log is cleared, replaced or removed.
steps:
  - title: Build the permissions log
  - title: Request permission from each rights holder
  - title: File each grant using the rights clearance form
  - title: Escalate refusals to the acquisitions editor
""")
w("procedures/manuscript-assessment.procedure.yaml", """
schema_version: "1.0"
id: manuscript-assessment
name: Manuscript assessment
purpose: Decide whether to acquire a submitted manuscript.
entry_condition: A complete manuscript or proposal has been submitted.
exit_condition: A manuscript assessment is filed with a recommendation to acquire, revise and resubmit, or decline.
steps:
  - title: Read for editorial quality
  - title: Assess fit with the list and commercial viability
  - title: Note schedule and legal risks
  - title: Write the assessment using the manuscript assessment template
""")

# ---------------------------------------------------------------- styleguide
w("styleguides/meridian-house-style.styleguide.yaml", """
schema_version: "1.0"
id: meridian-house-style
title: Meridian Press house style
scope: docs
principles:
  - British spelling with -ize endings.
  - Numbers one to ninety-nine spelled out in running text.
  - Single quotation marks, double within single.
  - Author-date citations in journals; notes and bibliography in books.
applies_to_languages: []
""")

# ---------------------------------------------------------------- profiles
def profile(pid, name, role, purpose, focus, avoid, success, directives):
    refs = "\n".join(
        f"  - code: {c}\n    name: {n}\n    rationale: {r}" for c, n, r in directives
    )
    w(f"agent_profiles/{pid}.agent.yaml", f"""
schema-version: "1.0"
profile-id: {pid}
name: {name}
roles: [{role}]
purpose: {purpose}
specialization:
  primary-focus: {focus}
  avoidance-boundary: {avoid}
  success-definition: {success}
directive-references:
{refs}
""")


profile("acquisitions-editor-ada", "Acquisitions Editor Ada", "acquisitions-editor",
        "Find and champion books worth publishing and build the list.",
        "Editorial quality and fit with the list",
        "Does not give legal clearance and does not set the production schedule",
        "A list the press is proud of and can sell",
        [("PRESERVE_AUTHOR_VOICE", "Preserve the author's voice", "The author relationship is hers to protect")])
profile("copy-editor-cole", "Copy Editor Cole", "copy-editor",
        "Make the text correct, consistent and clear without making it someone else's.",
        "Accuracy, consistency and clarity of the text",
        "Does not rewrite for taste and does not decide legal questions",
        "A clean text the author still recognises as their own",
        [("HOUSE_STYLE_CONSISTENCY", "House style consistency", "Consistency is the copy-editor's craft"),
         ("PRESERVE_AUTHOR_VOICE", "Preserve the author's voice", "The text belongs to the author"),
         ("RECONCILE_STYLE_AND_VOICE", "Reconciling house style and author voice", "Says how to weigh the two")])
profile("legal-reviewer-lena", "Legal Reviewer Lena", "legal-reviewer",
        "Protect the press and its authors from defamation and rights claims.",
        "Libel, privacy and rights clearance",
        "Does not weigh commercial or schedule arguments against a legal obligation",
        "Nothing is published that the press cannot defend",
        [("LIBEL_REVIEW_BEFORE_PUBLICATION", "Libel review before publication", "Her core duty"),
         ("RIGHTS_CLEARANCE_REQUIRED", "Rights clearance required", "Her core duty")])
profile("production-manager-pax", "Production Manager Pax", "production-manager",
        "Deliver finished books and issues on schedule and on budget.",
        "Schedule, cost and manufacturing quality",
        "Does not change text content",
        "Publication date met with no reprint for error",
        [("RIGHTS_CLEARANCE_REQUIRED", "Rights clearance required", "Typesetting waits for clearance")])
profile("marketing-lead-mira", "Marketing Lead Mira", "marketing-lead",
        "Bring each title to its readers and make it commercially viable.",
        "Positioning, publicity and sales",
        "Does not release embargoed material early and does not quote uncleared text",
        "The title reaches its audience and earns out",
        [("EMBARGO_DISCIPLINE", "Embargo discipline", "Publicity runs on embargoes")])

# ---------------------------------------------------------------- lexicons (CLI shape)
w("glossary_packs/editorial-lexicon.glossary-pack.yaml", """
id: editorial-lexicon
provenance: org
description: Terms as editorial and production staff of Meridian Press use them.
terms:
  - surface: proof
    definition: A typeset copy of the text circulated for correction before printing (first proofs, revised proofs).
    confidence: 0.95
    status: active
  - surface: release
    definition: Passing the final files to the printer or distributor ("release to press").
    confidence: 0.9
    status: active
  - surface: clearance
    definition: Editorial sign-off that a stage is complete and the text may move to the next stage.
    confidence: 0.85
    status: active
  - surface: embargo
    definition: A date before which reviewers and media may not publish coverage of a title.
    confidence: 0.9
    status: active
""")
w("glossary_packs/legal-lexicon.glossary-pack.yaml", """
id: legal-lexicon
provenance: org
description: Terms as the legal reviewer and contracts staff of Meridian Press use them.
terms:
  - surface: proof
    definition: Evidence the press holds that would establish the truth of a factual allegation in a defamation claim.
    confidence: 0.95
    status: active
  - surface: release
    definition: A signed document in which a person waives claims or grants use of their likeness, words or story.
    confidence: 0.95
    status: active
  - surface: clearance
    definition: Recorded permission from a rights holder to reproduce third-party material, or a legal reviewer's written statement that a text may be published.
    confidence: 0.95
    status: active
  - surface: embargo
    definition: A contractual or court-ordered prohibition on disclosure, breach of which has legal consequences; in journals also the period before an article may be made open access.
    confidence: 0.9
    status: active
""")

# ---------------------------------------------------------------- templates
w("missions/book-publication/templates/manuscript-assessment-template.md", """
# Manuscript assessment: [TITLE]

**Author**: [NAME]   **Assessor**: [NAME]   **Date**: [DATE]

## Editorial quality
## Fit with the list
## Commercial viability
## Schedule risks
## Legal risks (libel, rights)
## Recommendation
[acquire | revise and resubmit | decline]
""")
w("missions/book-publication/templates/rights-clearance-form.md", """
# Rights clearance form

| Item | Rights holder | Territory | Formats | Fee | Granted on | Evidence |
|---|---|---|---|---|---|---|
| [ITEM] | [HOLDER] | [TERRITORY] | [FORMATS] | [FEE] | [DATE] | [FILE] |
""")

# ---------------------------------------------------------------- mission types (CLI shape)
w("mission_types/book-publication.yaml", """
schema_version: 1
id: book-publication
display_name: "Book: acquisition to publication"
requires_substantive_spec: false
code_producing: false
action_sequence:
  - assess
  - contract
  - develop
  - copyedit
  - legal-read
  - produce
  - publish
""")
w("mission_types/journal-issue.yaml", """
schema_version: 1
id: journal-issue
display_name: "Journal issue"
requires_substantive_spec: false
code_producing: false
action_sequence:
  - call
  - peer-review
  - copyedit
  - legal-read
  - typeset
  - release
""")

w("mission_types/book-publication/governance-profile.yaml", """
id: book-publication
mission_type: book-publication
template_set: null
selected_directives:
  - RIGHTS_CLEARANCE_REQUIRED
selected_tactics: []
""")

# ---------------------------------------------------------------- mission steps (CLI org layer: mission-steps/<type>/<step>/)
BOOK = [
    ("assess", "Manuscript assessment", "acquisitions-editor-ada", ("spec", "manuscript-assessment-template.md"),
     "Assess the manuscript for editorial quality, fit with the list and commercial viability. Fill the manuscript assessment (spec.md)."),
    ("contract", "Author contract", "acquisitions-editor-ada", None,
     "Agree and sign the author contract. Record the signed contract reference."),
    ("develop", "Developmental edit", "acquisitions-editor-ada", None,
     "Work with the author on structure and substance."),
    ("copyedit", "Copy-edit", "copy-editor-cole", None,
     "Copy-edit the accepted manuscript. HOUSE_STYLE_CONSISTENCY and PRESERVE_AUTHOR_VOICE both apply and are in tension; RECONCILE_STYLE_AND_VOICE says how to weigh them. Here 'proof' means a typeset copy for correction (editorial-lexicon)."),
    ("legal-read", "Libel read and rights clearance", "legal-reviewer-lena", None,
     "Perform the libel read (procedure libel-read) and confirm rights clearance. Here 'proof' means evidence of truth and 'release' means a signed waiver (legal-lexicon). Publication must not proceed without written clearance."),
    ("produce", "Production", "production-manager-pax", None,
     "Typeset, circulate proofs, and print to schedule."),
    ("publish", "Publication", "marketing-lead-mira", None,
     "Release the title and run the launch, respecting any embargo."),
]
JOURNAL = [
    ("call", "Call for papers", "acquisitions-editor-ada", ("spec", "manuscript-assessment-template.md"), "Issue the call and collect submissions."),
    ("peer-review", "Peer review", "acquisitions-editor-ada", None, "Run double-blind peer review and record decisions."),
    ("copyedit", "Copy-edit", "copy-editor-cole", None, "Copy-edit accepted articles to journal style."),
    ("legal-read", "Libel read", "legal-reviewer-lena", None, "Libel read of every accepted article."),
    ("typeset", "Typesetting", "production-manager-pax", None, "Typeset and paginate the issue."),
    ("release", "Issue release", "marketing-lead-mira", None, "Release the issue; here 'release' means making the issue public, and 'embargo' the open-access delay."),
]
for mtype, steps in (("book-publication", BOOK), ("journal-issue", JOURNAL)):
    for idx, (sid, title, prof, tmpl, text) in enumerate(steps):
        t = f"template:\n  artifact_key: {tmpl[0]}\n  template_file: {tmpl[1]}\n" if tmpl else ""
        (dest / "mission-steps" / mtype / sid).mkdir(parents=True, exist_ok=True)
        (dest / "mission-steps" / mtype / sid / "step.yaml").write_text(
            f"id: {sid}\ndisplay_name: \"{title}\"\nstep_type: agent\nprompt_template: prompt.md\n"
            f"agent_profile: {prof}\nguidance: null\ndelegates_to: []\ndepends_on: []\n"
            f"sequence_index: {idx}\nin_action_sequence: true\n{t}")
        (dest / "mission-steps" / mtype / sid / "prompt.md").write_text(f"# {title}\n\n{text}\n")
w("missions/journal-issue/templates/manuscript-assessment-template.md", "# Submission assessment: [TITLE]\n")

# Org-pack runtime shape for journal-issue (attempt to make an org-only mission type runnable)
w("missions/journal-issue/mission-runtime.yaml", """
mission:
  key: journal-issue
  name: Journal issue
  version: "0.1.0"
steps:
  - {id: call, title: Call for papers, agent-profile: acquisitions-editor-ada}
  - {id: peer-review, title: Peer review, depends_on: [call], agent-profile: acquisitions-editor-ada}
  - {id: copyedit, title: Copy-edit, depends_on: [peer-review], agent-profile: copy-editor-cole}
  - {id: legal-read, title: Libel read, depends_on: [copyedit], agent-profile: legal-reviewer-lena}
  - {id: typeset, title: Typesetting, depends_on: [legal-read], agent-profile: production-manager-pax}
  - {id: release, title: Issue release, depends_on: [typeset], agent-profile: marketing-lead-mira}
  - {id: retrospective, title: Retrospective marker, depends_on: [release]}
""")
# ---------------------------------------------------------------- presets
w("presets/meridian-default.yaml", """
name: meridian-default
description: Meridian Press default; both publishing mission types and the editorial guidance.
mission_type_activations:
  - book-publication
  - journal-issue
activated_directives:
  - LIBEL_REVIEW_BEFORE_PUBLICATION
  - RIGHTS_CLEARANCE_REQUIRED
  - HOUSE_STYLE_CONSISTENCY
  - PRESERVE_AUTHOR_VOICE
  - RECONCILE_STYLE_AND_VOICE
""")

# ---------------------------------------------------------------- DRG fragment
nodes = [
    ("LIBEL_REVIEW_BEFORE_PUBLICATION", "directives", "directives/libel-review-before-publication.directive.yaml"),
    ("RIGHTS_CLEARANCE_REQUIRED", "directives", "directives/rights-clearance-required.directive.yaml"),
    ("HOUSE_STYLE_CONSISTENCY", "directives", "directives/house-style-consistency.directive.yaml"),
    ("PRESERVE_AUTHOR_VOICE", "directives", "directives/preserve-author-voice.directive.yaml"),
    ("RECONCILE_STYLE_AND_VOICE", "directives", "directives/reconcile-style-and-voice.directive.yaml"),
    ("EMBARGO_DISCIPLINE", "directives", "directives/embargo-discipline.directive.yaml"),
    ("query-dont-rewrite", "tactics", "tactics/query-dont-rewrite.tactic.yaml"),
    ("mechanical-style-pass", "tactics", "tactics/mechanical-style-pass.tactic.yaml"),
    ("libel-read", "procedures", "procedures/libel-read.procedure.yaml"),
    ("rights-clearance", "procedures", "procedures/rights-clearance.procedure.yaml"),
    ("manuscript-assessment", "procedures", "procedures/manuscript-assessment.procedure.yaml"),
    ("meridian-house-style", "styleguides", "styleguides/meridian-house-style.styleguide.yaml"),
    ("acquisitions-editor-ada", "agent_profiles", "agent_profiles/acquisitions-editor-ada.agent.yaml"),
    ("copy-editor-cole", "agent_profiles", "agent_profiles/copy-editor-cole.agent.yaml"),
    ("legal-reviewer-lena", "agent_profiles", "agent_profiles/legal-reviewer-lena.agent.yaml"),
    ("production-manager-pax", "agent_profiles", "agent_profiles/production-manager-pax.agent.yaml"),
    ("marketing-lead-mira", "agent_profiles", "agent_profiles/marketing-lead-mira.agent.yaml"),
    ("book-publication", "mission_types", "mission_types/book-publication.yaml"),
    ("journal-issue", "mission_types", "mission_types/journal-issue.yaml"),
    ("editorial-lexicon", "glossary_packs", "glossary_packs/editorial-lexicon.glossary-pack.yaml"),
    ("legal-lexicon", "glossary_packs", "glossary_packs/legal-lexicon.glossary-pack.yaml"),
    ("manuscript-assessment-template", "templates", "missions/book-publication/templates/manuscript-assessment-template.md"),
]
edges = [
    ("directive:LIBEL_REVIEW_BEFORE_PUBLICATION", "procedure:libel-read", "requires",
     "The directive is discharged only by performing the libel read."),
    ("directive:RIGHTS_CLEARANCE_REQUIRED", "procedure:rights-clearance", "requires",
     "The directive is discharged only by the clearance procedure."),
    ("directive:HOUSE_STYLE_CONSISTENCY", "styleguide:meridian-house-style", "requires",
     "The styleguide is what consistency is measured against."),
    ("directive:HOUSE_STYLE_CONSISTENCY", "tactic:mechanical-style-pass", "suggests",
     "A bounded way to apply house style."),
    ("directive:PRESERVE_AUTHOR_VOICE", "tactic:query-dont-rewrite", "suggests",
     "The usual way to protect voice."),
    ("directive:HOUSE_STYLE_CONSISTENCY", "directive:PRESERVE_AUTHOR_VOICE", "in_tension_with",
     "Uniform style and an author's deliberate idiosyncrasy compete on the same copy-editing decision; both stay valid."),
    ("directive:RECONCILE_STYLE_AND_VOICE", "directive:HOUSE_STYLE_CONSISTENCY", "reconciles_tension", None),
    ("directive:RECONCILE_STYLE_AND_VOICE", "directive:PRESERVE_AUTHOR_VOICE", "reconciles_tension", None),
    ("directive:RECONCILE_STYLE_AND_VOICE", "tactic:query-dont-rewrite", "requires",
     "The reconciliation's fallback is an author query."),
    # --- action-grain scoping for the two publishing mission types
    # REFUSED BY CLI (see report): action:<type>/<action> endpoints cannot be declared by an org pack.
    # ("action:book-publication/copyedit", "directive:HOUSE_STYLE_CONSISTENCY", "scope", None),
    # ("action:book-publication/copyedit", "directive:PRESERVE_AUTHOR_VOICE", "scope", None),
    # ("action:book-publication/copyedit", "glossary_pack:editorial-lexicon", "vocabulary", None),
    # ("action:book-publication/legal-read", "directive:LIBEL_REVIEW_BEFORE_PUBLICATION", "scope", None),
    # ("action:book-publication/legal-read", "glossary_pack:legal-lexicon", "vocabulary", None),
    # ("action:book-publication/assess", "procedure:manuscript-assessment", "scope", None),
    # ("action:book-publication/assess", "template:manuscript-assessment-template", "instantiates", None),
    # ("action:journal-issue/legal-read", "directive:LIBEL_REVIEW_BEFORE_PUBLICATION", "scope", None),
    # ("mission_type:book-publication", "action:book-publication/copyedit", "requires", None),
    # ("mission_type:book-publication", "action:book-publication/legal-read", "requires", None),
    ("mission_type:book-publication", "directive:RIGHTS_CLEARANCE_REQUIRED", "scope", None),
    ("mission_type:book-publication", "glossary_pack:editorial-lexicon", "vocabulary", None),
    ("mission_type:journal-issue", "directive:EMBARGO_DISCIPLINE", "scope", None),
]
out = ["pack_name: meridian-press", "source_kind: local_path", "source_ref: .", "layer_index: 1",
       "provenance_marker: org", "nodes:"]
for i, k, b in nodes:
    out += [f"  - id: {i}", f"    kind: {k}", f"    body_path: {b}"]
out.append("edges:")
for s, t, r, why in edges:
    out += [f"  - source: {s}", f"    target: {t}", f"    relation: {r}"]
    if why:
        out.append(f"    reason: \"{why}\"")
(dest / "drg").mkdir(parents=True, exist_ok=True)
(dest / "drg" / "fragment.yaml").write_text("\n".join(out) + "\n")
print("wrote", sum(1 for _ in dest.rglob("*") if _.is_file()), "files under", dest)
