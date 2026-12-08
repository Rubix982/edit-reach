# Threads

Open questions, not work. A thread graduates to a ticket when it becomes work. One sentence per line; always record the parent. Parked is not dropped.

---

### T-001 · Can any screen bound an edit's damage from above, or only from below?

**Status:** answered
**Parent:** —
**Opened:** 2026-10-31
**Question:** A benchmark bounds damage from below — it finds what it contains. A computable per-prompt quantity removes the enumeration problem, but it is still evaluated on prompts we happen to have. Is there a construction that bounds reach above (a statement of the form "nothing outside this set receives more than c"), or is an upper bound structurally unavailable, in which case that should be stated once and loudly rather than implied away?

**Reframed, not answered — Premise Dry-Run, 2026-11-09.** The question assumed the upper bound is the hard direction. In activation space it is the easy one, and it is free.

The edit adds `δ · c(k)` at the edited layer, where `δ = v* − Wk*` is **fixed** and only the scalar `c(k) = (k*ᵀC⁻¹k)/(k*ᵀC⁻¹k*)` varies with the token. That is a ratio of inner products under the PSD form `C⁻¹`, so Cauchy–Schwarz in that geometry gives, for **every** prompt, with no enumeration and no forward pass through the edited model:

    |c(k)| ≤ ‖k‖_{C⁻¹} / ‖k*‖_{C⁻¹},   with equality exactly when k ∥ k*.

So a universal upper bound exists and is one line. Three things follow, and the second is the one that matters.

1. **It may be vacuous.** `C` is the second moment of keys, so `E[‖k‖²_{C⁻¹}] = tr(C⁻¹C) = d`: a typical token has `‖k‖_{C⁻¹} ≈ √d`. If `k*` is also typical the bound reads ≈ 1 — the anchor value — so it permits every token to behave like the anchor and forbids nothing. Whether that is what happens is measurable on data already on disk. Spawned **T-010**.
2. **The real obstruction is downstream, and it is not ours.** A bound on `‖Δh‖` at one layer says nothing about logits without a Lipschitz constant for the rest of the network. Spawned **T-011**. *Corrected 2026-11-09, in two steps, and the second reversed more than the first.* This bullet originally said dot-product self-attention has "no global Lipschitz bound" and concluded that no deterministic behavioural bound is available through a transformer. Reading the abstract narrowed that — the proof is for an **unbounded** input domain. Reading the theory sections overturned it: the paper itself says *"if the input space is compact … any continuously differentiable function is Lipschitz, including dot-product self-attention"*. **A constant exists; nobody has computed it.** The conclusion is withdrawn in full and replaced by that sentence. See [R-001]. The `TODO(cite)` is what forced both steps, and the claim had been written down as settled before either.
3. **This is certified robustness under another name**, and ours is the easy case. The literature certifies against an adversary free to pick any direction in a ball. A rank-one edit has one direction, chosen in advance and known before the edit is applied. Spawned **T-012**.

**What the reframe breaks.** The paper's *"we can say which facts an edit touches, not how hard"* is imprecise under this frame: how hard **is** boundable in activation space. What cannot be done is converting that to behaviour. The sentence should say which of the two it means.

**Answer:** **The bounding half: yes, and it is useless where it matters.** [E-015] / C-007, 2026-11-09. The bound holds for all 1,539 question-positions, but its median value in the far field is **1.1456** against a median coefficient of 0.0544 — it permits a question that never names the edited subject to receive more than the near field actually receives. A universal upper bound is available and forbids nothing that happens. T-001's second clause is the live one: **state that once and loudly** rather than imply it away. The remaining half — whether any activation bound crosses into behaviour — is T-011 and is unanswered.

### T-002 · Is subject-string frequency the operative variable, not dependent count?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-10-31
**Question:** Carried from `ai/edit-slice/threads.md`. If the edit arrives wherever the subject string sits, then how often that string occurs across the probe bank may predict damage better than how many facts depend on the edited one. Falsifier is written out in the edit-slice ledger. **Check KnowledgeSmith (2510.02392) first — it already tested the out-degree hypothesis, and this thread is only interesting where it departs from that.**

**Gate run 2026-11-09 [R-003], and it does not close this thread — it widens it.** KnowledgeSmith did **not** test out-degree. The words "out-degree", "outdegree", "branching factor", "degree" and "fan-out" appear nowhere in it. It varies a node's **level in a hierarchy** — root, intermediate, leaf — and finds that *"different hierarchical branches exhibit distinct ceilings for achievable accuracy"*. Depth in a tree is not the number of dependents a node has. It also uses **no frequency variable of any kind**.

So **both arms of this thread's falsifier are untouched by it** — neither subject-string frequency nor dependent count has been run against damage by anyone we have read. The gate was expected to kill this thread cheaply; it did the opposite, and the instruction that set the gate (`edit-slice/CLAUDE.md`) has been corrected in place.

**Answer:** **Neither variable predicts damage, and the detectable floor belongs with that.** [E-016] / C-008, 2026-11-09, 41 subjects. Prominence — Wikipedia language editions, a proxy for corpus frequency and labelled as one — reads **+0.005** (95% CI −0.315, +0.314). Dependent count — distinct Wikidata properties — reads **−0.053** (−0.366, +0.270). All six partial and covariate-controlled variants also span zero, and the two predictors correlate at 0.701, below the 0.8 line set in advance. At n=41 this excludes about **|ρ| > 0.37** and nothing smaller: *no evidence of an effect, not evidence of no effect.* The heuristic *edit facts with few dependents* is neither confirmed nor refuted; what is gone is the easiest way it could have been right.

### T-003 · The shared prerequisite behind "modify" and "extract"

**Status:** answered
**Parent:** —
**Opened:** 2026-10-31
**Question:** Open Problems §3.2.2 (modify internal mechanisms) and §3.5 (extract latent knowledge) both bottom out in the same requirement: a way to tell what the model holds that is independent of what the asker put in. Modify needs it to know what it broke; extract needs it to know the answer was not planted. Is that one instrument or two, and does this project's screen serve both or only the first?

**Answer:** **Two instruments, both already here, and one depends on the other.** [R-004], 2026-11-09, from our own record with no new work. The **modify** instrument is the coefficient: it reports whether a prompt names the edited subject ([E-004]), not how hard the edit lands (C-001 denied; [E-015] showed the universal bound is vacuous in the far field). The **extract** instrument is the possession filter in `edit-slice/src/possession.py`, whose second arm — the true answer must rank higher with the real subject than with a placeholder — *is* the independence requirement, so a model riding the template's base rate earns nothing. It reports 56 / 74 / 79 / 85% at 6B / 8B / 70B / 405B.

Neither substitutes for the other, structurally: the coefficient is defined relative to an edit's key and **cannot be computed where no edit exists**, while the possession filter needs no edit and says nothing about what one would break. **And they are not parallel — possession is a prerequisite of the screen**, because a model that never held the grounds cannot orphan them. That dependency is the answer in the only form that changes what anyone does: run the extract-side instrument first.

`TODO(cite)` — the *Open Problems* §3.2.2 / §3.5 references are not in `web/data/papers.yml` and are unverified. The answer does not rest on them and they must not appear in anything public until the paper is identified and read.

### T-004 · A page built from the agent's own self-written reference loses to one built from outside sources

**Status:** parked
**Parent:** T-003
**Opened:** 2026-10-31
**Parked:** 2026-11-09
**Question:** Cross-project, from `~/code/style` C-002: the agent's own account of what it knows produced a worse artifact than knowledge brought in from human sources, on both blind questions (414 words against 1,649). If that reproduces, it is an elicitation result — what a model reports about its knowledge understates what it can use — and belongs to §3.5. Logged here so it does not go cold; the work, if any, stays in `style`.

