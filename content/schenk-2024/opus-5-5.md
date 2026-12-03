# Schenk, Müller and Keiser (2024): independent reproducibility check (Claude Opus 5.5)

**Article:** *Social Status and the Moral Acceptance of Artificial Intelligence*, Sociological Science 11, 989–1016, [doi:10.15195/v11.a36](https://doi.org/10.15195/v11.a36)
**Engine:** Claude Opus 5.5, following Step 3 of the Initial Check runbook and REPRO_STANDARDS.md
**Audit date:** 3 December 2026
**Mode:** live run of the authors' unmodified script, Python recompute, exploratory sensitivity analyses
**Environment:** macOS (arm64), R 4.6.1, mice 3.19.0, lme4 2.1.0, lmerTest 3.2-1, parameters 0.30.0, carEx 0.2-0 with car 3.1-2; Python with statsmodels 0.15.0. The paper used R 4.3.0 (p. 1002).

## Bottom line

| P0 blocker | P1 high | P2 medium | P3 low |
|---:|---:|---:|---:|
| 0 | 0 | 5 | 6 |

All main and appendix regression estimates reproduce, as do the two published post-hoc *F* tests and both AICs. The authors' script ran without edits, using the real `carEx` package.

The pooled conclusions are robust: human agents are rated higher than AI, and organizational status has a positive effect across all agents. Three statements are weaker than the text suggests:
- The AI-only status effect (H5) keeps its size, but its *p* value depends on whether ratings of the same vignette are treated as independent.
- Two published M5 agent coefficients are evaluated at a status value that does not exist in the data.
- "Who does the task" is not distinguishable from "how" in the authors' own model.

## Release, terms and data trace

- **Release:** the live Zenodo API shows one version, 13850549 (revision 6, [record](https://doi.org/10.5281/zenodo.13850549)). The archive is 501,944 bytes with MD5 `94a3888a9623abb08a4d728a110289fd` (SHA-256 under "Artifacts"). This matches the local copy.
- **Terms:** the record grants CC BY-NC 4.0. The README and script header separately ask users not to use the code or data without the authors' explicit permission. These two statements conflict. This was a local, noncommercial check with no redistribution. No permission was sought, and the conflict should be noted for anyone planning wider reuse.
- **Primitive source:** the package starts at a cleaned analysis file. There is no survey export, so the raw-to-clean mapping cannot be traced. Agent, situation and framing labels rest on the codebook and script. The one value check available holds: no human vignette has a serial number (0 of 945).
- **Label trap (➖, not a swap):** the paper's Table 1 (p. 999) orders AI 1, program 2, human 3 and fact-checking 2, hiring 3. The codebook has E1 = program, E2 = AI and S2 = hiring, S3 = journalism. Table 1 numbering therefore cannot serve as a second source, and the 1,261/1,262 counts come from the script and cannot separate AI from program. The codebook agrees with the script. The M2/M3 column assignment rests on that one source.
- **Stale artifacts:** the result CSVs are dated 21 Sep 2024 and the script and MI file 25 Sep 2024, so the deposited outputs are older than their script. Identical regeneration resolves this.
- **Model specification trap:** checked for the AIC likelihood, the 1/2 coding and the independence structure (ADV-001, 002, 004). No wrong-quantity input was found in the main tables.
- **Input agreement:** the 18 CSV and RDS fields agree. The regenerated and shipped imputed files agree in value on all 37 columns and 38,148 rows (maximum numeric difference 0). The RDS files differ in bytes.

## Claims and recomputation

Conventions: REML random-intercept models pooled over 10 imputations with Rubin's rules. Rounding tolerance 0.005.

| Exhibit or claim | Check | Result |
|---|---|---|
| Table 3, p. 1003 (PDF text vs deposited CSV) | 90 estimates, 90 SEs, 90 significance marks | ✅ 180/180 numbers, 90/90 marks |
| Table 3 and A1 CSVs | Fresh run with an empty results folder | ✅ Identical after CR stripping. Converting LF to CRLF gives the shipped MD5s `467e2e7c…` and `fc027d36…`. The run's own POSIX files are not byte-identical. |
| M1–M6 in Python | statsmodels REML, all 10 imputations | ✅ 204/204 estimate and SE cells |
| Table A1, supplement p. S3 | 12 rows against the deposited CSV, by eye | ✅ |
| *F* for human vs program, p. 1002 | carEx, M1 | ✅ 326.67 (den. df 3,444.5) |
| *F* for male vs functional, p. 1002 | carEx, M2 | ✅ 0.4674 (*p* = .494). M1 0.0474 and M3 0.0046. |
| AIC M1 and M5, p. 1005 | Author script | ✅ 13,131.12 and 13,136.12 (REML, see P2) |
| Figure 2, p. 1004, organizational-status intervals | Recomputed from M2–M4 | AI 0.2004 [0.0270, 0.3739]; program 0.2830 [0.1154, 0.4507]; human 0.2152 [0.0009, 0.4294]. Agrees with Table 3. Other plotted coefficients come from the same verified models. ➖ image values not digitized |
| ICC, p. 1001 | Crossed null model | ✅ 0.0799 and 0.0059 |
| Table 2, p. 1001 | 285/289/4; age 32.02; schooling 16.23; income 2,190.67; region 426/70/82 | ✅ (income label: P3) |
| Design, p. 1000 | 132 vignettes, 22 decks of 6, 23–28 raters | ✅ |
| Order and response-time checks, p. 1001 | All 13 order and all 13 response-time interactions | ✅ all *p* > .05 (smallest .067, human × order in the pooled model). The script has no model adding response time alone, although its order-interaction models carry it as a control (*p* = .69–.89). I fitted the four missing models and all are null (*p* ≥ .68). |
| Mean response time "around 80 seconds", p. 1000 | 77.8 s (median 63.5) | ≈ |
| Vignette judgments 3,648, p. 1000 | 578 × 6 = 3,468 | ⚠ P3 |
| "Around 2.6 scale points", p. 1008 | Unrounded M1 sum 2.684 | ⚠ P3 |
| D-efficiency 99, power, SMOG | No design or power code or German stimuli in deposit | ➖ |

## Independent approach: claims tested beyond regeneration

These analyses are exploratory. The study was not preregistered (p. 1000) and the primary results above are unchanged.

### H5: organizational status for AI only

Each of the 132 vignettes is rated by 23–28 people. AI effects rest on 48 vignettes. The published models have a respondent intercept only, so ratings of one vignette are treated as independent. A vignette intercept improves the AI model (REML likelihood ratio 7.3–8.3 across imputations, boundary *p* ≤ .004).

| Status effect by approach | AI (48 vignettes) | Program (48) | Human (36) |
|---|---|---|---|
| Published model | 0.200, *p* = .024 | 0.283, *p* = .001 | 0.215, *p* = .049 |
| + random vignette intercept, Satterthwaite df | 0.189 (SE 0.116), *p* = .113† | 0.288, *p* = .008 | 0.224, *p* = .098 |
| Vignette-mean OLS | 0.205, *p* = .070 | 0.293, *p* = .007 | 0.281, *p* = .030 |
| Vignette-mean OLS, HC3 | *p* = .099 | *p* = .016 | *p* = .070 |
| Rows, vignette-clustered CR1 | 0.207, *p* = .043 | 0.295, *p* = .004 | 0.274, *p* = .023 |
| Permutation of vignette means (20,000) | *p* = .070 | *p* = .005 | *p* = .030 |
| Complete cases (520 people), published structure | 0.224, *p* = .017 | 0.307, *p* < .001 | 0.182, *p* = .116 |

† Mean of per-imputation *p* values (.102–.126). Rubin-pooled with a normal reference: *p* = .105. The other Satterthwaite entries in that row are also means. The vignette share of AI-model variance is about 0.025, below the paper's 0.05 ICC rule (p. 1001), but with about 26 raters per vignette the design effect is about 1.6, which matches the SE rising from 0.088 to 0.116.

The AI estimate is positive and stable (0.19–0.22) throughout. Its *p* value is .017 to .113, so the AI-specific claim is borderline rather than refuted. The pooled effect is secure: M1 0.307 (SE 0.074), *p* < .001 with the vignette intercept.

### "Irrespective of the outcome and the compliance with ethical standards" (p. 1006)

I let the human–AI gap vary with outcome, transparency, bias, situation and status.
- **Sign:** the human premium is positive in all eight outcome × transparency × bias cells (0.47 to 1.84; all *p* < .001 in the published structure, largest *p* = .002 with a vignette intercept). This supports the claim in direction.
- **Size:** it depends strongly on performance. Averaged over the other factors it is 1.64 without bias and 0.68 with bias. Human × bias is −0.96 (*p* < .001; −0.95 with vignette intercept). The pattern is visible in Table 3 (bias −0.77 in M2 and −1.74 in M4, p. 1003) but untested in the paper. The joint test for the three performance interactions is χ²(3) = 54.0 (37.5 with vignette intercept), *p* < .001.
- **Situation:** 0.73 for newspaper, 1.18 for recruitment and 1.56 for diagnosis.

The paper tests agent interactions only for organizational status (p. 1005).

## Findings

**ADV-001 (P2): M5's agent coefficients are evaluated outside the data.** The script converts factors with levels "0"/"1" by `as.numeric` (lines 150–152), giving 1 = bottom and 2 = top. The codebook defines 0/1. In the interaction model, Table 3's human coefficient of 0.77 (SE 0.22) is therefore the human–AI gap at status = 0, which no vignette has. The gap at bottom status is 1.03 (SE 0.10) and at top status 1.30 (SE 0.10). The program coefficient is −0.10 (SE 0.09) at bottom status, against −0.18 (0.20) printed. Constants are affected in all models because four binaries are coded this way. Interaction terms, main effects in M1–M4 and the paper's stated conclusions are unaffected. *Fix:* recode to 0/1 or state the reference point.

**ADV-002 (P2): H5 depends on independence between ratings of the same vignette.** See the table above. *Fix:* report vignette-level uncertainty or a crossed random effect, and base the status claim on the pooled model.

**ADV-003 (P2): "more important who does the task than how they do the task" (p. 1006) is not supported by the model.** Human minus absolute outcome is 0.063 (95% CI −0.10 to 0.23, *p* = .46). Human minus absolute bias is 0.114 (CI −0.05 to 0.28, *p* = .18). Only transparency is clearly smaller (difference 0.64). The paper's own sums (p. 1008) also have performance ahead: 2.68 against 1.47. *Fix:* describe the effects as comparable to outcome and bias.

**ADV-004 (P2): AIC comparison across different fixed effects uses REML.** REML gives a difference of 5.00; ML gives 0.32 (13,036.52 vs 13,036.84). The REML AIC also moves with covariate scaling: 13,131.12 becomes 13,117.31 after recoding binaries and dividing income by 1,000. The direction (M1 lower) holds. The joint test of the two status interactions is χ²(2) = 3.68, *p* = .16. Converges with the Codex check.

**ADV-005 (P2): respondent-level covariates are imputed by row.** Income differs within the same completed dataset for 56, 56 and 55 of 56 affected respondents in imputations 1, 5 and 10. Schooling differs too. The one missing outcome is also imputed, so *N* = 3,468 includes an imputed rating. Models without income, schooling or the imputed rating give AI status 0.203 (*p* = .022) and human 0.223 (*p* = .041), so the focal results do not hinge on this.

**P3**
- **ADV-006:** 3,648 should be 3,468 (p. 1000).
- **ADV-007:** Table 3's fifth column is headed "M6: All" but is M5.
- **ADV-008:** "exactly at the scale's midpoint of 3.5" (p. 1000): the observed mean is 3.536 (3,467 ratings) and the midpoint of 1–7 is 4.
- **ADV-009:** Table 2 income is square-root equivalized and labelled dollars, whereas the codebook defines PPP in German euros.
- **ADV-010:** "around 2.6" (p. 1008) is 2.68.
- **ADV-011:** the deposit ships RStudio session files, two of which contain local Windows paths, and no lockfile. `carEx` 0.2-0 does not install with car 3.1-5.

## Cross-check against the two earlier audits (read after the above)

**Convergent:** full regeneration of tables, AICs, ICCs, Table 2, row count, "M6" header, midpoint, row-wise imputation, REML AIC (Codex).

**Divergent, resolved from primary sources:**
1. **Canonical ADV-007 (P2) should be withdrawn.** Only the canonical report makes this claim; Codex already places the value with M2–M4. It places *F* = 0.4674 at the end of the M1 paragraph. On p. 1002 the sentence is in the paragraph beginning "M2 for the AI is of special interest". It is correctly the M2 value.
2. **`carEx` availability.** The canonical report calls it retired with no build and Codex calls it unavailable locally. `carEx_0.2-0` is on R-Forge and installs and runs with car 3.1-2 on R 4.6.1. Both earlier *F* checks used substitutes (the canonical shim with a chi-square reference); the values agree with the native package.
3. **Second-language coverage.** The canonical Python check used complete cases and 8/9 M1 coefficients, stating pooling was impractical. Pooled Python recompute reaches 204/204 here, as in Codex.
4. **Imputation sensitivity.** The canonical report left it untested. Codex synchronized draws within person. Mine drops the affected covariates and the imputed rating.
5. **Byte identity.** The canonical run was on Windows, where native CSV line endings match. On POSIX I claim content identity and identity after LF to CRLF only.

**Not in either audit:** ADV-001, ADV-002, ADV-003 and the performance-conditional analysis.

## What this check does not guarantee

- Sensitivity analyses are post hoc. A random vignette intercept partly absorbs unmodelled interactions, and treating a fixed D-efficient set as sampled is a choice. Normal-theory *p* values are used for pooled contrasts other than the Satterthwaite rows.
- Nothing before the deposited file was checked: recruitment, quotas, randomization and questionnaire labels.
- Figure 2 was regenerated and its file differs from the shipped one in bytes. I did not compare the images pixel by pixel.
- The R and package versions differ from the authors' R 4.3.0.

## Artifacts

Under the audit folder: `scripts/` (run_author.R, 01_checks.R to 04_misc.R, 05_vigmeans.py, 06_table3.py, py_recompute.py, export.R) and `work/` logs. The run used `exec_clean/`, whose results folder started empty. `work/` contains local row-level files and must not be published. Archive SHA-256: `4dab5374f7bbb1073530d430f29f73c6e110d5de29fcad3f5294f8b9c9543c98`; carEx tarball SHA-256: `f0b6bdad750384874a5cee6720b9dcbfe88522f3775607e567878eebc10c1ea4`. Shipped package files were unchanged after the run.

```
summary of the run log (not verbatim)
==== START ====
author script, unmodified, exec_clean, empty results folder
Pooled AIC: M1 13131.12   M5 13136.12   M6 (appendix) 3617.73
F human=program M1 326.67 | male=serial M1 0.0474, M2 0.4674, M3 0.0046
==== END (status: OK, 22.6 s) ====
```
