# Field Analysis Report

## Paper Basic Information
- **Title**: Do larger discs decay more slowly? Outburst timescales of black hole X-ray transients in the MAXI era and a statistical test against orbital period
- **Abstract length**: about 300 words (313 by raw `wc` on the LaTeX source, macros included)
- **Full text length**: about 17,200 words of raw LaTeX including tables, captions and comments (704 lines); roughly 14,000-15,000 words of prose. The compile log reports 19 pages.
- **Number of references**: 67 entries in `references.bib`; 67 distinct keys cited in `main.tex`; every cited key has an entry and every entry is cited. No `.bbl` file is present in the folder.

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | High-energy astrophysics: accretion physics of black hole low-mass X-ray binaries (transient outbursts, disc instability model with irradiation) |
| Secondary Disciplines | Astrostatistics (Bayesian regression with measurement error and intrinsic scatter, small-sample model comparison, planned analysis); X-ray all-sky monitor data and archival catalogue construction (MAXI/GSC, Swift/BAT, RXTE/ASM, Ariel V, Ginga, Vela 5B, INTEGRAL/JEM-X); research transparency and reproducibility (analysis-plan freezing, AI-assisted workflow) |
| Research Paradigm | Quantitative Research (observational, archival) |
| Methodology Type | Statistical Modeling (Bayesian linear and saturating regression, hierarchical model, power simulation, injection-recovery validation) combined with a Comparative Study against two published samples; the main result is a null result with upper limits |
| Target Journal Tier | `criteria_binding_unavailable`. Field-general observation: a complete, single-author, catalogue-plus-hypothesis-test paper with a null result on a small sample (18 systems), at the level of a regular research article in a peer-reviewed astrophysics journal; its weight rests on the upper limits, the method-reproducibility findings and one source-misidentification claim, not on a detection. |
| Paper Maturity | Pre-submission, with open items. Rationale: all sections, 6 figures, 6 tables, acknowledgements, data-availability statement and a resolved bibliography are present, and the source header marks it "revision 3". Open items: the header comment calls authorship and the AI-use statement placeholders; the AI-use paragraph has an incomplete sentence; "Accepted/Received" dates are template text. |

## Target Journal
`criteria_binding_unavailable`

## Coverage

| Part | Status |
|------|--------|
| Source header comments (lines 1-7) | read |
| Abstract and keywords | read |
| §1 Introduction | read |
| §2 The expected slope | read |
| §3 Data and sample (§3.1-§3.4) | read |
| §4 Methods (§4.1-§4.5) | read |
| §5 Results (§5.1-§5.9) | read |
| §6 An extended test with a public freeze (§6.1-§6.5) | read |
| §7 Discussion (§7.1-§7.5) | read |
| §8 Conclusions | read |
| Acknowledgements, AI-use, funding and ethics statements, Data Availability | read |
| Table 1 (sample, 13 systems) | read |
| Table 2 (catalogue, 24 bright outbursts) | read |
| Table 3 (validation agreement) | read |
| Table 4 (first-test model comparison and variants) | read |
| Table 5 (added outbursts) | read |
| Table 6 (extended-test results) | read |
| Fig. 1 `figures/fig1_lightcurves.pdf` | read (the PDF itself was viewed) |
| Fig. 2 `figures/fig2_validation.pdf` | read (the PDF itself was viewed) |
| Fig. 3 `figures/fig3_tau_porb.pdf` | read (the PDF itself was viewed) |
| Fig. 4 `figures/fig4_shapes.pdf` | read (the PDF itself was viewed) |
| Fig. 5 `figures/fig5_decay_fits.pdf` | not read (the PDF was not opened; I viewed the sibling `fig5_decay_fits.png`, same timestamp to the minute) |
| Fig. 6 `figures/fig6_extended.pdf` | not read (the PDF was not opened; I viewed the sibling `fig6_extended.png`, same timestamp to the minute) |
| Embedded images other than the six figures | none |
| Appendices | none |
| Supplementary material inside the manuscript | none |
| Bibliography (`references.bib`, 67 entries) | not read (keys were counted and matched to citations; entry contents were not read and no reference was checked against ADS or Crossref) |
| Compiled `main.pdf` (19 pages) | not read (review was made from `main.tex`; typeset layout, table fit and float placement were not viewed) |
| External data release (GitHub repository, commit `a3f88ab`, analysis plan, amendment, override file) | not read (not supplied with the manuscript; the repository was not opened) |