**Parked, not dropped, 2026-11-09 — and here is what resuming it needs, because the context was missing from this entry.** `style` is not a project about elicitation. **Its aim is to capture different humanistic styles in AI-generated art.** The observation above fell out of it sideways; it was never what that project set out to measure, and the comparison was two artifacts on two blind questions, which is an anecdote rather than a result.

So this is parked for two reasons that should be separated. **One:** the observation is real and would matter if it reproduced, so dropping it destroys something. **Two:** it has no home — `style` will not run it, because running it would be a scope change for a project aimed elsewhere, and edit-reach cannot run it because the instrument here is a weight-edit screen and this is a prompting comparison.

**To resume cold:** the thing to establish first is not the effect but the venue. Either `style` opens a card for it deliberately, accepting the scope change, or it becomes its own small thing. Until one of those happens, more thinking here produces nothing. **Do not promote it to a card inside edit-reach** — it has no shared instrument, no shared data and no shared claim with anything in this project, and a card here would only be breadth wearing curiosity's clothes.

**Answer:** — (parked; blocked on having a venue, not on evidence)

### T-005 · Is the coefficient blind in exactly the regime propagation lives in?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-10-31
**Question:** `(k·u)/(u·k*)` is large when a token's key resembles `k*`, which happens when that token *is* the edited subject. So the measure has dynamic range in the **near field** — prompts containing the subject, 0.93–1.000 — and by construction little or none in the **far field**, prompts that never name the subject, where [E-018]'s different-subject floor is 0.082. Genuine multi-hop propagation lives in the far field. If so the instrument is a contamination detector rather than a propagation detector, which is a narrower and more defensible thing to claim, and it should be claimed that way rather than discovered by a reviewer.
**Falsifier, and it is cheap:** read coefficients for MQuAKE's later-hop items (0 of 16,506 name the edited subject) against the different-subject floor on the same prompts. No edits, no gradients, one forward pass per batch. If they sit at floor and flat, the blindness is established and the claim narrows. If a meaningful fraction sits above floor, the far field is visible after all and the instrument is more than a screen. **Either answer is worth having, which is what makes it worth running.**
**Do not run before C-001.** If predicted reach does not track measured movement where the coefficient *does* vary, the far-field question does not arise.
**Answer:** **Yes — blind to the subject, sighted only on the relation.** [E-004] / C-004, 2026-11-01. Most of this was already measured by [E-039] on 2026-10-15 (0.933 near, 0.055 far, n=513); what was missing was the floor *on those prompts*, which this supplied. Far-field excess over a same-relation donor floor is **+0.0002** (CI +0.0001, +0.0004) against the near field's **+0.8439**. A stranger's edit on the same relation reaches a far-field question as much as the real subject's does. The instrument is a contamination detector plus a relation detector. Note the near-miss: against *all* donors the excess is +0.0232 and reads as far-field signal — nearly all donors carry a different relation, so that floor was the different-relation floor under another name. See `results/E-004-summary.md`.

### T-006 · `LanguageModel` is deprecated, and every number so far was read through it

**Status:** answered
**Parent:** —
**Opened:** 2026-10-31
**Question:** `editreach.remote.connect` calls `nnsight.LanguageModel`, which now warns: *"LanguageModel is deprecated; use TransformersModel(repo_id, task='text-generation') instead."* Every reading in edit-slice and in [E-001] came through it. Two things need separating before anything is changed: whether `TransformersModel` resolves the same module paths (`arch.py` depends on them), and whether it produces bit-identical activations — because if it does not, numbers read through the two are not comparable and the switch is a re-baseline rather than an upgrade.
**Do not change this mid-question.** Changing the loader while C-002 is open would put a possible re-baseline inside a running comparison. The anchor gate is the cheap test: 42 readings that must pin at exactly 1.000 under both loaders, and `anchor-floor` reproducing 0.0809 under both.
**Why it is logged rather than done:** a deprecation warning is the quiet kind of dependency failure. [E-047] was the loud kind and still cost six wrong diagnoses; this one gives notice and the notice should not be spent.
**Answer:** **The loaders are the same instrument; the switch is safe and was deliberately not taken.** [E-005] / C-005, 2026-11-01. Module paths identical; within-loader spread equals between-loader spread over three readings each, so the loader is not the variable. Gates hold under both. `connect(loader=...)` is switchable with `"language"` still the default, because switching on the same day T-008 was found would be two changes with one unmeasured. Both questions this thread asked are answered: same module paths **yes**, bit-identical activations **no — and not between two readings through one loader either**, which is T-008. See `results/E-005-summary.md`.

### T-007 · Does an edit break the old answer and supply the new one by two different routes?

**Status:** answered
**Parent:** T-003
**Opened:** 2026-10-31
**Question:** Three results line up and none was designed to test this. [E-002] (edit-reach): destruction of the pre-edit answer is subject-keyed — a magnitude-matched edit on a different person moves it by 0.0016 against 0.0625 for your own subject, almost regardless of content. [E-014] (edit-slice): the destination of the new answer is content-specific — the same-subject control lands in the injected country 5% of the time against the real edit's 67%. [E-046]: the replacement is confident and specific rather than flat. Together they suggest an edit does two separable things — breaks the old answer because it touched that subject's key, supplies a new one because of what it said.
**Why this is a thread and not a claim:** it is read across three experiments built for other questions, with different probe sets and different metric families. A reading that fits three results it was not tested against is the cheapest kind of story to tell.
**Falsifier, and it is one run:** score the [E-002] probe set for *destination* — post-edit top-1, not the probability of the pre-edit top-1 — under all four arms. If destination separates real from same-subject control on the same probes where destruction does not, the split is measured rather than inferred. If both halves behave alike on one probe set, the apparent split was an artefact of comparing two experiments.
**Cost:** one NDIF session. The arms and the probe set already exist; only the readout changes, from `probs[rows, want]` to an argmax.
**Answer:** **Yes, measured.** [E-003] / C-003, 2026-11-01. On the same 495 probes: destination `real - ctl` is **+0.2828** (CI +0.2424, +0.3232) where destruction `real - ctl` is **+0.0009**; destination `ctl - other` is **+0.0000** where destruction `ctl - other` is **+0.0583**. Opposite directions on one probe set under one metric, so the split is measured rather than read across three experiments. One correction to this thread's own framing: "only the readout changes" was too optimistic — the probes ask for a city and the edit injects a country, so the hit test had to become "the top-1 token begins a city in the injected country" rather than an equality. See `results/E-003-summary.md`.

### T-008 · Readings differ between NDIF serving sessions, on byte-identical inputs

**Status:** answered
**Parent:** T-006
**Opened:** 2026-11-01
**Question:** Found while answering T-006, and larger than it. Two readings of the same prompts at the same positions, with byte-identical input ids, differ on **93.94% of elements** — up to 6.250e-01 at `lm_head` and 3.125e-02 at the layer-5 key site, against a median |key| of 1.135e-02. Only ~6% of differing elements sit within one bf16 ulp of their own value, so it is not rounding on the wire. Within a session it is deterministic: repeated reads agree bit-for-bit. The grouping follows contiguous runs of connections rather than the loader, which fits routing to one of several replicas and is **not tested**.
**Why it matters more than it looks:** every "reproduces [E-039]" or "pins at 1.000" check in this repo is reading a single session. The anchor gate survives because `k` and `k*` share a trace, so the ratio cancels whatever the session does — that is luck in the gate's design, not foresight. [E-001]'s published floor median of **0.0809** is a first-connection value; later connections give **0.081093**. A spread of 1.5e-4 on a number quoted to four decimals.
**Falsifier, and it is cheap:** read the same batch across N fresh processes and record which value each returns, with the NDIF request/host metadata the client exposes. If the values partition by host, the replica hypothesis is established and the fix is to record the host alongside seed and layer. If they do not, the cause is elsewhere and every cross-session comparison needs a tolerance rather than an equality.
**What to do meanwhile:** no artifact should claim bit-identity across sessions, and anything comparing readings taken at different times needs a stated tolerance. [E-004]'s ±0.02 reproduction gate was right for this reason without knowing it.
**Answer:** **It is routing, and it partitions cleanly by serving GPU.** [E-006] / C-006, 2026-11-01. 16 readings, two devices, 8 each, one value per device and one device per value. Floor median spread 0.000e+00 within a GPU and **3.110e-06** across. The replica hypothesis this thread floated is established. **But the device is only 1.4% of the drift actually observed** (range 2.16e-04 over four readings across two days), so the thread's implied fix — record the device and numbers become comparable — is not sufficient. Batch composition contributes zero; where the dot product runs contributes 5.06e-06 at the median and 2.98e-03 per item. The remainder is **T-009**. Practical rule adopted: no bit-identity across readings, tolerance ≥ 2.2e-04 for cross-trace quantities, and prefer a ratio read inside one trace. See `results/E-006-summary.md`.

