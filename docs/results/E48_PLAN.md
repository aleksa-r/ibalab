# E48: is the final recipe readable, and what does it offer beside EBM? (plan, written before any measurement)

30 December 2026. E17 measured size, stability and faithfulness on the set-ups used before `recipe-v1`, and did not
refit EBM. This study measures both on `recipe-v1`, with one set of measures that every model can be given.

**Tasks.** The 66 confirmation tasks of [E37](E37_CONFIRMATION.md) without the two image tasks (`ham10000`,
`pneumoniamnist`), whose inputs are nameless embedding numbers: 64 tasks. Only their development splits are used, as
in E17. The hold-outs are not scored or looked at.

**Models.** IBA (`recipe-v1`), EBM, lasso, decision tree and RuleFit (no multiclass), each with the setting E37 chose
for the task ([`chosen_settings.json`](E37/chosen_settings.json)). Each is refitted on every development split, and the
refit must give E37's stored development score. EBM has E37's settings: 4 bags and 10 interactions.

**Terms and parts.** A term is what gets a weight or a curve of its own: an IBA statement, a lasso input, a RuleFit
rule or linear term, an EBM curve (one input) or heat map (two inputs). Its parts are what it names: literals, inputs
or rule conditions; an EBM curve is one part and a heat map two. A curve says more than a literal, so counting both as
one part favours EBM. A term's importance is the mean absolute size of its contribution on the training rows (for
several classes, contributions are centred over the classes).

**Four comparisons, IBA against EBM.** One value per task (mean over splits, and over labels in multilabel tasks).

1. **Length:** parts of the strongest terms that together carry 90 % of the importance. Fewer is better.
2. **Stability:** do two refits explain the same case the same way? Contributions are added up per input (a term with
   several inputs is shared equally among them) on the same 1,000 development rows, and two splits are compared by
   1 - sum|A - B| / sum(|A| + |B|): 1 for identical explanations, 0 when nothing agrees. Mean over pairs of splits.
3. **Faithfulness (E17's measure):** Spearman correlation between a term's importance and the rise of the loss on the
   test rows when the term is set to its training mean. Models with at least 3 terms.
4. **Accuracy at equal length:** EBM is cut to its strongest terms that fit in as many parts as IBA has literals on that
   split, and refitted with only those terms. Gap in the task's primary metric, as in E37.

Each gets the median paired difference with a 95 % bootstrap interval over tasks and a two-sided Wilcoxon test,
Holm-corrected over the four.

**Reading, fixed now.** A model is ahead on a comparison if its corrected p is below 0.05; otherwise the two are not
separable. The thesis may claim an advantage of short statements over EBM only on comparisons where IBA is ahead, and
reports the ones where EBM is ahead beside them.

**Described, not tested.**
- The same measures for lasso, the tree (length = leaves and conditions, no faithfulness) and RuleFit.
- E17's own numbers on the new models: size, overlap of the literals and of the inputs used, faithfulness with |weight|.
- How much of EBM can be said in a phrase like "the higher, the more": the share of its importance in one-input curves
  that a monotone curve reproduces with R2 of at least 0.95 on the training rows. IBA's literals have this form by
  construction (except "about"), so this describes EBM and is not a contest.
- EBM cut without a refit, at IBA's number of literals and at IBA's number of statements.

**Limits known now.** The settings were chosen on these same splits, for every model. No person reads anything here:
these are properties of the models, not of readers. Six tasks are related financial series.

## Amendment before the main run (30 December 2026)

RuleFit is left out. `imodels` does not work with the scikit-learn installed here (1.10), and an older scikit-learn
would have to be installed only for a model that is described and not tested. E17 has RuleFit's numbers for the earlier
tasks. When this was written, the code had been tried on six small tasks (`blood_transfusion`, `mammographic_mass`,
`national_poll_on_healthy_aging_npha`, `healthcare_insurance_expenses`, `chd_49`, `contraceptive_method_choice`) and
the per-split values of the first five had been seen. No measure, task or reading rule was changed after that.

## Follow-up: the cut EBM (30 December 2026, written after the four results and before its measurement)

IBA was ahead of EBM in faithfulness (0.70 against 0.40), but EBM had about three times as many parts, and many small
terms may blur a rank correlation. The first run kept only the predictions of the EBM cut to IBA's number of literals.
Here its explanations are measured too.

- **Model:** the same cut EBM as in comparison 4, term by term. Its predictions must equal the stored ones.
- **Two comparisons, IBA against the cut EBM,** with the measures, tasks, splits, rows and test of the plan above:
  **faithfulness** and **stability**. Holm over the two. The reading rule is the same: ahead if the corrected p is below
  0.05, otherwise not separable.
- **What each outcome means.** If IBA is still ahead in faithfulness, the advantage is not only a matter of length. If
  the two are not separable or the cut EBM is ahead, the thesis may claim the advantage only over EBM as it is normally
  fitted. If the cut EBM is no longer ahead in stability, EBM's steadier explanations come with its length.
- **Described, not tested:** the cut EBM against the full EBM on both measures, its parts for 90 % of the importance,
  and how often its strongest term also matters most.

This is a follow-up to results already seen, on the same splits, so it can qualify the first four results but is not
independent evidence.
