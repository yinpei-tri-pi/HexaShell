# Experiment plan under an API budget

**Decision (2026-12-10):** predictors (delegation, controller selection, termination, ...) are trained on the rollout /
sweep / held-out data already collected with GPT-Astra; every evaluation from now on uses **Claude Opus 5.5 on Amazon
Bedrock** (`api=bedrock`, us-east-1, effort high, skills on) as the frontier model, on **E500** only.
 (RSS draft, "What Matters in Integrating Frontier Agents…")

All frontier runs: GPT-6-Astra, effort high, skills on. Dollar figures use GPT-6.2-Astra list prices
($8 / $0.40 / $40 per 1M uncached-in / cached-in / out) until GPT-6-Astra's are known; tokens and calls are exact.

## 1. Budget rules

| Rule | What it means |
|---|---|
| **E500** | THE evaluation set from 2026-12-10 on: the first 10 held-out episodes of each of the 50 target tasks (500; `paper/e500_episodes.json`). Every existing 1,500-episode run is re-scored on it for free (`paper/e500_table1.json`). |
| **Local arms are free** | S1/S2-only runs cost GPU time only: run them on all 1,500 when useful. |
| **Budgeted online evals** | a frontier-using configuration is evaluated at a per-episode budget b (default $0.20) with a hard cap of 2b per episode: E500 x $0.20 = **at most $100 per eval**. Budget-constrained delegation is the paper's problem, so this is also the right regime to report. |
| **Intervention-level trials** | the expensive comparisons (roles, context, termination, controller selection) run from *saved mid-episode states*, not whole episodes: one takeover costs ~$0.30 (mean of 3,223 held-out takeovers; median $0.27), local continuation afterwards is free. 100 states x 3 conditions is ~$90. |
| **Never rerun** frontier-only / frontier+S1: reuse the 1,500-episode runs (hexa6_alone, hexa6_s1). |
| **Splits** | predictors and thresholds are trained/tuned on rollouts (pretrain kitchens) and tuning episodes (sweep1203: the 5 recordings after each task's held-out ones); tested on E500. Unseen-task tuning data: see decision D2. |

Saved states are available: every rollout, sweep and held-out Harness record stores `trajectory/steps_*.npz`
with `sim_state` (MuJoCo time/qpos/qvel) before every control step, plus `model.xml.gz` and `scene.json`.

## 2. Data we already have (free)

| Source | Size | Gives |
|---|---|---|
| Loop rollouts (HexaShell + S1, GPT-6.2, joint/hybrid/free selection), rounds 0-4 | 18,000 eps (10,800 local, all on S3), ~20 subgoal attempts each | RQ1: S1 vs code outcomes per skill; S1-fail -> code on the same subgoal (near-paired); controller-selection training data; S2/S1 nominal + corrective data |
| sweep1203: 6 S1/S2 pairs x {cap0, cd3/cap4, cd3/cap8, cd0/cap4} x 250 tuning eps | 6,000 eps; ~10k takeovers | RQ3: episode-level pairs (local-only vs assisted, same start); takeover states, S2 view, P(expert), outcome, cost per takeover |
| sweep1202 (seen tasks, 2 pairs x 5 settings) | ~1,000 eps | same, smaller |
| Held-out S1+S2 runs (many pairs) | 1,500 each | local-only references; free |
| Held-out heldout1203 (S1r1+S2r1, cd0/cap4, GPT-6-Astra) | 1,500 | Harness reference; 3,223 takeovers with states |
| Held-out hexa6_alone / hexa6_s1 (GPT-6-Astra) | 1,500 each | frontier-only and frontier+S1 references, per-episode cost |

## 3. Infrastructure to build first (no API)

1. **State branching**: a server op `restore(record, step)` (scene from model.xml.gz/scene.json, `sim_state[step]`,
   placed fixtures synced, task attributes restored). Validate on ~200 records: restore at step t, replay the recorded
   actions to the end, check the success flag and object poses match. Keep a per-task exclusion list for tasks whose
   success depends on Python-side state (fixture on/off flags, timers).
2. **Budget accounting in the pilot**: running $ per episode, hard cap, query budget (max frontier calls), adaptive
   lambda hook.
3. **Pilot variants**: termination (fixed horizon / objective completion by S2 / agent-led), context (minimal /
   structured / full history), assistance roles I-IV, control interface (VLA-only / hybrid), controller-selection prompt
   (free / skill prior / predicted).
4. **Paired-trial runner**: from a list of (record, step), run condition X, then continue locally to the end; write
   δR, δC per state.

## 4. Per research question

### Phase 0 - analyses on existing data ($0)
- Table I re-scored on E500 and the exact oracle: per episode, use the actual frontier-only cost on episodes local
  fails (not 0.525 x mean).
- Cost decomposition per call (uncached prompt, cached, output, images, briefing) for Harness / frontier-only /
  frontier+S1: where the extra $0.021 per call comes from (fresh conversation per takeover, 79% vs 91% cached).
- Failure taxonomy of heldout1203: missed interventions (local failed, no takeover), failed recoveries, post-handback
  failures, budget exhaustion (cap reached).
- RQ1 descriptive: S1 vs code success per skill category from 18k rollouts (the SKILL PRIOR table).
- Offline termination / query-budget curves: from cap8 records, cost and success if takeovers were cut after k or after
  $x (bounds: episodes already failed lose nothing; successes that needed takeover k+ are lost).

### RQ3 - delegation and termination (core; do first)
- **Models** (CPU/1 GPU, hours):
  - V_local(h_k): P(local success from boundary k). Labels free: local-only episodes (sweep cap0, held-out local
    runs, plus more cap0 rollouts on tuning episodes generated for free).
  - V_assist(h_k), C_assist(h_k): success and cost if a takeover starts at k. Labels from the ~13k takeovers in
    sweep1203/heldout1203 (episode outcome, takeover cost).
  - Delta = V_assist - V_local - lambda x C_assist; features: S1 progress stats, S2 judge and P(expert), retries,
    step type, milestone index/total, steps used / horizon.
  - Calibration set: 200 saved states, local branch (free) vs frontier branch (~$0.30) = **$60**.
- **Evals (E500, b = $0.20, each <= $100)**: S2-TRIGGERED with cap/cooldown tuned to b; EXTERNAL with a *local*
  larger VLM (e.g. Qwen3-VL-32B on our GPUs, $0 API); LEARNED fixed lambda; LEARNED adaptive lambda.
  Report the success-cost curve (b = $0.10 / $0.20 for the best one if budget allows).
- **Termination**: fixed horizon / objective completion / agent-led on 100 intervention states x 3 = **~$90**.

### RQ4 - context transfer
- 100 intervention states x {minimal, structured, full history} = **~$90**; measure recovery success, task
  success after local continuation, tokens, $ per intervention, latency.

### RQ1 - controller complementarity and selection
- Paired subgoal trials: at rollout states where Astra used code, branch S1 on the same subgoal (free; judged by S2,
  spot-checked by Astra on 100 for ~$5); at ~100 states where S1 was used, branch a code-only attempt (**~$30**).
  Report both/VLA-only/code-only/neither per skill.
- STATE PREDICTION model: shared encoder (frozen image/subgoal embeddings + state features) with two binary heads
  (S1 success, code success), trained on the rollout attempts + paired trials.
- Selection eval: 100 intervention states x {free, skill prior, state prediction} = **~$90**.

### RQ2 - planning responsibility
- 60 intervention states from composite tasks x {I hybrid, II hybrid, III hybrid, IV hybrid, IV VLA-only} =
  300 trials, **~$90**; local continuation free. If milestone assistance matters, the effect shows on
  composite-unseen states.

### RQ5 - learning from assistance (compute, little API)
- Data: nominal = loop rollouts; corrective = the ~13k takeovers (sweep + held-out); mixed = both.
- Updates: FROZEN, S1-ONLY, S2-ONLY, S1+S2 (S1 ~14 h on 2 x p5, S2 ~2 h; SageMaker, no API).
- Evals: local-only on all 1,500 held-out (free) for every update; one budgeted E500 Harness eval for the best
  update (**<= $100**); retrain the delegation predictor on cheap local cap0 rollouts of the updated models.

## 5. Order and budget

| Step | API |
|---|---|
| Phase 0 analyses; infrastructure 1-4 | $0 |
| RQ3 models + calibration states | $60 |
| RQ3 online: S2-triggered@b, learned@b (+ external@b, local model) | $200 (+$0) |
| RQ4 context (intervention level) | $90 |
| RQ3 termination (intervention level) | $90 |
| RQ5 update + one budgeted eval | $100 |
| **Tier 1 total** | **~$540** |
| RQ1 paired trials + selection eval | $120 |
| RQ2 roles | $90 |
| RQ3 adaptive lambda / second budget point | $100 |
| **Tier 2 total** | **~$310** |

## 6. Decisions needed
- D1: GPT-6-Astra list price (for the $ columns and the budget b).
- D2: may tuning episodes of composite-unseen tasks train the predictors? (Default: no; report unseen as
  generalization.)
- D3: budget point b for the main table ($0.20 suggested; $0.10 as a second point).
- D4: Table I in the draft: rows 3-4 do not match the matched-protocol runs (see the chat report).
