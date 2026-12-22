# Validation

The instrument is validated in two layers, per its design: planted truth
(synthetic archives whose right answers are chosen) and a frozen calibration
corpus of real repeated-draw logs whose rulings are byte-compared in CI.

## Layer one: planted truth

Every estimator has known-answer tests against the generator
(`tests/test_known_answer.py`): the flakiness U-statistic recovers the planted
`2q(1-q)` rate, the single-draw flip rate matches the normal approximation at
the planted gap, planted grader defects are counted exactly, and the drift
guard fires on planted version changes, single-draw corruption, and monotone
drift. The selection null is itself calibrated: on null-structured archives its
p-values do not systematically reject, and planted draw-coherent structure
(which i.i.d. per-cell resampling cannot produce) lands outside the null band.
A test also pins the trap the design warns about: within-cell permutation
changes nothing (every statistic is a function of per-cell pass counts), which
is exactly why the null resamples verdicts (LMN-RNK-006).

The gate's operating point is measured directly: see
[Gate sensitivity](spec/sensitivity.md) for the full sweep. Headline: at
n=1500, k=8, ~2% flaky items, the gate resolves a 0.5 pp true gap at >= 80%
pass rate with a measured false-pass rate <= 2% at true gap zero. At k=2 it is
conservative, needing ~5 pp.

## Layer two: the calibration corpus

Per-draw verdict tables graded read-only from the Spaghetti-Architect
committed archives (4 models, k=8 draws, temperature 0, deterministic
exact-match graders, one OpenAI-compatible endpoint), frozen under
`calibration/spaghetti/` with golden rulings that CI regenerates byte-for-byte
from the committed tables.

**Cross-check against independent prior analysis.** The comprehend-dev regrade
reproduces the number the research programme computed with its own independent
script exactly: 99/6000 cells mixed (1.65%), per-model 31/23/20/25. The
refactor-dev regrade (a limb no prior script had regenerated) lands at
291/6000 (4.85%), independently consistent with the upstream repository's own
4.9% docstring assertion.

### What the instrument rules on this corpus

| split | aligned items | mixed cells | misranking draws | pair rulings |
|---|---|---|---|---|
| comprehend_dev | 1500 | 99/6000 (1.65%) | 0/8 | 6/6 SIGN-STABLE |
| comprehend_test | 1846 | 163/7426 (2.19%) | 0/8 | 6/6 SIGN-STABLE |
| refactor_dev | 1500 | 291/6000 (4.85%) | 0/8 | 6/6 SIGN-STABLE |

Every one of the 18 within-task pair orderings is SIGN-STABLE across all 8
single-draw leaderboards, with zero drawn ties. Not one of the 24 single-draw
leaderboards misranks any pair. The smallest pooled gap anywhere
(Llama-3.3-70B vs Mistral-Small on comprehend_test, +1.52 pp) still clears its
minimum detectable difference eight-fold; the median pair clears it ~50-fold.
Because zero flips at k=8 bounds the per-draw flip probability only below
0.312 (one-sided 95%), every SIGN-STABLE ruling prints that bound beside
itself.

**This is a clean null, and it was predicted.** The four models are a
deliberately spread capability ladder: a model's score cannot move between two
draws by more than its mixed-cell share, so with pooled gaps of 1.5–28.6 pp
against mixed shares of 0.7–7.8%, sign flips were arithmetically nearly
impossible on this substrate. The corpus therefore validates the instrument's
plumbing on real data and demonstrates the ruling a well-separated ladder
*should* get. It does not exhibit the misranking phenomenon, which is already
published elsewhere (single-run evaluations misranking close models ~29% of
the time on other benchmarks). An archive of *close* models is where the
SIGN-UNSTABLE limb earns its keep. The planted-truth layer covers that regime
by construction.

Further readings from the corpus, all with their scope caveats machine-embedded:

