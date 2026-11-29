# Results notes (working notes behind paper/main.tex)

> 2026-11-25: sections below dated 22 Nov are kept as written; corrections and the number audit are in the section "2026-11-25 audit" at the end. Where they disagree, the audit section is right.

Generated 2026-11-22 from the code in `src/`. Every number below can be regenerated with:
`.venv/bin/python -m src.literature && .venv/bin/python -m src.outbursts --raw && .venv/bin/python -m src.outbursts && .venv/bin/python -m src.catalogue && .venv/bin/python -m src.validate && .venv/bin/python -m src.tau_vs_porb > results/h1_run.log && .venv/bin/python -m src.hierarchical > results/h1_hierarchical.txt && .venv/bin/python -m src.h1_extra > results/h1_extra.log && .venv/bin/python -m src.paper_figures`
(MCMC is seeded since 22 Nov 2026, so reruns give identical numbers.)

## Data product
- Uniform catalogue `results/outburst_table.csv`: 55 MAXI windows in 2016–2026; 40 unflagged; **24 bright (>0.1 Crab, 2–10 keV) main outbursts from 13 sources**.
- Two-point e-folding rise/decay times (Yan & Yu 2015 rule), Monte Carlo errors (300 resamplings), smoothed-crossing variant, BAT 15–50 keV decay times, shape ratio τ_50–90/τ_10–50.

## Method findings (results/method_check.md)
- Injection–recovery into real quiescent MAXI data: no bias (|median| < 0.04 dex) for τ_d = 5–80 d; scatter 0.07–0.10 dex at 0.1 Crab peaks, < 0.04 dex at ≥ 0.3 Crab.
- This work vs Saraswati et al. 2025 (same MAXI outbursts, N = 6): median −0.04 dex, robust scatter 0.03 dex.
- This work vs Yan & Yu 2015 (ASM, same outbursts 2009–10, N = 5): +0.16 dex, scatter 0.19 dex; differences traced to (i) ASM noise at the 10% level for faint outbursts (H1743−322, MAXI J1659−152), (ii) re-flare handling (4U 1630−47).
- Yan & Yu vs Saraswati on the SAME ASM outbursts (N = 9): robust scatter 0.10 dex but outliers up to a factor 4.6 (XTE J1550−564 1998: 19 vs 89 d) → the "same" two-point method is not reproducible between groups for multi-peaked outbursts.
- Baseline subtraction matters near the Galactic Centre (non-zero MAXI floor up to ~0.02 Crab).
- **Source confusion found in Saraswati et al. 2025:** their "GS 1354−64 outburst at MJD 58524 (1.92 Crab)" coincides with MAXI J1348−630's peak (MJD 58523.5), 1.82° away; Swift/BAT shows GS 1354−64 quiet then (median 0.003 Crab). Also MAXI J1631−479's MAXI light curve is dominated by 4U 1630−47 (0.6° away).
- Soft-X-ray (MAXI 2–10 keV / ASM 2–12 keV) brightness cuts miss hard-only outbursts that are bright in BAT (e.g. GX 339−4 2013, 2017–18, 2018, 2022) → failed outbursts are under-represented in all three samples.

## H1: τ_d vs P_orb (primary, plan frozen in results/analysis_plan_v1.md)
- 13 systems with independent P_orb, 26 bright outbursts (13 this work, 13 literature).
- Power check (before the result): 84% power to detect B = 0.5, 39% for B = 0.3 (σ_int = 0.23 dex from the literature-only sample; 200 simulations, ±3%). [First, unseeded run gave 84%/41%.]
- **B = 0.17, 95% interval [−0.17, 0.52]** → H1 not supported; slope consistent with zero.
- Kendall τ = 0.31, permutation p = 0.16.
- Model comparison: M0 (constant) preferred — AIC 4.26 vs 4.91 (M1) vs 5.60 (M2); BIC same order; leave-one-source-out lpd −2.36 (M0) vs −5.67 (M1) vs −6.97 (M2).
- Intrinsic scatter σ_int = 0.24 dex (95%: 0.15–0.41).
- Robustness (results/h1_robustness.csv): every variant consistent with B = 0 — re-flares, faint outbursts, raw MAXI, smoothed crossings, σ_method 0 or 0.3, dynamical only, this-work only, literature only. Largest B_median 0.24 (literature only, wide interval).
- Hierarchical per-outburst model (results/h1_hierarchical.txt): B = 0.23 [−0.09, 0.55]; outburst-to-outburst scatter within a system σ_out ≈ 0.27 dex, between-system scatter σ_src consistent with zero → **each outburst's own conditions dominate, not the orbit** (GX 339−4 alone spans τ_d ≈ 19–110 d).
- Upper limit B < 0.52 (95%). Discuss with mentor: what slope does the irradiated DIM predict? (R_out ∝ P^(2/3); τ ∝ R^(4/5) → B ≈ 0.53; τ ∝ R^(5/4) → B ≈ 0.83.) If confirmed, the simple prediction is disfavoured at ~95%.
- Saraswati et al.'s qualitative "decay increases with P_orb" is not reproduced once (a) a formal test is used, (b) mini-outbursts below 0.1 Crab are treated consistently, (c) the GS 1354−64 confusion event is removed.

## H2 (exploratory): rise time vs P_orb
- 12 systems: B = 0.33, 95% [−0.38, 1.03]; Kendall τ = 0.42, p = 0.06. Hierarchical B = 0.33 [−0.36, 1.03]. Same direction as Yan & Yu's rise–P correlation, not significant here.

## Decay shapes (exploratory)
- Shape ratio τ_50–90/τ_10–50 among the 24 bright 2016–2026 outbursts spans 0.1–13; many < 1 (decay slows down, e.g. 4U 1543−47 2021: 0.21), which neither a pure exponential (1) nor exponential→linear (≥ 1, up to ~2.7) predicts.

## Post-review changes (22 Nov 2026, internal referee; results/h1_extra.json — NOT in the frozen plan)
- Fixed: GS 1354−64 re-flare window MJD 58560 (tail of the MAXI J1348−630 confusion event) now flagged → only the '+ re-flares' variant changes (13/27, B = 0.17).
- Plan record: v1 SHA-256 matches the plan text WITHOUT the appended 'Implementation clarifications'; those and data/literature_porb.csv were written 1–2 min after the hash, before the first H1 result (file times). Say so in the paper; commit + tag.
- Model comparison is weak: ΔAIC 0.65, AICc 5.46/7.58/10.60; ML-plug-in LOSO gap driven by GRS 1716−249; posterior-predictive LOSO −2.17/−3.18/−2.79.
- Leave-one-system-out: B median 0.06–0.25, upper 95% 0.44–0.61. Without GRS 1716−249: B = 0.25 (−0.01, 0.52), AIC prefers M1 by 2.3.
- Theory: irradiation-dominated disc → B = 2/3; Kramers SS disc → B = 5/6; edge pinned at T_ion → B = 1/3. P(B ≥ 2/3) = 0.006, P(B ≥ 5/6) = 0.001, P(B ≥ 1/3) = 0.16.
- Hierarchical σ_sys is prior-limited (report upper limit only: < 0.24 dex log-uniform, < 0.35 dex half-normal); σ_out ≈ 0.27 dex mostly from GX 339−4. Rise: σ_sys 0.50 dex ≫ σ_out 0.13 dex (opposite of decay).
- Validation with window matching (confused events removed): TW vs S25 N = 8, median −0.04, MAD 0.05, SD 0.24.

