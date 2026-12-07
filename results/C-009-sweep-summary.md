# C-009 · the layer sweep, and the thing it found instead

*Continent, all three counterfactual kinds, Llama-3.1-8B over NDIF, 32 layers each, batch 120, 6 generated tokens, seed 0. n per layer after MIB's two filters: 96 / 85 / 104. `results/C-009-sweep-Continent-{prompt_template,attribute,wikipedia}.json`, pooled in `results/C-009-sweep-Continent-combined.json` by `agents/engineer/workspace/ravel_sweep_combine.py`.*

**Written first on one cell, and one sentence in that version was wrong.** It read *"no layer's intervention beats not intervening"*, which was true of `prompt_template` and is not true of the other two. The corrected statement is below and it is weaker and more exact: no layer beats not intervening **by more than two examples**, against a worst layer that loses twenty-six points. What that costs the conclusion is set out under the branch; what it does not cost is the conclusion itself.

## The reproduction control passed, and now it is like for like

[T-018] made this a stopping condition: an implementation that cannot reproduce MIB's published Full Vector baseline cannot be trusted to rank layers.

| | mean across layers | best layer |
| --- | ---: | ---: |
| MIB Table 3g, Full Vector, Continent | 53.0 | 62.0 |
| this reimplementation | **55.3** | **61.4** |

+2.3 and −0.6 points. The one-cell version of this table compared our single counterfactual kind against their mean over three, which was not the same quantity. This one is: mean across the three kinds and across all 32 layers, with the best layer read off that mean, which is how Table 3g defines both columns. The remaining difference in denominators is **n = 285 against their 10,000**, so this is *consistent with* their number, not equal to it.

## The profile, and what it is a profile of

Each cell's unintervened accuracy is one number, identical at every layer, because that arm patches nothing: **62.50 / 61.18 / 58.65**, mean **60.78**.

| layers | IIA (mean of three kinds) | against doing nothing |
| --- | ---: | ---: |
| L0 | 34.56 | −26.2 |
| L1–L13 | 50.69 – 52.79 | −8.0 to −10.1 |
| L14–L15 | 46.68 – 47.78 | −13.0 to −14.1 |
| L16–L18 | 58.71 – 59.23 | −1.6 to −2.1 |
| **L19–L31** | **60.38 – 61.42** | **−0.4 to +0.6** |

Five of the thirty-two layers do beat not intervening: L19, L21, L22, L23 and L29, by between **+0.3 and +0.6 points**. The best of them, L23, is **+0.64 points** — **1.8 examples out of 285**. Per cell the best layer's gain over inaction is **0.00, +1.18 and +1.92 points**, which is **zero, one and two examples**.

So the profile is not a map of where the attribute lives. It is a map of **how much damage the intervention does**, and the damage falls from twenty-six points at L0 to roughly nothing from L19 on. The "best layer" is where patching stops costing anything, give or take two examples.

That is the metric working as designed rather than a defect in it: 58–79% of pairs are *held* rather than *moved*, so inaction scores well, and Full Vector swaps the whole residual vector and drags every attribute across at once. It is the weak baseline in Table 3g on purpose. What these three cells add is a measurement of how weak: **its ceiling is inaction plus two examples.**

## What this does to the card's branches

**The branch test, with the interval control the card fixed in advance.**

| | IIA | interval |
| --- | ---: | --- |
| best layer (L23) | 61.42 | [60.6, 62.5] |
| layer 5, the edit site | 52.32 | [48.2, 57.7] |
| **gap, paired within kind** | **+9.1** | **[+2.9, +12.9]** |

The two intervals are disjoint, so the comparison **resolves** — the route by which the card said branch 3's substance might arrive, two intervals overlapping, did not fire. The gap's own interval straddles the 5-point threshold, so *"the gap exceeds 5 points"* is resolved by the point estimate and not by the interval.

**So it closes on branch 2 by its own pre-registered threshold: +9.1 points, against 5.**

**Branch 2's wording states a mechanism this measurement does not support, and the close says so.** Branch 2 reads *"edits go in upstream of where the attribute becomes swappable."* The attribute does not become swappable anywhere in these 32 layers — at the layer that scores highest, patching the entire residual stream from a different city beats not patching it at all by under two examples in 285. Later layers score higher because the intervention stops doing damage, not because the attribute is more available there. The branch is right about **where layer 5 sits**; it is wrong about **what the later layers are doing**, and only the first half is measured here.

**One cell disagrees about layer 5, and it is the least trustworthy of the three.** Layer 5's shortfall against inaction is −11.5, −12.9 and **−1.0** points on `prompt_template` / `attribute` / `wikipedia`. The `wikipedia` cell is the one whose source arm passes MIB's correctness filter unconditionally — its causal-model answer is the empty string and `"" in anything` is True — so it keeps 300 of 300 on that side where the others keep 245 and 251, and its 104 balanced pairs are filtered on one arm rather than two. That ported quirk is kept deliberately, for comparability; it is also the reason this cell's disagreement is reported rather than averaged away.

## Limits

- **One attribute.** Continent only. Table 3g reports Country and Language too, and neither was run.
- **The interval control is coarse, and it is the one that was pre-registered.** It bootstraps over the three counterfactual kinds. Three clusters resampled with replacement admit ten distinct multisets, so each tail can take at most ten distinct values. A per-example cluster bootstrap would be sharper; `score_batch` keeps aggregates only, so running one would have meant re-running all three cells, and choosing a different control after reading the first cell is what the card exists to prevent.
- **The +0.3 to +0.6 point gains over inaction are not tested and cannot be from these files**, for the same reason: no per-example verdicts were kept. They are reported as counts of examples, which is what they are.
- **n = 285** across the three cells, after MIB's two filters cut 900 built pairs to 628 correct and then to 285 balanced.
- **Ours, not theirs.** The task, data, splits and metric are MIB's; the interchange intervention is this project's nnsight implementation. The reproduction control above is what that distinction rests on.
- **Batch size is part of the configuration.** These runs used batch 120; the card's recorded keep rates were measured at batch 48 and differ by one to two pairs per cell (`base_ok` 237 here against 238 there on `attribute`). Per-example verdicts are not reproducible across batch sizes, as the card records; the aggregate is the quantity.
- NDIF returned 502 at layer 13 of the first cell and the run was resumed, so that cell's layers 0–12 and 13–31 were scored in separate sessions with the device unpinned across them. The other two cells each ran in one session.
