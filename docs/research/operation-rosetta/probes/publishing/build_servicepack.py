#!/usr/bin/env python3
"""Generate 'meridian-press-svc': the same publishing organisation written to the
shapes spec-kitty-charter publishes (contracts/packs/schemas @ acb4b140b).
It reuses the directive/tactic/procedure/styleguide files of the CLI-shaped pack.

Usage: python3 build_servicepack.py <cli-pack-dir> <dest-dir>
"""
import shutil
import sys
import textwrap
from pathlib import Path

src, dest = Path(sys.argv[1]), Path(sys.argv[2])


def w(rel: str, body: str) -> None:
    p = dest / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(body).lstrip("\n"))


for d in ("directives", "tactics", "procedures", "styleguides", "agent_profiles"):
    shutil.copytree(src / d, dest / d, dirs_exist_ok=True)
shutil.copytree(src / "missions" / "book-publication" / "templates",
                dest / "missions" / "book-publication" / "templates", dirs_exist_ok=True)

# --- reshape the three kinds whose service schema differs from the CLI's
import re
for f in (dest / "agent_profiles").glob("*.agent.yaml"):
    f.write_text(re.sub(r"roles: \[(.+)\]", r"role: \1", f.read_text()))
for f in (dest / "procedures").glob("*.procedure.yaml"):
    f.write_text(f.read_text().replace("\nname:", "\ntitle:").replace("\npurpose:", "\ndescription:"))
for f in (dest / "styleguides").glob("*.styleguide.yaml"):
    t = re.sub(r"(?m)^  - (.+)$", lambda m: f"  - name: {m.group(1).split(' ')[0].strip('.,;')} rule\n    description: \"{m.group(1)}\"", f.read_text())
    f.write_text(t)

w("pack.yaml", """
pack_id: 01M9PVBK1SH1NGPR0BE0000001
pack_version: 0.1.0
name: meridian-press-svc
pack_level: org
pack_drg: drg/fragment.yaml
mutability_policy: policy.yaml
""")

# Item 5: integrity restriction, in the service's contract (ADR-0012/0063)
w("policy.yaml", """
schema_version: 1
kind_defaults:
  directive: extendable
artifacts:
  directive:LIBEL_REVIEW_BEFORE_PUBLICATION: locked
  directive:RIGHTS_CLEARANCE_REQUIRED: locked
  procedure:libel-read: locked
role_pins:
  legal-reviewer: legal-reviewer-lena
""")

# Item 4: required floor = must-have items of a governing preset (ADR-0031)
w("presets/meridian-default.yaml", """
schema_version: "1.0"
id: meridian-default
description: Meridian Press default with the organisation's required floor.
activated_directives:
  - id: LIBEL_REVIEW_BEFORE_PUBLICATION
    must_have: true
  - id: RIGHTS_CLEARANCE_REQUIRED
    must_have: true
  - id: HOUSE_STYLE_CONSISTENCY
  - id: PRESERVE_AUTHOR_VOICE
  - id: RECONCILE_STYLE_AND_VOICE
activated_procedures:
  - id: libel-read
    must_have: true
activated_agent_profiles:
  - id: legal-reviewer-lena
    must_have: true
activated_glossaries:
  - id: legal
    must_have: true
  - id: editorial
activated_mission_types:
  - id: book-publication
  - id: journal-issue
""")

# Item 7: two glossary contexts (ADR-0049) defining the same surface forms
def glossary(gid, name, desc, terms):
    body = [f'schema_version: "1.0"', f"id: {gid}", f"name: {name}", f"description: {desc}", "terms:"]
    for tid, definition in terms:
        body += [f"  - id: {tid}", f"    name: {tid}", f"    definition: {definition}", "    status: active"]
    (dest / "glossaries").mkdir(parents=True, exist_ok=True)
    (dest / "glossaries" / f"{gid}.glossary.yaml").write_text("\n".join(body) + "\n")


glossary("editorial", "Editorial lexicon", "Terms as editorial and production staff use them.", [
    ("proof", "A typeset copy of the text circulated for correction before printing."),
    ("release", "Passing the final files to the printer or distributor."),
    ("clearance", "Editorial sign-off that a stage is complete."),
    ("embargo", "A date before which reviewers and media may not publish coverage."),
])
glossary("legal", "Legal lexicon", "Terms as the legal reviewer and contracts staff use them.", [
    ("proof", "Evidence that would establish the truth of a factual allegation."),
    ("release", "A signed document waiving claims or granting use of a likeness or story."),
    ("clearance", "Recorded permission from a rights holder, or a written legal statement that a text may be published."),
    ("embargo", "A contractual or court-ordered prohibition on disclosure."),
])