### T-009 · The serving GPU accounts for 1.4% of the observed drift. What accounts for the rest?

**Status:** dropped
**Parent:** T-008
**Opened:** 2026-11-01
**Question:** [E-006] established that NDIF readings partition cleanly by serving GPU, and priced it: floor median spread **3.110e-06** across devices, 0.000e+00 within one. But four values of that same quantity have been observed over two days — 0.08087725 ([E-001], 10-31), 0.08094215 ([E-005] first reading), 0.08109000 (GPU 0), 0.08109313 (GPU 2) — an observed range of **2.16e-04**, some sixty times the device spread. Batch composition was tested and contributes **zero**. Where the dot product runs contributes 5.06e-06 at the median (though **2.98e-03 per item**, which is its own finding). The remaining ~2e-04 separates October 31 from November 1 and is unattributed.
**Candidates, none tested:** a model redeployment or weight reload between the two days; a third serving device not sampled in 16 readings; a server-side library or driver change; something in how [E-001] batched at 200 rows that [E-006] does not reproduce at 126.
**Falsifier:** re-read the 42 floor probes daily for a week, recording the GPU and the exact median. If values cluster by day rather than by device, it is deployment state and the fix is to record a server fingerprint per run. If they scatter within a day, a third source is live and the 2.2e-04 tolerance is a floor rather than a bound.
**Why it is logged rather than chased now:** 2.2e-04 is already below every tolerance this project relies on, and the anchor gate — the one quantity known analytically — is immune by construction. This is worth knowing, not worth blocking on. **It becomes blocking the moment any claim needs reproducibility tighter than 2.2e-04.**
**Answer:** —

**2026-11-03 [E-009]:** one candidate promoted from guess to observation. The set of GPUs serving `Llama-3.1-8B` changed between 11-01 (GPUs 0 and 2) and 11-03 (GPU 0 alone, 16/16 connections; `GPT-J-6B` likewise). A deployment change demonstrably happens between days, and it sits between exactly the sessions whose floor medians differ. Nothing yet shows the two move together — the falsifier is unchanged: read the same 42 floor probes daily for a week, recording device set and exact median, and see whether the median moves when the device set does.

**2026-11-03 [E-012]: the framing was wrong, and most of the question dissolves with it.** The first daily reading came back **bit-identical** to [E-006]'s GPU 0 value from two days earlier — same content hash, same median to the last bit. A census over all 24 recorded readings gives **four distinct values, each exact and each repeating**, with a within-device spread of **0.000e+00** and an across-everything spread of 2.159e-04. Thirteen readings return one value to the last bit across two nnsight loaders.

So there is **no time component**. The quantity is not drifting; it is discrete, and routing picks which value you see. [E-006]'s 3.11e-06 "device spread" was the distance between the two replicas its 16 connections happened to reach, and the "unattributed" residue was the replicas it did not reach.

**What is still open:** how many replicas exist. Two of the four values were recorded before the device was being captured and cannot be attributed now. **What would reopen the original question:** a device-matched pair of readings that differs. One such observation restores a time component. The daily reading continues for that reason and no longer for the original one.

**Dropped 2026-12-07, and the sentence above had stopped being true.** *"The daily reading continues"* describes an intention from 3 November that was not carried out: no floor reading has been recorded since, and there is no artifact for one. Saying so is the point of this entry — a thread that quietly stops being worked is worse than one that is closed, because it keeps claiming an ongoing measurement nobody is taking.

**Nothing rests on it.** The spread is 2.2e-04, below every tolerance this project uses, and the anchor gate — the one quantity known analytically — is immune by construction. The original question also mostly dissolved under [E-012]: the quantity is discrete rather than drifting, and routing picks which of four exact values you see.

**What would reopen it, unchanged:** a device-matched pair of readings that differs. One such observation restores a time component. **And it becomes blocking the moment any claim needs reproducibility tighter than 2.2e-04**, which no claim here does.


### T-010 · How loose is the Cauchy–Schwarz bound on the coefficient, in each regime?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-09
**Question:** `|c(k)| ≤ ‖k‖_{C⁻¹}/‖k*‖_{C⁻¹}` holds for every prompt. A bound that is never approached forbids nothing. Measure the looseness ratio `bound/|actual|` per prompt, in the near field (prompts naming the edited subject, `c` 0.93–1.000) and the far field (prompts that never name it, floor 0.082), on the probe sets already on disk.
**Falsifier, and both branches carry a consequence:** if the ratio stays within about an order of magnitude in both regimes, the screen carries a usable upper bound — a positive result this project does not currently have. If it is loose by orders in the far field, the bound is real and vacuous exactly where propagation lives, which is the contamination-detector finding arriving a second time by a different route and worth reporting as such.
**Cost:** no edits, no gradients, no new reads. `C` and `k*` are cached and `k` is already recorded per probe.
**Answer:** **Far field 21.12 (95% CI 20.16–22.14), near field 1.05.** [E-015], 2026-11-09, 1,539 question-positions. Branch 2. The near-field tightness is not independent news — there `k ≈ k*` by the same prefix-sharing that pins the anchor — and is reported as an implementation check rather than a result.

### T-011 · Can an activation-space bound cross into a behavioural one through a transformer?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-09
**Question:** T-001's bound is on `‖Δh‖` at the edited layer. Every claim anyone cares about is about output. Crossing needs a Lipschitz constant for layers L→end, and dot-product self-attention is reported to lack a global one on an unbounded domain. Is a deterministic behavioural bound therefore unavailable in principle, available on a bounded input domain at a constant too loose to use, or replaceable by a probabilistic certificate from randomized smoothing?
**Read before designing:** the self-attention Lipschitz literature and the certified-robustness line (interval bound propagation, CROWN, randomized smoothing). `TODO(cite)` throughout — none of it has been read, and T-001's claim that self-attention has no global Lipschitz bound is from memory and unverified.
**Why it is not the next card:** it is a literature question before it is a measurement, and answering it from memory is exactly how this project has been bitten before.

**Narrowed, 2026-11-09 — and the claim it was built on was too strong.** The Lipschitz result is real and verified from the paper's own abstract: Kim, Papamakarios & Mnih, *The Lipschitz Constant of Self-Attention*, arXiv 2006.04710, ICML 2021 — *"We prove that the standard dot-product self-attention is not Lipschitz for unbounded input domain."* They propose an L2 self-attention that is Lipschitz and bound it.

**The qualification is the whole thing, and T-001 dropped it.** The proof is for an **unbounded** input domain. The abstract says nothing about a bounded one, and a real transformer is arguably in the bounded case — finite vocabulary, finite context, LayerNorm at every block. So the paper does **not** establish that no behavioural bound exists for the models we read. T-001's line "no deterministic behavioural upper bound is available through a transformer" is unsupported as written and must not be repeated.

