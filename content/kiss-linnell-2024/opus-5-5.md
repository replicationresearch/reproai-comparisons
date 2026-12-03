# Kiss and Linnell (2024): independent reproducibility check

**Article:** [*The role of mood and arousal in the effect of background music…*, Scientific Reports 14, 9485](https://doi.org/10.1038/s41598-024-60218-z)
**Engine:** Claude Opus 5.5 (`claude-opus-5-5`). **Rules:** `REPRO_STANDARDS.md`. **Date:** 3 December 2026
**Mode:** reimplementation from raw data; there is no author code to run. R 4.6.1 (lme4 2.1.0, lmerTest 3.2.1, nlme 3.1.172); Python (pandas 3.0.3, numpy 2.5.1, scipy 1.18.1, statsmodels 0.15.0).
**Independence:** my findings were frozen in `independent_findings_frozen.md` before I opened the primary (canonical) report or the Codex report. Prepared Codex inputs (workbooks, text) were reused; the article text I extracted was byte-identical to theirs.

## Verdict

Most printed point estimates reproduce or come close (tables below). Once each person's observations are kept together, music effects on mind-wandering, mood and arousal hold in both experiments, and fewer false alarms hold in Experiment 2. **Faster reaction times do not hold in either experiment** (participant means: −7.3 ms, 95% CI [−37.8, 23.1], *p* = .63; −7.5 ms [−30.7, 15.7], *p* = .52). More task focus is supported only in Experiment 2 (*p* = .033 to .041 across tests). More external distraction is supported only in Experiment 1 on participant means (*p* = .024), and depends on the specification (*p* = .015 to .070 in slope models).

Two printed analyses were recovered to three decimals, and both differ from their description. (1) Every attentional-state contrast for mood, arousal and RT is pooled OLS, not a mixed model with participant effects. (2) The Experiment 1 state–RT contrast includes 182 correctly withheld no-go trials entered as **0 ms**, despite the stated 100 ms floor. Neither reverses its conclusion.

| P0 | P1 | P2 | P3 |
|---:|---:|---:|---:|
| 0 | 1 | 8 | 4 |

## Scope and source identity

- The four OSF workbooks match the repository SHA-256 values. No analysis script or PROCESS syntax is deposited, and the OSF metadata record no licence.
- The [correction](https://doi.org/10.1038/s41598-024-61470-z) (13 May 2024; read at source) changes only the Reference 77 URL and the acknowledgements. No statistic is affected.

## Mapping and flags

| Check | Exp. 1 | Exp. 2 |
|---|---:|---:|
| Participants; trial rows | 106; 36,040 | 77; 26,180 |
| Probes, 30 per person-condition, 6 per block | 6,360 | 4,620 |
| No-go trials, 3 per block | 3,180 | 2,310 |
| Music-first / absent-first; file order agrees with the order flag | 51 / 55; all | 38 / 39; all |
| RT <100 / >5,000 ms, go trials | 159 / 101 | 60 / 13 |
| RT <100 / >5,000 ms, all recorded | 167 / 101 | 64 / 13 |
| Probe rows on no-go trials (of which withheld) | 581 (182) | 420 (127) |

RT is stored in **seconds**. Blank RT occurs only on no-go trials (929; 720), so a recorded no-go RT is a false alarm. False-alarm rates are about 66–71%. No duplicated RT blocks were found; one 30-probe response sequence repeats in E2, and both copies are constant responses. Mapping is supported by the coding sheets and by file order; no independent randomiser or survey export exists. The smallest gap between no-go trials is 5 positions (252 and 174 cases), i.e. four intervening go trials, against "at least five" (p. 6). I did not examine Qualtrics data or exclusions before deposit.

## Printed versus refitted music effects

Random-intercept refits (absent − present; `glmer`/`lmer` with participant intercept; go-only for RT). Binary rows are log odds. SEs for the printed mixed models are not matched.

| Outcome | E1 printed (SE) | E1 refit (SE) | E2 printed (SE) | E2 refit (SE) |
|---|---|---|---|---|
| Task focus | −0.181 (.064) | −0.194 (.058) | −0.382 (.078) | −0.406 (.070) |
| Mind-wandering | 0.437 (.066) | 0.408 (.064) | 0.741 (.085) | 0.740 (.081) |
| External distraction | −0.454 (.077) | −0.441 (.077) | −0.278 (.087) | −0.273 (.082) |
| Mind-blanking | 0.464 (.101) | 0.499 (.128) | *p* = .397 | 0.143 (.138), *p* = .300 |
| False alarm | *p* = .726 | −0.026 (.086), *p* = .763 | **−0.270** (.093) | **+0.272** (.097) |
| RT, ms | 7.785 (3.928) | 7.571 (3.147) | 8.100 (3.733) | 7.455 (3.146) |
| Mood | −0.476 (.028) | −0.476 (.018) | −0.435 (.031) | −0.415 (.020) |
| Arousal | −0.174 (.026) | −0.185 (.020) | −0.200 (.032) | −0.201 (.023) |

The E2 false-alarm coefficient has the opposite sign to the other absent-minus-present coefficients; it matches a model of correct withholding.

## What the paper's numbers actually are

**State contrasts (pp. 10–13).** OLS on pooled probes (SEs assuming independent rows, df = *N* − 4) returns the printed *b*, SE and *t* (largest deviation 0.001):

| Contrast | Printed | Pooled OLS | Participant random intercept |
|---|---|---|---|
| E1 mood, MW−TF | −0.496, SE 0.030, t(6356) −16.569 | −0.496, 0.030, −16.569 | −0.295, t −11.38 |
| E1 arousal, MW−TF | −1.131, 0.029, −38.681 | −1.131, 0.029, −38.681 | −0.871, t −35.27 |
| E2 mood, MW−TF | −0.535, 0.031, −17.404 | −0.535, 0.031, −17.404 | −0.388, t −13.54 |
| E2 RT, MW−TF (go only, *n* = 4,184) | 96.147, 10.026, t(4180) 9.590 | 96.147, 10.026, 9.590 | 85.0, t 7.98 |
| E2 RT, ED−TF | 77.100, 10.951, 7.040 | 77.099, 10.951, 7.040 | 73.0, t 6.50 |

The random-intercept fits keep direction and significance; the mind-wandering mood contrast shrinks by 41% (E1) and 27% (E2).

**Experiment 1 state–RT (p. 10).** Printed df 6301 implies *N* = 6,305. There are only 6,178 probe rows with any recorded RT. Keeping valid recorded RTs *plus the 182 withheld no-go rows set to 0 ms* gives 6,305 exactly (6,360 − 55 out-of-range), and reproduces *b* = 48.328 (SE 9.937, *t* 4.863) and 81.090 (19.853, 4.084) exactly. *b* moves 0.0124 per ms of imputed value, so the printed 48.328 pins the value to within about 0.04 ms of zero. E1 also includes false-alarm RTs; E2 does not. Go-only pooled estimates are 41.4 and 86.9. With participant intercepts: 62.4, 113.7, and 49.6 for external distraction (*t* 4.12). The Discussion (p. 15) says both experiments show faster task focus than external distraction, though E1 Results do not report that contrast; the pooled model gives *t* = 1.04 (go-only) or 1.51 (zero-coded).

**Probe models (pp. 9–10).** df 6358 and 4618 are *N* − 2, which leaves no parameter for the time-on-task covariate stated on p. 8. Refit with time-on-task: negligible change. Coefficients are log odds (GLMM), not linear.

**Mediation, point estimates**, PROCESS-style products (music present = 1).

| Path | Printed | Recomputed | Note |
|---|---:|---:|---|
| E1 mood→"MW vs TF" | .153 [.125, .184] | .178 (TF/MW) / **.153 [.124, .184]** (MW vs all, *n* = 6,360) | printed = MW vs **all other** states |
| E1 arousal→ same | .126 | .192 / **.126** | same |
| E1 mood→arousal→ same | .229 [.199, .262] | .319 / **.229 [.198, .261]** | same |
| E1 arousal→mood→ same | −.029 [−.043, −.016] | **−.0285 [−.043, −.016]** / −.012 | this one is TF vs MW (*n* = 5,064) |
| E1 MW vs ED (mood; arousal; serial) | .064; .018; .041 | .0635; .0178; .0405 | exact |
| E2 TF/MW (3 paths); E2 ED/MW (3) | .293, .367, .429; .138, .173, .156 | exact to 3 dp | |
| E1 mood→RT; serial | −10.297; −8.420 | **−10.297; −8.420** (go-only, *n* = 5,724) | exact to 3 dp |
| E1 arousal→RT | **+0.153** [−7.738, −3.230] | **−5.297** [−7.69, −3.18] | 0.153 is the p. 12 mood→MW/TF value |
| E2 mood→RT; arousal; serial | −13.335; −8.699; −9.738 | **−13.335; −8.699; −9.738** (go-only, *n* = 4,184) | exact to 3 dp |

Across three seeds at 5,000 draws, the E1 interval limits checked moved by ≤ 0.004 for serial and mood paths and ≤ 0.008 overall. So the E1 mediations use 5,724 valid go probes, whereas the E1 state–RT table uses 6,305 zero-coded rows.

## Independent sensitivity: the substantive claims

Participant-mean paired tests, music minus no music. Period-adjusted crossover estimates and 20,000-draw rerandomisation *p* values (complete re-allocation of the observed 51/55 and 38/39 split) agree.

| Outcome | E1 diff, *p* | E2 diff, *p* | Printed claim (both experiments unless noted) |
|---|---|---|---|
| Mind-wandering | −.064, .014 | −.102, .0006 | down: **supported** |
| Task focus | +.036, .193 | +.073, .033 | up: E2 only |
| External distraction | +.048, .024 | +.036, .182 | up: E1 only |
| Mind-blanking | −.020, .099 | −.007, .632 | down in E1 only |
| RT, ms | −7.3 [−37.8, 23.1], .635 | −7.5 [−30.7, 15.7], .521 | faster: **not supported** |
| log RT; median RT | *p* .761; .514 | *p* .487; .517 | |
| False alarms | +.004, .802 | −.050 [−.091, −.009], .018 | E2 fewer: **supported** |
| Mood; arousal | +.476 *p* <.001; +.185 *p* .006 | +.415 *p* <.001; +.201 *p* .003 | up: **supported** |

Adding a participant music slope and period and time-on-task to the RT model gives *t* = 0.52 (*p* = .61) and 0.69 (*p* = .49); trial-level random-intercept *p* values are .016 and .018. In logistic models with correlated slopes, period and time-on-task: task focus *p* = .106, .041; mind-wandering *p* = .0001, .0003; external distraction *p* = .070, .59; mind-blanking *p* = .023, .12. E1 external distraction (.070 with a correlated slope, .015 uncorrelated, .024 participant means) and E1 mind-blanking (.023 slope model, .099 paired) depend on the specification.

**Mediation, resampling participants (2,000 draws; 5,000 for E1 TF/MW).** TF/MW intervals exclude zero for mood, arousal and mood→arousal (E1 .178 [.097, .276], .192 [.042, .342], .319 [.185, .474]; E2 .293 [.157, .467], .367 [.137, .653], .429 [.234, .701]). **E1 MW/ED all include zero:** mood [−.064, .190], arousal [−.010, .070], serial [−.036, .129]. E1 mood→RT includes zero [−29.2, 3.6]. E2 MW/ED mood includes zero [−.004, .312]; arousal and serial exclude it. E1 and E2 arousal→RT and serial→RT exclude zero, but the RT total effect does not (above).

**Two-condition within-participant mediation (exploratory; difference scores, 10,000 draws).** It uses no pooled rows. Joint indirect effect on all-go RT: −2.0 ms [−23.8, 18.8] and −1.8 [−14.9, 12.6]. E1 serial mood→arousal is nominally negative, −14.9 [−38.7, −0.4]; E2 is −0.3 [−6.5, 8.7]. On probe RT, E2 joint is −19.5 [−36.1, −4.4]. For P(TF) − P(MW), arousal alone (.075 [.019, .148]; .097 [.030, .183]) and mood→arousal (.095 [.050, .152]; .104 [.043, .173]) exclude zero in both, while joint indirect effects do not (.020 [−.053, .106]; .067 [−.006, .159]).

**Order of mediators.** "Effects of mood precede those of arousal" (p. 16) is not identified. Both orders use the same outcome regression and have identical total indirect and direct effects. The arousal→mood path is near zero because mood has little partial association with the outcome after arousal (E1 TF/MW is negative). Arousal (p. 6) and mood (p. 7) are rated after the state report on the same probe, and RT precedes all three. Product-of-coefficients intervals do not identify causal mediation.

## Findings

**P1-1 (sensitivity result, not a failure to reproduce the printed numbers). RT benefit and several state effects depend on how repeated observations are modelled.** Random-intercept models give *p* = .016 and .018 for RT; participant slopes and paired tests do not support it. Affects the Abstract ("in both experiments music also led to faster reaction times") and the p. 16 summary. *Fix:* random music slopes or paired tests; restate RT and E1 task focus / E2 external distraction as unsupported.

**P2-8. State contrasts are pooled OLS, not the described mixed models.** Exact *b*, SE, *t* and df. Conclusions hold with random intercepts and most effects shrink, so this is a misdescribed method (P2). *Fix:* refit, relabel.

**P2-1. E1 state–RT includes 182 zero-coded withheld no-go trials.** Contradicts the exclusion rule on p. 10. *Fix:* go-only refit.

**P2-2. Three E1 "MW vs TF" indirect effects are MW vs all others.** A fourth in the same set is TF vs MW.

**P2-3. Two impossible SDs (p. 4).** On the stated bounded scales the largest possible sample SD is √[(M−min)(max−M)·n/(n−1)]: E1 liking *M* = 4.860 (1–5) allows .739, printed .908; E1 lyricalness *M* = 0.849 (0–1) allows .360, printed .722. The other six bounded-scale SDs I checked are possible.

**P2-4. E1 arousal→RT printed +0.153 outside its interval;** recomputed −5.297.

**P2-5. RT exclusion count 1,084 vs 345 (333 go-only).** A logged scan of 1,344 combinations (four row scopes, blanks kept or set to 0, seven floors 0–300 ms, eight ceilings 1–10 s, each experiment and both) has no exact hit; the nearest is 1,093 under a rule unlike the paper's. Near misses: 1,088 (E1 929 blanks + 159 go RTs <100 ms) and 1,072 (636 + 436 probe rows that do not enter the go-only RT mediations).

**P2-6. Continuous-model SE/df (pp. 10–12) not reproduced.** Tried pooled, random intercept, slopes, time-on-task, AR(1) alone and intercept+AR(1). Closest for RT: intercept + AR(1) go-only, 7.437 (SE 3.851) against 7.785 (3.928); 7.451 (3.704) against 8.100 (3.733). Mood/arousal SEs were not matched, and E1 arousal and E2 mood *b* differ by .011 and .020. Judgment: undocumented specification.

**P2-7. Music-track workbooks cover 41 and 20 participants** (40 and 16 of these numbers also occur as raw-data IDs; I did not confirm the two files share an ID scheme), against 104 and 70 in Figs 1–2. Deposited tempo 115.6 (SD 10.5) and 124.4 (17.7) vs printed 116.5 (14.1) and 117.6 (28.9), so stimulus descriptives cannot be rechecked. The deposit may be partial.

**P3-1.** E2 false-alarm SDs are swapped (.473 present, .452 absent). **P3-2.** Time-on-task covariate absent from the probe df. **P3-3.** False-alarm df 2306 vs 2,310 rows; 2,308 residual df expected. **P3-4.** E2 playlist-use answers total 74 of 77 (p. 4).

## Primary report: errors and limits found after the independent pass

| Type | Primary report (2026-11-25, re-verified 12-01) | Evidence |
|---|---|---|
| Limitation (overstatement) | Bottom line: "direction and statistical significance of every headline result reproduce" (l. 24); "conclusions stand" (l. 153) | True only under the paper's independence model. RT is unsupported by paired, crossover, rerandomisation and slope tests in both; E1 TF and E2 ED also fail. Its own ADV-008 already shows a cluster interval including 0 |
| Error | "Decreases … mind-blanking … in both experiments" (l. 24, 221) | Article p. 10: E2 *p* = .397; paired *p* = .63 |
| Error (E1 81.9 tick, wrong rows) / limitation | State–RT rows graded ≈/✅ (l. 92–98: 43.0 vs 48.328; 81.9 vs 81.090; 92.4 vs 96.147) | Pooled means over the wrong rows. E2 is exact on go-only; E1 is exact with zeros, which the report missed. The 81.9 tick is not identical at printed precision |
| Limitation | State contrasts listed as descriptive "raw differences match" | Missed that the matched quantity is the *whole model*: identical SE, *t* and df = pooled OLS |
| Error | ADV-003: "threshold is applied identically"; go-only 337 | E1 uses 6,305 zero-coded rows for states and 5,724 for mediation. Go-only is 333, since E2 has 4 no-go RTs under 100 ms and E1 has 8 |
| Limitation | RT mediation ≈: −10.14, −5.26, −11.47, −7.38, "coding detail unspecified"; serial not run | Go-only valid probes give −10.297, −5.297, −13.335, −8.699, and serial −8.420 and −9.738 |
| Error | ADV-002 "b exact" for E2 RT, 8.109 vs 8.100 | Not identical at printed precision; SE 3.020 vs 3.733 |
| Limitation | ADV-008 limited to mood→RT | All paths re-bootstrapped: E1 MW/ED is 0-of-3 supported |
| Error | Cites "Kiss, A." (l. 9); mood→RT reported as −10.05 (l. 224) and −10.14 (l. 118) | First author is Luca Kiss; the two values conflict |
| Limitation | Not examined: bounded-scale SDs, track-workbook coverage, time-on-task, mediator order, ED–TF Discussion claim | Above |

**What Opus did differently.**
1. Treated printed SE, *t* and df as evidence about the sample and model, which identified pooled OLS and the 6,305-row, zero-coded E1 sample; the primary report compared point estimates and left SE/df unresolved.
2. Recomputed the RT mediations on go-only trials, matching all five correctly printed estimates to three decimals (E1 mood and serial; E2 mood, arousal and serial) and giving −5.297 for the misprint.
3. Tested every music effect at participant level (paired, period-adjusted, rerandomisation, random slopes) and bootstrapped every mediation path by participant, not only mood→RT.
4. Checked values outside the Results: bounded-scale SD limits, track-workbook coverage, df against the stated covariate, and mediator-order identifiability.

Correct in the primary report, and independently confirmed: log-odds interpretation, E1 comparison mismatch, 345 vs 1,084 (except the go-only figure), swapped SDs, misprinted arousal→RT (right value about −5.3), correction scope.

**Against the Codex check:** its participant-level RT and bootstrap conclusions agree with mine (its scripts rerun on a copy gave byte-identical logs). Because it kept false-alarm RTs in "valid RT" it missed the exact go-only mediations and state contrasts, and called the state-model df unresolved. It found the swap of comparison and the misprint. It did not cover the zero-coding, impossible SDs, or tracks.

## What this package already does right

Trial-level data with order, probes, ratings and RT are complete and consistent; hashes match; the article gives df and estimates that were precise enough to identify undocumented coding.

## What this audit does not guarantee

- Pre-deposit exclusions, recruitment, randomisation, music/noise delivery and Qualtrics variables could not be checked.
- SPSS was not run. Pooled OLS is the recovered quantity; I infer a mis-specified random term but cannot show how it arose.
- Participant-level tests trade trial information for validity; they support no-evidence, not equivalence, for RT (CIs admit about ±30 ms).
- Cluster bootstrap and difference-score mediation are exploratory; the primary (printed) analysis is unchanged above. Figures 3–4 were not digitised.
- Claims were inventoried across Results, Methods sample/stimulus values and Discussion; I did not itemise every background citation or recompute Methods Qualtrics values.
- P1/P2 grades are judgments of impact on conclusions.

## Artifacts

Scripts (relative paths; run from this folder): `scripts/{prep,explore,rt,state_ols,paired,mediation,med2,med3,memore,tracks,scan1084}.py`, `scripts/{mixed,ar1,lme_ar1,sens}.R`. Logs of the same names are in `out/`. All logs are aggregate. Copied Codex scripts and rerun logs: `rerun/`.
