#!/usr/bin/env python3
"""[C-009] combine the three counterfactual cells and run the card's interval control.

    python3 agents/engineer/workspace/ravel_sweep_combine.py \
        results/C-009-sweep-Continent-*.json

Table 3g reports Full Vector as a MEAN ACROSS COUNTERFACTUAL DATASETS and layers,
with the best layer in parentheses. This reproduces that shape from three sweeps of
one attribute, and runs the control the card fixed in advance:

    "layer 5's accuracy and the best layer's are each reported with a bootstrap
     interval over the counterfactual datasets, and the branch is read off the
     intervals as well as the point estimates."

THE CONTROL IS COARSE AND THIS SCRIPT SAYS SO RATHER THAN HIDING IT. Resampling
three clusters with replacement admits ten distinct multisets, so the interval
can take at most ten distinct endpoints at each tail. It is reported because it
was pre-registered, not because three is enough. A per-example cluster bootstrap
would be sharper and is NOT run here: `score_batch` keeps aggregates only, so it
would mean re-running all three cells, and choosing a different control after
reading the first cell is the thing the card exists to prevent.

THE CEILING CHECK NEEDS NO INTERVAL AND IS REPORTED SEPARATELY. Every layer's
intervened accuracy is compared against the unintervened accuracy of the same
pairs, which is one fixed number per cell because that arm patches nothing. That
comparison is a layer against a constant, not two noisy layers against each other.
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import sys
from pathlib import Path


def pct(x: float | None) -> str:
    return "  --  " if x is None else f"{100 * x:6.2f}"


def boot(per_kind: dict[str, float], rng: random.Random, draws: int = 20000
         ) -> tuple[float, float]:
    """Percentile interval from resampling the counterfactual kinds."""
    keys = list(per_kind)
    means = []
    for _ in range(draws):
        pick = [per_kind[rng.choice(keys)] for _ in keys]
        means.append(statistics.fmean(pick))
    means.sort()
    lo = means[int(0.025 * len(means))]
    hi = means[min(len(means) - 1, int(0.975 * len(means)))]
    return lo, hi


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--edit-layer", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out")
    a = ap.parse_args()

    cells = {}
    for f in a.files:
        d = json.loads(Path(f).read_text())
        cells[d["kind"]] = d

    target = {d["target"] for d in cells.values()}
    model = {d["model"] for d in cells.values()}
    if len(target) != 1 or len(model) != 1:
        print(f"refusing to pool across {target} / {model}", file=sys.stderr)
        return 2
    target, model = target.pop(), model.pop()

    n_layers = max(d["n_layers"] for d in cells.values())
    complete = [k for k, d in cells.items() if len(d["layers"]) == d["n_layers"]]
    print(f"{target} on {model}")
    print(f"{len(cells)} counterfactual kind(s): "
          + ", ".join(f"{k} ({len(cells[k]['layers'])}/{cells[k]['n_layers']} layers,"
                      f" n={cells[k]['balanced']})" for k in cells))
    if len(complete) != len(cells):
        print(f"INCOMPLETE: only {complete} ran every layer")

    # per layer, the kinds that have it
    rows = []
    for L in range(n_layers):
        got = {k: d["layers"][str(L)] for k, d in cells.items() if str(L) in d["layers"]}
        if len(got) != len(cells):
            continue
        rows.append({
            "layer": L,
            "iia_by_kind": {k: v["iia"] for k, v in got.items()},
            "unint_by_kind": {k: v["unintervened"] for k, v in got.items()},
            "iia": statistics.fmean(v["iia"] for v in got.values()),
            "unintervened": statistics.fmean(v["unintervened"] for v in got.values()),
        })
    if not rows:
        print("no layer is present in every cell", file=sys.stderr)
        return 2

    print(f"\n{'L':>3}  " + "  ".join(f"{k.split('_')[0][:5]:>6}" for k in cells)
          + "    mean   no-op    gap")
    for r in rows:
        gap = 100 * (r["iia"] - r["unintervened"])
        print(f"{r['layer']:>3}  "
              + "  ".join(pct(r['iia_by_kind'][k]) for k in cells)
              + f"  {pct(r['iia'])}  {pct(r['unintervened'])}  {gap:+6.1f}")

    best = max(rows, key=lambda r: r["iia"])
    edit = next((r for r in rows if r["layer"] == a.edit_layer), None)
    mean_across = statistics.fmean(r["iia"] for r in rows)

    rng = random.Random(a.seed)
    best_ci = boot(best["iia_by_kind"], rng)
    print(f"\nmean across layers {100 * mean_across:.1f}   "
          f"best layer {best['layer']} at {100 * best['iia']:.1f} "
          f"[{100 * best_ci[0]:.1f}, {100 * best_ci[1]:.1f}]")

    verdict = {}
    if edit is not None:
        edit_ci = boot(edit["iia_by_kind"], rng)
        diffs = {k: best["iia_by_kind"][k] - edit["iia_by_kind"][k] for k in cells}
        d_ci = boot(diffs, rng)
        d = 100 * statistics.fmean(diffs.values())
        print(f"layer {a.edit_layer} at {100 * edit['iia']:.1f} "
              f"[{100 * edit_ci[0]:.1f}, {100 * edit_ci[1]:.1f}]")
        print(f"\nbest minus layer {a.edit_layer}: {d:+.1f} points, paired "
              f"within kind, [{100 * d_ci[0]:+.1f}, {100 * d_ci[1]:+.1f}]")
        overlap = not (edit_ci[1] < best_ci[0] or best_ci[1] < edit_ci[0])
        if overlap:
            print("  the two intervals OVERLAP -- the card calls that the comparison"
                  "\n  failing to resolve, which is branch 3's substance by a"
                  "\n  different route than branch 3's letter.")
        branch = 1 if d <= 5 else 2
        print(f"  point estimate reads branch {branch} "
              f"(threshold 5 points, fixed in advance)")
        verdict = {"edit_layer_iia": edit["iia"], "edit_layer_ci": edit_ci,
                   "gap_points": d, "gap_ci": [100 * x for x in d_ci],
                   "intervals_overlap": overlap, "branch_by_point_estimate": branch}

    # the ceiling check
    beats = [r for r in rows if r["iia"] > r["unintervened"]]
    print(f"\nCEILING CHECK: {len(beats)} of {len(rows)} layers beat not intervening.")
    if not beats:
        worst = min(rows, key=lambda r: r["iia"])
        print(f"  no layer does. The best layer scores {100 * best['iia']:.2f} "
              f"against a no-op {100 * best['unintervened']:.2f};")
        print(f"  the worst, L{worst['layer']}, scores {100 * worst['iia']:.2f}, "
              f"{100 * (worst['iia'] - worst['unintervened']):+.1f} points.")
        print("  So the profile maps how much DAMAGE the intervention does, and the"
              "\n  'best layer' is where it stops having an effect at all.")
    else:
        for r in beats:
            print(f"  L{r['layer']} {100 * r['iia']:.2f} vs no-op "
                  f"{100 * r['unintervened']:.2f} "
                  f"({100 * (r['iia'] - r['unintervened']):+.1f})")

    if a.out:
        Path(a.out).write_text(json.dumps({
            "card": "C-009", "target": target, "model": model,
            "kinds": {k: {"balanced": d["balanced"], "tally": d["tally"],
                          "batch": d["batch"], "seed": d["seed"],
                          "layers_scored": len(d["layers"])}
                      for k, d in cells.items()},
            "layers_pooled": len(rows),
            "mean_across_layers": mean_across,
            "best_layer": best["layer"], "best_iia": best["iia"],
            "best_ci": best_ci,
            "layers_beating_no_op": len(beats),
            "bootstrap": {"over": "counterfactual kinds", "clusters": len(cells),
                          "draws": 20000, "seed": a.seed,
                          "note": "three clusters admit ten distinct resamples"},
            **verdict,
            "rows": rows,
        }, indent=1) + "\n")
        print(f"\nwritten: {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
