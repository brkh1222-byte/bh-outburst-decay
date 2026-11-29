# Analysis plan for the EXTENDED test (v1)

Written 2026-11-29 by the AI pilot agent (Claude), before any decay time of the added data was compared
with an orbital period in any form (no plot, correlation, fit or ranking). This plan, the input tables
and the code are committed and pushed to GitHub (branch `research-plan`) before `src/extended_test.py --run`
is executed; the commit hash and SHA-256 fingerprints are in `results/analysis_plan_extended_v1.sha256`.
The public push is the timestamp that the first plan lacked (see amendment 1).

## What is already known (not blind)
- The first test (13 systems, 26 outbursts): slope B = 0.17 (−0.17, 0.52). Those 26 outbursts are part of
  the extended sample, so the extended test is **not independent** of the first. The only independent
  evidence is the subsample of new systems, which is reported separately (robustness row 2).
- The decay times of the added outbursts and the periods of the added systems have each been seen
  separately while the tables were built. Their relation has not been examined.
- All rules below were fixed with that knowledge. Three choices could be influenced by it and are therefore
  also run the other way (robustness rows 6–8): the manual flag on 4U 1755−338, the use of archival
  remeasurements instead of the published values, and the inclusion of V404 Cyg.

## Hypotheses
- **H1e (primary, confirmatory):** log τ_d increases with log P_orb in the extended black-hole sample.
  Model and decision rule identical to plan v1: log τ_d = A + B log(P/1 d) + ε, ε ~ N(0, σ_int² + σ_k²), one
  point per system, flat priors A ∈ [−1, 4], B ∈ [−3, 3], log σ_int ∈ [−3, 0.5]; emcee, 32 walkers, 8000 steps,
  first quarter discarded, seed 0. **Supported if the 95% credible interval of B lies above zero.**
- **H1e-b (secondary, confirmatory):** the saturating form of King & Ritter (1998): log τ_d = A + B min(x, 0),
  x = log(P/1 d), break fixed at 1 d, same priors. Supported if the 95% interval of B lies above zero.
  Two tests are made; a claim of detection requires H1e. If only H1e-b passes it is reported as suggestive.
- In both cases the posterior probabilities of B ≥ 1/3, 2/3 and 5/6 are reported, and the plateau 10^A for H1e-b.
- If neither is supported the conclusion is "not detected", with the upper limit on B; no further
  model is searched for.

## Sample (built by `src/extended_sample.py` → `data/extended_outbursts.csv`; periods in `data/extended_periods.csv`)
Primary tier, black holes and candidates, soft X-rays:
1. The 26 outbursts of the first primary sample, unchanged (values, errors and periods as in plan v1).
2. Outbursts before 1996 listed in Table 7 of Chen, Shrader & Livio (1997, CSL) for black holes or candidates
   with an orbital period of quality A or B, observed with a soft X-ray instrument (not BATSE, WATCH, SIGMA,
   balloon or HEXE), peak above 0.1 Crab in the instrument band, not of morphology "Pl" (long plateau: CSL's
   decay time then describes the plateau), decay time not an upper limit and shorter than the observed duration.
   - Value: our own two-point time from the public archival light curve (Ariel V ASM 3–6 keV, Ginga ASM
     1–20 keV, Vela 5B 3–12 keV; `src/archival.py`, same code as for MAXI, daily bins, Crab units from the
     Crab light curve of the same instrument) **if** a bright window peaks within 60 d of the CSL date, has at
     least 8 daily points between the peak and the 10% point, no gap longer than 15 d in that stretch, a Monte
     Carlo error, and the match is unique per instrument (if two instruments qualify, the one with more decay
     points). Error: Monte Carlo error with 0.10 dex added in quadrature (other instrument and band).
   - Otherwise the CSL e-folding time (exponential fit to the dominant decay phase), with σ = 0.19 dex
     (the method uncertainty of plan v1; CSL give no errors).
3. MAXI-era windows (2009–2026) of black holes that were not in the first source table
   (`data/sample_extended.csv`), with the cuts of plan v1 (bright, not a re-flare, not flagged) and at least
   5 daily points between the peak and the 10% point.
- Period quality: A = radial-velocity orbit of the companion (or pulsar timing); B = photometric,
  emission-line or X-ray-dip period given as the orbital period; C = limits, values quoted without decimals,
  or disputed. A and B enter; C does not. Periods inferred from the decay itself are excluded as before.
- Manual decision made before the test: the 2026 window of 4U 1755−338 is set aside as a suspected artefact
  (`data/outburst_windows_extended.yaml`, with the reason). It is restored in robustness row 7.
- Not in the sample by these rules (for the record): 4U 1543−47 1983 (upper limit), GS 1354−64 1987 (0.087 Crab),
  H 1705−250 1977 (CSL time longer than the observed duration; archival curve has a 60 d gap), GRS 1716−249 1993
  (plateau, hard band), Swift J1910.2−0546 (no period), MAXI J1305−704 (never above 0.1 Crab), V404 Cyg 2015
  and XTE J1118+480 (no window found by the automatic detection).
