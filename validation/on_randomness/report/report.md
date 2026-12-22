# limen ruling document

- schema: `report/v2`, rulings version: `onr2`, spec: `1.0.0`
- dataset digest: `sha256:ae882a2edc1204b9e2e7563c0d7fda19cd9873c3ba53d6c65b917eef40d6cc40`

This document rules on measurement stability only. It makes no statement about which model is better.

## task `swebench_verified`

500 aligned items, k=10, models: `nano-agent-Qwen_Qwen3-32B`, `nano-agent-Qwen_Qwen3-32B-temp0`, `nano-agent-agentica-org_DeepSWE-Preview`, `nano-agent-agentica-org_DeepSWE-Preview__temp0`, `nano-agent-mistral_devstral-2512`, `nano-agent-mistral_devstral-2512__temp0`

Single-draw leaderboards misranking at least one pair: **8/10**

| pair | ruling | audit | delta_pool | flips | ties | MDD | effect/MDD |
|---|---|---|---|---|---|---|---|
| `nano-agent-Qwen_Qwen3-32B` vs `nano-agent-Qwen_Qwen3-32B-temp0` | SIGN-UNSTABLE | FALLS-INTO-NOISE | +0.0002 | 5/10 | 1/10 | 0.009941 | 0.02 |
| `nano-agent-Qwen_Qwen3-32B` vs `nano-agent-agentica-org_DeepSWE-Preview` | SIGN-STABLE | FALLS-INTO-NOISE | -0.0278 | 0/10 | 0/10 | 0.011899 | 2.34 |
| `nano-agent-Qwen_Qwen3-32B` vs `nano-agent-agentica-org_DeepSWE-Preview__temp0` | SIGN-STABLE | FALLS-INTO-NOISE | -0.0398 | 0/10 | 0/10 | 0.00867 | 4.59 |
| `nano-agent-Qwen_Qwen3-32B` vs `nano-agent-mistral_devstral-2512` | SIGN-STABLE | SURVIVES | -0.4716 | 0/10 | 0/10 | 0.009668 | 48.78 |
| `nano-agent-Qwen_Qwen3-32B` vs `nano-agent-mistral_devstral-2512__temp0` | SIGN-STABLE | SURVIVES | -0.4744 | 0/10 | 0/10 | 0.012901 | 36.77 |
| `nano-agent-Qwen_Qwen3-32B-temp0` vs `nano-agent-agentica-org_DeepSWE-Preview` | SIGN-STABLE | FALLS-INTO-NOISE | -0.028 | 0/10 | 0/10 | 0.013549 | 2.07 |
| `nano-agent-Qwen_Qwen3-32B-temp0` vs `nano-agent-agentica-org_DeepSWE-Preview__temp0` | SIGN-STABLE | FALLS-INTO-NOISE | -0.04 | 0/10 | 0/10 | 0.010825 | 3.70 |
| `nano-agent-Qwen_Qwen3-32B-temp0` vs `nano-agent-mistral_devstral-2512` | SIGN-STABLE | SURVIVES | -0.4718 | 0/10 | 0/10 | 0.01164 | 40.53 |
| `nano-agent-Qwen_Qwen3-32B-temp0` vs `nano-agent-mistral_devstral-2512__temp0` | SIGN-STABLE | SURVIVES | -0.4746 | 0/10 | 0/10 | 0.014438 | 32.87 |
| `nano-agent-agentica-org_DeepSWE-Preview` vs `nano-agent-agentica-org_DeepSWE-Preview__temp0` | SIGN-UNSTABLE | FALLS-INTO-NOISE | -0.012 | 2/10 | 0/10 | 0.012647 | 0.95 |
| `nano-agent-agentica-org_DeepSWE-Preview` vs `nano-agent-mistral_devstral-2512` | SIGN-STABLE | SURVIVES | -0.4438 | 0/10 | 0/10 | 0.013351 | 33.24 |
| `nano-agent-agentica-org_DeepSWE-Preview` vs `nano-agent-mistral_devstral-2512__temp0` | SIGN-STABLE | SURVIVES | -0.4466 | 0/10 | 0/10 | 0.015849 | 28.18 |
| `nano-agent-agentica-org_DeepSWE-Preview__temp0` vs `nano-agent-mistral_devstral-2512` | SIGN-STABLE | SURVIVES | -0.4318 | 0/10 | 0/10 | 0.010575 | 40.83 |
| `nano-agent-agentica-org_DeepSWE-Preview__temp0` vs `nano-agent-mistral_devstral-2512__temp0` | SIGN-STABLE | SURVIVES | -0.4346 | 0/10 | 0/10 | 0.013594 | 31.97 |
| `nano-agent-mistral_devstral-2512` vs `nano-agent-mistral_devstral-2512__temp0` | SIGN-UNSTABLE | FALLS-INTO-NOISE | -0.0028 | 4/10 | 0/10 | 0.014251 | 0.20 |

## scope