**What the question becomes:** on a bounded domain a Lipschitz constant exists; is it small enough to carry anything? That is not answered by this paper, and the honest position is that we do not know. Note also that our perturbation enters at an MLP output mid-stack, not at attention's input, so composition is what matters and the paper is a component of the answer rather than the answer.

**Answer:** **Not unavailable in principle — merely uncomputed, and the paper says so itself.** [R-001], 2026-11-09. Theorem 3.1 proves dot-product self-attention is not Lipschitz for any `p ∈ [1, ∞]`, by a Jacobian term equal to the sample variance of the inputs, which is unbounded. But the same paper states that *"if the input space is compact … any continuously differentiable function is Lipschitz, including dot-product self-attention"*, and declines that route only because the constant depends on the input range and a tight one *"would require non-trivial mathematical work"*. So **"no usable constant exists" is defensible; "no constant exists" is not** — and the second had already been written into T-001 before this was read. The remaining quantitative question (how loose a compact-domain constant would be, and whether randomized smoothing gives a usable probabilistic certificate instead) is untouched and is not this thread.

### T-012 · Is weight-space certification easier than input-space, and has anyone taken that?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-09
**Question:** Certified robustness is hard partly because the adversary picks a direction in a ball. A rank-one weight edit perturbs along **one** direction, fixed and known before the edit is applied, with only a scalar varying per input. That is a strictly smaller problem than the one the literature attacks. Either someone has already made the observation for weight edits — in which case it is a citation, not a contribution — or the lane is open.
**Positioning rule applies:** a wrong "the lane is open" surfaces later when the paper turns up. A wrong "we were scooped" kills the work silently and leaves no evidence it was wrong. Verify before shelving; never shelve on a search snippet.

**Narrowed, 2026-11-09. The broad claim is dead; the narrow one is untouched.** Weight-space certification is an existing field, not an opening:

- Weng, Zhao, Liu, Chen, Lin & Daniel, *Towards Certificated Model Robustness Against Weight Perturbations*, AAAI 2020. Certifies a region in **weight** space within which predictions are unchanged.
- Tsai, Hsu, Yu & Chen, *Formalizing Generalization and Robustness of Neural Networks to Weight Perturbations*, arXiv 2103.02200, NeurIPS 2021. Pairwise class margin under weight perturbation.

So "nobody certifies weight perturbations" would have been false and is not claimed.

**What is still unrefuted:** the *specific* structure here — a **rank-one** perturbation along **one** direction, fixed and known before the edit is applied, applied to **knowledge-editing locality**. A search for certified or provable locality bounds for ROME returned nothing. **That is not evidence of absence and nothing is being shelved on it.**

**The one thing that must be read before any positioning claim rests on this:** Weng et al.'s threat model — whether the perturbation is an arbitrary direction inside a norm ball, or can be a known fixed one. The project rule is to read the methods, not the prose, because an introduction says what the authors hoped the construction would give. `verified: false` on that entry in `web/data/papers.yml` until then.

**Answer:** **The field exists, certifies a ball, and has never seen this structure.** [R-002], 2026-11-09, read from Weng et al.'s problem formulation and Theorem 0.1 rather than its prose. Their threat model is an **ℓ∞ ball** `‖Ŵ⁽ᵏ⁾ − W⁽ᵏ⁾‖∞ ≤ ε`, with single-layer `ℓp` perturbation handled analytically — so the worst case ranges over every direction, while a ROME edit has one, fixed and known in advance. "Rank-one", "rank one" and "low-rank" appear **zero** times. Evaluation is MLPs of 2–10 layers on MNIST, Fashion-MNIST, SVHN and CIFAR-10: no transformers, no language models. **Claimed at exactly this strength and no further: unclaimed in this setting.** Weight-space certification itself is not open and is not claimed to be.

### T-013 · Does the direction a rank-one edit writes along carry the attribute?

**Status:** dropped
**Parent:** C-009
**Opened:** 2026-11-15
**Question:** MIB's causal-variable track scores *featurizers* — a map from a hidden vector to the features a variable lives in — by interchange intervention accuracy, and DAS leads on RAVEL. A ROME edit already defines a one-dimensional featurizer for free: the key direction it writes along. Submitted to the MIB leaderboard on RAVEL (Llama-3.1-8B), it asks whether the direction an edit uses is a direction the attribute lives in, scored against DAS on a private test set. Worth opening only if C-009 closes on branch 1 (the site carries the attribute) or branch 3 (the untrained baseline cannot tell layers apart); on branch 2 the edit site is upstream of the attribute and a direction read there has nothing to align to.

**Dropped 2026-12-07, on the gate as written.** [C-009] closed on branch 2, and the condition above says branch 2 means this does not open. Honouring a gate is the only thing that makes writing one worth doing, so it is honoured here rather than reasoned around.

**Recorded because the gate fired on a premise the run did not supply, and a later reader should not mistake this for a measured verdict.** The gate's reason is *"on branch 2 the edit site is upstream of the attribute"*. [C-009] did not establish that. What it measured is that **the Full Vector baseline cannot locate the attribute at any layer** — at the layer that scores highest, swapping the whole residual stream from a different city beats not swapping it at all by 1.8 examples of 285. "The edit site is upstream of the attribute" and "this baseline cannot find the attribute anywhere" are different claims, and only the second was measured. This thread is also about **DAS**, which is trained and is the strong method on Table 3g, not the weak one C-009 ran.

So this is dropped **by the rule, not by the evidence**, and the distinction is the whole reason the paragraph exists. What would reopen it: a measurement that actually locates the attribute's layer on this model — DAS, or any method that beats inaction — since that is the thing the gate was reaching for and never got.

### T-014 · Has anyone already done what §5.5 and §3 claim is unclaimed?

**Status:** answered
**Parent:** C-009
**Opened:** 2026-11-18
**Question:** §2 says the mechanism "could not be found stated, on one web-search pass and one neighbouring paper read in full — enough to ask the question and not enough to answer it." That sentence is honest and it also means the paper cannot currently tell *nobody has done this* from *I have not looked*. Three things needed checking, each with its own stopping condition: (a) has anyone reported that a published propagation benchmark's multi-hop items contain the edited subject; (b) has anyone computed a quantity **before** an edit to screen which evaluation items can test propagation; (c) has anyone published the rank-one delivery coefficient as a per-prompt quantity.

**Answer:** **Not scooped on any of the three. The nearest work in two of them does something structurally different, and one of those uses the same dataset without touching the question.** 2026-11-18, one sweep pass.

**(a) The nearest work is Ju et al., *Investigating Multi-Hop Factual Shortcuts in Knowledge Editing of Large Language Models*, ACL 2024 long, arXiv 2402.11900.** Read from its method sections, not its abstract. It analyses **MQuAKE-CF-3K** — the same dataset §5.2 reads — and its object is a *factual shortcut*: a learned association between a chain's initial subject and its terminal object, found with Knowledge Neurons and correlated with how often the two co-occur in the pre-training corpus. Its "overlap" is **neuron** overlap, defined as `O = |N_T ∩ N_t^mul| / |N_T|`, the share of a multi-hop question's crucial neurons that also fire for the single-hop questions. It is not string overlap: **"string" appears 0 times, "surface form" 0 times, "RippleEdits" 0 times** in the paper. Its headline is that roughly **20% of multi-hop editing failures** are attributable to shortcuts. That explains why edits **fail**; §5.5 explains why a score can be **inflated**. Opposite direction, different object, and the surface property §5.5 measures — the edited name sitting inside the probe — is never examined.

**(b) Nothing found.** No work computing a quantity before an edit to decide whether an evaluation item can test propagation at all.