Hard tier (robustness only): CSL outbursts known from BATSE or WATCH (GRO J0422+32, GRS 1009−45,
GRO J1655−40 1994, 4U 1543−47 1992), CSL value, σ = 0.19 dex.
Neutron-star tier (separate comparison, never mixed into H1e): Yan & Yu (2015) outbursts of neutron stars with
a tabulated period; our MAXI windows of Aql X-1, 4U 1608−52, MAXI J1816−195, SAX J1808.4−3658 and Cen X-4
(same cuts as item 3; our value replaces a Yan & Yu outburst whose peak lies in one of our windows); CSL
outbursts of Cen X-4, 4U 1608−52 and Aql X-1 under the rules of item 2. Globular-cluster fields (Terzan 5,
NGC 6440) are not used because MAXI cannot tell which cluster source is active.

## Uncertainties and aggregation
As in plan v1: per system, mean of log τ_d over its outbursts, σ_k² = Σσ_j²/n². Period errors are neglected.

## Reported with the test (all fixed here)
- Model comparison on the per-system data: M0 constant, M1 power law, M2 free break in [−0.7, 0.7],
  M2 with the break fixed at 1 d; AIC, AICc, BIC. Kendall's τ with 10 000 permutations.
- Robustness rows: (1) the original 13 systems alone (must reproduce the first result); (2) **new systems only**;
  (3) all new outbursts only; (4) plus the hard tier; (5) period quality A only; (6) without V404 Cyg;
  (7) with the flagged 4U 1755−338 window; (8) CSL values instead of archival remeasurements;
  (9) 0.27 dex outburst-to-outburst scatter added to every outburst; (10) leave-one-system-out.
- Neutron stars: the M1 fit and Kendall's τ on the neutron-star systems; and a joint fit of black holes and
  neutron stars with a common slope and an offset for neutron stars (the model predicts a mass dependence).
  Descriptive: the neutron-star sample has few systems (power below).

## H3 (luminosity), exploratory
Question: does τ_d depend on the peak luminosity, and differently for short and long periods?
- Quantity: band-limited peak Eddington ratio λ_X = 4πd² F_peak / L_Edd, with F_peak in Crab units in the
  instrument's soft band, 1 Crab = 2.12 × 10⁻⁸ erg cm⁻² s⁻¹ (2–12 keV; Yan & Yu 2015), L_Edd = 1.26 × 10³⁸ (M/M_⊙)
  erg s⁻¹. **No bolometric correction is applied**: published corrections depend on spectral state and we
  have not classified states. A constant correction would not change a slope.
- Sample: outbursts of the extended primary tier whose system has a distance with an uncertainty and a mass
  estimate (`data/luminosity_params.csv`, column `h3_use = yes`; values from BlackCAT and data/sample.csv).
  GX 339−4 (distance is a lower limit) enters only a sensitivity run with d = 8 kpc, M = 5.9 M_⊙.
- Test: per-outburst regression log τ_d = a + c log λ_X with intrinsic scatter (same sampler), for all
  outbursts and separately for P < 1 d and P ≥ 1 d. Reported: c with its 95% interval. H3 as proposed
  (no dependence at short periods, positive at long periods) is called supported only if the interval of c
  lies above zero for P ≥ 1 d and includes zero for P < 1 d. Distance and mass errors are not propagated;
  this is stated as a limitation. No claim is made from H3 unless that rule is met.
## H4 (transition luminosity)
Not tested. It needs the time and luminosity of the soft-to-hard transition for each outburst, which this
project has not measured, and a bolometric correction for two spectral states. Stated as out of scope.

## Power (simulated before the freeze from periods and errors only; `results/extended/power.json`)
Simulated data sets (300 per case) with the real periods and per-system errors of the extended primary sample
(18 systems, 32 outbursts, 0.100–6.47 d; 12 systems below 1 d, 6 at or above), intrinsic scatter 0.24 dex
(the posterior median of the first fit), analysed with the planned models; power = fraction with the 95%
interval of B above zero. Monte Carlo uncertainty about ±0.03.

| Truth | Fitted model | Power |
|---|---|---|
| single power law, B = 0.2 | single power law (H1e) | 0.28 |
| B = 0.3 | H1e | 0.54 |
| B = 0.5 | H1e | 0.91 |
| B = 2/3 | H1e | 1.00 |
| B = 0 (false-positive rate) | H1e | 0.03 |
| rise with slope 1/3 below 1 d, flat above | fixed break (H1e-b) | 0.36 |
| slope 2/3 below 1 d, flat above | H1e-b | 0.87 |
| slope 5/6 below 1 d, flat above | H1e-b | 0.96 |
| slope 2/3 below 1 d, flat above | H1e | 0.82 |

For comparison, the first test (13 systems) had power 0.39 for B = 0.3 and 0.84 for B = 0.5 (plan v1), and 0.83
for the saturating form with slope 2/3 (computed afterwards). Neutron-star tier (7 systems with period quality
A or B, 71 outbursts, 0.067–11.8 d): power 0.70 for B = 0.5 and 0.90 for B = 2/3.
The extended test is therefore well powered for the slopes that simple disc scalings give (≥ 0.5) and for a
steep saturating relation, and still weak for shallow slopes (≤ 0.3).

## Code check before the freeze
`src/extended_test.py --run` was executed once with the orbital periods randomly permuted among systems, writing to a
scratch directory with all output suppressed, only to confirm that the program runs to the end (a bug in the
neutron-star selection was found and fixed this way). No result of that run was looked at or kept.

## After the test
The result is reported whichever way it goes. Anything not listed above is labelled post hoc.
