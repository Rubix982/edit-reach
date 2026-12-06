#!/usr/bin/env python3
"""[C-009] the layer sweep: where does Llama-3.1-8B hold a city's attribute?

    python3 agents/engineer/workspace/ravel_layer_sweep.py \
        --target Continent --kind prompt_template_counterfactual \
        --out results/C-009-sweep-Continent-prompt_template.json

Scores MIB's Full Vector interchange intervention at EVERY layer for one
(target, counterfactual kind) cell, and reports each layer's accuracy beside
the best layer's. That comparison is the card's branch test: layer 5 within 5
IIA points of the best layer, or more than 5 below it.

WHY ONE CELL AND NOT TABLE 3g. [T-018]'s pilot measured a full reproduction at
8.8 hours over 288 cells. This is one column of that -- 32 layers of one cell --
which the same pilot puts at about an hour, because FILTERING IS
LAYER-INDEPENDENT and is therefore paid once here rather than 32 times. The
filter reads unintervened generations only; no layer is touched by it.

WHAT THIS CELL CAN AND CANNOT SETTLE. One counterfactual kind is not the mean
over three that Table 3g reports, so this does not reproduce their number and
must not be written as if it did. What it does give is a LAYER PROFILE, and the
card's branches are about the shape of that profile rather than its level.

RESUMABLE, because an hour of remote traces should not be lost to one dropped
connection. Completed layers are read back from `--out` and skipped; delete the
file to start over. The filter is recomputed on resume -- it is 195s against the
hour it guards, and caching it would mean trusting that the data and seed had
not moved between runs.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ravel_filter import answer_cache, balance, build, correctness_filter  # noqa: E402
from ravel_iia import ATTRS, load, score_batch  # noqa: E402

from editreach.remote import connect, uses_remote  # noqa: E402

KINDS = ("prompt_template_counterfactual", "attribute_counterfactual",
         "wikipedia_counterfactual")


def _layers(model) -> int:
    for path in ("model.layers", "transformer.h", "gpt_neox.layers"):
        obj = model
        for part in path.split("."):
            obj = getattr(obj, part, None)
            if obj is None:
                break
        if obj is not None:
            return len(obj)
    raise RuntimeError("cannot count layers on this model")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", default="meta-llama/Llama-3.1-8B")
    ap.add_argument("--target", default="Continent", choices=ATTRS)
    ap.add_argument("--kind", default="prompt_template_counterfactual", choices=KINDS)
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--batch", type=int, default=120)
    ap.add_argument("--tokens", type=int, default=6)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--edit-layer", type=int, default=5,
                    help="the layer the card is asking about")
    ap.add_argument("--local", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out = Path(a.out)
    done: dict[str, dict] = {}
    if out.exists():
        done = json.loads(out.read_text()).get("layers", {})
        print(f"resuming: {len(done)} layer(s) already in {out.name}")

    model = connect(a.model, backend="local" if a.local else "ndif")
    remote = uses_remote(model)
    tok = model.tokenizer
    n_layers = _layers(model)

    rows = load("val")
    ps, dropped = build(rows, a.target, a.kind)
    ps = ps[: a.limit]

    t0 = time.time()
    prompts = [p["base_prompt"] for p in ps] + [p["source_prompt"] for p in ps]
    answers = answer_cache(model, tok, prompts, remote=remote,
                           batch=a.batch, tokens=a.tokens)
    kept, tally = correctness_filter(ps, answers)
    t_filter = time.time() - t0
    bal = balance(kept, a.target, random.Random(a.seed))
    print(f"{a.kind}/{a.target}: {len(ps)} built (dropped {dropped}), "
          f"{tally}, balanced {len(bal)}, filter {t_filter:.1f}s")
    print(f"sweeping {n_layers} layers, n={len(bal)} per layer\n")

    def write() -> None:
        ordered = {str(k): done[str(k)] for k in sorted(int(x) for x in done)}
        best = max(ordered.values(), key=lambda r: r["iia"]) if ordered else None
        out.write_text(json.dumps({
            "card": "C-009",
            "target": a.target, "kind": a.kind,
            "model": a.model, "n_layers": n_layers,
            "built": len(ps), "dropped": dropped,
            "tally": tally, "balanced": len(bal),
            "batch": a.batch, "tokens": a.tokens, "seed": a.seed,
            "limit": a.limit, "remote": remote,
            "filter_seconds": t_filter,
            "edit_layer": a.edit_layer,
            "best": best,
            "layers": ordered,
        }, indent=1) + "\n")

    for layer in range(n_layers):
        if str(layer) in done:
            continue
        t = time.time()
        res = score_batch(model, tok, bal, layer, remote=remote,
                          tokens=a.tokens, batch=a.batch)
        res["seconds"] = time.time() - t
        done[str(layer)] = res
        write()
        print(f"  L{layer:<3} iia {res['iia']:.4f}   "
              f"unintervened {res['unintervened']:.4f}   {res['seconds']:5.1f}s")

    write()
    rows_ = {int(k): v for k, v in done.items()}
    best_l = max(rows_, key=lambda k: rows_[k]["iia"])
    edit = rows_.get(a.edit_layer)
    print(f"\nbest layer {best_l} at {rows_[best_l]['iia']:.4f}")
    if edit is not None:
        gap = (rows_[best_l]["iia"] - edit["iia"]) * 100
        print(f"layer {a.edit_layer} at {edit['iia']:.4f} -- {gap:+.1f} points "
              f"from best (card's threshold is 5)")
    print(f"\nwritten: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
