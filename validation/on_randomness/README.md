# Reproduction study: "On Randomness in Agentic Evals"

limen's strongest credential is recovering a published number on data it did
not collect. This study runs the instrument over the released artifact of
Bjarnason, Silva and Monperrus, *On Randomness in Agentic Evals -
Trajectories* (Zenodo, doi
[10.5281/zenodo.18684663](https://doi.org/10.5281/zenodo.18684663),
CC-BY-4.0), and compares limen's noise-floor block against the statistics the
paper published.

## The data

Six configurations on the nano-agent scaffold over SWE-Bench-Verified
(500 instances), ten identical runs each: three models (DeepSWE-Preview,
Devstral-2512, Qwen3-32B), each at its default sampling settings and at
temperature 0. Per run, the artifact carries the SWE-bench harness report
(`resolved_ids`) and every submitted `model_patch`. `ingest.py` maps this
into limen's long verdict table: one cell per (configuration, instance),
k = 10 draws, verdict = resolved, `raw_sha256` = hash of the submitted patch.

## Correction, 2026-12-22: two sets of reports are swapped in the archive

The released archive stores the harness reports of two configurations in each
other's directories: nano-agent DeepSWE-Preview at its default temperature,
and r2e-gym DeepSWE-Preview at temperature 0. Until 2026-12-22 this study read
the reports where they were stored, so its DeepSWE-Preview verdicts came from a
different scaffold and temperature than its patches.

The evidence is a check that needs no judgment. The harness lists the
instances whose submitted patch was empty, and that list must equal the empty
patches in the run's own predictions. Across the archive's twelve
configurations it does so in all ten runs of ten configurations, in none of
the ten runs of these two as stored, and in all ten runs of both once their
reports are exchanged. The report filenames agree: the ones stored under
nano-agent are named `deepswe_32b_agent_swebv_eval_temp_0.0_..._r2egym_...`.

`ingest.py` now reads each report from where it belongs and stops if any run
fails the check. The table and the report (label `onr2`) are regenerated; 1,101
of 30,000 verdicts changed, all of them DeepSWE-Preview at its default
temperature. Statements this study made before the correction, now withdrawn:

| statement | before | corrected |
|---|---|---|
| Qwen3-32B vs DeepSWE-Preview, pooled gap | 15.00 pp, 16.6x MDD | 2.78 pp, 2.3x MDD |
| DeepSWE-Preview vs its temperature-0 setting | 11.02 pp, SIGN-STABLE | 1.20 pp, SIGN-UNSTABLE |
| DeepSWE-Preview discordant run-pairs with identical patches | 896 of 4,383 (20.4%) | 12 of 2,856 (0.4%) |
| mixed cells, all configurations | 1,113 of 3,000 (37.1%) | 1,029 of 3,000 (34.3%) |

The old spot check compared the table with the report it was built from, which
could not detect a report that grades other predictions. Agreement with the
published table could not either: the published DeepSWE-Preview row carries the
same values as the misplaced reports.

Note one deliberate labelling choice: limen's "model" column holds the full
configuration name (scaffold, model, temperature variant). Pair rulings
therefore compare configurations. Rulings involving two different underlying
models say nothing about the models themselves (NO_MODEL_QUALITY_CLAIM), and
the same-model pairs compare sampling settings.

## The reproduction

Published (quoted from the occupancy record the study was planned against):
single-run pass@1 varying by **2.2 to 6.0 percentage points** depending on
which run is selected, with standard deviations **above 1.5 pp at
temperature 0**.

limen's per-configuration noise floor (`noise_floor` in the MT rulings,
min/max/range/sd of the 10 single-run scores):

| configuration | min | max | range | sd |
|---|---|---|---|---|
| Qwen3-32B | 15.00% | 17.20% | 2.20 pp | 0.75 pp |
| Qwen3-32B, temp 0 | 14.40% | 18.00% | 3.60 pp | 1.17 pp |
| DeepSWE-Preview | 17.00% | 21.60% | 4.60 pp | 1.49 pp |
| DeepSWE-Preview, temp 0 | 18.20% | 21.40% | 3.20 pp | 0.96 pp |
| Devstral-2512 | 61.80% | 65.00% | 3.20 pp | 1.13 pp |
| Devstral-2512, temp 0 | 60.60% | 66.60% | 6.00 pp | 1.64 pp |

The per-configuration ranges span 2.20 to 6.00 pp: the published bracket's
endpoints, recovered exactly. The temperature-0 standard deviations reach
1.64 pp, matching the "above 1.5 pp at temperature 0" claim (on the Devstral
configuration; the other temp-0 configurations sit at 0.96 and 1.17 pp). The
DeepSWE-Preview row at its default temperature is the corrected one and
differs from the published row, 28.8% to 32.4%.

## What limen adds that the paper did not report

- **Sign-stability rulings.** 8 of the 10 single-run leaderboards misrank at
  least one configuration pair. All three same-model temperature pairs rule
  SIGN-UNSTABLE: Qwen3-32B default vs temp 0 differs by +0.02 pp pooled and
  flips direction in 5 of 10 runs; Devstral default vs temp 0 differs by
  -0.28 pp and flips in 4 of 10; DeepSWE-Preview default vs temp 0 differs by
  -1.20 pp and flips in 2 of 10. The 12 cross-model pairs rule SIGN-STABLE,
  clearing their minimum detectable difference 2.1x to 49x.
- **Verdict flakiness.** 1,029 of 3,000 cells (34.3%) are mixed across the
  10 identical runs; per configuration between 144/500 and 190/500. At
  temperature 0 the mixed counts are 144-190 per 500: greedy decoding does
  not buy determinism here. For comparison, limen's own calibration corpus
  (single-turn code comprehension, temperature 0, deterministic exact-match
  grading) shows 1.65%.
- **Measured harness nondeterminism.** The grader-defect check counts
  discordant run-pairs whose submitted patch bytes are identical. The six
  configurations show 0 to 21 such pairs each, at most 0.9% of their
  discordant pairs, on at most four instances per configuration. In those
  cases the model submitted the same patch and the evaluation resolved it
  differently. A large count is also a reason to check the archive: the count
  of 896 reported here before the correction came from the swapped reports.
- **The stable-items-only trap, avoided.** Only 120/500 instances are stable
  across all 60 runs. The selection null puts the observed stable-only
  tidiness at p = 0.96: entirely explained by selection. Reporting the
  stable-only ordering as a cleaned-up leaderboard would be the artifact
  limen's mitigations exist to catch.
- **Drift**: UNAVAILABLE. The artifact carries no per-run timestamps or
  serving-version records, so limen refuses to certify drift absence rather
  than assuming it.

## Reproducing this study

```sh
# ~7.7 GB download from Zenodo, then:
tar xzf randomness-agentic-evals.tar.gz -C extracted \
    --wildcards '*run_*/*.json' '*/run_*/preds.jsonl'
python validation/on_randomness/ingest.py --archive-dir extracted \
    --out validation/on_randomness/tables
limen report validation/on_randomness/tables/on_randomness.verdicts.csv.gz \
    --out validation/on_randomness/report --rulings-version onr2 --replicates 1000
```

The committed `tables/` and `report/` are the outputs of exactly that
sequence; the report regenerates byte-identically from the table. These are
study artifacts (attribution above), not CI-gated goldens.

## Scope

Everything in `docs/honesty.md` applies. In particular: no statement about
which model or setting is better; verdicts here are SWE-bench harness
resolutions, whose own environment sensitivity is part of what is being
measured; and the drift guard's UNAVAILABLE is not a clean bill of health.