## Not done yet
- T1.1 manual ADS novelty search; T2.2 notebook; T2.4 MAXI on-demand 2–12 keV runs; T3.3 physical decay fits; T3.4 peak L/L_Edd; T3.5 hardness transitions; H3, H4.
- Verify the original references for periods taken from Yan & Yu / Saraswati tables (data/literature_porb.csv).
- Figure polish (labels overlap in results/fig_tau_porb.png).


## 2026-11-25 audit (AI pilot agent)

### Corrections to the notes above
- "40 unflagged" windows → **39** (after the GS 1354−64 MJD 58560 flag; results/outburst_table.csv).
- H2 slope "B = 0.33 [−0.38, 1.03]" → **0.34 [−0.34, 1.06]** (results/h1_results.json; 0.33 [−0.39, 1.02] is the hierarchical value).
- "plan frozen" → the plan was written before the first run but is **not verifiably frozen and not pre-registered**; see results/analysis_plan_amendment_1.md.
- GS 1354−64 "confusion found" → "most likely contamination"; evidence and limits in notes/confusion_check.md. BAT median for MJD 58505–58545 is 0.005 Crab (the 0.003 above was for a different interval).
- "+ re-flares" check: 13/27, B = 0.17 with the late flag; **13/28, B = 0.05 [−0.36, 0.47]** with the fingerprinted files. Both are reported in the paper.
- Five last-digit rounding errors in Table 2 of the paper were corrected against results/outburst_table.csv.

### Number audit: every number in paper/main.tex and its source
Recomputed with `.venv/bin/python -m src.audit_numbers` (writes results/paper_numbers.json). "OK" = the paper value equals the file value at the quoted precision. Checked 2026-11-25.

