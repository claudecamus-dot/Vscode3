"""Iteration indicator for dev lots: fix commits per feat commit, and review rounds per lot.

Usage: py scripts/indicateur_iterations.py [--depuis REV] [--derniers N] [--json]

A lot is one first-parent merge of the hub history; its commits are `parent1..parent2`
(merges of main into a branch are skipped: their range is inflated). Per lot:
  feat    - commits whose subject starts with `feat`
  fix     - commits whose subject starts with `fix` or `revert`
  ratio   - fix / feat, only for lots with at least one feat (None otherwise)
  rounds  - the `Review-rounds: N` trailer of the merge commit when present (measured),
            else None. `revue_citee` counts subjects naming a review (proxy, not a count of
            rounds: review sub-agents leave no commit).
Summary: median / p90 of the ratio, share of lots with a fix, rounds coverage.
Decision rule (set 2026-10-24): baseline = `--derniers 20` at the freeze commit; measure the 20
lots merged after it; the upstream controls are removed if the median ratio does not drop by
at least 25 %.
"""
import argparse
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_REVUE = re.compile(r"review|revue|round|adversar", re.IGNORECASE)
_ROUNDS = re.compile(r"^Review-rounds:\s*(\d+)\s*$", re.MULTILINE)
_SEP = "\x1f"
PARENTS_FUSION = 2  # a lot is a merge commit with exactly two parents


def _git(args, root=ROOT):
    """Run git and return stdout, or None on failure."""
    res = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                         encoding="utf-8", errors="replace", timeout=120, check=False)
    return res.stdout if res.returncode == 0 else None


def classer(sujet):
    """Return 'feat', 'fix' or 'autre' for a commit subject."""
    s = sujet.strip().lower()
    if s.startswith("feat"):
        return "feat"
    if s.startswith(("fix", "revert")):
        return "fix"
    return "autre"


def mesurer_lot(sujets, corps_merge=""):
    """Metrics of one lot from the subjects of its commits and the merge commit body."""
    feat = sum(1 for s in sujets if classer(s) == "feat")
    fix = sum(1 for s in sujets if classer(s) == "fix")
    m = _ROUNDS.search(corps_merge)
    return {"commits": len(sujets), "feat": feat, "fix": fix,
            "ratio": round(fix / feat, 3) if feat else None,
            "revue_citee": sum(1 for s in sujets if _REVUE.search(s)),
            "rounds": int(m.group(1)) if m else None}


def lister_lots(root=ROOT, depuis=None, derniers=None):
    """Lots (first-parent merges) as dicts, oldest last in git order; main-into merges skipped."""
    args = ["log", "--first-parent", "--merges", f"--format=%H{_SEP}%P{_SEP}%s"]
    if depuis:
        args.append(f"{depuis}..HEAD")
    if derniers:
        args.append(f"-{int(derniers) * 2}")
    sortie = _git(args, root)
    if sortie is None:
        raise RuntimeError("git log failed")
    lots = []
    for ligne in sortie.splitlines():
        sha, parents, sujet = (ligne.split(_SEP) + ["", ""])[:3]
        p = parents.split()
        if len(p) != PARENTS_FUSION or re.search(r"merge branch '(main|master)'", sujet, re.IGNORECASE):
            continue
        sujets = (_git(["log", f"{p[0]}..{p[1]}", "--no-merges", "--format=%s"], root) or "")
        corps = _git(["log", "-1", "--format=%b", sha], root) or ""
        lot = mesurer_lot([s for s in sujets.splitlines() if s], corps)
        lot.update({"merge": sha[:8], "sujet": sujet})
        lots.append(lot)
    return lots[: int(derniers)] if derniers else lots


def resume(lots):
    """Summary of a list of lots; None-valued fields when there is nothing to measure."""
    ratios = sorted(x["ratio"] for x in lots if x["ratio"] is not None)
    rounds = [x["rounds"] for x in lots if x["rounds"] is not None]
    p90 = ratios[min(len(ratios) - 1, int(0.9 * len(ratios)))] if ratios else None
    return {"lots": len(lots), "lots_avec_feat": len(ratios),
            "ratio_mediane": statistics.median(ratios) if ratios else None,
            "ratio_p90": p90,
            "part_avec_fix": round(sum(1 for x in lots if x["fix"]) / len(lots), 3)
            if lots else None,
            "rounds_renseignes": len(rounds),
            "rounds_moyenne": round(statistics.mean(rounds), 2) if rounds else None}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--depuis", help="only lots merged after this revision")
    ap.add_argument("--derniers", type=int, help="only the N most recent lots")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        lots = lister_lots(depuis=a.depuis, derniers=a.derniers)
    except (RuntimeError, subprocess.TimeoutExpired) as exc:
        print(f"indicateur_iterations: {exc}", file=sys.stderr)
        return 2
    res = resume(lots)
    if a.json:
        print(json.dumps({"resume": res, "lots": lots}, ensure_ascii=False, indent=1))
    else:
        for k, v in res.items():
            print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
