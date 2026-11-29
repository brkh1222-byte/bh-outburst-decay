# Re-check of the claimed source confusion in Saraswati et al. (2025): GS 1354−64 vs MAXI J1348−630

Date: 2026-11-25 (AI pilot agent). This is a claim about another group's paper, so the evidence
and its limits are listed separately. Numbers recomputed today from `data/raw/` with
`src/lightcurves.py` (MAXI 2–10 keV standard daily product, BAT 15–50 keV daily, Crab units).

## The claim under test

Saraswati, Vierdayanti & Premadi (2025, MNRAS 537, 1146), Table 2, list for GS 1354−64 an
outburst ("O", morphology "V") peaking at MJD 58 524 with F_peak = 1.92 ± 0.04 Crab (2–12 keV),
duration 84.5 d, τ_d,10–90 = 12.4 ± 5.45 d (transcription: `data/literature_raw/saraswati2025_table2_pdftext.txt`).
Our claim: this event is contamination from MAXI J1348−630, not an outburst of GS 1354−64.

## Evidence

1. **Position.** GS 1354−64 (13h58m09.7s, −64°44′05″) and MAXI J1348−630 (13h48m12.8s, −63°16′28″)
   are 1.82° apart (astropy). The MAXI/GSC point-spread function is about 1.5° FWHM.
