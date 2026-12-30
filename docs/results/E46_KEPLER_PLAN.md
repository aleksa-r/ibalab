# E46 plan: which Kepler signals look like planets

Written 29 December 2026, before any model was fitted on these data. Frozen when committed.

**Question.** Can IBA with recipe-v1 give a readable rule that separates planet candidates from false positives, and how
close does it come to the usual comparison models?

## Data

- **One uniform release: Q1-Q17 DR25** (NASA Exoplanet Archive, table `q1_q17_dr25_koi`, status "Closed",
  DOI 10.26133/NEA5; downloaded 29 December 2026, SHA-256 `eecf21bd...30b99aff`). 8,054 signals on 6,923 stars. The
  cumulative table (9,564 signals) is not used: the archive says that it mixes dispositions and fits from different
  searches.
- **Target:** `koi_pdisposition`, 1 = candidate (4,034), 0 = false positive (4,020). In DR25 this label is set for
  every signal by one automatic rule, NASA's Robovetter. So the task is to **imitate that rule from the general
  measurements**, not to find out what is truly a planet. `koi_disposition` is not the target, because its "confirmed"
  comes later, from the literature.

## Inputs: 27 columns

- **The signal (8):** period, duration, depth, number of transits, detection strength (MES), signal-to-noise, the order
  in which the search found it on its star, quarters searched.
- **From the fit (6):** planet radius, orbit size, orbit over star radius, planet temperature, starlight received,
  stellar density implied by the transit.
- **The star (5 + 8):** temperature, gravity, metallicity, radius, mass; brightness in 8 bands.

## Columns left out

| Why | Columns |
|---|---|
| The label, or decided with it | `koi_pdisposition`, `koi_disposition`, `koi_score`, the four flags `koi_fpflag_*`, `koi_comment`, `koi_vet_stat`, `koi_vet_date`, `koi_disp_prov`, `kepler_name` (only confirmed planets have one) |
| Known only after vetting | `koi_count`: here it equals the number of signals on the star that made it into this table |
| Read directly by a Robovetter test | V-shape: `koi_ror`, `koi_impact`, and `koi_incl`, which gives the impact parameter back. Single event: `koi_max_sngle_ev`. Odd-even: `koi_bin_oedp_sig`. Centroid offset: all `koi_fwm_*`, `koi_dicco_*`, `koi_dikco_*`. Ephemeris match: `koi_time0bk`, `koi_time0` |
| Names, position, links | `kepid` (used only to keep a star together), `kepoi_name`, `ra`, `dec` and their text forms, `koi_datalink_*`, `koi_delivname`, `koi_tce_delivname` |
| Uncertainties and fit type | every `*_err*`, `koi_fittype`: they depend on which kind of fit was run, and would double the inputs |
| Constant, empty or looked up from the star | `koi_eccen`, `koi_longp`, `koi_ingress`, `koi_sage`, `koi_model_dof`, `koi_model_chisq`, `koi_ldm_coeff*`, `koi_limbdark_mod`, `koi_trans_mod`, `koi_parm_prov`, `koi_sparprov` |

**What still overlaps with the rule.** Period and detection strength stay, although the Robovetter also uses them
(period matching, a minimum strength of 7.1), because without them there is no description of the signal. Planet radius
and depth partly give back the V-shape measurement. The centroid columns were left out as a family; whether the
flux-weighted ones are used by the DR25 rule was not confirmed.

## Splits

Whole stars only. Stars are put in seeded random order (seed 712279371); the last 15 % of stars (1,038 stars, 1,206
signals) are the hold-out. The rest gives 4 development folds and, inside each, 3 inner folds, all by star.

## Models

- **IBA:** recipe-v1 as frozen, automatic groups, its 16 settings, each with C = 0.1, 1, 10. Nothing is changed.
- **Compared with:** linear (logistic), lasso, EBM (4 bags, 10 interactions) and LightGBM (8 settings), with the same
  grids as in E37. XGBoost, RuleFit and the decision tree are left out to keep it simple.
- Each model takes the setting with the lowest mean log loss on the development folds (a tie: fewer literals).
- LightGBM on top of the IBA statements is not part of this experiment.

## What is reported

- **Primary claim, one:** on the held-out stars IBA has a lower log loss than lasso, with the 95 % interval of the
  difference (10,000 resamples of stars) below zero.
- **Without a claim:** the same difference to linear, EBM and LightGBM; ROC AUC, average precision, accuracy, Brier score;
  the formula, its literals, and how often its variables come back across the 4 development folds; among the
  held-out signals later confirmed as planets, the share that each model calls a candidate (probability above 0.5).
- **Check, development stars only:** the chosen settings again, with the 16 measurement columns that the tests read
  added (`koi_time0*` stays out). It shows how much of the label those columns carry.
- The hold-out is scored once, after the development results are committed.

## Amendment, 29 December 2026: star metallicity left out (26 inputs)

Made after the first development run and **before the hold-out was opened**. IBA's formulas leaned on "star metallicity
above 0.075", so its origin was checked on the development stars. The archive's stellar table (`q1_q17_dr25_ks`)
says how each metallicity was obtained. Where it came from the largest spectroscopic source (code SPE90), 91 % of
the signals are candidates; where it came from the original catalogue (KIC0), 34 %. The large spectroscopic sources
measured mostly stars that already had promising candidates, and they give higher metallicities (median 0.08 against
-0.16). So the column partly says "astronomers had already followed this star up", which is a leak of the label. It is
removed for every model and the development run is repeated. All else stays as planned.

Temperature, gravity, radius and mass of the same stars partly come from the same sources. They stay, because their
typical values hardly differ by source, but a small leak through them cannot be ruled out.

Development log loss of the first run, with metallicity: LightGBM 0.316, IBA 0.379, linear 0.429, lasso 0.430, EBM 0.348.