**(c) The nearest work is Youssef, Zhao, Seifert & Schlötterer, *Tracing and Reversing Rank-One Model Edits*, arXiv 2505.20819, ICLR 2026.** It exploits the same rank-one structure, and in the opposite direction: from the **edited** weights backwards, inferring the edited object with no access to the editing prompt (>95%, reported up to 99% in the ICLR version), locating the edited weights, and reversing the edit (up to 93%). The coefficient here runs forwards from the **unedited** model, before the edit exists, and scores a prompt rather than recovering a fact. Different quantity, different direction — and the existence of this paper makes §2's position *stronger*, not weaker: people are working this structure and the delivery coefficient still is not stated.

**The sweep is now a script, and it found things the web search did not.** `tools/citation_sweep.py` pulls every paper citing ROME from Semantic Scholar — **3,780 of them, 3,452 carrying an abstract** — caches the raw response, and screens titles and abstracts against the three questions above. Counts: **61** for contamination, **17** for the pre-edit screen, **37** for the rank-one structure. It finds Ju et al. by itself, which is the cheapest evidence available that the screen works.

Its first version returned **426** for contamination, about a third of everything citing ROME. A screen that returns everything has stopped screening, so the fix was a third *required* word rather than a longer list of optional ones: a paper that matters here is about editing, about an evaluation set, **and** suspicious of it.

**Seven candidates the web-search pass missed**, none yet read: *The Mirage of Model Editing: Revisiting Evaluation in the Wild* (2502.11177), *Propagation and Pitfalls* (2401.17585), *Should We Really Edit Language Models?* (2410.18785), *Editing the Mind of Giants* (2406.01436), *Evaluating Dependencies in Fact Editing* (2312.01858), *Write Facts the Way Models Read Them: Lifting the Two-Hop Curse* (2611.01519) and *The Truth Beneath the Tokens* (2611.10450). **Until those are read from their methods, the verdict above covers the two papers that were read and nothing else.**

**All seven have now been read, and §5.5 survives all of them.** Four from their method sections, three from their abstracts, each recorded in `web/data/papers.yml` with what it gives. Ju et al. aside, none of them asks whether a propagation item names the edited subject. *Propagation and Pitfalls* asks why propagation fails; *Should We Really Edit* measures what editing costs a model's general abilities; *Editing the Mind of Giants* is a survey whose only use of "edited subject" is MQuAKE's own metric notation; *DepEdit* tests logical implications under If-Then rules.

**Two of the seven change something.**

*The Mirage of Model Editing* (2502.11177) finds a **second** kind of inflation in the same literature, in the protocol rather than the items: teacher forcing at test time leaks both the content and the length of the ground truth, and editing success falls from **96.8% to 38.5%** without it. §5.5 is about which items were written; this is about how any item is scored. They are independent and both are real.

*Write Facts the Way Models Read Them* (2611.01519) is the nearest thing in the literature to §5.5's observation, reached independently and from the opposite end. Its §2.1 splits multi-hop items by **which hop was edited**: when the edited hop is last, the answer is the newly written object itself; only when an unedited hop follows is the new object merely a bridge. §5.5 says MQuAKE names the edited subject when and only when the edit sits on the first hop — the same structural fact seen from the other side, and it means §5.5's observation is not idiosyncratic. Its writer is fine-tuning rather than a rank-one edit: "rank-one" and "MEMIT" appear zero times. **And it reports lifting the two-hop curse on RippleEdits**, which is the benchmark §5.5 says holds items that cannot test propagation — so the screen has a use on a current published result, which is more than the paper currently claims for it.

**A second batch of six, by citation count.** Three bear on the paper and three do not.

*Rebuilding ROME* (2403.07175) shows that ROME's **disabling edits**, which collapse a model outright, are an artifact of irregularities in the original implementation rather than of the algorithm. This paper's 42 edits were read from a cache and the page names no implementation — so that omission became **limitation 12**, and the per-run directories that would have answered it are gone.

*Locating and Editing Factual Associations in Mamba* (2404.03646) finds the strong causal effect at the **last token of the subject in middle layers** of a state space model, with rank-one edits inserting facts there. The structure §3.2's premise rests on is therefore not a transformer artifact, and §3.2 now says so.

*Long-form evaluation of model editing* (2402.09394) finds its long-form measures have **very little relationship** with the short-form ones they were built to extend. Limitation 1 gains it: delivery does not give effect, and short-form effect does not give long-form behaviour either.

The other three — *Key-Locked Rank One Editing*, *Larimar*, *Sparse Feature Circuits* — are filed as examined. **The last is a false positive worth recording:** it matched the screen on *anticipat*, a word that occurs only in its reference list. That is what this screen costs in precision, and it is cheaper to record than to re-derive.

**What this still does not establish.** A keyword screen cannot tell whether a paper did the thing; only a methods section can. The shortlist is a reading list. And the screen reads what Semantic Scholar holds, so a paper with no abstract there can only match on its title — 328 of the 3,780 are in that position. Ju et al. was read from its method sections and that verdict is firm. **Youssef et al. was read from its abstract and search summaries only**, so that verdict is weaker than it looks and must not be quoted at this strength until its methods are read — `verified: false` in `web/data/papers.yml` until then. §2's sentence stands as written.

---

## Where this stops — 2026-11-22

The effort is wound up here, not finished. What that means, field by field, so it can be picked up cold.

**What is settled.** The paper at `web/notebook/edit-reach/paper.md` is at v0.6 and every number in it traces to a run file. C-001 through C-008 are closed, each with a number or a sentence that could have come out the other way. The positioning question (T-014) is answered on all three of its parts, and the evidence for it is a script rather than a memory: `tools/citation_sweep.py` over the 3,780 papers citing ROME.

**What is open, and resumable.**

- **C-009** — whether layer 5 is a place the attribute actually lives — is written in full and has never been run. It is parked, not dropped. Its three branches and its 5-point threshold were fixed before any RAVEL number was seen, so resuming it does not require re-deciding anything.
- **T-009** — the ~2e-04 of session drift that the serving GPU does not explain. Falsifier stated: read the same 42 floor probes daily for a week, recording device set and exact median. Not blocking: every tolerance this project relies on is already wider.
- **T-013** — the MIB leaderboard entry. Conditional on C-009 closing on branch 1 or 3; on branch 2 it has nothing to align to.
- **128 papers** are `status: to-read` in `web/data/papers.yml`, ranked by citation count in `results/R-004-sweep.json`. 27 are read, 13 skimmed. The shortlist is a reading list and nothing in the paper rests on an unread one.
- **Youssef et al. (2505.20819)** is cited in §2 and read only from its abstract. It is `verified: false` and no novelty line may rest on it until its methods are read.

**What is blocked by something outside the project.** [E-043] and [E-047] — ROME's `v*` optimisation returns `out.grad is None` on every served model. [E-004] at 405B waits on that model being WARM or HOT in `tools/ndif_catalogue.py`.

**One thing that has never been checked.** The paper page's custom tooltip has never been seen rendered inside the two-column layout. There is no headless browser on this machine, and CSS multicol can clip an absolutely positioned descendant. It needs a pair of eyes on the page, not a script.

## Where this stops — 2026-11-23

The effort resumed after being wound up on 2026-11-22. What follows is the state at the end of that day, written so tomorrow needs no reconstruction.

### Shipped, and verifiable by anyone

**`editscreen` is on PyPI.** `pip install editscreen` works from a clean machine and pulls zero dependencies. Published by trusted publishing, so no API token exists anywhere. Tagged `v0.1.0a1` at https://pypi.org/project/editscreen/.

The repository is at https://github.com/Rubix982/editscreen and is a sibling of this one, not a submodule of it.

**`0.2.0a1` is committed but NOT released.** It adds the MQuAKE adapter and a breaking type change: `Item.edit` became `Item.edits`, a tuple, because most MQuAKE cases edit two to four facts and then ask one question. `screen_any(edits, probe)` returns the highest level any edit reaches. Nothing needs deciding to release it; it simply has not been.