Parts not read, and what is requested:

- **Fig. 5 and Fig. 6 PDFs.** I viewed PNG files of the same name and timestamp, not the PDFs that the manuscript includes. The PNG and PDF are probably identical, but I did not confirm it. Please confirm that the PNGs match the PDFs, or ask for these two PDFs to be opened before the reviewers rely on them. Card items that touch these figures are marked `[unverified]`.
- **Bibliography contents.** Only the keys were matched. Reviewers who check citation accuracy need the `.bib` contents (or a compiled reference list) read in full; please confirm they should open `paper/references.bib`.
- **Compiled PDF.** Please confirm whether reviewers should also view `paper/main.pdf` for layout matters (abstract length as typeset, table widths, figure legibility at print size).
- **Data release.** The manuscript relies on a public repository and a dated commit for its "public freeze" claim. These were not supplied and were not checked. If the panel is to assess that claim, please supply the plan files and the commit record, or authorise a reviewer to open the repository.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior scientific editor in high-energy astrophysics with a research background in accretion on to compact objects and long experience handling observational papers on X-ray binaries, including catalogue papers and papers that report null results and upper limits. Field-general configuration; no journal or venue is bound.
**Review Focus**:
  1. Check whether the stated novelty (the first formal test of the decay-time-period relation with measurement errors, intrinsic scatter, model comparison and a power estimate on a sample including post-2016 outbursts) is supported by the description of prior work, and whether the "we have found no published study" statement is adequately backed [§1, paragraphs 3-4].
  2. Check whether the paper has one clear main contribution or several loosely joined ones (catalogue, null test, extended test, neutron-star comparison, luminosity test, method-reproducibility findings, source-confusion claim), and whether the abstract, the conclusions list and the title give them the same weight [Abstract; §8 items 1-7; title].
  3. Check whether the writing register fits a specialist research article: each section and subsection opens with a plain-language summary and definitions of basic terms (light curve, orbital period, prior, posterior, power). Check whether this helps or duplicates, and whether the length is proportionate to the result [§1 paragraph 1; §2 paragraph 1; §3 opening; §4.4 opening; §5 opening; 19 pages per compile log, `[unverified]` as typeset].
  4. Check whether the abstract's length and structure meet the limits of whichever venue is later confirmed, and whether it states the main result and its limits in the same proportion as the body [Abstract; §7.5].
  5. Check the completeness and consistency of the declarations: the AI-use paragraph (one sentence appears incomplete), the source-header comment that calls authorship and the AI-use statement placeholders, the single-author byline, and the funding, ethics and data-availability statements [source lines 1-2; author block lines 24-30; Acknowledgements, "Use of AI tools"; Data Availability].
  6. Check whether the strength of the conclusions as worded matches the evidence the paper itself reports as limited (18 systems, 13 analysed twice, only the second plan verifiably fixed) [§8 closing paragraph; §7.5; Abstract].
