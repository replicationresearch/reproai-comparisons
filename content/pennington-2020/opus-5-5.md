# Pennington et al. (2020): independent computational reproducibility check

**Engine** Claude Opus 5.5 · **Date** 3 December 2026 · **Rules** Initial-check runbook Step 3 and REPRO_STANDARDS.md
**Article** *Where's the wine?*, *Addiction* 115(9), 1650–1659, [10.1111/add.14997](https://doi.org/10.1111/add.14997). Page numbers are those printed in the 10-page Wiley PDF.
**Data** [OSF 46sn8](https://osf.io/46sn8/): 516 MATLAB files (129 people × 4 tasks), two workbooks, preregistration, questionnaires, experimenter sheet. The Wiley S1/S2 files are SHA-256 identical to the OSF copies.
**Mode** Reconstruction from trials in Python, cross-check in R 4.6.1. Python 3.14.6, numpy 2.5.1, scipy 1.18.1, pandas 3.0.3, statsmodels 0.15.0. The deposit has no author analysis code, so author software was not run. The standards ask for approval of the claim list before checking; that was not possible in a non-interactive run.

## Verdict

The main RT results, the AUDIT-only regression, and the trial-to-workbook chain reproduce. Three of four VCS alphas round to the printed value; the fourth is .965 against .97. Three points change how the results should be read:

1. Block order explains 32% of the variance in the attentional-bias (AB) score. The bias is absent on average among people who saw alcohol targets first. The AUDIT slope survives adjustment for order.
2. The stated exclusion rule is not the rule applied, and S1's reassurance covers the ANOVA main effects only.
3. Table 1 reports reliability of raw RT among the small subsets with no errors. It does not describe the AB score.

| P0 | P1 | P2 | P3 |
|---:|---:|---:|---:|
| 0 | 1 | 8 | 3 |

## Conventions

A value reproduces if it rounds to the printed precision. ANOVA effects are 1-df paired contrasts; partial η² = F/(F+98); d_z = mean difference / SD of differences; OLS with conventional SEs; Pearson r; raw Cronbach's α. Alternatives not in the paper or preregistration are labelled **exploratory**.

## Source trace

| Link | Result |
|---|---|
| Decoding | RT (s) = `response_time` + `onset`. Columns are presentation positions; `block` gives the target type. `block` is [1,2,3,4] for 64 people and [4,3,2,1] for 65, matching `CB` = 1/2. |
| Answer key | Absent correct = no target box. Present correct = modal box per stimulus. |
| Trials → `VisSearch_Raw` D:S | 967/967 non-blank RT cells (difference 0.0) and 1,008/1,008 accuracy cells (tolerance .006) match after joining on ID. Three IDs are formatted differently; matching by value (RT tolerance .005 s) then pairs all 129 people uniquely. 41 RT cells are blank; every one has zero accuracy. |
| `Raw_Accuracy…xlsx` | 1,584/1,584 RT and accuracy cells identical for the retained 99. |
| Labels | Stimulus filenames, block codes and the experimenter sheet agree that `CB` 1 starts on alcohol. RT condition labels are right. |
| Questionnaires | 1,290/1,290 AUDIT and 1,548/1,548 DMQ responses match. ACQ matches once items 3, 8, 11 are reversed (8 − x). Sex and age match for all files. Retained totals match. |
| Outliers | Four cells across two people recoded, as documented. `Analysis Data` AB = P = Y − X. |
| **DMQ labels** | **`Coping` is items 7, 11, 12; `Conformity` is items 2, 3, 9: swapped (ADV-001).** |

## Numerical results

| Claim | Published | Recomputed | |
|---|---|---|:-:|
| Sample, p. 3 | 99; 64 female; age 20.77 (2.98); AUDIT 12.89 (5.79), 3–30 | identical | ✅ |
| AUDIT "> 8", p. 3 | 81.8% | > 8: 75/99 = 75.8%; ≥ 8: 81/99 = 81.8% | ⚠ |
| Table 2, p. 5 | 4 cell and 4 marginal means (SD) | all reproduce | ✅ |
| Target, p. 5 | F = 18.00, CI .08–.23 | 18.00 with full-precision cells and 2-dp recoded values (sheet cells 18.04); .084–.230 | ✅ |
| Presence, p. 5 | F = 263.16, CI .85–1.09 | 263.16 by the same route (sheet cells 263.47); .854–1.093 | ✅ |
| d_z, pp. 1, 5 | .41, 1.64 | .43, 1.63. Using the printed means/SDs and observed r gives .407 and 1.637 | ⚠ |
| Interaction, p. 5 | P > .05 | F = 1.99, p = .161 | ✅ |
| Absent alcohol vs non-alcohol, p. 5 | P < .01 | t = 2.59, p = .011 | ⚠ |
| One-sample tests on AB variables, p. 5 | all P < .001 | overall AB p = .00005, present AB p = .000003, absent AB p = .011. Which variables were tested is not stated | ⚠ if absent included |
| AUDIT → AB, pp. 1, 5 | β = .25, F = 6.47, p = .013 | .250, 6.47, .0126, R² = .0625 | ✅ |
| "R² = 0.06%", pp. 1, 5 | .06% | 6.25% | ⚠ |
| Table 3 coefficients, p. 7 | b, SE, CI, β | reproduce under workbook labels, except the Step 2 AUDIT upper limit (.30; recomputed .026) and Coping β (−.20; −.19) | ⚠ |
| Table 3 "ΔR²" | .06, .06, .09 | ΔR² .0625, .0118, .0703. Total R² .0625, .0743, .1446; adjusted .053, .055, .089 | ⚠ |
| Table 4, p. 8 | 21 correlations | 20/21 with stored AB. Coping–AB is −.096 (printed −.09); unrounded AB gives −.094 | ≈ |
| "4–5% of variance", pp. 5, 7 | AUDIT, ACQ, Social | R² 6.3, 4.8, 7.2%; adjusted 5.3, 3.9, 6.2% | ⚠ |
| VIF < 1.50, p. 5 | all | final step: AUDIT 1.71, ACQ 1.57, sheet Conformity 1.58 | ⚠ |
| Predictors and outcome normal, p. 5 | met | Shapiro p: AUDIT .007, ACQ .064, four motives ≤ .0002, AB .59, model residuals .94. Criterion not stated; OLS concerns residuals | ≈ |
| DMQ subscale range, p. 4 | 3–15 | 3–15 is a sum; the workbook holds means on 1–5 | ⚠ |
| VCS accuracy, p. 4 | > 95% | 94.94% | ⚠ |
| Questionnaire α, p. 4 | .78, .85, .81, .85, .83, .70, .77 | .783, .847, .809, .846, .834, .696, .768 | ✅ |
| VCS α, Table 1, p. 5 | .79, .97, .82, .97 | .790 (n = 33), .967 (53), .822 (**7**), .965 (51) | ✅/≈ |
| S1 ANOVA | F = 11.20, 200.29; p = .001, < .001 | 11.20, 200.29; p = .0011, < .001 (cells rounded to 2 dp, no recoding) | ✅ |
| S2 comparisons | 9/13 = 69% | Feldt test, n = 33, F(32, n₂ − 1): 12/13 shadings. Stroop 1a is borderline (p = .049; simulated ≈ .057). Reversed df give p = .079 and 13/13 | ≈ |
| S2 Stroop "67%" | 3 studies | 3/6 = 50% | ⚠ |

## Findings

**ADV-001 (P1) Coping and Conformity are swapped.** Workbook labels contradict the deposited questionnaire in 99/99 rows per scale. Tables 3 and 4 inherit the swap; the p. 4 alphas do not. True Coping–AUDIT r is .49 and Conformity–AUDIT .19; printed the other way round. In Step 3 the −.19 coefficient (p = .062) belongs to Conformity. The block test and Social coefficient are unaffected. *Fix:* relabel `Analysis Data` J:K and both tables.

**ADV-002 (P2) Block order dominates the AB score.** Order was counterbalanced (p. 4) but no reported model includes it.

| Order (analysed sample) | n | Mean AB, s [95% CI] | Share AB > 0 |
|---|---:|---|---:|
| Alcohol first (`CB` 1) | 46 | −.065 [−.155, .025] | 37% |
| Non-alcohol first (`CB` 2) | 53 | +.350 [.266, .434] | 89% |

Order effect t(97) = 6.77, p = 1.0 × 10⁻⁹, R² = .32. It holds for target-present trials (−.06 vs +.40), target-absent trials (−.08 vs +.30), median RT (+.04 vs +.24) and mean log RT. The last block is fastest in both orders (2.20 and 2.23 s), consistent with practice. Beer and lemonade always occupy the first and last positions. *Exploratory adjustment:* weighting the orders equally gives a target effect of .142 s, F(1,97) = 21.5, so the group effect survives. AUDIT, adjusted for order: b = .0148 vs .0159, p = .005 vs .013 (R gives the same); AUDIT × order p = .63. The implication concerns the AB score as an individual measure: much of it reflects assigned order. *Fix:* include order; report AB by order.

**ADV-003 (P2) Exclusion rule and S1 robustness claim.** The article (p. 3), S1 and the `Exclusions` sheet describe under 50% accuracy on the task. The 27 are exactly those under 50% in *any one* of eight 16-trial cells. Overall accuracy is under 50% for 7; the other 20 range from 57.0% to 87.5%. Fifteen of the 27 fail only in their first block and 16 fail only in absent cells. Of 743 wrong absent responses in this group, 61% lie within 30 px of screen centre, which would fit a misunderstood click rule.
S1 says the exclusions do not alter the findings. Its F(1,121) implies N = 122. These are exactly the 122 people with overall accuracy ≥ 50%: the other 7 have an empty absent composite. S1 reports main effects only. In that sample:

| Sample (**exploratory**) | AUDIT → AB, as in S1 (no recoding) | With the preregistered 3-SD recode |
|---|---|---|
| 122 (S1) | b = .0072, p = .330 | b = .0126, p = .044 |
| 119 (S1 minus 3 AUDIT exclusions) | b = .0087, p = .264 | b = .0147, p = .026 |
| 110 (all eight cells present) | b = .0106, p = .103 | b = .0101, p = .115 |
| 107 (110 minus the AUDIT exclusions in it) | b = .0130, p = .061 | b = .0132, p = .058 |
| 99 (published) | b = .0157, p = .013 | b = .0159, p = .013 |

The slope stays positive throughout. Its significance depends on undocumented handling. Adding order gives p = .596 (122, unrecoded) to .032 (119, recoded). The Target × Presence interaction, inconclusive in the article, has p = .023 in S1's sample (.041 recoded). *Limit:* re-admitted cells can rest on few correct trials, so these samples are noisier and some exclusion is defensible. *Fix:* state the minimum-cell rule; report AUDIT and the interaction without exclusions.

**ADV-004 (P2) Reliability claim.** Each Table 1 α keeps only people correct on all 32 trials of a cell: 33, 53, 7 and 51 of 99. The article says nothing of this; S2 mentions only n = 33. Non-alcoholic-present α (.82) rests on seven people. The values describe raw RT, where general speed dominates (split-half of overall mean RT .97). The score used in the regression is a difference. *Exploratory:* its Spearman–Brown split-half is .71 (500 random halves within person × block × presence, correct trials, seed 20261203; 2.5–97.5% of splits .60–.79), and .57 (.41–.69) after removing the order means. "Excellent reliability (α > .79)" (p. 1) therefore does not describe the AB score. The range is across random splits, not a sampling CI. *Fix:* report listwise n and AB-score reliability.

**ADV-005 (P2) Table 3.** The "ΔR²" figures are not increments (see above). Step 2 AUDIT upper limit should be .03. Social motives at Step 3 have b = .108, p = .040, and the printed CI (.005, .21) excludes zero. "Did not explain any unique variance" (p. 7) holds for the four-motive block (p = .119), not that term.

**ADV-006 (P2) Effect sizes and thresholds.** d_z .41/1.64 conflict with the printed Fs (√(F/99) = .43/1.63); the absent contrast is p = .011, not < .01. VIF and accuracy bounds are exceeded or missed as tabled.

**ADV-007 (P2) Explained variance.** "R² = 0.06%" is a proportion printed as a percentage; "4–5%" does not fit AUDIT or Social. AUDIT operator should be ≥ 8.

**ADV-008 (P2) Task description.** (a) Trial order is described as randomised within blocks (p. 3). Across 129 people there are only three full stimulus sequences, shared by 114, 12 and 3 (87, 10 and 2 of the 99). Where the presented pictures were saved (last block), they match in 129/129. A default random seed is a likely explanation, not established. (b) Targets are said to appear eight times per row (p. 4). Present targets per row are 10, 11, 4, 7 for alcohol and the same for non-alcohol. Positions do match exactly within beer/lemonade and wine/cola, so (b) creates no location confound.

**ADV-009 (P2) No analysis code or response key deposited.** Reconstruction was possible only by inference.

**ADV-010 (P3)** S2 Stroop share is 50%, not 67%. One comparator (Ataya Study 4a, α = .98) is significantly *higher* than the VCS value used, which the "superior to other paradigms" claim (p. 1) omits. **ADV-011 (P3)** "± 60" (p. 5) should be ± .60. **ADV-012 (P3)** Review participant identifier disclosure before reusing the deposit.

## Runbook failure modes

Label swap: found (ADV-001). Semantic model error: AB is built as described but omits order (ADV-002); d_z inputs (ADV-006). Stale artefacts: none established. Non-reproduced values: each has a method and gap above.
Preregistration: the DMQ total was planned; AUDIT, ACQ and DMQ mean entered together give AUDIT p = .111, ACQ .258, DMQ .764 (model p = .059). One person is an outlier on three RT cells; whether the multivariate rule applies is ambiguous. Without them: target F = 16.69, AUDIT p = .017.

## Comparison with the primary reports (opened after findings were frozen)

The earlier audit's script names were visible, and its 37 scripts were run, before the freeze; their output was compared by hash, not read.

**Canonical report (DeepSeek, 3 Dec 2026)**

| Statement | Evidence against it |
|---|---|
| §1, §4.1: block order identical for all 129 | `block` is [1,2,3,4] for 64 and [4,3,2,1] for 65. This hides ADV-002. |
| §4.5, D7: Table 1 reliability not reproducible | Under listwise deletion three α round to the printed value and the fourth is .965 vs .97. Ignoring `block` in an all-trials α gives .863/.905/.892/.926, close to the report's .868/.905/.895/.926: a likely cause. |
| §4.4: present accuracy not recoverable | The modal-box key recovers every present-accuracy cell. |
| §4.1 "No label swap found"; §2 rows 7–8 | Holds for RT only; the DMQ swap (ADV-001) is missed. |
| §3.2: `AnovaRM` gives wrong F (.33, 3.29) | Run on the long-format data it gives 18.04, 263.47, 1.99, identical to paired t². |
| §3.6: all one-sample tests p < .001 | True for overall and present AB. If the set includes absent AB it is not: p = .011, a value the same section reports. |
| D2: d_z gap due to unrounded data | F = 18.00 fixes d_z at .426; rounding the raw data cannot give .41. |
| §4.3, D6: 20 exclusions range .57–.98, "no documented reason" | Range is .570–.875; the 27 fit the minimum-cell rule exactly. The .98 occurs among the AUDIT exclusions. |
| Header: pages 1471–1480 | 115(9), 1650–1659. |
| §3.4 "all 21 to 2 dp" | Coping–AB is −.096 with stored AB. |

**Codex report.** Accurate on the chain, the swap, the minimum-cell rule and the listwise ns. Errors and limits: ADV-008 is partly a false positive, since S1 prints p = .001, not p < .001, for F = 11.20 (the S2 half stands). It notes both block orders, but neither report nor logs model them. It reproduces S1's ANOVA. Its log contains the N = 122 interaction (p = .023) but the report does not discuss it; neither shows AUDIT → AB in that sample or notes that it is the ≥ 50% sample. The 13/13 S2 match is reported without df. ADV-007 treats reliability as documentation only and says prediction results stay intact, without testing the AB score.

**What this run did differently.** Modelled order; tested S1's unreported outcomes; estimated AB-score reliability; traced the sequences and target rows; tested the earlier reports' disputed statements.

## Not checked / limits

ω coefficients, Figure 2 and the G*Power calculation were not recomputed; the Codex report covers them. Historical alphas cited in S2 were taken as given, and I did not verify whether they describe RTs or difference scores. Author MATLAB was not available. The box key is inferred from responses. No claim-by-claim preregistration audit or full PII sweep. Licence terms were not re-verified.
**Archived scripts:** 37 archived Python scripts re-run on copies; all 37 outputs byte-identical to the earlier logs.
**Artefacts** (local working folder): `CLAIMS_AND_CONVENTIONS.md`, `INDEPENDENT_FINDINGS_FROZEN.md` (written before opening earlier reports), `a0–a18.py`, `cross.R`, `logs/`. Participant-level intermediates stay local and are not for release.
