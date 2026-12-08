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

---

# Country · the second of Table 3g's three rows, run 2026-12-08

*Same code, same configuration, `--target Country`. Three counterfactual kinds, Llama-3.1-8B over NDIF, 32 layers each, batch 120, 6 generated tokens, seed 0. n after MIB's two filters: 145 / 168 / 188, total **501**. `results/C-009-sweep-Country-{prompt_template,attribute,wikipedia}.json`, pooled in `results/C-009-sweep-Country-combined.json`.*

## The reproduction control does not pass on this row

| | mean across layers | best layer |
| --- | ---: | ---: |
| MIB Table 3g, Full Vector, Country | 47.0 | 53.0 |
| this reimplementation | **53.6** | **64.2** |

**+6.6 and +11.2 points.** On Continent the same comparison read +2.3 and −0.6. So the implementation tracks Table 3g on one row and overshoots it on the next, and the overshoot at the best layer is larger than the 5-point threshold [C-009]'s branches turn on.

This is the mismatch [T-018] named as a stopping condition — *"an implementation that cannot reproduce a published baseline cannot be trusted to rank layers"* — arriving one row late. What it does **not** do is retract the Continent measurement, which is a different attribute with its own published target and its own agreement. What it does is withdraw the general form of the claim: **this implementation is demonstrated to reproduce Table 3g for Continent, and is demonstrated not to for Country.** Which of the two is the anomaly is not established here, and nothing in these files can establish it.

## Country has a peak, and Continent's central sentence does not survive it

Each cell's unintervened accuracy, the arm that patches nothing: **50.34 / 50.60 / 52.13**, mean **51.02**.

| layers | IIA (mean of three kinds) | against doing nothing |
| --- | ---: | ---: |
| L0 | 28.61 | −22.4 |
| L1–L13 | 54.95 – 60.82 | +3.9 to +9.8 |
| **L14** | **64.22** | **+13.2** |
| L15 | 61.98 | +11.0 |
| L16 | 53.45 | +2.4 |
| L17–L31 | 49.38 – 51.20 | −1.6 to +0.2 |

**Seventeen of thirty-two layers beat not intervening, and L14 is the peak in all three counterfactual kinds separately** — +15.5, +12.4 and +11.7 points, which is **26, 18 and 22 examples**. Three independent cells agreeing on one layer index is not two examples of noise.

The Continent section above reads *"the profile is not a map of where the attribute lives, it is a map of how much damage the intervention does"*, and *"its ceiling is inaction plus two examples."* **Both sentences are about Continent and neither holds for Country.** Here the intervention beats inaction by between eighteen and twenty-six examples per cell at a layer the three cells pick out independently, which is what a profile with a readable shape looks like.

So the corrected statement is narrower than the one it replaces: on Continent, Full Vector's ceiling is inaction plus two examples; on Country it is inaction plus roughly twenty-two examples, at L14. Whether the difference is in the attribute, in the denominators, or in this implementation is exactly what the failed reproduction above leaves open.

## The branch test on this row

| | IIA | interval |
| --- | ---: | --- |
| best layer (L14) | 64.22 | [62.8, 66.1] |
| layer 5, the edit site | 56.28 | [52.7, 58.9] |
| **gap, paired within kind** | **+7.9** | **[+5.5, +11.2]** |

The gap exceeds the card's 5-point threshold on the point estimate **and** on the interval, where Continent's cleared it only on the point estimate. So Country reads branch 2 more strongly than Continent did. **This is recorded, not acted on**: [C-009] is closed, and a closed card is not re-decided on a row whose reproduction control failed.

## Limits specific to this row

- **The reproduction control failed here**, so everything below the first table is a reading of this implementation's output and not of MIB's baseline. Reported because it was run and pre-registered, not because it inherits the benchmark's credibility.
- **n = 501** against Table 3g's 10,000.
- **The `wikipedia` cell keeps 300 of 300 on the source arm** for the same ported reason as on Continent — the causal model's answer is the empty string and `"" in anything` is True. Kept deliberately for comparability.
- `attribute` balanced to **168** here against the **169** recorded on the card, which was measured at batch 48. One pair, consistent with the batch-size note above.

# Language · not run