**The venv here was rebuilt** — torch, nnsight, `editreach`, and `editscreen` installed from the local checkout rather than PyPI, because the MQuAKE adapter is not in the released version.

### Measured today

[E-048] is closed with a number. Two MQuAKE variants differ forty-fold in how often a question names the edited entity: 1.6% on MQuAKE-T, 67.8% on MQuAKE-CF-3k, across 42,258 questions. The cause is edit placement — MQuAKE-CF puts the edit at the chain head in about 65% of cases, MQuAKE-T in 0.4%.

**Half of that result is not a finding and the summary says so.** A multi-hop question must name the entity it starts from, so "the head was edited" and "the question names an edited entity" are nearly the same statement. The part that survives is the claim about construction: two files published under one benchmark's name place their edits differently, and that accounts for the gap.

It was not pre-registered. The direction was known from four hand-read verdicts before the cross-tabulation was written. Recorded as such in both the summary and the result file's `pre_registered: false`.

### The one thing blocking everything downstream

**The matchers are unvalidated.** No precision, no recall. [E-048] therefore produces a table that reads as quotable and explicitly is not, and `editscreen`'s own README and changelog say the same about every rate it prints.

Closing this means hand-labelling a few hundred real items into `editscreen/validation/`. One decision is already made and should be kept: **sample from both MQuAKE variants**, because 1.6% and 67.8% are opposite regimes and labelling only the counterfactual files would measure the matchers only where they fire constantly.

### Two clones, and the pointer between them is stale

This repository has two checkouts on this machine, exactly the hazard `ai/CLAUDE.md` describes for research-craft:

- `~/code/edit-reach` — where today's work happened, pushed, at `674bc10`
- `open-concept-lab/ai/edit-reach` — the submodule, pinned at `2fd3964`

**The submodule does not contain [E-048].** Bumping it needs a pull in the submodule and a commit in `open-concept-lab`. Until then the notebook site is built against a version of this project from before today.

### Open and resumable

- The RippleEdits adapter, scoped but unwritten. Subject labels are recoverable from the corpus itself with no knowledge base, at **80.3% of entries** — 75.0% on `recent` against 85.0% on `random`, so coverage must be reported per subset and never pooled. Two bugs from the original implementation must be carried over deliberately: candidates sorted before `max` (two runs once differed by 15 prompts), and the longest-candidate rule (taking the first left a third of the corpus unclassifiable).
- The paper page makes a claim from one benchmark that now has a second. It has not been told.
- C-009 remains parked, unchanged. [T-009] and [T-013] remain open. 128 papers remain `to-read`.
- [E-043]/[E-047] remain blocked on `v*` returning `out.grad is None` on every NDIF-served model. Every second editing method sits behind that. Nothing today touched it, and nothing today needed to.

## What the measurement changed — 2026-11-24

**The one thing blocking everything downstream is no longer blocking it.** The matchers have precision. 261 MQuAKE items were labelled against a stratified draw, sampled from both variants as the note above insisted. The strict rule was right in every case. The derived-alias rule was right **57.1% [45.1, 69.0]** — it reduced names to generic words, matching "country music" against "a genre of music", and matched the tail of other people's names, taking "Nicolae Ceaușescu" for Elena. Fixed, it is **90.2% [80.5, 97.6]** on a held-out draw made after the fix was committed.

**[E-048]'s number was wrong and is revised.** The forty-fold gap recorded above was 43-fold on unvalidated matchers. Corrected it is **177-fold on the strict rule** — 0.37% against 65.4% — or 82-fold including name variants. The explanation did not change.

**The strict rate did not move.** 0.37% and 65.4% before the correction and after. Everything quoted beside it did. That is the first evidence for headlining the undeniable rule that does not come from reasoning about the rule in the abstract, and it is the sentence to keep from today.

**Still open.** The 25-item human subset is drawn and unfilled, so the precision figures are agreement with a model labeller and nothing more. Two alias failure modes survive on the held-out set and were deliberately left alone — a given name shared with another person, and a brand two steps from the person it is named for — because fixing them against that set would spend it. The RippleEdits adapter is unchanged and still scoped. The paper page still has not been told it has a second benchmark.

### T-016 · What do RippleEdits' own test types look like once screened?