# Item 6/9: guard + lifecycle (ADR-0050/0054).  A publishing guard has to be an
# executable asset: the closed builtin list is software work-package checks only.
w("assets/libel-cleared.sh", """
#!/bin/sh
# guard/1: exit 0 pass, 1 fail, 2 could not evaluate
test -s libel-read-report.md
""")
w("assets/libel-cleared.sh.asset.yaml", """
id: libel-cleared
mime: text/x-shellscript
path: libel-cleared.sh
title: Libel clearance check
""")
w("guards/libel-cleared.guard.yaml", """
schema_version: '1.0'
id: libel-cleared
title: A signed libel-read report exists
description: The legal reviewer's libel-read report is present; publication may not proceed without it.
interface: guard/1
implemented_by: asset:libel-cleared
on_indeterminate: block
""")
w("lifecycles/manuscript.lifecycle.yaml", """
schema_version: '1.0'
id: manuscript
title: Manuscript
description: The states one manuscript moves through at Meridian Press.
initial: submitted
states:
  - {id: submitted, title: Submitted}
  - {id: accepted, title: Accepted}
  - {id: in-edit, title: In edit}
  - {id: legal-hold, title: Legal hold}
  - {id: cleared, title: Cleared for press}
  - {id: published, title: Published, terminal: true}
  - {id: declined, title: Declined, terminal: true}
transitions:
  - {from: submitted, to: accepted, event: acquire}
  - {from: submitted, to: declined, event: decline}
  - {from: accepted, to: in-edit, event: start_edit}
  - {from: in-edit, to: legal-hold, event: raise_libel_query}
  - {from: legal-hold, to: in-edit, event: resolve_libel_query}
  - from: in-edit
    to: cleared
    event: clear
    guard:
      - ref: libel-cleared
  - {from: cleared, to: published, event: publish}
""")

STEPS = [
    ("assess", "Manuscript assessment", "acquisitions-editor"),
    ("contract", "Author contract", "acquisitions-editor"),
    ("copyedit", "Copy-edit", "copy-editor"),
    ("legal-read", "Libel read and rights clearance", "legal-reviewer"),
    ("produce", "Production", "production-manager"),
    ("publish", "Publication", "marketing-lead"),
]
mt = ["schema_version: '1.0'", "id: book-publication", "title: 'Book: acquisition to publication'",
      "description: Take one book from manuscript assessment to publication.",
      "expected_output_artifacts:",
      "  - {artifact_key: output.libel-read-report, artifact_class: evidence, path_pattern: libel-read-report.md}",
      "steps:"]
for sid, title, role in STEPS:
    mt += [f"  - id: {sid}", f"    title: {title}", f"    role: {role}", f"    prompt_path: steps/{sid}.prompt.md"]
    if sid == "assess":
        mt += ["    expected_output_artifacts:",
               "      - {artifact_key: input.assessment, artifact_class: input, path_pattern: spec.md, blocking: true, template_path: templates/manuscript-assessment-template.md}"]
    if sid == "copyedit":
        mt += ["    substeps:", "      - id: weigh-style-and-voice",
               "        description: Weigh house style against the author's voice",
               "        delegates_to: {kind: directive, candidates: [HOUSE_STYLE_CONSISTENCY, PRESERVE_AUTHOR_VOICE, RECONCILE_STYLE_AND_VOICE]}"]
    if sid == "legal-read":
        mt += ["    expected_output_artifacts:",
               "      - {artifact_key: output.libel-read-report.legal, artifact_class: evidence, path_pattern: libel-read-report.md, blocking: true}",
               "    substeps:", "      - id: libel-read", "        description: Perform the libel read",
               "        delegates_to: {kind: procedure, candidates: [libel-read, rights-clearance]}"]
    if sid == "produce":
        mt += ["    expected_input_artifacts:",
               "      - {artifact_key: output.libel-read-report.legal, path_pattern: libel-read-report.md, blocking: true}"]
    (dest / "missions" / "book-publication" / "steps").mkdir(parents=True, exist_ok=True)
    (dest / "missions" / "book-publication" / "steps" / f"{sid}.prompt.md").write_text(f"# {title}\n\n## What to do\n\n1. Do the {title.lower()} work.\n")
(dest / "missions" / "book-publication" / "book-publication.mission-type.yaml").write_text("\n".join(mt) + "\n")

frag = """
nodes:
  - {id: HOUSE_STYLE_CONSISTENCY, kind: directives, body_path: directives/house-style-consistency.directive.yaml}
  - {id: PRESERVE_AUTHOR_VOICE, kind: directives, body_path: directives/preserve-author-voice.directive.yaml}
  - {id: RECONCILE_STYLE_AND_VOICE, kind: directives, body_path: directives/reconcile-style-and-voice.directive.yaml}
  - {id: book-publication/copyedit, kind: actions}
  - {id: book-publication/legal-read, kind: actions}
edges:
  - source: directive:HOUSE_STYLE_CONSISTENCY
    target: directive:PRESERVE_AUTHOR_VOICE
    relation: tension
    reason: Uniform style and an author's deliberate idiosyncrasy compete on the same copy-editing decision; both stay valid.
  - {source: directive:RECONCILE_STYLE_AND_VOICE, target: directive:HOUSE_STYLE_CONSISTENCY, relation: reconciles_tension}
  - {source: directive:RECONCILE_STYLE_AND_VOICE, target: directive:PRESERVE_AUTHOR_VOICE, relation: reconciles_tension}
  - {source: action:book-publication/copyedit, target: directive:HOUSE_STYLE_CONSISTENCY, relation: scope}
  - {source: action:book-publication/copyedit, target: directive:PRESERVE_AUTHOR_VOICE, relation: scope}
  - {source: action:book-publication/copyedit, target: glossary_context:editorial, relation: vocabulary}
  - {source: action:book-publication/copyedit, target: term:editorial/proof, relation: vocabulary}
  - {source: action:book-publication/legal-read, target: directive:LIBEL_REVIEW_BEFORE_PUBLICATION, relation: scope}
  - {source: action:book-publication/legal-read, target: term:legal/proof, relation: vocabulary}
"""
w("drg/fragment.yaml", frag)
print("wrote", sum(1 for _ in dest.rglob("*") if _.is_file()), "files under", dest)