**Will particularly care about**: Whether a null result on 18 systems is framed as a useful upper limit with honest scope, and whether a reader in the field would see one coherent paper or material for two (a catalogue-and-methods paper and a hypothesis test).
**Possible blind spots**: Will not re-derive the statistics or the disc-theory scalings, and will not check instrument-level details of the confusion claim. May underweight the value of the transparency record (deviation log, plan amendment) because it lengthens the paper.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Astrostatistician specialising in Bayesian regression with heteroscedastic measurement errors and intrinsic scatter in small astronomical samples (Kelly-type linear models, hierarchical models with random system effects, MCMC diagnostics), with a particular interest in inference from null results: power, upper limits, prior sensitivity, and the handling of researcher degrees of freedom in planned versus post hoc analyses.
**Review Focus**:
  1. Check whether the regression model, the per-system averaging and its error formula (sigma_k^2 = sum sigma_jk^2 / n_k^2), the flat priors and their bounds, and the decision rule (95 per cent interval above zero, stated as equivalent to P(B>0) > 0.975) are specified completely and are mutually consistent [§4.4 "Model", Eq. 3].
  2. Check how the per-outburst uncertainties are built and whether they are valid inputs to the likelihood: the Monte Carlo ranges that do not contain the measured value (stated for 6 of 24 outbursts), the use of half the 16-84 per cent width with a 0.02 dex floor, and the method term of 0.19 dex chosen from comparisons with N = 5 to 9 [§4.2; Table 2, e.g. rows GRS 1716-249 and GX 339-4 at MJD 60560.5; Table 3; §5.2].
  3. Check whether the posterior tail probabilities quoted for steep slopes (0.006, 0.001, 10^-4) are supported by the stated chain lengths and effective sample sizes, and whether they are conditional on the single power-law model and the prior range in a way the text makes clear [§5.3 paragraph 2 (about 4600 effective samples); §5.4 paragraph 3; §6.3; Abstract].
  4. Check the model-comparison evidence: the use of AIC, AICc and BIC at N = 13 and N = 18, the two leave-one-system-out scores and the stated dependence on one system, the behaviour of the free-break model (break at the edge of its range), and whether the statement that the models "cannot be told apart" follows from the reported values, including the extended-test AIC values [§5.3 paragraph 3; Table 4 upper part; §5.5; §6.3 paragraph 1].
  5. Check the power analyses: the assumed intrinsic scatter (0.23 and 0.24 dex) and where it comes from, the number of simulations (200), the quoted false-positive rate, and whether power computed after the result is distinguished from power computed before it [§4.4 "Power"; §5.3 paragraph 1; §5.5 "Third"; §6.2].
  6. Check the planned-versus-post-hoc accounting: what was fixed before each test, the four stated reasons the first plan is not called pre-registered, the two clarifications added after the fingerprint, the flag changed after the first results, the three choices in the extended test made with partial knowledge, and the hand-removed 4U 1755-338 event that moves the upper limit from 0.37 to 0.62 [§4.4 "Plan" and "Implementation clarifications"; §4.5; §6 opening; §6.1 "MAXI era"; §6.3 paragraph 2; Table 6; §7.5 "Independence" and "Status of the analysis plans"].
  7. Check the hierarchical model and what its variance components can support: the sigma_sys posterior at the prior boundary, the dependence on GX 339-4, and whether the wording of the within-system versus between-system claim in the conclusions matches that evidence [§4.4 check (viii); §5.6; §8 item 5].
  8. Check internal numerical consistency between text and tables, for example the fixed-break slope for the first test given in §5.5 and Table 4 against the "First test alone" row of Table 6, and the system and outburst counts across sections [§5.5 "First"; Table 4 last block; Table 6 row 2; §3.3 (19 sources with a window) against §5.1 (17 sources); §6.2 (18 systems, 32 outbursts)].
  9. Check the neutron-star and joint fits: the dependence on single systems, the disagreement between the rank test and the regression, and whether the "hint" wording is proportionate [§6.4; Table 6 lower block; Fig. 6b `[unverified]`].
**Will particularly care about**: Whether the upper limit on the slope is a robust inferential statement or one of many reasonable answers, given the number of analyst choices that the paper itself documents; and whether the uncertainty model for two-point timescales is adequate when the estimator is discontinuous.
**Possible blind spots**: May treat the theoretical slopes as fixed targets without asking whether the disc physics justifies them, and may not recognise instrument-specific systematics (band, cadence, confusion) that are not expressed as error terms.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Senior researcher in accretion-disc theory and observation for low-mass X-ray binaries, specialising in the disc instability model with irradiation and winds (viscous decay timescales, alpha determinations from outburst light curves, exponential-to-linear decay transitions), with working knowledge of the dynamical parameters and outburst histories of the Galactic black hole transients.
**Review Focus**:
  1. Check the derivation of the expected slopes (2/3, 5/6, 1/3), the temperature and viscosity scalings each case assumes, the attribution of the R^(5/4) scaling and the 40 d normalisation to the cited paper, the luminosity-dependent variant (2/3 - s/4), and the stated mass dependence (M^(2/3) in the edge-pinned case) [§2, Eq. 1 and the three bullet cases; §2 final two paragraphs] `[unverified]` (the algebra was read but not re-derived).
  2. Check whether the description of the saturating prediction (rise up to about a day, plateau near 40 d, linear decay above) matches the cited source, and whether the test of that form (fixed and free break, plateau level) is the right operationalisation of it [§1 paragraph 3; §5.5; §6.3; §7.1 paragraph 2].
  3. Check whether a 10-90 per cent two-point e-folding time in a fixed 2-10 keV band is an adequate proxy for the viscous decay time the theory describes, given the reported shape ratios, the model-fit preferences, state transitions, and the inclusion of hard-state-only ("failed") outbursts [§4.1; §5.8; §5.9; Fig. 4a; §7.1 paragraph 4; §7.5 "Selection against failed outbursts"; Fig. 5 `[unverified]`].
  4. Check the orbital periods and classifications used: the period method and status for each system, the treatment of GRS 1716-249 and Swift J1753.5-0127 as dynamical, the X-ray-dip periods of the two candidates, the exclusion of MAXI J0637-430, and the periods of the added pre-1996 systems [§3.3; Table 1 and its footnotes; Table 5 caption; §7.5 "Orbital periods"] `[unverified]` (values were not checked against the cited papers).
  5. Check whether the literature coverage of the disc-instability and decay-timescale field is complete and current, including work on alpha from light curves, wind mass loss, irradiation strength, and earlier decay-time compilations, and whether the two prior studies are characterised fairly [§1 paragraphs 2-4; §7.1 paragraph 3; §7.2] `[unverified]` (cited papers were not opened).
  6. Check whether the physical interpretation of the null result is supported: the reading that alpha or irradiation differs between systems, the role of disc mass at outburst start and quiescence time, the GX 339-4 trend with date, and the statement that the plateau level agrees with the prediction [§7.1 paragraphs 2-4; §5.6; Fig. 4b; §8 items 3 and 5].
  7. Check the luminosity test: the band-limited Eddington ratio without bolometric correction, the distances and masses used, and the phrase "the pattern goes the way that was proposed" against where that proposal is stated [§6.5; §2 final paragraphs; §7.5 "Luminosity"].
  8. Check whether the neutron-star comparison is physically like-for-like (magnetised pulsar, different band behaviour, mass scaling argument) [§6.1 "Neutron stars"; §6.4].
