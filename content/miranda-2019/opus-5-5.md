# Reproducibility check: Miranda et al. (2019), PNAS 116(18), 9020–9029

**Engine** Claude Opus 5.5 · **Rules** ReproAI `REPRO_STANDARDS.md`, Initial Check runbook Step 3 · **Audit date** 3 December 2026
**Package** final article ([10.1073/pnas.1818210116](https://doi.org/10.1073/pnas.1818210116)), 16-page SI Appendix, Datasets S1 and S2
**Mode** source-artifact checks, figure re-measurement, and two-language rescoring of public GEO deposits: a Python port, then a live R run with GSVA 3.0.0 and xCell's own unmodified `rawEnrichmentAnalysis`. The authors' code is not published, so nothing of theirs was run.
**Host** macOS arm64; Python 3.14.6, NumPy 2.5.1, SciPy 1.18.1, OpenPyXL; R 4.6.1, GSVA 3.0.0 (the paper's versions are not recorded beyond R 3.4.2 or newer)

## Bottom line

| P0 | P1 | P2 | P3 |
|---:|---:|---:|---:|
| 0 | 1 | 9 | 5 |

The stemness score itself reproduces well. Scoring the 109 deposited genes on public data gives a five-class AUC of **0.922** on GSE30652 (paper 0.92) and the medians drawn in SI Fig. S1A and S1B. The stemness–interferon correlation in the same data is close (ρ = −0.78 or −0.79 by gene-set version; paper −0.81).

Two transcriptome-wide stemness–immunity correlations did not reproduce. In the 199 GSE81089 lung tumours ρ was **−0.12, P = .09** (paper −0.19, P = .007). In GSE39582, ρ was **−0.09** for all 585 samples and **−0.02** for the 566 tumours (paper −0.22, n = 585). That cohort's n = 585 equals the full series, which includes 19 non-tumoural mucosa samples.

The probe rule matters in GSE39582: ρ ranged from −0.07 to −0.19 for all samples and from 0.01 to −0.13 for tumours.

Several summary sentences are stronger than their figures. The "majority" survival claim for the immune signature rests on 8 or 9 of 21 cancers. The same claim for stemness rests on 10 or 11 of 21, which the figure cannot resolve. The across-cancer survival correlation reproduces only when six cancers without an evaluable median are tied at the top rank. The CCLE evidence for CD276 has no significant within-tissue result. The deposited NANOG and SOX2 gene lists are alphabetical fragments.

These results do not refute the paper's thesis. No TCGA, CCLE or single-cell estimate was recomputed from expression data.

## What was actually recomputed

| Tier | Meaning | Content |
|---|---|---|
| **R** recomputed from expression data | Public matrix → probe/gene collapse → ssGSEA → statistic | Fig. S1A, Fig. S1B, GSE30652 AUC and ρ, GSE81089 ρ, GSE39582 ρ |
| **F** recomputed from a published figure | Plotted ranks, points or intervals re-measured | Figs. 1B, 1C, 3A, 3B, 4A, 4C, 5A, 6C, S3A, S9 |
| **A** source-artifact check | Workbook cells, GEO sample metadata, MSigDB membership | Datasets S1/S2, n = 585, S1 sample counts |
| **M** manuscript-only | Text, legend and panel compared; arithmetic on printed values | All other numeric claims |
| **N** not checkable here | Inputs missing, restricted or outside this pass | Remaining TCGA, CCLE and single-cell estimates; IHC models |

### Claim inventory and coverage
73 numbered claims, each assigned its strongest tier (counted by script): R 6, F 15, A 7, M 21, N 24.

<details><summary>Inventory</summary>

C1 109 genes p9021 **A**; C2 AUC 0.92 ssGSEA **R**; C3 AUC 0.91 mRNAsi **N**; C4 8,290 tumours, 21 types **N**; C5 rho 0.43 mRNAsi **N**; C6 rho 0.74 Shats **N**; C7 rho 0.66 Smith **N**; C8 ANOVA R2 54% **N**; C9 Fig1B rho/P **F**; C10 Fig1C rho/P **F**; C11 Fig1C majority **F**; C12 Fig1C positive for none **F**; C13 pan-cancer logHR 0.23+-0.03 P **M**; C14 mRNAsi ns **N**; C15 Fig2A 8 cell types **M**; C16 Fig2B nearly all negative **M**; C17 S3A majority **F**; C18 S4 clearest NANOG/SOX2/MYC **M**; C19 CIBERSORT P<1e-15 **N**; C20 median immune vs stemness P=.82 **N**; C21 BRCA R2 .26 **N**; C22 UCEC Tukey P=.003 **N**; C23 subtype LMs P<1e-7 **N**; C24 purity P=.23 **N**; C25 >52,000 cells vs 52,698 **M**; C26 S7 Tukey P **N**; C27 3A rho/P **F**; C28 3A n 33 **F**; C29 immune-CD3 rho .69 **M**; C30 GSE39582 rho/P **R**; C31 n=585 **A**; C32 3B rho/P/n **F**; C33 GSE81089 rho/P **R**; C34 n=199 **A**; C35 3C P **M**; C36 3C n 44 **F**; C37 hotspot P<.01 / panel .007 **M**; C38 3D n 44 **F**; C39 4A rho/P/n **F**; C40 4B P .0002, n 935 **M**; C41 4C rho/P/n **F**; C42 4D P, n 6,791 **M**; C43 mutation n 6,682 **N**; C44 mut-immune rho .49 **M**; C45 5A rho/P **F**; C46 5B within cancers **M**; C47 S8 neoantigen **M**; C48 201 CT genes **A**; C49 5C most cancers **M**; C50 S9 8 of 21 **F**; C51 ERV n 4,252, 33 ERVs **N**; C52 RDA P<.001 **N**; C53 1,048 cell lines **N**; C54 S10 3/3 and 2/3 ERVs **M**; C55 11 ERVs **M**; C56 CCLE IFN rho/P **M**; C57 CCLE IFN tissue P<.001 **N**; C58 CCLE IFN no-heme P=.02 **N**; C59 6A most cancers **M**; C60 6B 4 of 5 **M**; C61 GSE30652 IFN rho **R**; C62 6C CD276/PVR/TGFB1 **F**; C63 6D TCGA genes **M**; C64 61 of 109 genes scRNA **N**; C65 S1A direction and n **R**; C66 S1B medians and n **R**; C67 S1C n 138/89 **A**; C68 S1D n 48/69/54 **A**; C69 S2D Venn **A**; C70 permutations 1,000 **M**; C71 top-50 OCLR weights IDO1 etc **N**; C72 top 1,000 genes / S5-S6 pathways **N**; C73 top-30 pathways S6 **N**

</details>

### Conventions
ssGSEA uses exponent 0.25 on ranks, without normalisation, then z-scores within dataset (article p. 9028). The closed form was tested against a brute-force random walk and agreed to 1e-8. The R column repeats the same matrices through GSVA and xCell. Probes were collapsed to the one with the highest mean. The immune signature is the sum of z-scored raw xCell CD8+, NK and B-cell scores, using the gene sets in the public xCell data object. Spearman P values use the t approximation unless marked exact. Counts must match exactly; a printed decimal must match at its printed precision.

### R: estimates recomputed from public expression data

| Claim | Paper | Python port | Live R (GSVA, xCell) | Verdict |
|---|---|---|---|---|
| Fig. S1A, GSE15192 (4 vs 4) | 0.95 / −0.9 (read from raster) | CD44+/CD24− 0.94; CD44−/CD24+ −0.92 | not run | ✅ direction; ⚠ caption (ADV-08) |
| Fig. S1B, GSE31257 (2/3/3/3) | −1.8, −0.25, 0.5, 0.9 (read from raster) | −1.813, −0.261, 0.518, 0.900 | −1.813, −0.261, 0.518, 0.900 | ✅ |
| GSE30652 multiclass AUC, p. 9021 | 0.92 | 0.922 (mean pairwise, 5 classes, n = 239; 106/109 genes) | 0.9225 | ✅ |
| GSE30652 stemness–IFN ρ, p. 9025 | −0.81 | −0.777 (current MSigDB Reactome), −0.794 (Reactome 2016) | not run | ≈ gene-set version |
| GSE81089, 199 tumours, p. 9023 | −0.19, P = .007 | −0.119, P = .093 (bootstrap 95% −0.25 to 0.02) | −0.119, P = .093 | ⚠ ADV-04 |
| GSE39582, p. 9023 | −0.22, P < 1e-7, n = 585 | −0.090, P = .030 (585); −0.018, P = .68 (566 tumours) | −0.090, P = .030; −0.018, P = .67 | ⚠ ADV-05 |

With four samples per tight group, z-scoring forces Fig. S1A medians near ±0.94 for any score that separates them. S1A therefore confirms direction only. The AUC and S1B are the informative validations. Classes, probe collapse and symbol mapping were shared by both languages.

The IFN association also holds within the pluripotent samples (ρ = −0.45, n = 166) and within the somatic samples (ρ = −0.38, n = 73). It is therefore not only a contrast between cell classes.

### F: checks from published figures

| Exhibit | Paper | Re-measured | Verdict |
|---|---|---|---|
| 1B | ρ = −0.60, P = .004, n = 21 | 21 with six tied top: −0.594, P = .0045. 15 evaluable: −0.518, exact P = .051 | ⚠ ADV-03 |
| 1C ρ | −0.59, P = .008 | −0.587, exact P = .006 | ≈ ADV-15 |
| 1C count | "majority" | 10/21 intervals clearly above 0; UCEC touches 0 within a pixel | ➖ unresolved (10 or 11) |
| 3A | ρ = −0.63, n = 33 | 29 visible points, ρ = −0.634, P = .0002 | ρ ✅; n ⚠ ADV-10 |
| 3B | ρ = −0.32, P = .07, n = 35 | 35 points, ρ = −0.31, P = .070 | ✅ |
| 3C, 3D | 44 samples | 44 and 44 markers after splitting merged ones | ✅ |
| 4A | ρ = 0.75 text, 0.74 panel; n = 11 | 10 points and labels; ρ = 0.789, P = .007 | ⚠ ADV-10 |
| 4C | ρ = 0.64; n = 21 text, 20 caption | 21 labels, 20 distinct dots; ρ = 0.653, P = .002 | ρ ≈; n ⚠ ADV-10 |
| 5A | ρ = 0.52, P = .015, n = 21 | 21 points, ρ = 0.523, P = .0149 | ✅ |
| 6B | 4 of 5 patients negative | Panel ρ: −0.62, −0.81, −0.02 (P = .43), −0.57, −0.36 | ✅ printed values |
| S3A count | "majority"; KIRP the exception | 9/21 below 0 (OV by 0.006); KIRP and KIRC above 0 | ⚠ ADV-02 |
| S9 | 8 of 21 | 21 bars, 8 asterisks | ✅ |

### A: workbook and metadata checks

| Item | Result |
|---|---|
| S1A curated list | 109 rows, 109 unique; all in the Palmer column; exact-string overlap with column B = 0 |
| S1A derivation | Palmer 189 cells (two literal `NA`, so 187 symbols) − 26 in column B − 52 others = 109. The 52 have no stated reason per gene |
| S1B | Nine lists. Deposited NANOG and SOX2 lists truncated; ES1 repeats 18 rows (ADV-06) |
| S2 | 201 rows, 201 unique |
| S2D Venn | Overlaps 2, 1, 0, 0 agree; exclusive regions are 107/77/48, not 109/80/49 (ADV-13) |
| S1C/S1D ns vs GEO | 138/89 and 48/69/54 agree; the missing CD34+/CD38+ n is 56 |
| GSE81089, GSE39582 | 199 tumours + 19 normals; 443 + 123 tumours + 19 non-tumoural = 585 |

### M: reported P values against ρ and n
All reported ρ/n/P triples were tested over the ρ rounding interval. Consistent: 3A, 3B, 4A (text version), 4C, 5A, 6B patient 3, CCLE IFN, GSE81089 and the mutation–immune correlation. GSE39582 is consistent at n = 585; at n = 566, P < 1e-7 requires |ρ| toward the top of its rounding interval. The 4A panel's 0.74 gives P = .009 at n = 11. The 1C P = .008 falls outside the n = 21 range (exact .005–.006). The pan-cancer log HR 0.23 ± 0.03 gives z = 7.7, P = 2e-14 as printed, but rounding allows P < 1e-15.

### N: not checkable here
- **TCGA** (Figs. 1A, 2, 5B–D, 6A, 6D, S2C–F, S4–S6, S8): public inputs in principle, but GDC data have since been reprocessed and the authors' per-sample scores, joins and filters are not published. Not attempted. Gap unknown.
- **CCLE** (Figs. 6C, S10, S11A): public, not attempted.
- **E-MTAB-6149** (Figs. 6B, S7): cell annotations and patient codes were provided by the authors (p. 9028).
- **IHC models** (Fig. 3): immune counts were supplied privately (p. 9028). Correlations were checked from plotted points; mixed models were not.
- **GSE76009** (Fig. S1C–D): the matrix download did not complete because the server was throttling. Only sample counts were checked.

## Release identity and provenance
- The four final files match the prior-input manifest by SHA-256 (article `f597bb94…`, SI `c81885bd…`, S1 `1c1b5dcd…`, S2 `f2bb01dc…`).
- An independent re-download was tried and failed. Europe PMC reports PMC6500180 is not in the open-access subset, PMC returned a web page, and PNAS returned 403. Identity therefore rests on the manifest hashes and internal dates: S1 last modified 5 Oct 2018, SI PDF modified 17 Apr 2019.
- Baseline files are the 20 June 2018 preprint set. Crossref links the preprint 10.1101/352559 and lists no update to the article. S2 is byte-identical across versions; S1A is cell-identical; final S1B removes seven repeated Consensus rows and adds the Smith list.
- The article is under the PNAS license. The GEO series are public. No AI-processing restriction was found in the files reviewed. External reference inputs were public MSigDB, HGNC, Enrichr/Reactome and xCell files, used locally for aggregate checks and not redistributed; their individual terms were not separately audited.
- No R reconstruction of this paper was found in the project files, so none is cited.

## Findings

### P1
**ADV-01 · No analysis code, scores or sample tables.** The package holds two PDFs and two gene-list workbooks. Primary TCGA estimates cannot be regenerated or their gaps diagnosed. Much is feasible from public data, as tier R shows, but data release, probe rules and package versions must be guessed. *Fix:* deposit per-sample scores, sample IDs, scripts and a lock file.

### P2
**ADV-02 · The immune signature's "majority" survival claim exceeds SI Fig. S3A.** P. 9022 says the signature is associated with longer survival in the majority of cancers. S3A shows 9 of 21 intervals below zero (LIHC, LUAD, CESC, BRCA, OV, BLCA, UCEC, HNSC, SKCM); OV's upper limit is −0.006, so 8 or 9. KIRC's interval (0.010 to 0.140) is also harmful, beside the one exception named. The parallel stemness claim (pp. 9021, 9025) is unresolved: 10 intervals in Fig. 1C are clearly above zero and UCEC's lower limit meets zero within one pixel (about 0.03 log HR). Eleven would be a bare majority. *Fix:* report both counts. "Positively for none" holds.

**ADV-03 · Fig. 1B depends on an unstated rule for six cancers.** The caption calls six median survivals not evaluable, yet reports n = 21. Tying all six at the top rank reproduces the paper (ρ = −0.594, P = .0045). The 15 evaluable cancers give ρ = −0.518, exact P = .051 (t P = .048; Kendall τ = −0.31, P = .11). Ranking undefined medians as longest is defensible, but it is not stated and carries the result. *Fix:* state the rule and report both.

**ADV-04 · GSE81089 correlation not reproduced.** Variants (all HGNC genes, protein-coding only, strict symbols) give −0.11 to −0.13 (P = .07 to .11) in the 199 tumours. Adding the 19 normals gives −0.18 to −0.20 (P = .004 to .008), at the reported ρ. That resemblance does not show which samples were used: the paper reports 199, and the printed P fits 199. *Judgment:* processing difference or cohort composition; unresolved. Algorithm: GSVA ssGSEA and xCell raw scores on the deposited FPKM table; the paper's expression file may differ.

**ADV-05 · The colorectal n = 585 equals a full series containing 19 non-tumoural samples, and the correlation was not reproduced.** GEO labels 443 + 123 tumours and 19 non-tumoural mucosae. The article calls the 585 a "patient cohort". Four probe rules give −0.07 to −0.19 for all samples and 0.01 to −0.13 for tumours. Dropping the 19 weakens ρ by 0.06 to 0.07 under every rule. The probe rule matters as much, and the highest-expression rules described in the Methods give the weakest values. The samples the authors used are inferred from n alone. *Fix:* confirm the list and rerun on tumours.

**ADV-06 · Deposited NANOG and SOX2 lists are alphabetical fragments.** Dataset S1B columns F and G each stop at row 361 after 360 genes, at `HIST1H4C` and `MYNN`. The cited Ben-Porath sets hold 988 and 734 genes in MSigDB. After HGNC symbol resolution, all 360 deposited genes in each column belong to the corresponding set, and nothing later in the alphabet is present. The ES1 column also restarts after row 361 and repeats 18 symbols, which suggests a shared 360-row limit. P. 9022 says the immune association was recovered "most clearly" with NANOG, SOX2 and MYC. In GSE81089 tumours the truncated and full scores correlate 0.88 (NANOG) and 0.94 (SOX2). The immune ρ moves from −0.16 to −0.22 and from −0.27 to −0.28, so the conclusion's direction survives there. Whether Fig. S4 used truncated lists is unknown. *Fix:* deposit full lists and state which were scored.

**ADV-07 · CCLE immunosuppression evidence is selective.** Fig. 6C marks CD276 significant in 0 of 20 tissues, PVR in 1 and TGFB1 in 4; their significance comes from the pooled "overall" column, which ignores tissue. That column marks 6 genes positive and 8 negative. The text (pp. 9025, 9028) and abstract describe only the positive ones. Panels C and D also test different genes (BTLA vs CLEC4G). TCGA support for CD276 (Fig. 6D) is much broader. *Fix:* report both directions and a tissue-adjusted estimate.

**ADV-08 · Fig. S1A caption reverses the cell labels.** The caption calls CD44−/CD24+ the stem cells and CD44+/CD24− differentiated. GEO GSE15192 says CD44+/CD24− has stem-cell properties, and both the panel and the recomputation give that population the high score. The data support the validation; the caption as written contradicts it.

**ADV-09 · Ovarian IHC P value.** P = 0.0028 in text (p. 9023) and panel; P = 0.028 in the Fig. 3C caption (p. 9024). Model inputs are not public.

**ADV-10 · Sample counts disagree.** Fig. 3A shows 29 separate points for n = 33. Fig. 4A shows 10 for n = 11 (4B's legend also lists 10), and ρ is 0.75 in text but 0.74 in the panel. Fig. 4C is n = 21 in text and n = 20 in the caption, with 21 labels and 20 distinct dots. Exact overplotting cannot be excluded.

### P3
**ADV-11 · Three proliferation-list genes survive under newer symbols.** DLGAP5 (S1A C11) is `DLG7` (B708), ORC1 (C25) is `ORC1L` (B549), HAUS1 (C34) is `CCDC5` (B348). A full HGNC previous-symbol sweep found exactly these three; 32 symbols could not be resolved. Exact matching gives zero overlap only because the names differ. Removing them barely changes the score (ρ = 0.997 in GSE81089).

**ADV-12 · Fig. 3C y-axis.** The top tick reads 2000 at the position of 1200 (ticks rise by 200 to 1000). Either the label is wrong or the axis is broken without marking.

**ADV-13 · Fig. S2D** prints set totals in exclusive regions (109/80/49 for 107/77/48).

**ADV-14 · Curation label wording.** The S1A header says the list is without immune genes, yet CCL26 remains (C69). The Methods describe removing Palmer's immune *cluster*, whose membership is not deposited, so the label is loose rather than contradicted. This is a documentation point.

**ADV-15 · Minor.** Fig. 1C P = .008 vs about .006; SI contents list "S1 to S9" for S1–S11; Fig. S10 caption `ERVK13-5` vs panel `ERVK13-1`; Discussion (p. 9027) cites Fig. 5D for the CT-antigen–immune result shown in S9; S9 bars lack cancer labels; Fig. 6B prints `2.2^-16` for 2.2e-16; R "newer than 3.4.2" vs "R 3.4.2"; S1A blank at A80, `NA` at A143/A179, 109 excess rows in column B; S1B Shats_iPSC has 15 excess rows.

## Errors in the primary report
Primary report: the published DeepSeek-V4-Flash check. The findings log in `INDEPENDENT_DRAFT.md` was written before either report was opened. Four analyses were run afterwards: the GSE39582 correlations (the n = 585 flag came before), the HGNC alias sweep (prompted by the primary report's three pairs), the truncated-versus-full list scores, and the scripted Fig. 6C count. The live R run also came later and changed no verdict.

1. **"The article does not cite Fig. S4"** (§5) is wrong. P. 9022 cites it for the alternative signatures. This is also where ADV-06 bites.
2. **"No proliferation marker retained ✅"** (§3.1) contradicts the same table's alias row. The three pairs it lists are retained proliferation-list genes, not "resolved" symbols.
3. **"Exactly the Palmer set with the proliferation markers and the immune cluster removed"** (§7) is unsupported. No immune-cluster membership is deposited and 52 removals are unexplained.
4. **"One `NA` placeholder"** (ADV-003): there are two, A143 and A179. The `withouth` typo is in C1, not A1.
5. **Locators:** the 201-gene claim is on p. 9024, not 9023; the Key Resources Table is on SI pp. 2–3, not 1–2.
6. **"None of the headline claims can be recomputed"** is right for the four-file scope, but C7 (AUC) and other claims use public GEO data and were recomputed here.
7. **"All nine alternative signatures present"** (§7) misses the truncation, although both 360-row counts are printed in its table.
8. **Its only P2** (curation label, CCL26) is real but rated too high. No score or estimate depends on the wording; see ADV-14.
9. **Coverage:** 3 findings, none on figures or on text–figure agreement. C18–C56 are grouped as uncheckable, including 1B, 3C, 4A/C and 5A, which can be checked from the pages.

## What Opus did differently
| | DeepSeek | GPT | Opus |
|---|---|---|---|
| Estimates recomputed from expression data | 0 | 0 | 5 GEO series |
| Figures re-measured | none | 1B, 4A, 4C, S9 | 1B, 1C, 3A–D, 4A, 4C, 5A, 6C, S3A, S9 |
| External metadata and gene-set check | none | none | GEO, MSigDB, HGNC |

- **Shared with GPT, found independently:** missing workflow, Fig. 3C P, Fig. 4 counts, Venn totals, Fig. 1B rule, workbook hygiene, SI cover, R version.
- **Opus only:** ADV-02, 04, 05, 06, 07, 08, 12, Fig. 3A count, KIRC, S10 name, Fig. 5D cross-reference, and the confirmed estimates.
- **Extended from the primary report:** ADV-11. It listed the three alias pairs; the full sweep and the conclusion that they are retained list members are mine.
- **GPT only:** MYC list lacks a full reference; workbook-XML and privacy scans. I did not repeat these.
- **Differences:** GPT treats the proliferation subtraction as verified; the alias match shows three exceptions. GPT's Fig. 4C diagnostic (0.666) differs from mine (0.653) because the plotted x values were rounded differently; neither settles n. GPT also rates curation wording P2; I rate it P3.

## What the paper already does right
Exact gene lists for the main score, named accessions and settings, a working stemness score that reproduces on two validation sets, honest marking of the six unevaluable cancers, and reporting of the non-significant lung IHC result.

## What this check does not guarantee
- The live R run uses 2026 versions of R and GSVA, and my probe collapse, symbol mapping and xCell data object. It is not the authors' workflow. The immune score has no published positive control to match, so ADV-04 and ADV-05 are "not reproduced", not "shown wrong".
- Figure measurements come from raster images; heatmap colours were not converted to ρ.
- Fig. 6C star counts for the three headline genes and the overall column were counted by script; D was read by eye.
- Nothing here tests causality or biology.

## Artifacts
Scripts (`../work/`): `wb.py`, `alias.py`, `ms.py`, `stats.py`, `dig.py`–`dig4.py`, `heat.py`, `ssg.py`, `small.py`, `big.py`, `ifn2.py`, `r81089.py`, `r81089b.py`, `sens.py`, `v39582.py`, `export.py`, `live.R`. Logs and public-input hashes: `../logs/`.
