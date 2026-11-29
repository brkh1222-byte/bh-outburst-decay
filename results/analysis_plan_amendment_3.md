# Analysis plan v1 — Amendment 3 (two confusion flags added after a post hoc audit)

Date: 2026-11-29. Written by the AI assistant (Claude) after the simulated review of the same day; the researcher asked for the
review items to be finished. The plan and its `.sha256` file were not edited.

## 1. Change to a fingerprinted input file
`data/outburst_windows.yaml` gained one entry (appended at the end; nothing else in the file changed):

    H1743-322: flag_peaks: 60016 (confusion, SLX 1746-331), 61279 (probable confusion, MAXI J1750-327)

SHA-256 of the file after this change: run `shasum -a 256 data/outburst_windows.yaml` (the fingerprinted value in
`analysis_plan_v1.sha256` is that of the file of 2026-11-21 and no longer matches; amendment 1 already recorded one earlier added flag).

## 2. Why
The review (R3 W3) asked for a systematic check of our own catalogue against neighbouring sources. `src/confusion_audit.py`
(→ `results/confusion_audit.csv`, `.md`) found two events listed under H1743−322 that probably belong to other sources:

- Peak MJD 60016.5 (2023 March, 0.26 Crab in MAXI). Swift/BAT (light curve filed as IGR J17464−3213) shows at most 0.012 Crab
  (5-day median) at H1743−322 during the whole window, against 0.13–0.18 Crab in each of its six outbursts of 2010–2018.
  SLX 1746−331, 1.22° away, peaks on the same day in its MAXI light curve (r = 0.92) and is detected by BAT later (0.055 Crab).
- Peak MJD 61279.5 (2026, 1.0 Crab in MAXI). MAXI J1750−327, 0.93° away, reaches 2.0 Crab in its own MAXI light curve on the same
  day (r = 0.95). BAT has no good data at the peak and shows < 0.02 Crab at H1743−322 from MJD 61298. This attribution is
  probable, not certain.

## 3. What was known when the flags were set
Everything: all results of the first and the extended test, and the paper draft. This is a change made after the results.

## 4. Effect
- No measured value changed. `src/apply_flags.py` changed only the `flag` column of `results/timescales_maxi.csv` and
  `timescales_maxi_raw.csv` and checked that every other cell is identical; nothing was remeasured.
- H1743−322 has no orbital period and is in no test. The H1, H1e, H1e-b, neutron-star and H3 results do not use these windows
  and were not regenerated.
- Catalogue: 55 windows, 18 flagged (was 16); 22 bright unflagged main outbursts of 12 sources (was 24 of 13). Median decay
  time 30.6 d (was 30.6), range unchanged. Shape ratios: median 1.75 (was 1.60); 8 below 1 (was 10); 10 above 2 (unchanged).
- Decay-shape fits: the six fits of the two events were removed from `results/decay_fits.csv` (99 rows left; no refit).
  Preferred model for 2016–2026: broken 15 (10 clear), linear 4 (3), exponential 3 (1) of 22 (was 17 (12), 4 (3), 3 (1) of 24).
- Figure 4 was regenerated. `results/paper_numbers.json` was regenerated.

## 5. Not done
- H1743−322 still has no BAT name in `data/sample.csv` (its BAT file is `IGRJ17464-3213`), so the catalogue has no BAT decay
  times for it. Adding the name would require remeasuring that source; it is not in any test.
- The 4U 1755−338 event of the extended test (set aside by hand before that test) is probably leakage from the same
  MAXI J1750−327 (2.1° away); this is an inference and is stated as such in the paper.
- The audit covers our own MAXI measurements only, not the literature values.
