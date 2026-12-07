"""Read-only probe for WP1b: exercises the #7300 containment refusal's named recoveries and --abort. Scratch only."""
from __future__ import annotations
import os, subprocess
from pathlib import Path
import pytest
from tests.terminus.conftest import build_coord_mission, run_terminus
from tests.terminus import test_7300_pre_landing_foreign_commit as t

OUT = Path(os.environ["PROBE_OUT"])

def _refs_containing(mission, sha):
    return subprocess.run(["git", "-C", str(mission.repo), "for-each-ref", "--contains", sha, "--format=%(refname)"], capture_output=True, text=True).stdout.split()

def _all_refs(mission):
    return subprocess.run(["git", "-C", str(mission.repo), "for-each-ref", "--format=%(refname) %(objectname:short)"], capture_output=True, text=True).stdout

def _setup(tmp_path, mid8):
    mission = build_coord_mission(tmp_path, wps=("WP01",), mid8=mid8)
    rel = f"kitty-specs/{mission.slug}/tasks/WP01-work.md"
    original = t._show(mission, mission.coord_branch, rel) or ""
    t._amend_on_target(mission, rel, original + "\namended on the target\n", date="2026-06-01T00:00:00+00:00")
    first = t._run(mission, rel=rel, content=original + "\nfrom another checkout 7935\n", date="2001-01-01T00:00:00+00:00")
    injected = (mission.repo / t._INJECTED_SHA_FILE).read_text().strip()
    return mission, rel, original, first, injected

def _dump(name, mission, injected, *steps):
    lines = []
    for label, res in steps:
        lines.append(f"=== {label}: exit {res.returncode}\n--- stdout\n{res.stdout}\n--- stderr\n{res.stderr[-3000:]}\n")
    lines.append(f"=== refs containing injected {injected[:12]}: {_refs_containing(mission, injected)}\n")
    lines.append(f"=== injected object still exists: {subprocess.run(['git','-C',str(mission.repo),'cat-file','-t',injected],capture_output=True,text=True).stdout.strip()}\n")
    lines.append("=== all refs\n" + _all_refs(mission))
    wt = subprocess.run(["git", "-C", str(mission.repo), "worktree", "list"], capture_output=True, text=True).stdout
    lines.append("=== worktrees\n" + wt)
    (OUT / f"{name}.txt").write_text("\n".join(lines))

def test_s1_land_by_hand_merge(tmp_path):
    mission, rel, original, first, injected = _setup(tmp_path, "01MPRB01")
    t._amend_on_target(mission, rel, original + "\namended on the target\n\nfrom another checkout 7935\n", date="2026-12-07T00:00:00+00:00")
    again = t._run(mission, rel=rel, content="", resume=True)
    _dump("s1", mission, injected, ("first", first), ("resume after hand merge on target", again))

def test_s2_revert_on_coord(tmp_path):
    mission, rel, original, first, injected = _setup(tmp_path, "01MPRB02")
    wt = mission.repo / ".worktrees" / f"{mission.slug}-coord"
    rv = subprocess.run(["git", "-C", str(wt), "revert", "--no-edit", injected], capture_output=True, text=True, env=t.cli_env(mission.home))
    again = t._run(mission, rel=rel, content="", resume=True)
    _dump("s2", mission, injected, ("first", first), ("git revert on coord", rv), ("resume after revert", again))

def test_s3_abort_after_refusal(tmp_path):
    mission, rel, original, first, injected = _setup(tmp_path, "01MPRB03")
    ab = run_terminus(mission, ["consolidate", "--abort", "--mission", mission.slug])
    _dump("s3", mission, injected, ("first", first), ("abort straight after refusal", ab))

def test_s4_hand_commit_on_target_then_abort(tmp_path):
    mission, rel, original, first, injected = _setup(tmp_path, "01MPRB04")
    t._amend_on_target(mission, rel, original + "\namended on the target\n\nfrom another checkout 7935\n", date="2026-12-07T00:00:00+00:00")
    ab = run_terminus(mission, ["consolidate", "--abort", "--mission", mission.slug])
    _dump("s4", mission, injected, ("first", first), ("abort after hand commit on target", ab))

def test_s5_target_copy_byte_identical_to_coord(tmp_path):
    mission, rel, original, first, injected = _setup(tmp_path, "01MPRB05")
    t._amend_on_target(mission, rel, original + "\nfrom another checkout 7935\n", date="2026-12-07T00:00:00+00:00")
    again = t._run(mission, rel=rel, content="", resume=True)
    _dump("s5", mission, injected, ("first", first), ("resume after target made identical to coord copy", again))
