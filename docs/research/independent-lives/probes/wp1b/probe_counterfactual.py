"""Counterfactual probe (test s6, outputs s6*): the s4 scenario in probe_d1d2.py (hand commit on target, then abort), but with the #7956-review 'clear the landed ref on containment refusal' step disabled in the first run only."""
from __future__ import annotations
from tests.terminus.conftest import run_terminus
from tests.terminus import test_7300_pre_landing_foreign_commit as t
import probe_d1d2 as p

PATCH = """
import specify_cli.consolidation.phase_teardown as _pt
_pt._refuse_unlanded_pre_landing_commits_clearing_landed_ref = _pt._refuse_unlanded_pre_landing_commits
"""

def test_s6_counterfactual_no_clear(tmp_path, monkeypatch):
    monkeypatch.setattr(t, "_INJECTION_DRIVER", PATCH + t._INJECTION_DRIVER)
    mission, rel, original, first, injected = p._setup(tmp_path, "01MPRB06")
    before = p._refs_containing(mission, injected)
    t._amend_on_target(mission, rel, original + "\namended on the target\n\nfrom another checkout 7935\n", date="2026-12-07T00:00:00+00:00")
    ab = run_terminus(mission, ["consolidate", "--abort", "--mission", mission.slug])
    (p.OUT / "s6_before.txt").write_text(f"first exit {first.returncode}; refs containing injected after first run: {before}\n")
    p._dump("s6", mission, injected, ("first", first), ("abort after hand commit on target (landed-ref clear disabled in first run)", ab))
