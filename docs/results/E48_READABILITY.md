# E48: is the final recipe more readable than EBM?

Run 30 December 2026 on the development splits of E37's tasks (64 tasks, 1,016 fits); the hold-out was not touched. The
measures, the four comparisons and the reading rule were fixed in the [plan](E48_PLAN.md) before the main run.

**Two each.** IBA's explanations are shorter and more faithful to the model. EBM's are more stable when the training
data change, and EBM stays more accurate when it is cut to IBA's length.

| Comparison, median over tasks | IBA | EBM | Median paired difference (95 % interval) | IBA better on | Holm p | Ahead |
|---|---|---|---|---|---|---|
| Length: parts that carry 90 % of the importance | **11** | 28 | 13 fewer [6.5, 17.8] | 56 of 64 | 2e-8 | IBA |
| Faithfulness: rank correlation of importance and loss | **0.70** | 0.40 | +0.18 [+0.11, +0.24] | 55 of 62 | 5e-9 | IBA |
| Stability: same case, same explanation (0 to 1) | 0.63 | **0.75** | -0.11 [-0.16, -0.07] | 10 of 64 | 3e-7 | EBM |
| Accuracy, EBM cut to IBA's literals and refitted | | | -1.7 % [-4.5, -0.2] | 21 of 64 | 0.002 | EBM |

## What the thesis can say

- **As fitted, IBA's explanation is less than half as long as EBM's, and its importances say better what the model
  relies on.** Those are the two advantages over EBM that the plan's rule allows.
- **Shortness is not something EBM cannot have.** Cut to the same number of parts (a median of 18) and refitted, EBM
  loses 0.1 % in the median (more than 5 % on 11 of 64 tasks) and is still ahead of IBA. Cut without a refit, it is not
  separable from IBA (-0.3 % [-2.2, +0.8], p = 0.18).
- **Neither advantage comes from the logic alone.** Lasso needs fewer parts than IBA (6), is more stable (0.84) and is
  not separable from it in faithfulness (p = 0.61). What IBA adds over lasso is accuracy: +2.5 % [+1.3, +6.1], better
  on 50 of 64 development tasks. The comparisons with lasso were not among the planned four.
- **What a literal says in words, much of EBM says too.** 63 % of EBM's importance is in curves that amount to "the
  higher, the more" or "the lower, the more"; 18 % is in heat maps of two inputs.

- **The faithfulness lead shrinks when EBM is cut to IBA's length, but stays** (0.70 against 0.55, see the follow-up).
  In regression it disappears.

So the case for short statements is a middle place: shorter and more faithful than EBM, more accurate than lasso, and
less stable than both.

## Follow-up: the explanations of the cut EBM

Planned after the four results and before its own measurement ([plan](E48_PLAN.md)): 254 more fits on the same splits.
Every one reproduced the predictions of the cut EBM stored in the first run.

| Median over tasks | IBA | Cut EBM | Full EBM | IBA against the cut EBM (95 % interval) | IBA better on | Holm p | Ahead |
|---|---|---|---|---|---|---|---|
| Faithfulness | **0.70** | 0.55 | 0.40 | +0.07 [+0.03, +0.12] | 44 of 62 | 0.0003 | IBA |
| Stability | 0.63 | **0.71** | 0.75 | -0.08 [-0.11, -0.03] | 17 of 64 | 0.00005 | Cut EBM |

- **Length explains much of the first faithfulness gap, not all of it.** The median difference falls from 0.18 to 0.07.
  By the plan's rule the thesis may claim the advantage over a short EBM too, as a small one.
- **Cutting costs EBM little stability** (median -0.02), so its steadier explanations do not come only with its length.
- The cut EBM needs 13 parts for 90 % of the importance and IBA 11. Its strongest term also matters most in 50 % of
  the splits, against 75 % for IBA.