| Where in paper | Statement (paper value) | Value in file | Source file | Status |
|---|---|---|---|---|
| Abstract, §5.1 | 55 outburst windows, 17 sources | 55, 17 | results/outburst_table.csv | OK |
| Abstract, §5.1 | 24 bright main outbursts, 13 sources | 24, 13 | results/outburst_table.csv | OK |
| §5.1 | 16 flagged, 13 of them MAXI J1631−479; 39 unflagged | 16, 13, 39 | results/outburst_table.csv | OK |
| §5.1 | τ_d 15–86 d, median 31 d | 15.28, 85.86, 30.57 | results/outburst_table.csv | OK |
| §5.1, §6.1 | BAT/MAXI decay-time ratio median 0.61 (18 outbursts); ≈0.2 dex | 0.610, N = 18, 0.215 dex | results/outburst_table.csv | OK |
| §4.2 | 6 of 24 measured values outside their own 16–84% range | 6 | results/outburst_table.csv | OK |
| §3.3 | 27 table entries; 24 with a MAXI light curve; 19 with a window | 27, 24, 19 | data/sample.csv; results/timescales_maxi.csv | OK |
| §3.4 | 42 Yan & Yu BH outbursts; 33 Saraswati events; 9 in both | 42, 33, 9 | data/literature_timescales.csv | OK |
| Table 1 | periods, n, ⟨τ_d⟩, status, origin of 13 systems | all 13 rows equal | results/h1_sources_primary.csv | OK |
| Abstract, §3.3, §7 | P_orb = 0.10–2.62 d (0.100 and 2.62) | 0.1004, 2.6217 | results/h1_sources_primary.csv | OK |
| Table 2 | 24 rows (peak MJD, F_pk, τ_r, τ_d [range], SR, τ_BAT) | all rows equal after 5 rounding fixes | results/outburst_table.csv | FIXED |
| §5.2, Table 3 | TW/YY: N 5, +0.16, MAD 0.20, SD 0.18 | 5, +0.162, 0.195, 0.182 | results/h1_extra.json (validation_window_matched) | OK |
| §5.2, Table 3 | TW/S: N 8, −0.04, 0.05, 0.24 | 8, −0.038, 0.046, 0.240 | results/h1_extra.json | OK |
| §5.2, Table 3 | YY/S: N 9, −0.05, 0.10, 0.25 | 9, −0.049, 0.098, 0.245 | results/h1_extra.json | OK |
| §5.2 | 4U 1543−47 2022: 4.6 vs 20.4 d, 0.06 Crab; GS 1354−64 2015 differs by 0.17 dex | 4.60, 20.4, 0.061; log(21.65/14.74) = 0.167 | results/h1_extra.json; results/outburst_table.csv | OK |
| §5.2, abstract | XTE J1550−564 1998: 19 vs 89 d, factor 4.6; GRO J1655−40 1996: 172 vs 97 d | 19.2, 89.2 (4.65); 172.3, 97.3 | results/method_check.md | OK |
| §5.2 | injection: bias ≤ 0.035 dex; scatter 0.07–0.10 dex at 0.1 Crab, ≤ 0.04 at ≥ 0.3 Crab; ≥ 96% recovered | 0.035; 0.074–0.101; 0.040; 0.96 | results/method_check.md | OK |
| §4.2 | σ_method = 0.19 (0.195); plain SDs 0.18–0.25 | 0.195; 0.182–0.245 | results/h1_extra.json | OK |
| §4.4 | fingerprint time 2026-11-21 21:54 UTC | frozen 2026-11-21T21:54:19Z | results/analysis_plan_v1.sha256 | OK |
| §4.4, §5.3 | power 0.84 (B = 0.5), 0.39 (B = 0.3); σ_int(lit) 0.23; 200 simulations | 0.84, 0.39, 0.230 | results/h1_results.json | OK |
| §5.3 | 26 outbursts, 13 systems; 13 ours, 13 literature | 26, 13, 13, 13 | results/h1_outbursts_primary.csv | OK |
| Abstract, §5.3, §7 | B = 0.17 (−0.17, 0.52) | 0.169 (−0.169, 0.521) | results/h1_results.json | OK |
| §5.3 | A = 1.52 (1.34–1.69); τ_d = 33 d at 1 d | 1.518 (1.341–1.690); 32.9 | results/h1_results.json | OK |
| Abstract, §5.3 | σ_int = 0.24 dex (0.15–0.41) | 0.239 (0.154–0.413) | results/h1_results.json | OK |
| §5.3 | P(B > 0) = 0.85 | 0.853 | results/h1_extra.json | OK |
| §5.3 | Kendall τ = 0.31, p = 0.16 | 0.308, 0.164 | results/h1_results.json | OK |
| §5.3, Table 4 | AIC 4.26/4.91/5.60; BIC 5.39/6.61/7.86; LOSO −2.36/−5.67/−6.97 | same | results/h1_results.json | OK |
| §5.3, Table 4 | AICc 5.46/7.58/10.60; posterior-predictive LOSO −2.17/−3.18/−2.79 | 5.46/7.58/10.60; −2.172/−3.175/−2.794 | results/h1_extra.json | OK |
| §5.3 | M2 break at P = 0.2 d | 0.1995 | results/h1_results.json | OK |
| §7 | constant decay time of about 30 d | 30.2 (M0) | results/h1_results.json | OK |
| Table 4, plan rows | (i)–(vii) N, B, interval, τ_K, p | all equal | results/h1_robustness.csv | OK |
| Table 4, §5.4 | (i) before the late flag: 13/28, 0.05 (−0.36, 0.47), 0.15, 0.50 | 13/28, 0.051 (−0.356, 0.469), 0.154, 0.497 | re-run on fingerprinted inputs; results/analysis_plan_amendment_1.md §4 | OK (not regenerated by the pipeline; see amendment) |
| Table 4 | (viii) hierarchical 0.23 (−0.09, 0.55) | 0.229 (−0.089, 0.546) | results/h1_hierarchical.txt | OK |
| Table 4 | added checks: RV only 0.12 (−0.21, 0.50) 10/23; no J1550 2001 0.18 (−0.14, 0.51) 13/25; ASM shift 0.20 (−0.13, 0.54); duplicates 0.17 (−0.16, 0.50); variance 0.23 (−0.09, 0.53); half-normal 0.21 (−0.16, 0.58); τ_50–90 0.05 (−0.54, 0.66) | all equal | results/h1_extra.json | OK |
| Table 4, §5.4 | clarifications undone: 0.18 (−0.16, 0.52) 13/28; 0.15 (−0.18, 0.48) 13/28; 0.15 (−0.18, 0.49) 13/30 | 0.177 (−0.159, 0.519); 0.147 (−0.176, 0.485); 0.149 (−0.177, 0.487) | results/amendment_1_checks.json | OK |
| §5.4 | GRS 1716−249 as candidate: 0.12 (−0.21, 0.50) | 0.122 (−0.211, 0.501) | results/h1_extra.json | OK |
| §5.4 | corrections change B by < 0.07 | max 0.063 | results/h1_extra.json | OK |
| §5.4 | leave-one-out medians 0.06–0.25; upper limits 0.44–0.61 | 0.059–0.247; 0.443–0.607 | results/h1_extra.json | OK |
| §5.4 | without GRS 1716−249: 0.25 (−0.01, 0.52); ΔAIC 2.3 | 0.247 (−0.014, 0.518); 2.26 | results/h1_extra.json | OK |
| Abstract, §5.4, §6.1, §7 | P(B ≥ 1/3) = 0.16; P(B ≥ 2/3) = 0.006; P(B ≥ 5/6) = 0.001 | 0.160, 0.006, 0.001 | results/h1_extra.json | OK |
| §5.4 | 2/3 above the upper limit in all 13 leave-one-out fits and both hierarchical fits | 13 of 13 (max 0.607); 0.546, 0.578 | results/h1_extra.json; results/h1_hierarchical.txt | OK |
| Abstract, §5.5 | σ_out = 0.27 dex (0.19–0.40); σ_sys < 0.24 | 10^−0.561 = 0.275 (0.193–0.401); 10^−0.628 = 0.236 | results/h1_hierarchical.txt | OK |
| §5.5 | half-normal: σ_out 0.28 (0.19–0.41); σ_sys < 0.35 | 0.276 (0.192–0.408); 0.346 | results/h1_extra.json | OK |
| §5.5 | 9 of 13 systems with one outburst; GX 339−4 gives 9 of 13 within-system comparisons | 9; 9 of 13 | results/h1_sources_primary.csv | OK |
| §5.5, §6.1 | GX 339−4: ten outbursts, 19–123 d, 0.80 dex, factor six; system means span 0.76 dex | 10; 19.4–123.5; 0.804; 6.36; 0.756 | results/h1_outbursts_primary.csv; results/h1_sources_primary.csv | OK |
| §5.6 | H2: 12 systems, 25 outbursts; B = 0.34 (−0.34, 1.06); τ_K = 0.42, p = 0.06 | 12; 25; 0.343 (−0.344, 1.060); 0.424, 0.061 | results/h1_results.json; results/h1_hierarchical.txt | OK |
| §5.6 | hierarchical rise: 0.33 (−0.39, 1.02); σ_sys 0.50 (0.33–0.87); σ_out 0.13 (0.08–0.23) | 0.330 (−0.386, 1.022); 0.503 (0.325–0.865); 0.131 (0.080–0.230) | results/h1_hierarchical.txt | OK |
| §5.6 | rises 0.7 d (4U 1543−47) and 57.7 d (MAXI J1820+070) | 0.7, 57.7 | results/outburst_table.csv | OK |
| §5.7 | shape ratio 0.11–13, median 1.6; ten > 2; ten < 1; examples 0.21, 0.32, 0.30, 0.11 | 0.106–13.02, 1.60; 10; 10; same | results/outburst_table.csv | OK |
| §6.1 | period range 1.42 dex; slope 1/3 → 0.47 dex | 1.417; 0.472 | results/h1_sources_primary.csv | OK |
| §6.2 | Saraswati peak fluxes 1.6–2.0 × ours (bright, after 2015); 4 × for GS 1354−64 2015 | 1.59–1.95 (five outbursts); 0.25/0.065 = 3.8 | data/literature_timescales.csv; results/timescales_maxi.csv | OK (hand calculation, 2026-11-25) |
| §6.4 | separation 1.82°; J1348 peak 3.1 Crab at MJD 58523.5; r = 0.84; 0.002 → 0.4 Crab; 0.001 Crab before; BAT median 0.005 Crab; BAT 0.26 and ≈0.2 Crab in 2015 and 2025–26 | 1.822; 3.11, 58523.5; 0.837; 0.002, 0.41–0.44; 0.0014; 0.0048–0.0051; 0.262, 0.19–0.25 | notes/confusion_check.md (recomputed from data/raw); results/h1_extra.json (bat_checks) | OK |
| §6.5 | GX 339−4 hard-only outbursts: 0.03–0.06 Crab MAXI, 0.10–0.18 Crab BAT | 0.029–0.059; 0.099–0.178 | results/h1_extra.json (bat_checks) | OK |
| §2 | theory slopes 2/3, 5/6, 1/3; factor 2 in mass → 0.2 dex | (2/3)·log 2 = 0.20 | derivation in the text | OK (algebra re-checked) |
| §1 | Yan & Yu: 110 outbursts, 36 transients; Saraswati: nine black holes, to 2024; Maheshwari: 42 LMXBs | same | abstracts via Crossref/arXiv (notes/novelty.md) | OK |
| §5.8 | χ²_red (lmfit, preferred model) median 15, range 1.9–270; scatter term median 0.20 | 14.6, 1.89–270.7; 0.201 | results/decay_fits_porb.json | OK |
| §5.8 | 2016–2026 (24): broken 17 (12 clear), linear 4 (3), exponential 3 (1); all 35: 25 (19), 4 (3), 6 (2) | same | results/decay_fits_porb.json | OK |
| §5.8 | exponential-fit τ vs two-point τ (24): median 0.00, robust 0.11, SD 0.14, max 0.46 dex | 0.002, 0.109, 0.142, 0.461 | results/decay_fits_porb.json | OK |
| §5.8 | this-work subsample (8 systems, 13 outbursts): B = 0.19 (−0.29, 0.69) two-point; 0.16 (−0.40, 0.71) exponential; 0.08 (−0.85, 0.91) broken | 0.193 (−0.288, 0.691); 0.159 (−0.397, 0.714); 0.083 (−0.855, 0.907) | results/decay_fits_porb.json | OK |
| §5.8 | 14 of 105 fits with chains shorter than 50 autocorrelation times; preferred model changed for one outburst between the 4000-step and 16000-step runs | 14 of 105; exp 7→6, broken 24→25 | results/decay_fits_porb.json; first run not kept (counts recorded in git history of notes/STATUS.md only) | OK |
| §6.5 | XTE J1650−500 period 0.3205 ± 0.0007 d vs 7.63 h (0.8% low); refit B = 0.17 (−0.16, 0.51) | 0.3205 d = 7.692 h; 0.171 (−0.161, 0.506) | notes/porb_check.md; results/amendment_1_checks.json (porb_1650_corrected) | OK |