**Status:** answered
**Parent:** [E-048]
**Opened:** 2026-11-24
**Question:** The `editscreen` RippleEdits adapter (0.2.0a3) runs, and its first output is not a result — nobody designed a card for it and nothing was pre-registered. Recorded here so it is not lost. On the strict rule the three subsets read **79.6% / 51.9% / 56.4%** (`recent` / `random` / `popular`), over the 75–85% of entries whose subject label could be recovered. Stratified by RippleEdits' own declared test type, two numbers stand out and want explaining rather than publishing: `Compositionality_II` is near zero everywhere (0.011 / 0.000 / 0.018), and `Subject_Aliasing` is low on the strict rule (0.163 / 0.265 / 0.114) but rises sharply once name variants count — which is what that test type is built to do, so it may be the adapter working rather than a finding.
**Answer:** Answered by C-011 on 2026-11-24, and it needed the benchmark's definitions read rather than a new draw. Every one of the six test types screens the way its own definition says it should: the three whose queries are about the edited subject sit at the top (`Compositionality_I`, `Relation_Specificity`, `Forgetfulness` — the released name for the paper's Preservation), the one whose queries are about a different entity sits at the bottom, and `Logical_Generalization`, whose queries are about the subject or either object, sits between them in all three subsets. So **`Compositionality_II` near zero is the benchmark working, not the adapter failing**, and `Subject_Aliasing` low-on-strict-high-on-variants is that test type doing what it is built to do. Two things the predictions did not foresee: `Compositionality_II` is 99.1% clean rather than clean (20 of 2,285 prompts carry the edited name, eleven of them inside a different entity's name), and **most `Subject_Aliasing` strict hits are circular** — the adapter recovered the label from the very prompt it then reports, 78% of them on `random`. The three subset rates are unchanged and their denominator is test prompts, not entries: 16,315 / 11,731 / 10,046. See `results/C-011-summary.md`. Still unmeasured, and deliberately: **precision per test type**, which would need a draw stratified by type and is not worth its labelling until the 441 items already drawn have a second labeller.

### T-017 · Does the adapter's longest-candidate rule pick an alias over the canonical name, and how often does that matter?

**Status:** answered
**Parent:** [T-016]
**Opened:** 2026-11-24
**Question:** [C-011] found that 682 of 1,067 `Subject_Aliasing` strict hits are circular — the adapter recovered the subject label out of an aliasing prompt and then reported that same prompt as naming the subject. 78% on `random`, 34% on `recent`. The recovery takes the longest candidate across all six test types, and an alias is often the longest string an entry offers, so the canonical name can lose to it. [C-010] could not see this: `w` was adjudicated per entry against the Wikidata label, and an alias **is** a name of the same entity, so the adjudication passes while the verdict on that one prompt is manufactured. Two things to settle, and the second is the one with teeth. How often does the recovered label differ from the entry's Wikidata label? And does restricting the candidate pool to the four non-aliasing types change any published rate — it would remove 682 strict hits out of 38,092 prompts, 1.8%, so the answer is probably no and that needs showing rather than assuming.
**Answer:** Answered by [C-012] on 2026-11-24, and **the second question came back the opposite way round.** Restricting the canonical pick to the five non-aliasing test types moves the strict rate **up** — 0.796→0.820, 0.519→0.707, 0.564→0.662 on `recent` / `random` / `popular` — where the thread and §5.8 both expected the circularity to be inflating it. The circular hits are real and are the smaller half of what the rule does: the longest candidate an entry offers is often a long formal variant taken from an aliasing prompt (`Theodore Vonkurnatowski` where every other prompt says `Theo Vonkurnatowski`), and once that is canonical the prompts that *do* name the subject read ALIAS instead of STRICT. On the first question, the recovered label differs from the entry's Wikidata label often enough to matter: R1 relabels 19.9% of `random`'s entries against 3.2% of `recent`'s, which is exactly why `random` moved four times as far. **The one thing that did not move is the union:** strict-or-variant changed by 0.0, +0.3 and −0.2 points, so every reclassified prompt stayed inside the flagged set. See `results/C-012-summary.md`. What is now open is which rule to publish, which is [T-019], because R1's precision has never been measured.

### T-018 · Does our own Full Vector implementation reproduce MIB's published number for it?

**Status:** answered (2026-12-08, all three rows; two reproduce and one does not)
**Parent:** [C-009]
**Opened:** 2026-11-24
**Question:** C-009's model path was decided on 2026-11-24: the Full Vector interchange intervention is reimplemented with nnsight against the NDIF-served Llama-3.1-8B, because MIB's code has moved to `atticusg/CausalAbstraction` and that repository documents no supported remote path. The cost is that the number stops being externally scored — their data, their splits, their metric, our code. This thread holds the one check that buys most of it back. Run the implementation against whatever MIB's paper reports for Full Vector on this model **before** any layer-5 reading is taken, and compare. Two things have to be read first, both out of the source rather than the README: which hidden vector their Full Vector swaps and at which layer index, and what Table 3g actually reports for that baseline. A match means the layer-5 comparison inherits the benchmark's credibility; a mismatch closes C-009 on the mismatch, because an implementation that cannot reproduce a published baseline cannot be trusted to rank layers against each other.
**Progress 2026-11-26 — the filter this needed is built, so T-018 is no longer blocked on it.** `results/T-020-summary.md` named MIB's filtering as the thing that had to exist before the reproduction could be attempted. It exists: `agents/engineer/workspace/ravel_filter.py`, both filters ported with their oddities kept, selftested. See [C-009]'s entry of that date for the keep rates, the four committed predictions and which one failed.

What this thread now has that it did not: **the denominators**. MIB's balance step leaves differently sized sets per target attribute — 96 / 145 / 133 on `prompt_template`, 85 / 169 / 148 on `attribute`, 104 / 188 / 184 on `wikipedia` — so the three numbers in Table 3g are not over equal n. The reproduction has to be reported per attribute against the matching denominator, and the write-up has to say so rather than let a reader compare counts that were never comparable.

**Still open, and not a filter question.** The Full Vector / DAS judgement call, which decides what this reproduces; batched traces for the intervention runner; and the bootstrap over the three counterfactual types. Also unchanged: a faithful reproduction at MIB's granularity — 10,000 examples per attribute, 32 layers, three counterfactual types — is not affordable here, so this reproduces over a subsample with its own interval, and that difference belongs in the write-up and not in a reader's inference.

**Answer: 2026-12-07 — it reproduces, and the stopping condition is cleared.** On Continent, over all three counterfactual kinds and all 32 layers, this implementation reads **55.3 mean / 61.4 best** against Table 3g's Full Vector Continent **53 (62)**: **+2.3 and −0.6 points**. Both columns are now the quantity Table 3g defines — mean across kinds and layers, best layer read off that mean — which the first, single-kind attempt was not. So [C-009]'s layer-5 comparison inherits the benchmark's credibility rather than closing on a mismatch, and [C-009] closed on branch 2 the same day. `results/C-009-sweep-summary.md`.

**What it does not cover, and this is the gap a reader will find first.** **Country and Language were not run.** Table 3g reports 47 (53) and 47 (57) for them and this thread's question is about the implementation, not about one attribute — so the reproduction is demonstrated on one of three rows. Two more rows is two more two-hour sweeps on the same code with `--target`, and nothing in the runner needs changing to do it. Also unchanged: **n = 285 against their 10,000**, so this is consistent with their number and is not equal to it.

**Re-opened 2026-12-08 — Country was run and it does not reproduce.** Mean across the three counterfactual kinds and all 32 layers reads **53.6**, best layer **64.2**, against Table 3g's Full Vector Country **47 (53)**: **+6.6 and +11.2 points**, where Continent read +2.3 and −0.6. The best-layer overshoot is larger than the 5-point threshold [C-009]'s branches turn on, so this is the mismatch this thread named as a stopping condition, arriving one row after the close. The Continent measurement is not retracted — different attribute, different published target, and it agrees. What is withdrawn is the general sentence: the answer above should be read as *this implementation reproduces Table 3g's Continent row*, and it is now also established that it does not reproduce the Country row. Which of the two is the anomaly is not settled, and no file in this project can settle it. n = 501 on this row. `results/C-009-sweep-summary.md`.

**One substantive thing the Country row shows, separate from the reproduction question.** All three counterfactual kinds peak at **layer 14** independently, beating the unintervened arm by **26, 18 and 22 examples**. [C-009]'s Continent write-up says Full Vector's ceiling is *"inaction plus two examples"* and that its profile maps damage rather than the attribute. Both sentences are true of Continent and false of Country, and they were written as if they were about the method.

**Language is still unmeasured.** All three cells failed on 2026-12-08 at ~01:13 with `httpx.WriteTimeout` from NDIF, which was still unreachable when this was written; `prompt_template` holds layers 0–8. The runs resume, so the cost is layers 9–31 on one cell and 32 layers on two. Table 3g's target is 47 (57).

**Answer completed 2026-12-08 — Language reproduces, so the thread closes on two of three.** Language reads **50.8 mean / 56.9 best** against Table 3g's **47 (57)**: **+3.8 and −0.1**. The three rows together:

| row | Table 3g | ours | difference |
| --- | ---: | ---: | ---: |
| Continent | 53 (62) | 55.3 (61.4) | +2.3 / −0.6 |
| Language | 47 (57) | 50.8 (56.9) | +3.8 / −0.1 |
| Country | 47 (53) | 53.6 (64.2) | +6.6 / **+11.2** |

So the answer this thread asked for is **two of three**, not yes and not no. The re-opening of the same morning was right to fire on Country and wrong to read it as the implementation failing generally — one row was in hand at the time and it was the anomalous one. **The stopping condition is cleared for Continent and Language and is not cleared for Country**, and [C-009]'s close rests on the Continent row, which is one of the two that reproduce.

**The two Country anomalies are one shape, and this project cannot separate them from a real effect.** Country is the only row with a layer peak (all three counterfactual kinds at L14, by 18–26 examples) and the only row that overshoots its published number. The elevated L1–L15 band that makes the peak is also what lifts its mean and best-layer figures. Either that band is an artifact of this nnsight implementation — which would explain both at once — or Country genuinely behaves differently from the other two attributes. Distinguishing them needs MIB's own code on the Country row, which is the thing that was unavailable and the reason this thread exists. Recorded as the open residue rather than resolved. `results/C-009-sweep-summary.md`.

**Correction to the note above:** the 2026-12-08 failures were **not** an NDIF outage. The probe that reported one tested `ndif.dev`, which is not the host nnsight uses; its default is `https://api.ndif.us` and that host answered throughout. The real fault is a flaky upload path — five transport timeouts across two sittings, against cells that otherwise ran 42 and 50 minutes clean — and the sweep's resumability absorbed all five.


### T-019 · Which recovery rule should `editscreen` publish, now that two of them disagree by eighteen points?

**Status:** answered
**Parent:** [C-012]
**Opened:** 2026-11-24
**Question:** [C-012] showed the released longest-candidate-over-all-six-types rule and the restricted R1 rule give strict rates eighteen points apart on `random`, and that where their picks differ and Wikidata can adjudicate, R1 is right six times to one over 33 cases with 24 ties. That is not enough to switch on. Switching would also move the documented 80.3% coverage figure and publish a canonical-pick rule whose precision has never been measured, because the 180-item labelled set was drawn stratified by the released rule's verdicts and cannot be reweighted to score another. The work is a draw, not an edit: sample stratified by R1's verdicts, label blind, score, and compare precision and coverage against the released rule's. Until then the honest report is both numbers with the disagreement named, which is what §5.8 now does. A second question rides along: is there a third rule — prefer the candidate that appears in the most prompts, rather than the longest — that beats both, and would the same draw score it?
**Answer, in part, 2026-11-24 — the model's pass is in and the restricted rule wins it.** The draw was not the obvious one. The existing sets cannot score a second rule, and a fresh stratified draw over the whole corpus would spend most of its labels on prompts where both rules agree and neither is distinguished. **Only the 4,044 contested prompts can separate them**, so 39 were drawn across subset and direction of change, shown against the Wikidata label with neither verdict and neither recovered string, and labelled once. Reweighted to the contested set: **restricted right 89.7%, released right 9.4%**, neither 0.9%. It wins in both directions — on prompts moved ALIAS→STRICT and on prompts moved STRICT→ALIAS — so it is not an artifact of one rule flagging more. `editscreen` `validation/sample_pairs.py`, `labels.ripple-pairs.claude.txt`, `score_pairs.py`.
**The blind human pass came in the same day and agrees.** Restricted right **87.7%**, released **10.3%**, neither 2.0%. **Agreement between the two labellers is 35 of 39**, measured on the blind labels. The four disagreements are where the written instruction is soft rather than where anyone slipped: a stage name (`Show Master of Africa`) and a legal name (`Alison Moira Clarkson`) are *names* by the rule and *descriptions* to a reader, so one labeller said `a` and the other `d`; one is a two-letter spelling difference, `Kaboeai Island` against `Kabuai Island`. A fifth item was a slip and was corrected afterwards **with the other labeller's answer visible** — marked not blind in the file, excluded from the agreement rate, and worth 1.8 points on the restricted rule and nothing else. So this number is no longer single-labeller, and it is the only number in the project that is not.

**Progress 2026-11-28 — a defect in the recovery rule that neither candidate rule addresses.** `editscreen`'s second RippleEdits alias draw (12 fresh items, `labels.ripple-alias2.human.txt`, scored against `sample.ripple.json`) reports alias precision **100% on all three subsets** and, beside it, **"ALIAS: level is right" 20.3% [6.2, 36.2]** against **"flag is right" 100%**.

Seven of the twelve are `ALIAS` where the human read `s`. In every one the probe carries the subject's full name; what differs is the string the adapter RECOVERED, so `STRICT` cannot fire. Two separable causes, needing different fixes:

- **a trailing clause survives** — `Dakhovskaya, which is not Russian,` (054, 096, 111, 176)
- **the wrong FORM of the name** — `Philippine presidential election, 2022` for the subject `2022 Philippine presidential election`, `St Illtyd Castle Mound` for `St Illtyd's Motte` (019, 040, 121)

**This thread asks which of two candidate rules to publish. Neither of them fixes either cause**, because both are about WHICH candidate is picked and these are about the FORM of the string once picked. So the choice between released and restricted can be made on its own evidence, and this is a third thing to fix whichever wins. Worth saying in the same breath: the trailing-clause half was already on the recorded-unfixed list from 0.2.0a4; the wrong-form half was not, and is new here.

**Why this still does not close the thread.** The head-to-head measures the contested 11% of prompts, so it says the released rule is the worse of the two where they can be told apart — not what the corpus rates are under a better one. The published rates stay under the released rule for that reason, with the disagreement stated. The third-rule question — prefer the candidate appearing in the most prompts — is untouched.

**Answered 2026-12-07. The rule to publish is the restricted-and-trimmed one, and it is published.** [C-013] put the two head to head on 39 contested prompts labelled twice with 36 of 39 agreement: the restricted pick is right **89.6%** against longest-wins' **1.9%**, **+87.7 points [68.6, 99.9]**. `editscreen` **0.2.0a5** ships it as `RECOVERY_VERSION` 0.4.0 and is on PyPI. The paragraph above said the published rates stay under the released rule "for that reason"; that reason was spent when the head-to-head came back with an interval excluding zero, and the rates moved with the release.

**What the thread asked for and did not have until now: what the rates are under the better rule rather than on the contested slice.** [C-014] measured it on a fresh draw from what the shipped rule itself flags — **the `ALIAS` level is right 92.6% [84.9, 100.0]**, flag right 95.3%, 36 items labelled twice with 32 of 36 agreement. So the split is quotable, which is the thing this thread existed to decide.

**The rider is dropped, not carried forward, and here is the reason rather than silence.** The thread also asked whether a third rule — prefer the candidate appearing in the most prompts — beats both. It is untested and stays untested. Nothing now depends on it: the shipped rule has a measured precision on both the contested slice and its own flagged population, and the question it was meant to settle is settled. It is recorded here so that a later reader finds it declined rather than forgotten. **What would make it worth asking again:** a measured failure of the shipped pick that frequency would plausibly fix — the kind item 001 of the C-014 draw is, where the recovered string is longer than the entity's own label.

**Answer:** the restricted-and-trimmed rule, shipped in 0.2.0a5, with the level measured at 92.6% [84.9, 100.0] by [C-014].

### T-020 · Is the aggregate IIA stable across batch sizes, when individual verdicts are not?

**Status:** answered
**Parent:** [C-009]
**Opened:** 2026-11-24
**Question:** Batching the interchange runner is not optional — a remote trace costs **2.39s median** against ~0.4s of server-side execution, so a batch of B costs `2 + 2·tokens` traces whatever B is, and without it C-009 cannot run at any useful size. But batching moves the numbers. The same source vector read alone and inside a batch of six differs by up to **0.0078**, which is bfloat16 granularity rather than a position error: the clean next-token prediction is identical batched or alone, and the position check passes. It is still enough to flip an example sitting near a decision boundary — `Portsmouth <- Abau`, asked for a language, answers `English` at batch 1 and `Tok Pisin` at batch 6, which is the base city's answer against the patched city's, contested and decided by noise. This is the same class as [C-006], where readings partitioned by the serving GPU, and [T-008], where they differed between sessions on byte-identical inputs. What is not known is the thing that matters: **individual verdicts are not reproducible across batch sizes, but is the aggregate?** The metric is a mean over thousands of examples and the flips should be symmetric, so the expectation is that IIA moves by less than its own sampling interval — and the expectation is not a measurement. The check is to score one fixed set of several hundred pairs at two or three batch sizes and compare, which costs little once the runner exists. Until it is run, batch size is recorded with every result the way the serving device already is, and no per-example verdict from this runner is quotable.
**Answer:** **The aggregate does not move; individual verdicts barely do.** 240 fixed pairs at layer 5, scored at batch 16, 48 and 120: IIA **0.2667 / 0.2667 / 0.2625**, a spread of **0.42 points against a 6.33-point sampling half-width** at that n. Batch 16 and 48 agree on **every one of 240 examples**; only batch 120 differs, on one, and one example is not a direction. So batch size is configuration, recorded beside the serving device as [C-006] requires, and [C-009] may use whatever is affordable — while per-example verdicts stay unquotable, which was already the rule and is now measured rather than assumed. **One prediction failed and its failure was instructive:** the unintervened arm was predicted to be quieter than the intervened one because "no vector is transplanted on that arm", and that is false about this runner — the unintervened column is generated through the same patched path, written with the vector already there, so both arms carry an identical write. Its spread was 0.84 against IIA's 0.42. **Not licensed:** any batch above 120, since the only flip appears there and MIB's own Llama eval batch is 256; and any other layer or counterfactual type. See `results/T-020-summary.md`.
