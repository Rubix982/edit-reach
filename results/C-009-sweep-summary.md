# C-009 · the layer sweep, and the thing it found instead

*Continent, `prompt_template_counterfactual`, Llama-3.1-8B over NDIF, n=96 per layer, batch 120, seed 0, 32 layers. `results/C-009-sweep-Continent-prompt_template.json`.*

## The reproduction control passed

[T-018] made this a stopping condition: an implementation that cannot reproduce MIB's published Full Vector baseline cannot be trusted to rank layers.

| | mean across layers | best layer |
| --- | ---: | ---: |
| MIB Table 3g, Full Vector, Continent | 53.0 | 62.0 |
| this reimplementation | **55.6** | **62.5** |

+2.6 and +0.5 points. On **one** counterfactual kind against their mean over three, and n=96 against their 10,000, so the agreement is closer than the denominators justify and should be read as *consistent with*, not *equal to*.

## No layer's intervention beats not intervening

The unintervened accuracy is **0.6250** and is identical at every layer, as it must be — that arm patches nothing. The best layer, L21 and every layer above it, scores **0.6250**.

| layers | IIA | against doing nothing |
| --- | ---: | ---: |
| L0 | 0.3750 | −25.0 |
| L1–L15 | 0.4896 – 0.5208 | −10.4 to −13.5 |
| L16–L20 | 0.5417 – 0.6146 | −8.3 to −1.0 |
| **L21–L31** | **0.6250** | **0.0** |

So the profile is not a map of where the attribute lives. It is a map of **how much damage the intervention does**, falling monotonically to zero. The "best layer" is the layer at which patching stops having any effect.

This is the metric working as designed and not a defect in it: 58–79% of pairs are *held* rather than *moved*, so inaction scores well, and Full Vector swaps the whole residual vector and therefore drags every attribute across at once. It is the weak baseline in Table 3g on purpose. What this run adds is that on this cell it is weak enough that **inaction is its ceiling**.

## What this does to the card's branches

By the letter it is **branch 2**: layer 5 is 11.5 points below the best layer, which is 0.5104 against 0.6250, and the best layer (21) is later than 5.

**The letter is misleading and the card should not close on it.** Branch 2 reads *"edits go in upstream of where the attribute becomes swappable."* Here the attribute never becomes swappable in any sense that beats doing nothing — the later layers score higher because the intervention stops working there, not because the attribute is more available. Reporting branch 2 as written would put a mechanism in the paper that this measurement does not support.

What the run actually establishes is **branch 3's substance by a route its wording did not anticipate**. Branch 3 says the baseline cannot tell layers apart because its range is small; the range here is 25 points. But a baseline whose every reading is at or below the no-op score cannot rank layers for localization whatever its range, because the quantity it is ranking them by is damage.

## Limits

- **One cell.** One attribute, one of three counterfactual kinds. Table 3g's figures are the mean over three, so nothing here is a reproduction of a published number, only consistent with one.
- **The interval control specified in the card cannot be run on it.** That control bootstraps over the three counterfactual types; one was run. The ceiling observation above does not depend on it — it is every layer against a fixed no-op score, not two noisy layers against each other — but the branch-1-versus-2 comparison the card asks for does, and it is unavailable.
- **n=96**, after MIB's two filters cut 300 built pairs to 189 correct and then to 96 balanced.
- **Ours, not theirs.** The task, data and metric are MIB's; the interchange intervention is this project's nnsight implementation. The reproduction control above is what that distinction rests on.
- NDIF returned 502 at layer 13 and the run was resumed; layers 0–12 and 13–31 were scored in separate sessions. Device was not pinned across the two.