Not checked against a file because they are settings stated in the code: detection thresholds (§3.2; src/outbursts.py), selection rules (§4.1; src/timescales.py), priors (§4.4; src/tau_vs_porb.py, src/hierarchical.py), Crab rates (§3.1; src/config.py). These were compared with the code by eye on 2026-11-25 and agree.

### Reference check (2026-11-25)
All 47 entries of paper/references.bib: 46 DOIs resolve (45 on Crossref, lmfit on DataCite) and match authors, year, journal, volume and page. Corrected: titles of Saraswati2025, Tetarenko2018b, Maheshwari2026. Added and verified: Tominaga2020 (ApJ 899, L20), Orosz2004 (ApJ 616, 376), Newville2014 (Zenodo, doi:10.5281/zenodo.11813). ShakuraSunyaev1973 has no DOI; only the ADS bibcode (1973A&A....24..337S) was confirmed to resolve. Every \cite key has an entry and every entry is cited. Not done: opening each paper to confirm that it says what the text attributes to it (only abstracts were read for the papers named in notes/novelty.md).


## 2026-11-28 referee pass (AI pilot agent)

### What a referee would have caught, and what was done
1. **The prediction is not a single power law.** King & Ritter (1998, abstract) predict an increase that levels off near 40 d above about a day. New §5.5 and results/h1_break_checks.json. The paper no longer says steep slopes are "excluded"; it says they are disfavoured for a single power law and not excluded below a break.
2. **Swift J1753.5−0127 was labelled as a spectroscopic (radial-velocity) period.** It is from Hα line modulation (Yanes-Rizo et al. 2025 abstract). Label corrected in data/sample.csv (text field only; no number changed, H1 unaffected) and Table 1; "ten radial-velocity orbits" → nine; new strict variant.
3. **Slopes 2/3 and 5/6 are our own scalings**, not quoted by King & Ritter; now stated. Luminosity–period trend (Wu et al. 2010) lowers the expected slope; stated.
4. Table 1 cited compilations for five periods → now cites the original papers (all verified on Crossref).
5. Missing checks added: seeds/Monte Carlo precision, Student-t, median, prior, bands, BAT, leave-two-out, bootstrap, OLS, post-hoc power.
6. Dubus et al. (2019) find wind mass loss insufficient to explain fast decays; nuance added. Yan & Yu's own explanation (shrinking outer disc) added.
7. GX 339−4 "became shorter over time" was unquantified; now Kendall −0.64, p = 0.009 (unplanned, flagged as a hint).

### Citation-claim checks (does the cited paper say it?)
| Claim in paper | Source checked | Result |
|---|---|---|
| Yan & Yu: 110 outbursts, 36 transients, 1996–2011; 42 BH outbursts; 0.1 Crab cut; 90/50/10% selection rule with the 80/66/33/20/1% limits; factor-2 spike rule; no decay–period correlation below 40 d; rise Spearman 0.51, 0.63, 0.29; shrinking-disc explanation | arXiv:1408.5146 LaTeX source | all confirmed; the error-based spike rule is ours (now stated) |
| Shahbaz et al.: disc radius 80% of Roche lobe; τ = R_h²/3ν; exponential vs linear by peak luminosity | arXiv:astro-ph/9807174 source | confirmed |
| King & Ritter: decay 20–40 d; τ increases with period, levels off ≈ 40 d above ≈ 1 d; linear decay at late times | publisher abstract only (full text paywalled; not on arXiv) | confirmed at abstract level; formula taken via Shahbaz et al. |
| Dubus et al. 1999: T_irr⁴ ∝ Ṁ/R² | arXiv:astro-ph/9809036 source, eq. | confirmed |
| Mihara et al. 2011: GSC PSF 1.5° FWHM | arXiv:1103.4224 source | confirmed |
| Krimm et al. 2013: 1 mCrab = 0.00022 ct cm⁻² s⁻¹ (15–50 keV) | arXiv:1309.0755 source | confirmed |
| Saraswati et al.: 9 dynamical BHs, 15 outbursts + 18 mini-outbursts, 1996–2024; 0.1 Crab outburst/mini-outburst limit; MAXI 2–12 keV on-demand; "indeed increased with the orbital period", no saturation, mean 43.63 d, no statistic; two GS 1354−64 outbursts, no mention of MAXI J1348−630 | publisher full text through a summarising fetch tool (two reads) | confirmed, with the caveat that the tool summarises |
| Alabarta et al.: failed outbursts ≈ 33% of 128 outbursts | arXiv abstract | confirmed |
| Soria et al.: 2.2 h period inferred from decay etc. | arXiv abstract | confirmed |
| Casares et al. 2023: 0.278(8) d from superhump + ellipsoidal light; K2 from FWHM relation | arXiv abstract | confirmed |
| Yanes-Rizo et al. 2025: 3.26 ± 0.02 h from Hα centroid and trough modulation; companion velocities not detected | arXiv abstract | confirmed → label corrected |
| Jana et al.: dips every 7.02 ± 0.18 h | arXiv abstract | confirmed |
| Heida et al.: "confirm the 1.76 day orbital period" | arXiv abstract | confirmed; the 4-digit value is BlackCAT's (footnote c) |
| Torres et al. 2019: 0.68549 ± 0.00001 d; Mata Sánchez et al. 2025: 10.8038 ± 0.0010 h | arXiv abstracts | confirmed |
| Tetarenko et al. 2018a: 21 outbursts, α ≈ 0.2–1, winds; 2018b: irradiation | arXiv abstracts | confirmed |
| Dubus et al. 2019: thermal winds shorten outbursts, insufficient alone | arXiv abstract | confirmed; nuance added |
| Wu et al. 2010: peak L/L_Edd increases with period | arXiv abstract | confirmed (no exponent quoted in the paper) |
| Tominaga et al. 2020: discovery 2019 Jan 26; first peak at T = 14 d | Crossref abstract | confirmed |
| Corral-Santana et al. 2016; Tetarenko et al. 2016; Lasota 2001; Hameury 2020 (general statements) | arXiv abstracts | consistent |
Not checked beyond metadata: Dubus et al. 2001, Eggleton 1983, Kelly 2007, Vehtari et al. 2017, Akaike 1974, Schwarz 1978, Levine et al. 1996, Matsuoka et al. 2009, Frank, King & Raine 2002, Shakura & Sunyaev 1973, software papers (standard uses).