- **Stable-items-only view**: the stable-only orderings match the headline
  orderings; per-pair sign survival is 70/70 across every disjoint
  classify/rank split on all three tables, and the selection null shows the
  stable-only gaps *shrink* slightly relative to what selection alone predicts
  (t_gap at the null's far low side). There is no tidiness artifact to
  misread, and the stable-only ranking remains a view, not a correction.
- **Drift guard**: UNAVAILABLE on all twelve (model, task) scopes. The
  archives carry no `collected_at` and no per-draw `model_version`, so limen
  refuses to certify drift absence. The position-proxy sub-checks (the
  `raw_outputs` index is collection order within each item) found no positional
  effect, which by design reports UNAVAILABLE, never PASS.
- **Grader defects**: the check runs (raw hashes are stored) and finds 0
  byte-identical verdict flips in 6,143 discordant draw pairs across the three
  tables, consistent with the graders being deterministic code paths.
- 14 upstream stub records (failed fetches, no stored completions) were
  skipped and counted, never silently graded; see
  `calibration/spaghetti/MANIFEST.json`.

### Kill tests for the 0.2.0 audit sections

Release 0.2.0 added the gap-survival audit and the variance-component
section. Three kill tests for this corpus, each with a threshold stated in
advance, were committed to the project's planning documents on 2026-07-26,
four days before the release; they entered this repository together with
their results in the 0.2.0 release commit. The numbers below come from the
committed goldens (`calibration/spaghetti/rulings/cal1/`, rulings spec
1.0.0), which CI regenerates byte-for-byte. Two tests survived and one
fired.

(Corrected 2026-11-02: this section used to call the three tests
"pre-specified" without their committed thresholds, described KT2 as
"rulings must hold up under strata and leave-one-language-out" and KT3 as
"the saturation rollup must report association without inventing
mechanism", and presented both as passing. The committed tests are a
migration prediction (KT2, survived) and a directional saturation
prediction (KT3, fired); the headings and verdicts below now follow them.
Every number is unchanged.)

**KT1 — the partition must not degenerate.** Committed threshold: the test
fires if at least 99% of items have zero instability. It survived, as the
mixed-cell rates already suggested: more than 1% of (model, item) cells are
unstable on every table. The partition keeps 1,299–1,457 of 1,500 items per pair (1,742–1,790 of 1,846 on
comprehend-test), and all 18 pair orderings rule SURVIVES. The decisive-item
margin (how many stable items, removed adversarially largest-first, it takes
to change the ruling) runs from 18 (Llama-3.3-70B vs Mistral-Small on
comprehend-test, the smallest-gap pair) to 468; the share of each pooled gap
riding on unstable items runs 4.8% to 43.4%. The selection null manufactured
zero SIGN-INVERTS rulings in 1,000 replicates on every one of the 18 pairs.
The per-system retry-free-coverage comparison (arXiv 2606.00920) agrees with
every u_i ruling here while the two criteria disagree item-wise on 51–897
stable-but-always-wrong items per pair (Jaccard overlap of the exclusion
sets 0.06–0.69): on this corpus the two criteria reach the same verdicts
for different reasons.

**KT2 — gaps migrate onto unstable items.** Committed threshold: the
prediction is refuted if every pairwise ordering keeps its sign and shrinks
by less than its own replicate noise band when unstable items are removed.
It survived: every ordering keeps its sign, but every gap shrinks by more
than its band (0.22–1.60 points against bands of 0.15–0.43). With
per-language stratification (floor 30), 89 of the 90 language-stratum
rulings are issued; on comprehend-dev all 30 rule SURVIVES, and the noise
concentrates where the gaps are thinnest: refactor-dev javascript rules
FALLS-INTO-NOISE for 3 of 6 pairs and python for 2 (plus one stratum-level
UNAVAILABLE on a pooled tie). Leave-one-language-out re-rulings hold on 89
of 90 (table, pair, held-out language) subsets. The one flip is informative,
and it is printed here rather than smoothed over: DeepSeek-V4-Flash vs
Llama-3.3-70B on refactor-dev — the pair with the largest unstable gap share
(43.4%) — falls into noise when java is held out, because its java stratum
(SURVIVES 6/6 across pairs) carries the gap. Leave-one-profile-out was not
run: with 3 profiles the subsets are two-thirds removals, which this corpus
cannot support as a stability probe.

**KT3 — the unstable share rises with stratum saturation.** Committed
threshold: the directional prediction is killed if the Spearman correlation
between stratum saturation and unstable share is at most zero in two or more
of the six pairs. It fired: on every table at least two of the six pairs
have rho ≤ 0 over the language strata, whether the share counts unstable
items or the unstable part of the gap. Across label keys the association has
no consistent sign: for the
first pair alone, language gives rho 0.3 / 0.4 / −0.7 across the three
tables, scale gives −0.60 / −0.37 / −0.95, variant gives 0.31 / −0.26 /
−0.35, and profile's ±1.0 rests on 3 strata. The rollup prints `n_strata`
beside every rho, and the scope block carries
`NO_SATURATION_MECHANISM_CLAIM`. The directional prediction does not hold on
this corpus.

**Variance components, pre-specified outcomes.** Before computing, two
readings were fixed: a draw main-effect component indistinguishable from
zero means the instability is item-local with no draw-wide effect; a nonzero
one means some draw index systematically differs (an infrastructure or
ordering effect the drift guard should then be pointed at). The corpus
lands on the first reading in eleven of its twelve (model, task) scopes:
raw draw components within ±8.0e-06 with intervals containing zero. The
twelfth (Llama-3.1-8B on refactor-dev, raw 8.0e-06, interval
[2.0e-06, 2.9e-05]) is the pre-specified nonzero limb, at a magnitude no
leaderboard could notice. The item facet carries 74.8–99.1% of the
variance and the item-by-draw residual 0.9–25.2% (nine of twelve scopes
at or below 4%), which is where the 1.65–4.85% mixed cells live. All
intervals carry the low-draw-levels warning (k=8 is below the 20-level
floor), as designed.

### Boundary

These results are statements about the verdict stability of those committed
archives as re-analysed here: instruments over the same population as the
upstream project's own reporting. They are not claims about any table
published from that ladder elsewhere, and never statements about which of the
four models is better ([Honesty](honesty.md)).

## Layer three: reproducing a published number on third-party data

The strongest thing a measurement instrument can prove about itself is that
it recovers a published statistic on data it did not collect. limen was run
over the released artifact of Bjarnason, Silva and Monperrus, *On Randomness
in Agentic Evals* (Zenodo, doi 10.5281/zenodo.18684663, CC-BY-4.0): six
configurations on SWE-Bench-Verified, 500 instances, ten identical runs each.

The paper reports single-run pass@1 varying by 2.2 to 6.0 percentage points
depending on which run is selected, with standard deviations above 1.5 pp at
temperature 0. limen's per-configuration noise floors span ranges of exactly
2.20 to 6.00 pp, with sd reaching 1.64 pp at temperature 0. On the same data
the instrument adds what the paper did not report: 8 of 10 single-run
leaderboards misrank at least one pair; all three same-model temperature pairs
rule SIGN-UNSTABLE while the 12 cross-model pairs clear their MDD 2.1x to 49x;
and 34.3% of cells are mixed across identical runs (against 1.65% on the
comprehend-dev calibration split). Identical patches that graded differently
are rare: at most 0.9% of any configuration's discordant run-pairs.

(Corrected 2026-12-22: the released archive stores the harness reports of
nano-agent DeepSWE-Preview at its default temperature and of r2e-gym
DeepSWE-Preview at temperature 0 in each other's directories, and this study
read them as stored. This section used to report a 15.0 pp gap between
Qwen3-32B and DeepSWE-Preview with 98.7% of it on unstable items, an 11.0 pp
DeepSWE-Preview temperature gap, and 20.4% of one configuration's discordant
run-pairs as harness nondeterminism. All three came from the swapped reports
and are withdrawn. The ingest now checks that every report grades the
predictions it is paired with. Releases 0.2.0 and 0.2.1 carry the old
statements.)

The audit sections (schema report/v2, spec 1.0.0) split the picture three
ways. The three same-model temperature pairs rule FALLS-INTO-NOISE with 100% of
each gap riding on unstable items, agreeing with their SIGN-UNSTABLE rulings.
The eight cross-model pairs involving devstral rule SURVIVES, with removal
margins of 53 to 82 items. The third group is the four pairs of Qwen3-32B
against DeepSWE-Preview: gaps of 2.8 to 4.0 pp clear their MDD 2.1x to 4.6x and
still rule FALLS-INTO-NOISE, because no item that both configurations decide the
same way in every run separates them. The selection null reaches the same ruling in at
least 988 of 1,000 replicates on each of the four, so these rulings add no
evidence beyond what classifying and measuring with the same runs produces. The
audit does not overturn the MDD statement, and the stable-only view remains a
view (the threshold is crude by design, LMN-AUD-002). A reader who wants a gap that persists under
consistently-decided items must ask for it explicitly, and the gate flag
`--require-gap-survives` is that question. The variance components run against the
pre-specified readings splits by configuration: four of six put the draw
main effect at zero (intervals containing zero). devstral-2512 at temperature 0
(raw 1.33e-04, interval [2.9e-05, 5.98e-04]) and DeepSWE-Preview at its default
temperature (raw 9.4e-05, interval [1.4e-05, 5.10e-04]) show a small nonzero
draw component, 0.06% of variance each: the nonzero limb of the
pre-specification, too small to matter to a leaderboard and the kind of
run-indexed effect the drift guard exists for. The item facet carries 56 to
72% of the variance everywhere and the item-by-run residual the rest. All intervals carry the
low-draw-levels warning at k=10.

Full method, tables and scope caveats:
[validation/on_randomness/README.md](https://github.com/kureist/limen/blob/main/validation/on_randomness/README.md).

A second close-models study is pre-registered against "When Agents Disagree
With Themselves" (arXiv 2602.11619; 29.3% of single-run evaluations
misranking four models on HotpotQA). Its data remains unreleased as of
2026-08-01, so the exact-reproduction limb stays blocked; the protocol was
committed before seeing any of it, at
[validation/when_agents_disagree/README.md](https://github.com/kureist/limen/blob/main/validation/when_agents_disagree/README.md).
A fallback, not itself registered, ran instead and was scored against the
registered expectations: a conceptual replication of the design on
four open models we collected ourselves (8,000 ReAct episodes on HotpotQA
distractor, temperature 0.7, k=10, $3.50 of inference including the
1,200-episode pilot). The top three
models landed within 0.9pp; under the paper's own statistic 77.3%
[76.4, 78.1] of single-run evaluations misrank (closer models, more
misranking), all three close pairs rule SIGN-UNSTABLE, and two of the
three ~13.8pp pairs rule FALLS-INTO-NOISE with 92 to 96% of the gap on
unstable items. Graded by the report's own selection null, those refusals
are what selection alone predicts at this instability level (null
FALLS-INTO-NOISE base rates 179 to 762 per 1,000), so they are honest
refusals under extreme instability; the clean demonstrations of the
significant-but-unsupported regime remain the two 15-point pairs of the
On-Randomness study. One
pre-registered expectation missed outright and one split; both are
reported as measured, including the phi-4 stable-partition accuracy
inversion that makes the verdict-stability vs path-consistency boundary
concrete. Full scored scorecard:
[validation/when_agents_disagree/replication/README.md](https://github.com/kureist/limen/blob/main/validation/when_agents_disagree/replication/README.md).
