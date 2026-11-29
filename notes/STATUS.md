# STATUS (kept current by the pilot agent)

Last update: 2026-11-28. Branch: `research-plan` (from `main` at ba38f87; `main` already held the 22 Nov analysis as one commit, "progress", made by the researcher on 24 Nov).
Policy: Claude runs the project and drafts the paper; the researcher edits later. Authorship and the AI-use statement are placeholders in paper/main.tex.

## Where this project is (plain-language summary, 2026-11-28, end of session)

**About 90% done.** The paper (`paper/main.tex`, revision 3) is a complete draft with final abstract, discussion, limitations and data statement. Only two placeholders remain: `[AUTHORS — TBD]` and `[AI-USE STATEMENT — TBD]`.

- **Finished:** everything listed below, plus (28 Nov) a referee-style read; a check that each cited paper says what we claim; 14 extra robustness checks; a direct look at the form King & Ritter actually predicted (rise up to about a day, then flat); a new figure for the decay fits; corrected Table 1.
- **Main message now:** no increase of decay time with orbital period is detected (slope 0.17, range −0.17 to 0.52). A steep increase over the whole period range is unlikely. But the predicted "rise then plateau" shape is neither supported nor ruled out: the plateau we find (36 d) matches the predicted 40 d, and the 8 short-period systems are too few to test the rise.
- **Not done:** the LaTeX has never been compiled (no TeX on this Mac; paste into Overleaf with the MNRAS template). Luminosity analyses (H3, H4) are out of scope of this paper and stated as such.
- **Choices made without the researcher (please review):**
  1. Saraswati et al. were not contacted; the paper says "most likely contamination" and states the limits.
  2. Venue assumed MNRAS (full paper). A shorter note would need cutting.
  3. No bolometric correction adopted; H3/H4 dropped from this paper and listed under limitations.
  4. MAXI on-demand 2–12 keV not run; replaced by a 2–20, 2–4, 4–10 keV and BAT check.
  5. Table inputs left as analysed (XTE J1650−500 period 0.8% low; effect nil); only a text label for Swift J1753.5−0127 was corrected.
  6. Title changed to a question; conflict-of-interest and author-contribution lines removed (they belong to the authorship decision).
- **Needs the researcher:** (1) authorship and AI-use statement; (2) compile on Overleaf and read the PDF; (3) by-hand ADS citation check (two clicks, see notes/novelty.md); (4) decide whether to write to Saraswati et al. before submission; (5) mentor read, especially §2 (expected slopes) and §5.5; (6) venue.

## Update 2026-11-29 (later): weakness-patching phase

1. **Sample size.** Extended sample built: 18 black-hole systems / 32 outbursts (13 old + A0620−00, GS 2000+25, GS 1124−68, V404 Cyg, A1524−62), periods 0.10–6.5 d; four old outbursts remeasured from Ariel V / Ginga / Vela 5B archival light curves with our own code (`src/archival.py`). Neutron-star comparison sample: 8 systems. Tables: `data/extended_outbursts.csv`, `data/extended_periods.csv`.
2. **Frozen plan.** `results/analysis_plan_extended_v1.md` + one-page summary `notes/extended_plan_summary.md`. The user said to proceed without waiting; order kept: power simulation → plan → push (public timestamp) → test.
3. **H3/H4.** `data/luminosity_params.csv`; H3 planned as exploratory without bolometric correction; H4 not testable.
4. **GS 1354−64.** Decisive: INTEGRAL/JEM-X image shows nothing at its position (< 0.05 Crab) during the claimed 1.9 Crab outburst; no pointed observations were triggered; paper says "is contamination". Details: notes/confusion_check.md.
5. **Novelty.** Second search (citers of six key papers, 1200+ works): no formal decay-time vs period test found. notes/novelty.md.

## Update 2026-11-29: PDF built, citations fully checked