### New numbers in the paper (2026-11-28) and their source
| Where | Statement | Value in file | File |
|---|---|---|---|
| §5.3 | five seeds: medians 0.167–0.171, upper limits 0.506–0.521; ≈ 4600 effective samples | same; 4638 | results/h1_more_checks.json (seeds) |
| §5.3 | post-hoc power 0.48 (B = 1/3), 0.99 (B = 2/3) | 0.475, 0.99 | h1_more_checks.json (power_posthoc) |
| Table 4 | RV orbits only 9/22: 0.16 (−0.28, 0.67) | 0.159 (−0.278, 0.665) | h1_more_checks.json (rv_strict) |
| Table 4 | Student-t 0.20 (−0.16, 0.53); median 0.15 (−0.23, 0.52); flat σ prior 0.18 (−0.19, 0.54) | 0.204 (−0.157, 0.526); 0.150 (−0.228, 0.523); 0.175 (−0.191, 0.537) | h1_more_checks.json |
| Table 4, §5.4, §6.6 | bands: 2–20 keV 0.19 (−0.15, 0.54); 2–4 keV 0.17 (−0.15, 0.50); 4–10 keV 0.06 (−0.29, 0.42); BAT −0.03 (−0.60, 0.54); τ change median < 0.01 dex, SD 0.05, 0.10, 0.17 dex | 0.191 (−0.145, 0.539); 0.172 (−0.150, 0.497); 0.056 (−0.290, 0.422); −0.030 (−0.595, 0.540); −0.008/0.054, +0.009/0.095, −0.082/0.172 | h1_more_checks.json (band_*, bat_for_this_work). Note: the 4–10 keV median shift is −0.08 dex; "< 0.01" in the text refers to 2–20 and 2–4 keV only |
| §5.4 | leave-two-out: 78 fits, medians −0.07 to 0.33; upper limit < 2/3 in 75; lower limit > 0 in 2 (both without GRS 1716−249) | −0.074, 0.334; 75; 2 | h1_more_checks.json (leave_two_out) |
| §5.4 | bootstrap 0.17 (−0.24, 0.45); OLS 0.18 ± 0.15 | 0.171 (−0.241, 0.448); 0.182 ± 0.149 | h1_more_checks.json |
| Table 4, §5.5, abstract, §7 | P < 1 d: 8 systems, 0.43 (−0.41, 1.25), P(B ≥ 2/3) = 0.25; P ≥ 1 d: 5 systems/18 outbursts, 0.84 (−1.38, 2.65) | 0.426 (−0.409, 1.251), 0.248; 0.837 (−1.38, 2.645) | h1_more_checks.json (short_period, long_period) |
| §5.5, abstract, §7 | break at 1 d: slope 0.21 (−0.24, 0.67); P(≥1/3) 0.29; P(≥2/3) 0.03; plateau 36 d (21–58); AIC 5.04 | 0.214 (−0.240, 0.674); 0.289; 0.027; 35.5 (21.2–58.4); 5.04 | results/h1_break_checks.json (M2_fixed_1d); h1_more_checks.json (M2_break_1d) |
| §5.5 | break at 0.5 d: 0.39 (−0.27, 1.06), P 0.19; at 2 d: 0.18 (−0.18, 0.53), P 0.006; free break: 0.41 (−0.29, 1.81) | 0.394 (−0.273, 1.056), 0.19; 0.177 (−0.178, 0.534), 0.006; 0.413 (−0.29, 1.813) | h1_break_checks.json |
| §5.5 | power, short-period subsample: 0.43 (B = 2/3), 0.17 (1/3); fixed-break model, full sample, B = 2/3: 0.83 | 0.43, 0.17; 0.825 | h1_break_checks.json |
| §5.5 | five long-period systems span 0.37 dex | log10(2.622/1.116) = 0.371 | results/h1_sources_primary.csv |
| §6.1 | P(B ≥ 0.5) = 0.03 | 0.031 | results/h1_extra.json (P_B_gt) |
| §6.1 | GX 339−4 trend: τ_K = −0.64, p = 0.009 (10); −0.73, p = 0.06 (6 MAXI) | −0.644, 0.0092; −0.733, 0.057 | h1_more_checks.json (gx339_trend) |
| §3.3 | period errors ≤ 3% (0.012 dex) | GRS 1716−249: 0.008/0.278 | data/sample.csv |
| §1 | Saraswati mean decay time 44 d | 43.63 d | publisher text (see table above) |

## Suggested AI-use statement (draft for the author to approve; 2026-11-29)

To replace `[AI-USE STATEMENT --- TBD]` in the Acknowledgements of paper/main.tex. Edit freely; it must be true of what the author actually did.

> *Use of AI tools.* An AI assistant (Claude, Anthropic) was used extensively in this work, under the direction of the author. It wrote the analysis code, ran the analysis, searched the literature, checked the references and the numbers against the result files, reviewed the analysis critically, and drafted the text of this manuscript, which the author then read and edited. The research question, the choice of sample and the decisions on what to report were made by the author. The analysis plan, the record of its deviations and all code are public, so that every step can be checked. The author has reviewed the code, the results and the text and takes full responsibility for the content of this paper. The AI assistant is not an author.

Points to confirm before using it: (1) that the author has in fact read the code and the full text; (2) whether "the research question ... were made by the author" matches how the project was run (the proposal was also drafted with AI help; if so, say "developed by the author with AI assistance"); (3) the journal's current policy on AI disclosure (MNRAS/OUP asks for disclosure in the Acknowledgements or Methods and does not allow AI tools as authors).

## Complete citation check (2026-11-29)

Every entry of paper/references.bib (51) was checked by script: first author and listed author order, number of authors when no "and others", year, volume, first page or article number, and title, against the Crossref record of its DOI (`https://api.crossref.org/works/<DOI>`; DataCite for the Zenodo DOI). ADS pages and API were not reachable without a token; ADS was used only for the scans of King & Ritter (1998) and Shakura & Sunyaev (1973).