**Will particularly care about**: Whether the "standard model predicts slope 2/3 to 5/6" premise is a fair statement of what the irradiated disc instability model predicts for this observable, since the significance of the null result depends on it.
**Possible blind spots**: May accept the statistical machinery at face value, and may focus on physical plausibility of individual systems at the expense of the sample-level inference. Unlikely to audit the planning and deviation record.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Instrument and archive scientist for X-ray all-sky monitors, specialising in the construction and validation of transient light-curve catalogues from coded-mask and slit-camera monitors (point-spread function and source confusion, Crab normalisation across instruments and bands, background and baseline handling, cross-mission matching), and in the practical reuse of public catalogues and analysis pipelines by other groups. This is a practical-application perspective: how the data products were made, and what downstream users can safely do with them.
**Review Focus**:
  1. Check the light-curve handling: the Crab conversion factors, the 2-10 keV band against the 2-12 keV band of the literature samples, the BAT filtering, and the local baseline subtraction near the Galactic Centre [§3.1; §3.2 paragraph 2; §7.5 "Energy band and calibration"].
  2. Check the automatic window finder and the manual override file: thresholds, merging and splitting rules, re-flare labelling, and whether each manual decision is justified and reported [§3.2; §4.5 final paragraph; Fig. 1].
  3. Check the evidence chain for the claim that a published 2019 outburst of GS 1354-64 is contamination: the light-curve correlation, the BAT non-detection, the JEM-X mosaic flux and upper limit, the search for pointed observations, the aperture explanation, and the two points the manuscript states remain open (the light curve was not reproduced; a factor of about 4 in peak flux is unexplained) [§7.4 items (i)-(v) and second paragraph; §7.2; §8 item 7].
  4. Check the treatment of other confusion cases and their effect on the sample (MAXI J1631-479 and 4U 1630-47; the flagged GS 1354-64 windows; the 16 flagged windows of 55) [§5.1; §7.4 final sentences; Table 4 footnote a].
  5. Check the cross-instrument and archival measurements: the Ariel V, Ginga and Vela 5B remeasurements, their acceptance rules, the added 0.10 dex, the two values taken from a catalogue of exponential fits, and the ASM-MAXI offset of +0.16 dex [§6.1 "Black holes before 1996"; Table 5; §5.2 paragraph 2; Table 3; §7.5 "Old data" and "Mixed sample"].
  6. Check the injection-recovery test as an instrument-level validation: which sources and quiescent stretches were used, the single-exponential shape of the injections, and what the test does not cover [§4.3 item 4; §5.2 paragraph 4; Fig. 2b].
  7. Check whether the data release as described is sufficient for another group to reproduce the catalogue and the test (selected-point dates and fluxes, source table with references, override file, plan and amendment, code), and whether the "public commit before the test" statement can be confirmed from what is supplied [Data Availability; §6 opening paragraph; §7.3] `[unverified]` (the repository and commit were not opened).
  8. Stakeholder check: check who the manuscript assumes will use the catalogue and the method recommendations, who is affected by the correction claim and by the stated flux discrepancies (including the authors of the two earlier samples), whether those parties' data and methods are represented as they published them, and which classes of systems or outbursts fall outside the sample's scope by construction [§7.2; §7.3 recommendations (i)-(iii); §7.4; §7.5 "Selection against failed outbursts"; §3.3 exclusions; §6.1 "Excluded by the rules"; Acknowledgements; Data Availability].
