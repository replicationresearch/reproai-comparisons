## Primary ReproAI vs. GPT Sol 6.2

**Factual error in prior report.** ReproAI's ADV-007 (P2) claims *F*=0.4674 (*p*>.1, p. 1002) is reported under M1 despite belonging to M2. Published p. 1002 confirms the sentence appears inside the paragraph beginning *"M2 for the AI is of special interest."* GPT Sol 6.2 correctly links 0.4674 to M2 (0.467446, *p*=.4943; M1=0.047391), so ADV-007 should be withdrawn.

**Computational verification.** GPT Sol 6.2 extends ReproAI’s complete-case M1 Python check to pooled 10-imputation NumPy/SciPy REML fits matching 102/102 coefficients and SEs across M1–M6 (two *t*-statistics differ by 0.01 from R's pre-rounding format). It clarifies exact CSV identity requires normalizing Windows CRLF to POSIX LF, and replaces unavailable `carEx` with a scalar Rubin calculation rather than ReproAI's chi-square shim.

**Paper reporting and sensitivity.** GPT Sol 6.2 identifies an invalid REML AIC comparison across differing fixed effects (M1 vs. M5, p. 1005): refitting with ML shrinks ΔAIC from 5.00 (13,131 vs. 13,136) to 0.32 (LRT *p*=.154–.170). It also tests ReproAI's untested row-wise imputation finding (559/560 person-imputation income cells varying within person) by synchronizing donor draws per person, confirming AI status stability (0.2004 to 0.2012).

**Unresolved disagreements.** Both catch the 3,648 typo (p. 1000), "M6: All" header (p. 1003), and midpoint/income labels, but invert severities: GPT Sol 6.2 rates REML AIC and imputation P2 and typo/header P3, while ReproAI rates typo/header P2 and imputation P3. GPT Sol 6.2 also notes the Zenodo CC BY-NC 4.0 vs. README permission conflict.

## Primary ReproAI vs. Claude Opus 5.5

**Factual errors and computational verification.** Claude Opus 5.5 independently refutes ADV-007 from p. 1002 and corrects ReproAI's claim that `carEx` lacks an R 4.6 build: installing `carEx` 0.2-0 from R-Forge with `car` 3.1-2 (the conflict is with `car` 3.1-5) executes the unmodified script natively, reproducing both *F*-tests (326.67, 0.4674). Opus likewise notes CRLF/LF normalization and reproduces 204/204 cells in pooled Python (statsmodels).

**Paper reporting issues.** Beyond corroborating REML vs. ML AIC (ΔAIC 5.00 to 0.32; χ²(2)=3.68, *p*=.16), Opus catches an M5 coding bug: `as.numeric()` on `"0"`/`"1"` factors recodes `status_high` (and three other binaries) to `1`/`2`. Table 3's M5 agent terms (`Human` 0.77, `CP` −0.18) thus evaluate gaps at unobserved `status_high`=0; at bottom/top status, the human–AI gap is 1.03/1.30 (SE 0.10) and `CP` is −0.10 (SE 0.09) at bottom status. Interaction slopes and conclusions hold, though constants shift. Opus also flags Table 2's "dollars (PPP)" label against the codebook's German-euro PPP definition, "around 2.6" summing to 2.68 (p. 1008), and overstated "who vs. how" prose (p. 1006: human minus |outcome| *p*=.46; minus |bias| *p*=.18).

**Sensitivities and different estimands.** Opus confirms imputation robustness by dropping affected covariates and the imputed rating (AI status 0.203, *p*=.022). Adding a random vignette intercept across 48 AI vignettes keeps the slope near 0.19 (SE 0.116, pooled *p* = .105, compared with .024 in M2). Across all agents the estimate remains positive (0.307, *p* < .001). Agent × performance interactions keep the human premium positive in all eight cells (0.47–1.84) but shrink it under bias (1.64 vs. 0.68; interaction −0.96, *p*<.001).

**Unresolved disagreements.** Whether fixed D-efficient vignettes require a stimulus random intercept (ICC≈0.025, below the paper's 0.05 rule, yet design effect≈1.6) and how to grade exploratory sensitivities and the prose discrepancies remain judgment calls. Opus also notes the license conflict and Table 1 vs. codebook numbering mismatch.