**Summary: 51 entries; 51 verified; 0 not verifiable.** Corrections made today: Shakura & Sunyaev title punctuation; Astropy author list shortened to "Astropy Collaboration et al." (it printed without a comma). Corrections made on 25 Nov: titles of Saraswati2025, Tetarenko2018b, Maheshwari2026. arXiv ids are given for three entries only (Shahbaz1998 astro-ph/9807174, YanYu2015 1408.5146, Maheshwari2026 2602.20988); each was confirmed on 25 Nov to be the same paper as the journal reference.

| Entry | Source checked | Result |
|---|---|---|
| KingRitter1998 | Crossref 10.1046/j.1365-8711.1998.01295.x | VERIFIED |
| Shahbaz1998 | Crossref 10.1046/j.1365-8711.1998.01991.x | VERIFIED |
| Lasota2001 | Crossref 10.1016/S1387-6473(01)00112-9 | VERIFIED |
| Hameury2020 | Crossref 10.1016/j.asr.2019.10.022 | VERIFIED |
| Dubus2001 | Crossref 10.1051/0004-6361:20010632 | VERIFIED |
| Dubus1999 | Crossref 10.1046/j.1365-8711.1999.02212.x | VERIFIED |
| YanYu2015 | Crossref 10.1088/0004-637X/805/2/87 | VERIFIED |
| Tetarenko2016 | Crossref 10.3847/0067-0049/222/2/15 | VERIFIED |
| Tetarenko2018a | Crossref 10.1038/nature25159 | VERIFIED |
| Tetarenko2018b | Crossref 10.1093/mnras/sty1798 | VERIFIED |
| Dubus2019 | Crossref 10.1051/0004-6361/201936333 | VERIFIED |
| Alabarta2021 | Crossref 10.1093/mnras/stab2241 | VERIFIED |
| Saraswati2025 | Crossref 10.1093/mnras/staf042 | VERIFIED |
| Maheshwari2026 | Crossref 10.1007/s12036-026-10152-5 | VERIFIED |
| CorralSantana2016 | Crossref 10.1051/0004-6361/201527130 | VERIFIED |
| Matsuoka2009 | Crossref 10.1093/pasj/61.5.999 | VERIFIED |
| Mihara2011 | Crossref 10.1093/pasj/63.sp3.S623 | VERIFIED |
| Krimm2013 | Crossref 10.1088/0067-0049/209/1/14 | VERIFIED |
| Levine1996 | Crossref 10.1086/310260 | VERIFIED |
| ShakuraSunyaev1973 | ADS scan of first page (articles.adsabs.harvard.edu/pdf/1973A&A....24..337S), 19 pages | VERIFIED: A&A 24, 337–355 (1973), title and both authors read from the scan; no DOI exists |
| Eggleton1983 | Crossref 10.1086/160960 | VERIFIED |
| FrankKingRaine2002 | Crossref 10.1017/CBO9781139164245 | VERIFIED (book; Crossref title "Accretion Power in Astrophysics", the bib adds "3rd edn") |
| Kelly2007 | Crossref 10.1086/519947 | VERIFIED |
| ForemanMackey2013 | Crossref 10.1086/670067 | VERIFIED (Crossref title carries HTML tags around "emcee"; otherwise identical) |
| Akaike1974 | Crossref 10.1109/TAC.1974.1100705 | VERIFIED |
| Schwarz1978 | Crossref 10.1214/aos/1176344136 | VERIFIED |
| Vehtari2017 | Crossref 10.1007/s11222-016-9696-4 | VERIFIED |
| Astropy2022 | Crossref 10.3847/1538-4357/ac7c74 | VERIFIED (author list in the bib is "Astropy Collaboration and others") |
| Harris2020 | Crossref 10.1038/s41586-020-2649-2 | VERIFIED |
| Virtanen2020 | Crossref 10.1038/s41592-019-0686-2 | VERIFIED |
| Hunter2007 | Crossref 10.1109/MCSE.2007.55 | VERIFIED |
| McKinney2010 | Crossref 10.25080/Majora-92bf1922-00a | VERIFIED |
| Torres2019 | Crossref 10.3847/2041-8213/ab39df | VERIFIED |
| MataSanchez2025 | Crossref 10.1051/0004-6361/202451960 | VERIFIED |
| Orosz1998 | Crossref 10.1086/305620 | VERIFIED |
| Orosz2003 | Crossref 10.1017/S0074180900212448 | VERIFIED |
| Heida2017 | Crossref 10.3847/1538-4357/aa85df | VERIFIED |
| Casares2023 | Crossref 10.1093/mnras/stad3068 | VERIFIED |
| Jana2022 | Crossref 10.1093/mnras/stac315 | VERIFIED |
| Casares2009 | Crossref 10.1088/0067-0049/181/1/238 | VERIFIED |
| YanesRizo2025 | Crossref 10.1051/0004-6361/202452575 | VERIFIED |
| Kuulkers2013 | Crossref 10.1051/0004-6361/201219447 | VERIFIED |
| Soria2022 | Crossref 10.1093/mnras/stac1896 | VERIFIED |
| CorralSantana2013 | Crossref 10.1126/science.1228222 | VERIFIED |
| Tominaga2020 | Crossref 10.3847/2041-8213/abaaaa | VERIFIED |
| Orosz2004 | Crossref 10.1086/424892 | VERIFIED |
| Newville2014 | DataCite 10.5281/zenodo.11813 | VERIFIED |
| Orosz2011 | Crossref 10.1088/0004-637X/730/2/75 | VERIFIED |
| CorralSantana2011 | Crossref 10.1111/j.1745-3933.2011.01022.x | VERIFIED |
| Greene2001 | Crossref 10.1086/321411 | VERIFIED |
| Wu2010 | Crossref 10.1088/0004-637X/718/2/620 | VERIFIED |

### King & Ritter (1998), full text (ADS scan, 7 pages, text layer read 2026-11-29)
- Eq. (5): M_h = M_0 exp(−3νt/R_h²), i.e. τ = R_h²/3ν. Confirms the formula used in §1 and §2.
- Eq. (34): τ ≈ 40 R_11^{5/4} d, "we have used the fact that ν ∝ R_0^{3/4}". So their own scaling is τ ∝ R^{5/4}, which with R ∝ P^{2/3} gives B = 5/6. The paper text was corrected: it previously said they quote no scaling.
- Abstract: "The X-ray outburst decay constant τ should on average increase with orbital period, but saturate at a roughly constant value ∼40 d for orbital periods longer than about a day"; "Outbursts of long-period systems should be entirely in the linear decay regime".
- §2: in longer-period systems the critical accretion rate "may already exceed the Eddington limit", so they "may never be in the exponential regime". Matches the sentence added to §2 of the paper.
- No arXiv version was found (searches by author and title on 28–29 Nov); the ADS scan is the source.

### Compilation (2026-11-29)
paper/main.pdf built with tectonic 0.17.0 (`cd paper && tectonic main.tex`): 14 pages, no undefined references or citations, no overfull boxes in the log. Fix needed: mnras.cls already loads hyperref, so `\usepackage[hidelinks]{hyperref}` was replaced by `\hypersetup{hidelinks}`. Remaining harmless warnings: font substitution notes from newtx under XeTeX, and duplicate hyperref anchors for floats. All pages were rendered to images and inspected: five figures and four tables are placed and legible, Table 4 fits the page.