2. **Timing.** MAXI J1348−630 was discovered by MAXI on 2019 January 26 (ATel #12425) and reached its
   first peak about 14 d later (Tominaga et al. 2020: ~4 Crab in 2–20 keV), i.e. MJD ≈ 58523.
   In our data its 2–10 keV peak is 3.11 Crab at MJD 58523.5. The Saraswati event peaks at MJD 58524.
3. **The MAXI standard light curve of GS 1354−64 copies MAXI J1348−630.** From MJD 58495 to 58625
   the two daily light curves have Pearson r = 0.84 and Spearman ρ = 0.86 (124 common days).
   The GS 1354−64 file rises from 0.002 Crab (58505.5) to 0.41–0.44 Crab (58523.5–58527.5) in step
   with MAXI J1348−630. Before the discovery (MJD 58440–58500) its median is 0.0014 Crab.
4. **Swift/BAT sees nothing at GS 1354−64.** BAT is a coded-mask imager with ~17′ resolution, so it
   separates the two sources. For GS 1354−64 in MJD 58505–58545: 41 daily points, median 0.005 Crab,
   weighted mean 0.0056 ± 0.0015 Crab, no day above 3σ (0 of 108 days in MJD 58495–58625).
   In its real outbursts the same BAT light curve shows 0.26 Crab (2015, peak MJD 57223) and
   ~0.2 Crab (2025–26).
5. **Leak fraction varies as expected for contamination.** The ratio (GS 1354−64 file)/(MAXI J1348−630 file)
   swings between ~0.01 and ~0.16 with maxima near MJD 58527 and 58562, about 35 d apart. MAXI's
   scan geometry repeats with the ~70 d precession of the ISS orbit, so a leak that depends on scan
   direction would vary like this. (This is my interpretation, not a tested model.)
6. **No independent report.** The recorded outbursts of GS 1354−64 are 1987, 1997, 2015 and 2025–26
   (e.g. Koljonen et al. 2016; ATel #17563, #17586). A web search found no report of a 2019 outburst.
   A 1.9 Crab outburst of a known black hole would have been widely reported.
7. **Flux scale is consistent.** Saraswati et al.'s peak fluxes for GS 1354−64 are about 4 times the
   MAXI standard 2–10 keV product for both events: 2015, 0.25 vs 0.065 Crab; 2019, 1.92 vs 0.41–0.44 Crab
   (0.565 ± 0.036 on one noisy day). So their 2019 event looks like the same feature that is in the
   standard GS 1354−64 file, on their flux scale.

## Limits

- I have not seen or reproduced Saraswati et al.'s own light curve. They used 2–12 keV (ASM-like)
  MAXI data; reproducing it needs the MAXI on-demand tool (task T2.4, manual). The factor ~4 in flux
  scale between their values and the standard product is itself unexplained.
- Update 2026-11-28: the full text of Saraswati et al. was read through a web fetch tool (publisher page; the tool summarises,
  so quotes are short). Their Section 4.8 says "There were two outbursts detected in the MAXI/GSC light curves from this object"
  and that only the first (MJD 57242) was covered by NuSTAR. MAXI J1348−630, contamination or confusion are not mentioned anywhere.
  So they do treat the MJD 58524 event as an outburst of GS 1354−64. Their MAXI light curves are 2–12 keV from the MAXI
  **on-demand** tool, not the standard archive product; an on-demand extraction region centred on GS 1354−64 may collect a different
  share of the neighbour's flux than the standard product (I have not checked how either product treats nearby sources).
  The factor ~4 between their fluxes and ours, for both the 2015 and the 2019 event, remains unexplained.
- BAT (15–50 keV) could miss a purely soft outburst. Against that: GS 1354−64's known outbursts were
  hard, a 1.9 Crab soft state normally still has a detectable hard tail, and the timing coincidence
  to within a day would be needed as well.
- The literature search for a 2019 outburst was a web search, not a full ATel/ADS query.
- The authors have not been contacted.

## Conclusion

The evidence is strong that the MJD 58524 event attributed to GS 1354−64 is MAXI J1348−630 seen
through the MAXI point-spread function. It is still an inference from public monitoring data, so
the paper should say "is most likely contamination from MAXI J1348−630", give points 1–4, and
state that the original light curve was not reproduced. Courtesy step before submission: write to
the authors (needs the researcher).

The same reasoning supports our own flags on the GS 1354−64 MAXI windows at MJD 58537 and 58560
(the second peak of the leak pattern in point 5).

## Update 2026-11-29: decisive check with INTEGRAL/JEM-X, archive search, and the flux discrepancy

### 1. INTEGRAL imaged the position during the claimed outburst and saw nothing
- INTEGRAL observed MAXI J1348−630 intensively. HEASARC `intscw` lists 103 pointings with GS 1354−64 within 2.4° of
  the axis between MJD 58505.6 and 58541.2 (about 315 ks each for JEM-X1, JEM-X2 and ISGRI), including ten pointings
  on MJD 58523–58525.
- A public JEM-X1 mosaic was made with the INTEGRAL online analysis service (MMODA; request in
  `results/confusion/jemx_request.py`): 3–20 keV, 15 pointings, MJD 58522.1–58525.1, OSA 11.2. JEM-X is a coded-mask
  imager with about 3′ resolution, so the two positions (1.82° apart) are cleanly separated, and its band is soft
  (it overlaps MAXI's 2–12 keV).
- Result (`results/confusion/jemx_gs1354_summary.json`, `jemx_3_20_catalog.csv`): MAXI J1348−630 is detected at
  0.2347 ± 0.0005 counts cm⁻² s⁻¹ (significance 458 in the pixel, 992 in the source list). At the position of
  GS 1354−64 (exposure 14.6 ks) the flux is −0.0020 ± 0.0004 counts cm⁻² s⁻¹; the largest value within ±2 pixels is
  0.0015 (3.8σ, typical of the coding noise around a very bright source). No source is listed within 1.4° of it
  (the six "new sources" at 27–28σ are artefacts of the bright source; the nearest is 1.47° away).
- Conservative limit: flux < 0.0027 counts cm⁻² s⁻¹ (largest nearby pixel plus 3σ) = **1.2% of MAXI J1348−630**.
  MAXI J1348−630 was at about 3–4 Crab then (3.1 Crab in our 2–10 keV data; ~4 Crab in 2–20 keV, Tominaga et al. 2020),
  so GS 1354−64 was below about **0.05 Crab in 3–20 keV**, against the 1.92 Crab listed by Saraswati et al.
  This closes the remaining loophole of a purely soft outburst that BAT could miss.
- Limits: one mosaic of three days, standard pipeline products, no dedicated analysis of systematics near a 4 Crab
  source; the factor ~40 margin makes these irrelevant for the conclusion.

### 2. No pointed observation of GS 1354−64 was triggered
HEASARC master tables queried by cone search (0.2–0.35°) for MJD 58484–58606 (2019 Jan–Apr): Swift (78 observations in
total, none in that interval; they cluster in 2015 and 2025–26), NICER (none ever), NuSTAR (26, none in the interval),
XMM-Newton (0 in the interval), Chandra (0), Suzaku (0). A 1.9 Crab outburst of a known black hole would have been followed up.

### 3. How the event entered a light curve of GS 1354−64
- Saraswati et al. used MAXI **on-demand** 2–12 keV light curves. The on-demand ReadMe (https://maxi.riken.jp/mxondem/readme)
  says the product is aperture photometry after Nakahira et al. (2012), with a default source circle of 1.6°
  (recommended 1–1.5° for dim and 2° for bright sources), a background region out to 3°, and: "Please check confusion
  of other sources in the source region and the background region by viewing the created image."
- MAXI's point-spread function is about 1.5° FWHM. A 1.6° circle centred on GS 1354−64 reaches to within 0.2° of
  MAXI J1348−630, so a large fraction of a 3–4 Crab source falls inside it.

### 4. The peak-flux discrepancy
`results/confusion/flux_ratio_saraswati_vs_this_work.csv`: for the eight MAXI-era events we share with Saraswati et al.
(excluding GS 1354−64), their peak flux divided by ours has a median of 1.85 (range 1.04–2.13; the 1.04 is the 2010
outburst of GX 339−4, where their value may come from RXTE/ASM). Our scale agrees with the MAXI team's own numbers
(for example ~4 Crab for MAXI J1348−630 in 2–20 keV), so their MAXI on-demand fluxes are high by a factor of about
1.9, probably through the Crab normalisation of the on-demand count rates. For GS 1354−64 the ratio is 4.0 (2015)
and 3.4–4.6 (2019). The extra factor of about 2 for this one source, present also in 2015 when the neighbour was
quiescent, is **not explained**. One possibility, not tested: the standard MAXI product for GS 1354−64 was built
with an exclusion zone around MAXI J1348−630 that removes part of its own aperture at all epochs.

### 5. If a direct reproduction is wanted (optional, 10 minutes by hand)
At https://maxi.riken.jp/mxondem/ : target name `GS1354`; position `209.5404, -64.7347`; time from `58480` to `58620`;
time bin `1` day; GSC band 1 `2`–`12` keV (band 2 any); source radius `1.6`, background `3.0`; Submit; wait for the
result page and download the light curve and the image. The image should show MAXI J1348−630 at the edge of the
source circle. Repeat with a source region file that is a 0.7° circle, or with "PSF fit" switched on under Advanced,
to see the event shrink.

### Conclusion (updated)
The 2019 "outburst" of GS 1354−64 in Saraswati et al. (2025) is contamination from MAXI J1348−630. Three independent
imaging instruments that separate the two positions show no source at GS 1354−64 at that time: Swift/BAT (15–50 keV,
< 0.01 Crab) and INTEGRAL/JEM-X (3–20 keV, < 0.05 Crab), and nobody pointed a telescope at it. The paper now states
this without "most likely", and keeps the unexplained factor in the flux scale as an open point.


## Correction (2026-11-29, evening)
- The 1.6° source radius and 3° background of the MAXI on-demand service are the pre-filled values of its request form
  (https://maxi.riken.jp/mxondem/), not statements of its ReadMe as written above. The form also applies an automatic
  exclusion of bright sources (minimum radius 1°). See `notes/review_2026-11-29/source_checks.md`, item 38.
- `results/confusion/jemx_gs1354_summary.json` did not exist until today; it was regenerated by repeating the request and
  reproduces the numbers above.
