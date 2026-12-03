# Computational reproducibility check — Wald et al. (2024), Opus cross-check

**Article.** *Gender Differences in Climbing up the Ladder: Why Experience Closes the Ambition Gender Gap*, *Psychological Science*, 35(11), 1287–1307, [10.1177/09567976241266778](https://doi.org/10.1177/09567976241266778), with the final 15-page supplement and [OSF w8e35](https://osf.io/w8e35/).

**Audit.** Claude Opus 5.5 (`claude-opus-5-5`), 3 December 2026, following the Initial Editorial Check Runbook Step 3 and `REPRO_STANDARDS.md`. R 4.6.1 (lavaan 0.6.21, sandwich 3.1.3, survival 3.8.13, car 3.1.5) and Python 3.14.6 (statsmodels 0.15.0), macOS. All work ran on copies and printed aggregates only.

## Verdict

The published numbers reproduce. The authors' raw-to-clean Study 1 pipeline regenerates all 25,646 rows, and every Study 2 coefficient I refitted matches. The problems are in what some numbers are said to mean:

- The binary-choice "main effects" in Study 2 are simple effects. The actual experience main effect is significant (*z* = −2.87, *p* = .004), where the article reports none (*p* = .438).
- The article says men's lower self-expectations do not affect their willingness to run. In the deposited data, they predict it about as strongly as women's do.
- Table A1's year 1–9 result holds on the link scale. On the probability scale the difference is significant only in years 6–9.

| P0 | P1 | P2 | P3 |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 6 | 4 |

The main field interaction (*b* = 0.264, *p* = .012) and the preregistered intention interaction (*F* = 4.64, *p* = .032) are unaffected.

## What was run, and what was reused

| Component | Origin | Result |
| --- | --- | --- |
| Study 1 raw → clean regeneration and Tables 1–3, A1–A2, S1–S4 | **Reused** Codex scripts, rerun on copies | Exit 0. Output identical to the Codex log. |
| Study 2 ANOVAs, contrasts, alphas, mediation | **Reused** Codex R and Python scripts, rerun on copies | R output identical to the Codex log (seed 12345). |
| Study 1 covariance variants, joint tests, year-by-year contrasts, probability-scale derivatives, office splits, person-level Figure 1 | **New** `study1.R`, `study1b.R` | Below |
| Study 2 logistic recoding, gender-specific paths, preregistered moderated mediation | **New** `study2.R`, reading the raw export | Below |
| Second language for the new results | **New** `verify.py`, numpy and statsmodels | Agrees, except for the cluster-correction difference noted under OPUS-005 |
| Figure 3 coefficient recovery | **New** `fig3_invert.R` | Below |

**Native Stata coverage: none.** Stata was unavailable. Figure 3 was examined through an R port of the `.do` specification and the authors' archived Stata output, so this is not a Stata reproduction.

**Deposit state.** By SHA-256, all 15 files in the local snapshot match the current OSF files. The one remote file it lacked, `stata_output_study1_marginsplot.docx`, was downloaded and hash-checked. OSF metadata lists no licence. The node was last modified on 19 September 2024.

**Conventions.** Rounding tolerance is the last published digit. Study 1 uses cloglog GLMs with `vcovCL` clustered by `Name`. Stars and the reported *p* values hold under HC0 (*p* = .0123 and .0709), HC1 (.0125 and .0712) and clustering by `NameState` (.0123 and .0709). The two interaction terms are jointly significant, χ²(2) = 10.53, *p* = .005, which supports the authors' main claim.

## Reproduced quantities

| Quantity (locator) | Published | Recomputed | |
| --- | --- | --- | --- |
| Opportunities / names / women's and men's runs (p. 1290, Table 1) | 25,646 / 6,439 | 25,646 / 6,439; 57 and 732 runs | ✅ |
| First office held, chronological (p. 1289) | 4,060 / 789 / 863 / 727 | 4,060 / 789 / 863 / 727 | ✅ |
| Female × Experience, Table 2 M1 (p. 1294) | 0.26 (0.11), .012 | 0.2636 (0.1054), .0123 | ✅ |
| Table A1 significant years (p. 1303) | 1–9 | 1–9; year 9 *p* = .008, year 10 *p* = .066 | ✅ link scale |
| Women below men, Figure 3 (p. 1295) | Through year 5 | Direct contrast, year 5 *p* = .018 (link), .005 (probability); year 6 *p* = .133, .095 | ✅ |
| Opportunities at ≤ 9 years / > 14 years | 62.53% / 19% | 62.53% / 18.5% | ✅ |
| Study 2 intention interaction (p. 1300) | *F* = 4.64, .032 | *t* = −2.1545, .0318 (*F* = 4.64) | ✅ |
| Study 2 logistic terms (p. 1300) | −0.21 / 0.17 / −0.77 | −0.2094 / 0.1699 / −0.7674 | ✅ values, ⚠ labels |
| Self indirect effect (p. 1301) | −0.16, *z* = −4.33 | −0.155, *z* = −4.29, −4.30, −4.33 over three seeds | ≈ unseeded bootstrap |
| Four-item composite (supp. p. 15) | 73.41 / 1.52 / 0.46 | 73.41 / 1.52 / 0.46 | ✅ |

## Findings

### P2

**OPUS-001 — Binary-choice "main effects" are simple effects (p. 1300).** The article reports no main effect of experience (*b* = −0.21, *z* = −0.78, *p* = .438) or gender (*b* = 0.17, *z* = 0.56, *p* = .575). `study2_code.Rmd:302` fits `condition * male` with treatment coding, so these are the experience effect among men and the gender effect in the high-experience group. The same *z* and *p* values recur, up to sign, as simple contrasts later in that paragraph. With ±.5 coding, experience is *b* = −0.593, *z* = −2.87, *p* = .004 (Type III LR χ² = 8.34, *p* = .004), and gender is *b* = −0.214, *p* = .302. Python agrees. *Why it matters:* the binary result is said to parallel the intention result, and it does: both show an experience main effect. The interaction (*p* = .064) does not change. *Fix:* report sum-coded terms, or label the coefficients as simple effects.

**OPUS-002 — The claim about men's expectations is contradicted by a direct test (p. 1301, repeated p. 1302).** The article infers from men's null total effect that their lowered self-expectations do not affect their decisions. Regressing choice on self-expectations, others' expectations and condition gives the following.

| | Men | Women |
| --- | ---: | ---: |
| Self-expectation slope, linear probability | .254 (*p* < .001) | .264 (*p* < .001) |
| Self-expectation slope, logit | 1.44 (*p* < .001) | 1.86 (*p* < .001) |
| Indirect effect of low experience [95% bootstrap CI] | −.113 [−.186, −.049] | −.198 [−.310, −.101] |
| Direct effect | .100 [−.010, .211] | .017 [−.099, .132] |

The slopes do not differ detectably by gender (logit interaction *p* = .41; intention outcome *p* = .88). The men's pattern is a negative indirect path with an opposing direct estimate, not an absent path. The men's slope is positive and significant in each half of both counterbalancing factors (*p* ≤ .008). *Limits:* exploratory and correlational. The mediator was measured after the decision for about half the sample. A non-significant difference between slopes does not establish equality.

**OPUS-003 — The reported mediation does not isolate a gender-specific path, and the preregistered factorial mediation is absent (p. 1301; AsPredicted #89126, item 5).** The preregistration specifies a moderated mediation with experience as IV and gender as moderator, run for each mediator and then both, as well as the contrast-coded mediation. The article, supplement and `study2_code.Rmd:474–488` contain only the simultaneous contrast model, and I found no disclosure of the omission. Low-experience women versus the other three cells also carries the experience main effect: for self-expectations, the three cells pooled as one group differ (*F*(2, 409) = 8.08, *p* < .001). Moderated mediation through self-expectations gives index −.085 [−.215, .037]. Adding both main effects to the contrast model gives −.079 [−.180, .019]. *Limits:* my specification (both paths moderated, linear outcome, 10,000 percentile bootstraps) is one reading of the preregistration. The intervals allow a substantial gender difference. The claim that self outweighs others is better supported: the indirect effects differ by −.130 [−.222, −.052].

**OPUS-004 — Table A1's conclusion depends on an unstated scale (pp. 1295, 1303).** `study1_code.Rmd:1656–1671` computes derivatives of the cloglog linear predictor. The text describes marginal effects on the propensity to run and then turns to predicted probabilities. Averaged over observed covariates, the women-minus-men difference in probability slope is −0.06 percentage points in year 1 (*p* = .32), 0.01 in year 2 (*p* = .91), and significant only in years 6–9 (0.33–0.37, *p* = .019–.038). Year 5 has *p* = .065 and year 10 *p* = .081. Covariates at their means give the same four years. *Why it matters:* the early years, where the gender gap is significant, are not where women's probability rises detectably faster. *Fix:* state the scale, or report both. The link-scale analysis is valid. Averaged over the sample's experience distribution, the probability-slope difference is 0.12 points per year (*p* = .030), so the broad conclusion holds on both scales.

**OPUS-005 — Table S4 attributes to minority status a change produced by restricting the sample (supp. pp. 13–14).** The supplement says the model with the minority control seems to change the gender-by-experience effect. Before adding the control, the House-only model already gives *b* = 0.171, *p* = .223. Adding it gives *b* = 0.163, *p* = .244. The Python *p* values are .216 and .235, from its different cluster-covariance calculation. *Limits:* this subset has 24 women's runs. The other offices supply 33 of 57 women's runs from 24% of opportunities. A three-way test finds no reliable office difference (χ²(2) = 2.30, *p* = .316).

**OPUS-006 — Figure 1 counts person-years as people (p. 1293).** Independently derived and shared with Codex ADV-002. `study1_code.Rmd:1439` gives `Surv()` all 25,646 rows. With one row per person (6,445 name-state keys, 789 events), cumulative incidence at year 20 is 23.1% for men and 30.8% for women, against 6.1% and 10.3% in the published construction. The first year in which women's curve exceeds men's moves from 6 to 8, or to 10 with delayed entry. The printed levels are too low by a factor of about three to four at year 20, and the pattern survives. Figure only.

### P3

**OPUS-007 — Figure 3 predates the deposited data.** Independently derived and shared with Codex ADV-003. Inverting the archived Stata margins recovers quadratics to within 7×10⁻⁶, implying Experience = .17151 and Experience² = −.008199. The deposited CSV and `.dta` both give .16861 and −.008096. The cause is not identified. The Stata output is dated 26 March 2024 and the data 19 September 2024. The article's five-year conclusion holds in the refit.

**OPUS-008 — The linear interaction is described as an average effect (p. 1294).** 0.264 is the slope difference at zero years, outside the data range. Averaged over the sample, the link-scale difference is 0.080 (SE 0.030, *p* = .008). Significance holds and the size falls by about 70%.

**OPUS-009 — Two prose slips.** Page 1289 attaches 21% to the 6,439 pool members. The computed quantity is 789 runners out of 3,734 unique candidate names (21.1%). Page 1296 says women ran more than men later in their careers, while p. 1295 reports that difference as non-significant.

**OPUS-010 — Public Study 2 data still contain identifying fields.** Confirms ADV-007 in the previous ReproHack report. IP address and coordinates are populated for all 430 raw records in the current OSF file. No analysis uses them. Raise this with the authors. This entry reports only counts.

## Runbook failure modes

| Check | Outcome |
| --- | --- |
| Raw → clean labels | Field keys and columns regenerate. Study 2 condition agrees with the cell counts and comprehension check. Gender code 0 = female matches the script and Table A3. |
| Right quantity in the model | OPUS-001, -003, -004, -006 |
| Stale artefacts | OPUS-007 |
| Method note for non-identical values | Given for the bootstrap, Python clustering and Stata margins |

## Comparison with the other audits

**Canonical DeepSeek report.**
- It marks the logistic "Experience" and "Gender" rows ✅ with recomputed values −0.207, 0.173 and −0.771. Its saved logs contain none of these. They show a female-reference fit with experience −0.977 (*p* = .002), gender −0.170 and interaction 0.767. A high-experience, male-reference fit gives −0.209, 0.170 and −0.767. The logged experience coefficient changes from −0.977 to −0.21 with the reference group, which is the evidence for OPUS-001.
- It says the raw Study 2 file has 432 records. It has 430 plus two metadata rows.
- It places the four-item ANOVA on supplement p. 14. It is on p. 15.
- It did not regenerate Study 1 from raw data (its ADV-003) or check figures against their estimators.
- It verifies Table A1 on the link scale without testing the probability-scale reading.

**Codex report.** Its raw regeneration is stronger than DeepSeek's, and its rerun output matched here.
- It marks the logistic result ✅. It names the reference group but does not flag the "main effect" wording.
- Its Figure 1 sensitivity compounds hazards conditional on an election occurring at that exact year of experience, which describes someone with an election every year (529 of 5,906 men have a row in year 1). That is why its year-20 ordering reverses to 38.9% for women and 40.5% for men. The person-level curve keeps women higher, so the ordering change comes from that risk set.
- It excluded preregistration compliance and IP or geolocation fields from scope.

**Convergent:** sample sizes, all main coefficients, Figure 1 and Figure 3 problems, bootstrap variation.

## Limits

- No native Stata run, and no full knit of either R Markdown file. `miceadds` was not installed. The authors' wrapper was replaced by the same `vcovCL` call, as in the source notes.
- The inventory covers the principal, table and prose claims above. Scored cell counts are Codex's, not mine. Cell-by-cell scoring was not repeated.
- The Study 2 recruitment funnel, free-text exclusions and original archival sources were not checkable from the deposit.
- The moderated mediation, gender-specific paths, office splits and probability-scale tests are my analyses. They assume no unmeasured confounding of the mediator and choice.
- Four of the six P2 findings (OPUS-001 to -004) concern interpretation or reporting. None shows a wrong published coefficient.

## Artefacts

`scripts/{study1,study1b,study2,fig3_invert}.R`, `scripts/{verify,osf_list}.py`, `scripts/reused/` (Codex copies); `logs/`. Deposited `study1_code.Rmd` SHA-256 `6931954f…`, `study2_code.Rmd` `3e5f101b…`.