## 2026-11-29 extended test: numbers in the paper and their source

Freeze: commit `a3f88ab` (2026-11-29T07:53:14Z, pushed before the run); record in `results/extended/FREEZE_RECORD.md`.

| Where | Statement | Value in file | File |
|---|---|---|---|
| Abstract, §6.2, §8 | extended sample: 18 systems, 32 outbursts, 0.100–6.47 d | 18, 32, 0.1004, 6.4712 | results/extended/extended_results.json (N) |
| §6.2 | power: 0.54 (B = 0.3), 0.91 (0.5), 1.00 (2/3); false positives 0.03; break model 0.87 for 2/3; neutron stars 0.70 for 0.5 | 0.543, 0.913, 1.0, 0.033, 0.87, 0.70 | results/extended/power.json |
| Abstract, §6.3, §7.1, §8 | H1e: B = 0.13 (−0.12, 0.37); A = 1.54 (35 d); σ_int 0.20 (0.13–0.31); P(B>0) 0.86; P(≥1/3) 0.05; P(≥2/3) 10⁻⁴ | 0.130 (−0.115, 0.372); 1.544; 0.199 (0.134–0.314); 0.860; 0.047; 0.0001 | extended_results.json (H1e_single_power_law) |
| §7.1 | P(B ≥ 0.5) below 0.01 in the extended test | 0.003 | results/extended/chain_M1.npy (thinned chain) |
| Abstract, §6.3, §7.1, §8 | H1e-b: slope below 1 d 0.22 (−0.14, 0.57); plateau 39 d (26–56); P(≥2/3) 0.008 | 0.216 (−0.143, 0.568); 38.6 (26.3–56.1); 0.008 | extended_results.json (H1eb_break_1d) |
| §6.3 | Kendall 0.24, p = 0.18; AIC 0.33 / 0.93 / −0.25 / 0.72; AICc 1.13 / 2.65 / 2.82 / 2.44 | 0.242, 0.182; same | extended_results.json |
| Table 6 | ten planned rows and the neutron-star rows | all equal to 2 decimals | extended_results.json (robustness, NS, BH_plus_NS_common_slope); results/extended/extended_run.log |
| §6.3 | leave-one-out medians 0.03–0.19, no lower limit above zero | 0.026–0.190; 0 of 18 | extended_run.log; extended_results.json (leave_one_out) |
| Table 5 | added outbursts: periods, peak fluxes, τ_d used and Chen et al. values; differences −0.02 to +0.16 dex | A0620−00 31.5/26.3; GS 2000+25 29.0/30.1; GS 1124−68 40.8/28.3; 4U 1543−47 53.2/42.7; A1524−62 57.4; V404 Cyg 38.8 | data/extended_outbursts.csv; results/extended/timescales_archival.csv; data/extended_periods.csv |
| Abstract, §6.4, §8 | neutron stars: 7 systems, 71 outbursts, 0.07–11.8 d; B = 0.35 (0.17, 0.52); Kendall 0.33, p = 0.37; P(≥2/3) 0.001 | 7, 71, 0.0675–11.83; 0.348 (0.172, 0.517); 0.333, 0.374; 0.0014 | extended_results.json (NS); power.json |
| §6.4, Table 6 | post hoc: without GRO J1744−28 0.30 (−0.22, 0.59); others keep lower limit above zero | 0.296 (−0.224, 0.594); lower limits 0.054–0.249 | extended_results.json (POSTHOC_NS_leave_one_out) |
| §6.4, §8 | joint fit: B = 0.22 (0.05, 0.39); neutron-star offset −0.49 dex (0.28–0.69); (2/3)·log 6 = 0.52 | 0.221 (0.047, 0.392); −0.488 (−0.686, −0.279) | extended_results.json (BH_plus_NS_common_slope) |
| §6.5 | H3: 16 outbursts, 11 systems, log λ_X −2.4 to 0.1; c = 0.13 (−0.11, 0.40); P<1 d 7 outbursts −0.06 (−0.37, 0.32); P≥1 d 9 outbursts/4 systems 0.27 (−0.16, 0.72); with GX 339−4 0.26 (−0.08, 0.59) | same | extended_results.json (H3, H3_with_GX339); results/extended/h3_outbursts.csv |
| §6.1 | 4U 1755−338 event: ramp to 0.37 Crab, then 0.06 Crab; two-point time 1.9 d; period 0.18 d | 0.366, 0.057; 1.89; 4.4 h | data/outburst_windows_extended.yaml; results/extended/timescales_maxi.csv; data/extended_periods.csv |
| §7.5 | with the 4U 1755−338 event the upper limit would be 0.62 | 0.624 | extended_results.json (robustness) |
| §7.4 | JEM-X: 103 pointings MJD 58505–58541; mosaic MJD 58522.1–58525.1; 0.2347 ± 0.0005 vs −0.0020 ± 0.0004; exposure 14.6 ks; limit 1.2%; flux-ratio median 1.85 for eight events | same | results/confusion/jemx_gs1354_summary.json; flux_ratio_saraswati_vs_this_work.csv; notes/confusion_check.md |

New references (all verified on Crossref by DOI, 2026-11-29): Chen1997, Casares2019, YanesRizo2024, Bult2022, Hartman2009, Baglio2014, Lund2003, Winkler2003, Neronov2021. Bibliography now has 60 entries.

Not verified: the periods of A0620−00, GS 2000+25 and GS 1124−68 are BlackCAT values (original papers not opened); neutron-star periods of 4U 1608−52, Aql X-1, GRO J1744−28 and 1A 1744−361 are the values tabulated by Yan & Yu (2015).

## 2026-11-29 period check for the added systems; bibliography re-verified
See `notes/porb_check_extended.md`: all seven periods agree with the original papers to better than 1%; nothing rerun.
Seven references added (GonzalezHernandez2014, Wu2016, Casares1995, MataSanchez2017, Wachter2002, Finger1996, Bhattacharyya2006).
The bibliography now has 67 entries; all were rechecked by script against Crossref/DataCite. Remarks: Casares1995 has an
incomplete Crossref record (no authors or volume) and was verified from the first page of the ADS scan (MNRAS 277, L45–L50);
YanesRizo2024 and GonzalezHernandez2014 carry the year of the printed volume (Crossref lists the online year, 2023 and 2013);
ShakuraSunyaev1973 has no DOI (ADS scan); two title differences are formatting only (book edition, HTML tags).


## Revision 4 (2026-11-29): numbers added in answer to the simulated review