- **NO_MODEL_QUALITY_CLAIM**: A sign ruling is a verdict on the measurement, never on the models; a flip means 'this comparison is not supported by its own data', never 'the other model wins'.
- **NO_PRIVILEGED_DRAW**: No draw is the correct one; all k are equally legitimate executions of the declared configuration, and there is no true score behind them to prefer.
- **NO_FACTOR_ATTRIBUTION**: 'Draw' is a bucket holding everything that varies between two identical calls; no seed / hardware / order / version decomposition is claimed.
- **NO_DRIFT_ABSENCE_CLAIM**: A drift PASS means the checks that could run found nothing; UNAVAILABLE is not PASS, and absence of evidence of drift is not evidence of its absence.
- **STABLE_SUBSET_IS_A_VIEW**: The stable-items-only ranking conditions on a selected subset enriched for easy items; it is one view, not a corrected or true ranking.
- **UNSTABLE_ITEMS_NOT_DEFECTIVE**: Instability is a joint property of item, model, serving stack, grader and protocol; an item unstable for one model and stable for another is not defective.
- **NO_K1_CERTIFICATE**: The spread and MDD are reported at the observed k; no sufficiency certificate is issued for k=1 or any other k, on any benchmark or provider.
- **EXACT_MATCH_GRADING_ONLY**: Validity is scoped to deterministic exact-match grading; nothing here says anything about judge-scored, rubric-scored or preference-scored tasks.
- **CONSTANCY_IS_NOT_CORRECTNESS**: Flakiness and TARa measure repeatability only; a constant-but-wrong verdict is invisible to this instrument.
- **STABILITY_THRESHOLD_IS_CRUDE**: The v1 stable/unstable threshold (u_i == 0 for both systems) is deliberately crude; the principled benchmark is an IDR-style threshold, and every ruling is stamped with the threshold version it used.
- **NO_SATURATION_MECHANISM_CLAIM**: The unstable-share-versus-saturation correlation is an association across strata of one archive; no causal mechanism and no generalization beyond it is claimed.

## variance components (subordinate diagnostic)

subordinate diagnostic: the gate never reads this section (LMN-VAR-004), and no top-line summary prints it

'draw' is a bucket holding everything that varies between two identical calls; the components size the bucket and attribute nothing inside it (NO_FACTOR_ATTRIBUTION)

the draw facet has fewer than 20 levels: the draw and residual components rest on df_draw = k-1 and are wide by construction; this section is a subordinate diagnostic and never a headline (LMN-VAR-003) Applies to: `nano-agent-Qwen_Qwen3-32B`/`swebench_verified` (k=10), `nano-agent-Qwen_Qwen3-32B-temp0`/`swebench_verified` (k=10), `nano-agent-agentica-org_DeepSWE-Preview`/`swebench_verified` (k=10), `nano-agent-agentica-org_DeepSWE-Preview__temp0`/`swebench_verified` (k=10), `nano-agent-mistral_devstral-2512`/`swebench_verified` (k=10), `nano-agent-mistral_devstral-2512__temp0`/`swebench_verified` (k=10).

| model, task | component | estimate | ci95 | raw |
|---|---|---|---|---|
| `nano-agent-Qwen_Qwen3-32B`, `swebench_verified` | item | 0.081605 | [0.067009, 0.095024] | 0.081605 |
| `nano-agent-Qwen_Qwen3-32B`, `swebench_verified` | draw | 0.0 | [0.0, 0.000223] | -5.6e-05 |
| `nano-agent-Qwen_Qwen3-32B`, `swebench_verified` | residual | 0.055589 | [0.047595, 0.064155] | 0.055589 |
| `nano-agent-Qwen_Qwen3-32B-temp0`, `swebench_verified` | item | 0.083416 | [0.068341, 0.098609] | 0.083416 |
| `nano-agent-Qwen_Qwen3-32B-temp0`, `swebench_verified` | draw | 3e-05 | [0.0, 0.000357] | 3e-05 |
| `nano-agent-Qwen_Qwen3-32B-temp0`, `swebench_verified` | residual | 0.05357 | [0.04517, 0.061901] | 0.05357 |
| `nano-agent-agentica-org_DeepSWE-Preview`, `swebench_verified` | item | 0.091628 | [0.076653, 0.106832] | 0.091628 |
| `nano-agent-agentica-org_DeepSWE-Preview`, `swebench_verified` | draw | 9.4e-05 | [1.4e-05, 0.00051] | 9.4e-05 |
| `nano-agent-agentica-org_DeepSWE-Preview`, `swebench_verified` | residual | 0.063372 | [0.054852, 0.071668] | 0.063372 |
| `nano-agent-agentica-org_DeepSWE-Preview__temp0`, `swebench_verified` | item | 0.091138 | [0.076394, 0.10399] | 0.091138 |
| `nano-agent-agentica-org_DeepSWE-Preview__temp0`, `swebench_verified` | draw | 0.0 | [0.0, 0.000311] | -5.1e-05 |
| `nano-agent-agentica-org_DeepSWE-Preview__temp0`, `swebench_verified` | residual | 0.071251 | [0.062331, 0.079953] | 0.071251 |
| `nano-agent-mistral_devstral-2512`, `swebench_verified` | item | 0.166346 | [0.152924, 0.177425] | 0.166346 |
| `nano-agent-mistral_devstral-2512`, `swebench_verified` | draw | 0.0 | [0.0, 0.000382] | -4e-06 |
| `nano-agent-mistral_devstral-2512`, `swebench_verified` | residual | 0.065671 | [0.057334, 0.074054] | 0.065671 |
| `nano-agent-mistral_devstral-2512__temp0`, `swebench_verified` | item | 0.162787 | [0.149934, 0.173829] | 0.162787 |
| `nano-agent-mistral_devstral-2512__temp0`, `swebench_verified` | draw | 0.000133 | [2.9e-05, 0.000598] | 0.000133 |
| `nano-agent-mistral_devstral-2512__temp0`, `swebench_verified` | residual | 0.068334 | [0.059869, 0.07694] | 0.068334 |