**Will particularly care about**: Whether a correction to another group's published event is supported to the standard that such a claim needs, and whether a user of the released catalogue would know exactly which windows, flags and manual decisions produced each number.
**Possible blind spots**: May not weigh the theoretical significance of the slope values or the Bayesian inference details, and may treat instrument systematics as dominant even where the paper's reported between-outburst scatter is larger.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3), Review Focus item 8
Check: Check who the manuscript assumes will use the catalogue and the method recommendations, who is affected by the correction claim and by the stated flux discrepancies (including the authors of the two earlier samples), whether those parties' data and methods are represented as they published them, and which classes of systems or outbursts fall outside the sample's scope by construction [§7.2; §7.3 recommendations (i)-(iii); §7.4; §7.5 "Selection against failed outbursts"; §3.3 exclusions; §6.1 "Excluded by the rules"; Acknowledgements; Data Availability].
Competence basis: The card's identity is an instrument and archive scientist who builds and validates public transient catalogues and works on their reuse by other groups. That gives competence on who consumes such data products, how a correction to a published catalogue entry affects its authors and users, and which sources a flux-limited, band-limited selection includes or omits. It does not give competence on research-ethics questions about AI-assisted authorship; that check sits with Card #1, Review Focus item 5, as a declarations check.

## Review Strategy Recommendations

- **Null result with self-reported limits.** The manuscript documents its own deviations and limitations at length [§4.4 "Plan"; §4.5; §7.5]. Reviewers should test whether those disclosures are complete and whether the abstract and conclusions carry them, and should not treat disclosure as a substitute for assessment.
- **Two tests that share data.** The extended test reuses the 26 outbursts of the first [§6 opening]. Reviewer 1 should own the question of how much independent evidence the second test adds; Reviewer 2 should not count the two tests as two confirmations.
- **Sensitivity to single objects.** The manuscript reports dependence on individual systems and one hand-removed event (GRS 1716-249, MAXI J1659-152, V404 Cyg, GRO J1744-28, 4U 1755-338) [§5.4; §6.3; §6.4]. Reviewer 1 covers the statistical influence; Reviewer 2 covers whether each object physically belongs in the sample; Reviewer 3 covers whether each measurement is instrumentally sound. These three reads should be kept separate and then compared by the synthesizer.
- **Premise of the test.** The size of the result depends on what slope the model is taken to predict [§2]. Expect tension between Reviewer 2 (is the premise a fair statement of the theory, and is the observable the right proxy) and Reviewer 1 (given the premise, is the inference sound). Both findings are needed; neither settles the other.
- **Claim about a third party's published data.** §7.4 asserts a misidentified event in another group's catalogue and states two open points. Reviewer 3 owns this. The synthesizer should check that the final report states the evidential standard reached, not only whether the claim is plausible.
- **Complementarity.** Card #1 covers scope, register, length and declarations; Card #2 covers inference and the planning record; Card #3 covers theory, sample physics and literature; Card #4 covers data products, the confusion claim, reproducibility and the stakeholder check. Item 8 of Card #2 (text-table numerical consistency) and item 4 of Card #3 (period values) both touch Table 1 and Table 6 from different sides: one for arithmetic consistency, the other for astrophysical correctness.
- **Coverage gaps the reviewers inherit.** Fig. 5 and Fig. 6 were seen only as PNG renderings; the bibliography contents, the compiled PDF and the external repository were not read. No reviewer should make a finding about those parts until a readable copy has been opened; statements that depend on them are marked `[unverified]` in the cards.
- **Language.** The manuscript is in English; the review should be in English.
- **Fixed fifth seat.** The Devil's Advocate seat is fixed and is not configured here.