- **By kind of task (looked at afterwards):** IBA's faithfulness lead is in anomaly detection (13 of 13 tasks) and binary
  classification (12 of 15). In regression there is none (10 of 22, median difference 0.00). Multiclass (6 of 8) and
  multilabel (3 of 4) have too few tasks to tell.
- Without the financial series both readings stay the same.

This follows up results already seen, on the same splits: it qualifies the first four results and is not independent
evidence.

## The other measures

Medians over tasks. Size counts everything the model names, over all classes and labels.

| | IBA | EBM | Lasso | Tree |
|---|---|---|---|---|
| Size, in parts | 18 literals | 51 | 11 inputs | 21 conditions |
| Terms | 12 statements | 41 | 11 | 22 leaves |
| Parts for 90 % of the importance | 11 | 28 | 6 | |
| Stability of the explanation of a case | 0.63 | 0.75 | 0.84 | 0.70 |
| Overlap of the inputs used | 0.82 | 1.00 (uses all) | 0.82 | 0.65 |
| Overlap of the inputs that carry 90 % | 0.63 | 0.89 | 0.75 | 0.69 |
| Faithfulness | 0.70 | 0.40 | 0.62 | |
| Strongest term also matters most, share of splits | 75 % | 50 % | 75 % | |

- **IBA's literals themselves change a lot:** between two splits only a third are the same (overlap 0.34, without the
  value they are cut at). The inputs behind them are steadier (0.82).
- **IBA is not short with many classes or labels:** a median of 42 literals over 8 multiclass tasks and 344 over 4
  multilabel tasks, up to 780 (`asp_potassco_classification`). With several classes, length is about even with EBM (IBA
  shorter on 4 of 8).
- **Against [E17](E17_interpretability.md)** (earlier recipe, other tasks, so only a rough comparison): faithfulness
  0.61 then and 0.71 now by E17's measure, literal overlap 0.41 and 0.34, input overlap 0.65 and 0.82, size 11 and 18.

## Checks added after the results

- **Without the six related financial series** all four readings stay the same (58 tasks, largest p 0.0006 before
  correction).
- **EBM's many small terms explain only part of the faithfulness gap.** It grows with the ratio of EBM's terms to IBA's
  (rank correlation 0.25), but where EBM has 1.5 to 4 times as many terms, IBA is still ahead on 34 of 38 tasks. Only 4
  tasks have models of similar size, too few to settle it.
- **Accuracy at equal length depends on the kind of task:** EBM is ahead in regression (17 of 22) and anomaly detection
  (10 of 14, one tie); binary classification is even (8 of 16).

## Limits

- No person read anything. These are properties of the models, not of readers.
- The settings of all models were chosen on these same splits.
- At equal parts the cut EBM still has a few more terms than IBA (a median of 16 against 12), because statements join
  literals.
- A curve counts as one part, like a literal, although it says more. This favours EBM on length.
- RuleFit is missing: `imodels` does not work with the installed scikit-learn.
- **Refits against E37's stored scores:** nearly all agree to rounding. The largest differences are 2.3 % (IBA on
  `seoul_bike_sharing_demand`) and 0.9 % (EBM on `individual_household_electric_power_consumption`); the rest are
  below 0.7 %. E37 ran on another system with other library versions, which is the likely cause.
- The cut EBM was first trained on a wrong target for one task (`iba_dr_mdy_loss_4w`, whose event threshold is set on
  each training part). This was corrected, and the task's four EBM fits redone, before any comparison was computed.

Rerun: [`e48_readability.py`](../../scripts/e48_readability.py) with `run OUT --jobs 4`, `check OUT SELECTION_DIR` and
`report OUT`; the follow-up with `run OUT --models cut` and `followup OUT`. Results: [`tests.json`](E48/tests.json),
[`medians.csv`](E48/medians.csv), [`measures.csv`](E48/measures.csv) (task by task),
[`differences.csv`](E48/differences.csv), [`cut_ebm.csv`](E48/cut_ebm.csv) and
[`cut_ebm_tests.json`](E48/cut_ebm_tests.json).
