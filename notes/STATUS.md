# STATUS (kept current by the pilot agent)

Last update: 2026-11-28. Branch: `research-plan` (from `main` at ba38f87; `main` already held the 22 Nov analysis as one commit, "progress", made by the researcher on 24 Nov).
Policy: Claude runs the project and drafts the paper; the researcher edits later. Authorship and the AI-use statement are placeholders in paper/main.tex.

## Where this project is (plain-language summary, 2026-11-29, after the extended test)

**About 95% done** (29 Nov night: every review item the assistant can do is done; what remains is the author's and the mentor's read and the submission steps). The paper (`paper/main.pdf`, 22 pages) now contains a second, larger test whose plan was frozen by a public GitHub push before it was run.

- **Result of the extended test (18 black-hole systems, periods 0.1–6.5 days):** still no detected increase of decay time with orbital period: slope 0.13 (95% range −0.12 to 0.37). Steep slopes (2/3 or more), which simple theory gives, are now very unlikely (1 in 10 000). The King & Ritter "rise then plateau" shape: plateau 39 d (predicted 40 d), slope below one day 0.22 (−0.14 to 0.57), not detected.
- **Neutron stars (7 systems, comparison only):** slope 0.35 (0.17 to 0.52), positive, but it depends on one unusual system (GRO J1744−28). Black holes and neutron stars together: 0.22 (0.05 to 0.39). A hint of a shallow relation, not a detection.
- **Luminosity (H3):** inconclusive. H4 not tested.
- **GS 1354−64:** now decisive (INTEGRAL image shows nothing there).
- **Honest limits:** the new test reuses the 13 old systems; only 5 are new, and they alone say little. One odd MAXI event (4U 1755−338) was set aside by hand before the test; with it the upper limit would be 0.62 instead of 0.37.
- **Needs the researcher:** read the PDF (esp. new Section 6); approve the AI-use statement; decide whether to write to Saraswati et al.; mentor read of §2, §5.5, §6; venue; by-hand ADS check.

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

## Handover note (29 Nov 2026, 18:00, written before the chat session was cleared)

Done after the section above:
- Periods of the added systems verified against the original papers (commit 0b034d1); nothing changed.
- Author block filled in: Berkh Jadamba, Independent researcher, berkh@hologemma.com.
- "Use of AI tools" paragraph: the author wrote the current wording personally (commit 0e7afac). It contains a broken sentence ("...analysis scripts, edited."). Do not rewrite this paragraph without asking the author.
- Plain-language pass on the whole paper, two parts (commits 2c64ef3, 2f9ad80). Paper is 19 pages. Build: `cd paper && tectonic main.tex`.
- Simulated peer review, 5 reviewer reports, in `notes/review_2026-11-29/` (start with `quick_summary.md`). A brief editorial synthesis is in `editorial_decision.md` (decision: major revision; 43 roadmap items, 11 major).

REVIEW FIXES: finished on 29 Nov (night). All 43 roadmap items are addressed except item 19 (needs a Zenodo deposit by the author). Item by item: `notes/review_2026-11-29/revision_log.md`; quotes and URLs behind the source checks: `notes/review_2026-11-29/source_checks.md`. Post hoc checks: `src/review_checks.py`, `review_checks2.py`, `review_checks3.py`, `confusion_audit.py`. Paper: 22 pages, compiles with `cd paper && tectonic main.tex`; abstract about 250 words; new title (no "MAXI era").
- Main result unchanged: extended test B = 0.13 (-0.12 to 0.37); P(B >= 2/3) about 1e-4 for a single power law (confirmed by grid integration), 0.015 if the 4U 1755-338 event is real.
- King & Ritter (1998) read in full. Plateau 40 d (abstract) or 40-80 d (text). New caveat, our estimate, FOR THE MENTOR: for a 10 M_sun black hole the break lies near 0.2-0.5 d, where the slope is not constrained.
- Catalogue: THREE windows flagged after the results (amendment 3): H1743-322 at MJD 60016.5 and 61279.5, 4U 1630-47 at 58687.5. Now 21 bright outbursts of 12 sources. No source in a test is affected. `src/apply_flags.py` changed labels only.
- JEM-X values regenerated and saved; push time of the freeze documented from GitHub's server log.
SHORT VERSION (30 Nov, at the author's request): `paper/letter.tex` / `paper/letter.pdf`, 4 pages, MNRAS letter format, abstract about 200 words, one figure, two tables. It carries the extended test and its caveats only; every number is copied from `paper/main.tex`. The long paper (`main.pdf`, 21 pages, Appendix A removed at the author's request) remains the full account. The author has not yet chosen between them.
LEFT FOR THE AUTHOR: (1) complete the broken sentence in the "Use of AI tools" paragraph; (2) Zenodo DOI; (3) check the Monageng et al. 2021 reference against the journal page; (4) confirm the new title; (5) H1743-322 has no BAT name in data/sample.csv (its file is IGRJ17464-3213).

Waiting on the author: own read-through; teacher's read (sections 2, 5.5, 6); venue (MNRAS has a fee; Open Journal of Astrophysics is free); whether to write to Saraswati et al.
