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

## 6. Addition of the same day: a third flag (4U 1630−47, peak MJD 58687.5)
A check of the reviewers' questions about 4U 1630−47 and MAXI J1631−479 (`notes/review_2026-11-29/source_checks.md`, item 31;
`src/review_checks3.py` → `results/review_checks3.json`) found that the window MJD 58651.5–58818.5 (peak 58687.5, 0.16 Crab),
until now counted as an outburst of 4U 1630−47, is probably light from MAXI J1631−479, 0.62° away:

- Swift/XRT, which separates the two, shows MAXI J1631−479 back in a bright soft state on MJD 58678–58705
  (Monageng et al. 2021, Table 1 of the preprint arXiv:2101.01569).
- The ratio of the two standard MAXI light curves in this window is 0.68 (0.64–0.73), as in the NuSTAR-confirmed 2018–19
  outburst of MAXI J1631−479 (0.66), and unlike the 14 other bright windows of 4U 1630−47 (0.44–0.52).

`data/outburst_windows.yaml`: `4U 1630-47: flag_peaks: 58687` added. Set after all results were known. No value was remeasured.
4U 1630−47 has no orbital period and is in no test. Catalogue after this flag: 55 windows, 19 flagged; **21 bright unflagged
main outbursts of 12 sources**; median decay time 33.5 d (was 30.6); shape ratios: median 1.65, 9 above 2, 8 below 1. Decay fits:
96 rows; 2016–2026: broken 15 (10 clear), linear 3 (2), exponential 3 (1) of 21. Figure 4 and `results/paper_numbers.json`
were regenerated.

Also recorded here: the source-confusion audit of section 2 classed this window as "confirmed by BAT" because the catalogue's
BAT peak (0.06 Crab) passed its 0.03 Crab threshold, although BAT shows no outburst there. That class of the audit is therefore
not secure in every case, and the paper says so.

`results/confusion/jemx_gs1354_summary.json`, cited in the notes since 2026-11-25 but never committed, was regenerated on
2026-11-29 by repeating the public JEM-X request (`results/confusion/jemx_request.py`, then `jemx_summary.py`). The values
agree with those in the paper (−0.0020 ± 0.0004 at GS 1354−64, largest neighbouring pixel 0.0015, exposure 14.6 ks, 0.2347 at
MAXI J1348−630).