| Where | Number in the paper | Value in the file | File | Status |
|---|---|---|---|---|
| Abstract, §6.3, §7.1, §8 | P(B ≥ 2/3) about 1e-4; grid 1.0e-4; P(≥1/2) 0.002; P(≥1/3) 0.048; interval −0.11 to 0.37 | 0.000103; 0.00248; 0.0481; −0.11, 0.373 | results/review_checks.json (grid, extended primary, single power law) | OK |
| §6.3 | 22 of 192 000 draws ≥ 2/3; autocorrelation about 39 steps; about 4900 effective samples | 22; 39.0; 4922 | results/review_checks.json (extended_M1_sampling) | OK |
| Abstract, §6.3, §7.1, §8 | with the 4U 1755−338 event: P(≥2/3) 0.015; breaks 2, 1, 0.5 d: 0.04, 0.19, 0.61 | 0.0149; 0.0449, 0.189, 0.608 | results/review_checks.json (grid) | OK |
| §6.3, §7.1, §8 | break at 2 d: 0.15 (−0.12, 0.43), P 0.0005; at 0.5 d: 0.40 (−0.13, 0.92), P 0.15; at 1 d: P 0.007 | 0.15 (−0.125, 0.426), 0.000537; 0.40 (−0.132, 0.922), 0.147; 0.00736 | results/review_checks.json (grid) | OK |
| Table 6 caption | first test on the grid: 0.17 (−0.16, 0.51); break at 1 d 0.22 (−0.24, 0.67) | 0.17 (−0.164, 0.511); 0.217 (−0.237, 0.673) | results/review_checks.json (grid) | OK |
| §5.6 | without GX 339−4: 12 systems, 16 outbursts, 3 with more than one; σ_out 0.29 (0.17–0.49); σ_sys < 0.27 | 0.292 (0.172, 0.494); 0.273 | results/review_checks.json (hierarchical_first_test) | OK |
| §6.1 | BAT: no good data MJD 61262–61297; MJD 61298–61300 consistent with zero, errors 0.02–0.03 Crab; MAXI 0.12–0.19 Crab | 0.024±0.018, −0.019±0.030, −0.007±0.019; MAXI 0.122, 0.178, 0.191 | data/raw/bat/H1755-338.lc.txt, MAXI J1758-338 (not in git; re-download) | OK |
| §6.1 | H1743−322 3.0° away, peak 1.0 Crab two days earlier, r = 0.65 | as stated | data/outburst_windows_extended.yaml | OK (not recomputed) |
| §6 | pushes at 07:53:18 and 07:59:15 UTC | same | results/extended/github_activity_log.tsv | OK |
| §2, §5.5, §7.1, §8 | disc reaches 1–2e11 cm at 0.2–0.5 d (10 M_sun) and 0.6–1.8 d (1.4 M_sun); 160 d from eq. 34 at 1 d | 0.19–0.54 d (companion 1 M_sun); 0.63–1.78 d (companion 0.5 M_sun); 159 d | our estimate: Eggleton (1983) lobe radius, disc at 0.8 of it, Kepler's law | OK; needs the mentor's read |
| §1, §2, §5.5 | King & Ritter: 40 d above about a day (abstract); 40–80 d for the longest periods, R_11 ≳ 1–2, V404 Cyg about 40 d (text, p. L47); eq. 34 | read in the ADS scan of the article | 1998MNRAS.293L..42K | confirmed in the full text |
| §5.1, §7.4, Table 2 | audit: 35 outbursts; 11 clear, 16 BAT-confirmed, 8 neither; without the two H1743−322 events 22 outbursts of 12 sources, range 15–86 d, median 31 d | 35; 11, 16, 8; 22, 12, 15.3–85.9, 30.6 | results/confusion_audit.csv; results/outburst_table.csv | OK |
| §7.4 | H1743−322 BAT: 0.13–0.18 Crab in six outbursts 2010–2018; ≤ 0.012 in 2023; < 0.02 from MJD 61298; SLX 1746−331 BAT 0.055 at MJD 60058; MAXI J1750−327 2.0 Crab, r = 0.95, 0.93°; SLX 1746−331 1.22° | 0.178, 0.162, 0.159, 0.146, 0.159, 0.130; 0.012; 0.017; 0.055; 1.976, 0.95 | BAT files IGRJ17464-3213, SLX1746-331 (data/raw/bat, not in git); results/confusion_audit.csv | OK (5-day medians) |
| §6.1 | MAXI J1750−327 2.1° from 4U 1755−338; event is 15 per cent of its flux | 2.11°; 0.296/1.976 | results/confusion_audit.csv (row H1743−322 61279.5) | OK |
| Abstract, §5.1, Table 2, §5.7, §5.8 | after amendment 3: 55 windows, 19 flagged, 36 unflagged, 21 bright main outbursts of 12 sources; median 33 d; shape median 1.7, 9 above 2, 8 below 1; fits 15 (10), 3 (2), 3 (1) of 21 and 23 (17), 3 (2), 6 (2) of 32; 12 of 96 short chains; jitter 0.19 | 19, 36, 21, 12; 33.45; 1.65, 9, 8; as stated; 12 of 96; 0.19 | results/paper_numbers.json; results/outburst_table.csv; results/decay_fits.csv | OK |
| §7.4 | ratio of the two MAXI files: 0.68 (window 58687.5), 0.66 (58490.5), 0.44–0.52 in 14 other bright windows | 0.679, 0.661, 0.442–0.517 | results/review_checks3.json | OK |
| §6.1 | native points 107, 32, 22, 26; largest gaps 14, 13, 15, 9 d; Ariel V spacing 0.4 d, Vela 5B 4.7 d | 107, 32, 22, 26; 13.6, 12.6, 14.7, 9.3; 0.39, 4.67 | results/review_checks3.json | OK |
| §5.2 | non-exponential injections: median ≤ 0.003 dex; scatter 0.05 dex at 0.1 Crab, ≤ 0.03 above; ≥ 96 per cent recovered | 0.003; 0.048–0.050, 0.014–0.031; 0.963 | results/review_checks2.json (item40) | OK |
| §6.3 | MAXI J1659−152 with the RXTE value: 0.12 (−0.13, 0.39); mean of the two: 0.14 (−0.11, 0.40); 14.2 d and 7.2 d | 0.118 (−0.128, 0.391); 0.143 (−0.107, 0.402); 14.22, 7.24 | results/review_checks2.json (item36) | OK |
| §6.2 | power against scatter: 0.84/1.00/1.00 (0.15 dex); 0.65/0.98/1.00 (0.20); 0.41/0.80/0.97 (0.30); 0.26/0.60/0.85 (0.40); false detections 0.03–0.04 | 0.84, 1.0, 1.0; 0.647, 0.977, 1.0; 0.41, 0.80, 0.973; 0.26, 0.603, 0.85; 0.033–0.043 | results/review_checks2.json (item22) | OK |
| §7.4 | JEM-X: 0.2347; −0.0020 ± 0.0004; largest neighbouring pixel 0.0015; exposure 14.6 ks | 0.23473; −0.00196, sqrt(1.53e-7) = 0.00039; 0.00152; 14576 s | results/confusion/jemx_gs1354_summary.json (regenerated 2026-11-29) | OK |
| §6.3 | BIC 2.11, 3.61, 3.31, 3.39 | same | results/extended/extended_results.json | OK |