- `paper/main.pdf` compiles with tectonic (`cd paper && tectonic main.tex`): 14 pages, no undefined references, no overfull boxes; all pages inspected.
- Author details are three macros at the top of `paper/main.tex` (`\firstauthor`, `\firstaffil`, `\firstemail`), still to be filled in.
- `[AI-USE STATEMENT --- TBD]` is still in the paper; a suggested statement for the author to approve is in `paper/notes.md`.
- All 51 references verified (50 on Crossref/DataCite by DOI, Shakura & Sunyaev 1973 from the ADS scan); table in `paper/notes.md`.
- King & Ritter (1998) read in full (ADS scan): their eq. 34 is τ ≈ 40 R_11^{5/4} d, i.e. the 5/6 slope is theirs; §2 corrected.
- Still open: author name/affiliation/email; approval of the AI-use statement; mentor/teacher read; whether to write to Saraswati et al.; venue.

## Main result (unchanged)
H1: slope B = 0.17, 95% interval [−0.17, 0.52], 13 systems / 26 outbursts. H1 not supported. Power 0.84 for B = 0.5, 0.39 for B = 0.3.

## Done on 2026-11-25
1. **Hash mismatches explained** (results/analysis_plan_amendment_1.md). All three recorded hashes reproduced exactly:
   plan = current file minus the appended "Implementation clarifications"; windows file = minus one flag line (GS 1354−64 MJD 58560);
   sample.csv = LF line endings + two rows' text fields. Re-run on the fingerprinted inputs: primary H1 files byte-identical; only the
   "+ re-flares" row changes (B = 0.05 [−0.36, 0.47] before the flag, 0.17 [−0.18, 0.51] after). Clarifications undone: B = 0.15–0.18.
   Not verifiable: timestamps are local; test script was outside the fingerprint and edited after the first run; first-run output not kept.
   The paper says "written before the test, not pre-registered".
2. **References**: all entries checked against Crossref; 3 titles corrected; 3 entries added (Tominaga2020, Orosz2004, Newville2014).
3. **T1.1 novelty** (notes/novelty.md): no blocking paper found via OpenAlex / Semantic Scholar / INSPIRE / arXiv. ADS could not be queried, so the by-hand ADS check stays open.
4. **T2.2** src/plot_lightcurves.py → results/lightcurves/ (24 sources + overview).
5. **T3.3** src/fit_decay.py (lmfit then emcee, 16000 steps) → results/decay_fits.csv, decay_fits_summary.md, decay_fits/*.png; src/fit_decay_porb.py → results/decay_fits_porb.json. Broken model preferred for 17 of 24 (2016–2026). Exploratory.
6. **Confusion claim re-checked** (notes/confusion_check.md): strong but inferential; paper now says "most likely contamination".
7. **Literature periods checked** (notes/porb_check.md): XTE J1650−500 is 0.8% low; input table not changed; refit gives B = 0.17 [−0.16, 0.51].
8. **Number audit** (paper/notes.md, src/audit_numbers.py → results/paper_numbers.json): all numbers traced; 5 rounding errors in Table 2 fixed.
9. **paper/main.tex revision 2**: new title, placeholders, plan paragraph, both re-flare values, new checks in Table 4, §5.8 decay fits, expanded limitations, softened claims.

## Not done / open
- T2.4 MAXI on-demand 2–12 keV light curves (manual web tool) — needs the researcher.
- T1.1 by-hand ADS citation check — needs the researcher (or an ADS API token).
- T3.4 peak L/L_Edd, T3.5 hardness transitions, H3, H4 — not started; need a choice of bolometric correction and distances/masses.
- T3.8 cannot be met retroactively (see amendment).
- main.tex has **not been compiled**: no LaTeX on this machine. Static checks pass (braces, \begin/\end, all \cite keys in the .bib, all \ref labels defined).
- Figures in paper/figures/ are unchanged from 22 Nov (no figure for §5.8 yet).
- Cited papers were checked at metadata/abstract level only, not read in full.

## Questions for the researcher
1. Authorship and AI-use statement (placeholders in main.tex).
2. Whether to write to Saraswati et al. about the GS 1354−64 event before submission.
3. Whether to correct the XTE J1650−500 period in data/literature_porb.csv (changes nothing material) and cite original period papers in Table 1.
4. Venue: full MNRAS paper vs short note, given a null result with 13 systems and a non-registered plan.

## How to rerun
`.venv/bin/python -m src.audit_numbers` (light). Heavy, one at a time under `nice`:
`python -m src.amendment_checks`, `python -m src.plot_lightcurves`, `python -m src.fit_decay --steps 16000` (about 30–60 min on a loaded machine), `python -m src.fit_decay_porb`.