All three Language cells exited non-zero on 2026-12-08 at roughly 01:13 with `httpx.WriteTimeout` from NDIF. `prompt_template` had completed **layers 0–8** before the first timeout and the file holds them; the other two produced nothing. NDIF was still unreachable at the time of writing (`https://ndif.dev/` times out; the same machine reaches other hosts). The runs are resumable, so re-running the three cells when NDIF returns costs layers 9–31 on the first and all 32 on the other two. **Table 3g's target for this row is 47 (57) and it stands unmeasured.**

---

# Language · the third row, run 2026-12-08, and what the three rows say together

*Same code, same configuration, `--target Language`. n after MIB's two filters: 133 / 145 / 185, total **463**. `results/C-009-sweep-Language-{prompt_template,attribute,wikipedia}.json`, pooled in `results/C-009-sweep-Language-combined.json`.*

## It reproduces, and that makes Country the odd row rather than Continent

| row | Table 3g, Full Vector | this reimplementation | difference |
| --- | ---: | ---: | ---: |
| Continent | 53.0 (62.0) | 55.3 (61.4) | +2.3 / −0.6 |
| **Language** | **47.0 (57.0)** | **50.8 (56.9)** | **+3.8 / −0.1** |
| Country | 47.0 (53.0) | 53.6 (64.2) | **+6.6 / +11.2** |

Two of the three rows land within four points on the mean and within a point on the best layer. Country misses the best-layer column by **+11.2**, which is more than the other two combined and more than twice the 5-point threshold [C-009]'s branches turn on.

So the sentence to carry forward is narrower than *"the implementation reproduces Table 3g"* and much narrower than *"it does not"*: **it reproduces two of Table 3g's three rows and overshoots the third.** The amendment written on 2026-12-08 against the Country row stands as a record of what one row showed; this is the row that tells you which way to read it.

## Continent's withdrawn sentence holds here, which puts the exception in one place

Each cell's unintervened accuracy: **54.14 / 59.31 / 57.30**, mean **56.91**.

| layers | IIA (mean of three kinds) | against doing nothing |
| --- | ---: | ---: |
| L0 | 24.59 | −32.3 |
| L1–L15 | 44.90 – 47.62 | −9.3 to −12.1 |
| L16 | 51.84 | −5.1 |
| L17–L23 | 56.17 – 56.84 | −0.1 to −0.7 |
| **L24–L31** | **56.91** | **+0.0** |

**No layer beats not intervening.** From L24 on the intervened accuracy equals the unintervened accuracy **to the decimal, in all three counterfactual kinds** — the patch has stopped changing any verdict at all. The worst layer loses 32.3 points.

That is the Continent shape, more cleanly than Continent showed it. The sentence withdrawn against Country — *"the profile measures how much damage the intervention does, not where the attribute is held"* — is **true of Continent and true of Language, and false only of Country**, where all three kinds peak together at layer 14 by 18 to 26 examples.

**Which leaves one hypothesis worth naming and not testing here.** Country is the only row with a peak and the only row that overshoots its published number, and those two facts are the same shape: the elevated L1–L15 band that produces the peak is also what lifts Country's mean and best-layer figures above Table 3g's. If that band is an artifact of this implementation rather than a property of the attribute, it would account for both anomalies at once. Nothing in these nine cells distinguishes that from Country genuinely behaving differently, and no amount of re-running this code would — the check that separates them is running MIB's own implementation on the Country row, which is the thing this project could not do and the reason [T-018] exists.

## The branch test on this row

| | IIA | interval |
| --- | ---: | --- |
| best layer (L24) | 56.91 | [54.1, 59.3] |
| layer 5, the edit site | 46.96 | [44.1, 51.9] |
| **gap, paired within kind** | **+10.0** | **[+2.3, +15.2]** |

Branch 2 on the point estimate, as on both other rows. The interval straddles the 5-point threshold, as Continent's did and Country's did not. [C-009] is closed and this is recorded, not acted on.

## Limits specific to this row

- **n = 463** against Table 3g's 10,000.
- **`wikipedia` keeps 300 of 300 on the source arm**, the same ported quirk as on the other two rows, kept deliberately for comparability.
- **The transport failed five times across two sittings** — `httpx.WriteTimeout` and one `_ssl.c:1063: handshake operation timed out` — and each cell was resumed from its last completed layer. So `attribute`'s layers 0–18 and 19–31, and `wikipedia`'s 0–8 and 9–31, were scored in separate sessions with the device unpinned across them, exactly as the first Continent cell was. `api.ndif.us` answered throughout; this was not an outage, and an earlier diagnosis that said otherwise was wrong because it probed a host the client does not use.
