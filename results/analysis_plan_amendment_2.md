# Analysis plan v1 — Amendment 2 (changes and checks after 2026-11-25)

Date: 2026-11-28. Written by the AI pilot agent (Claude). The plan and its `.sha256` file were not edited.

## 1. Change to a fingerprinted input file
`data/sample.csv`, row Swift J1753.5−0127: `porb_method` "spectroscopy" → "Halpha modulation", `porb_quality` A → B, and two
reference text fields extended. Reason: Yanes-Rizo et al. (2025) measured the period from the modulation of the Hα emission line;
the velocity of the companion was not detected. No number changed. The analysis code reads `porb_method` only to exclude
"inferred from decay", so no result changes (the H1 result files were not regenerated and remain those of 2026-11-22).
SHA-256 of the file after this change: run `shasum -a 256 data/sample.csv`.

## 2. Analyses added after the plan on 2026-11-28 (all exploratory; none changes the H1 decision)
- `src/h1_more_checks.py` → `results/h1_more_checks.json`: seeds, short/long-period subsamples, break fixed at 1 d (maximum
  likelihood), Student-t residuals, per-system median, prior flat in σ_int, radial-velocity orbits only, leave-two-out, post-hoc
  power, BAT and other MAXI bands for this work's outbursts, bootstrap, least squares, GX 339−4 trend with date.
- `src/h1_break_checks.py` → `results/h1_break_checks.json`: posterior of the slope below a break fixed at 0.5, 1 and 2 d and with
  a free break; power of the short-period subsample and of the fixed-break model.

## 3. Why the saturating-form checks matter
The plan tested a single power law (H1) and included a saturating model (M2) only in the model comparison. King & Ritter (1998)
predict saturation above about a day. The checks in §2 were made after seeing the H1 result, to state fairly what the data say
about that form: slope below a 1 d break 0.21 (−0.24, 0.67); eight systems below 1 d alone 0.43 (−0.41, 1.25). The paper's
claims were weakened accordingly ("disfavoured as a single power law", "neither supported nor excluded" for the saturating form).

## 4. Known inconsistency between proposal and plan
PROPOSAL.md says the primary aggregation is "one median per source"; plan v1 says the mean of log τ. The plan governs and the
mean was used. The median gives B = 0.15 (−0.23, 0.52) (`results/h1_more_checks.json`).
