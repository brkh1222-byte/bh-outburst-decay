# Source checks for the remaining "check against a source" items (2026-11-29)

Done by a helper agent while the author edits `paper/main.tex`. Nothing in `paper/`, `src/`, `data/` or `results/` was changed.
Item numbers are those of `editorial_decision.md`. Paper text is quoted, not cited by line number, because the file is being edited.

How the sources were read: arXiv e-print TeX sources (full text), Crossref API (DOI metadata), OpenAlex API (abstracts),
the live MAXI and Swift/BAT web pages, the Internet Archive (older copies of the MAXI on-demand form), and a summarising
fetch tool for two ATels and the OUP page of Saraswati et al. **NASA ADS could not be read** (the abstract page returns
an empty body without JavaScript). The OUP site refuses direct download (HTTP 403).

Three findings go beyond what the reviewers asked. They are marked **NEW** and listed first.

## New findings (please read before the items)

1. **NEW (item 31): the Table 2 row "4U 1630−47, peak MJD 58687.5, 0.16 Crab" is very probably a re-brightening of
   MAXI J1631−479, not an outburst of 4U 1630−47.** A pointed, imaging instrument (Swift/XRT) saw MAXI J1631−479
   return to a soft state at 37–50 × 10⁻¹⁰ erg cm⁻² s⁻¹ on MJD 58678–58705, and the two MAXI files carry the
   flux ratio of the MAXI J1631−479 outburst in that window, not the ratio seen in every real 4U 1630−47 outburst.
   Details under item 31.
2. **NEW (items 10/31): the audit sentence "The brighter light curve is probably that of the active source" has a
   counter-example in our own data.** During the NuSTAR-confirmed outburst of MAXI J1631−479 the standard MAXI file
   of 4U 1630−47 reads 2.0 Crab and the file of MAXI J1631−479 itself reads 1.4 Crab on the same day (MJD 58490.5).
   The argument for the 2026 H1743−322 / MAXI J1750−327 event leans on that sentence.
3. **NEW (items 33/38): two provenance gaps.** (a) `results/confusion/jemx_gs1354_summary.json`, named in
   `paper/notes.md` (audit row for §7.4) and in `notes/confusion_check.md` as the source of the JEM-X numbers, **does
   not exist** in the repository and was never committed (`git log --all` shows only `jemx_request.py`,
   `jemx_3_20_catalog.csv`, `flux_ratio_saraswati_vs_this_work.csv`); `*.fits` is git-ignored. The numbers
   0.2347 ± 0.0005, −0.0020 ± 0.0004, 0.0015, 14.6 ks are therefore not traceable to a file. (b) The default radius of
   1.6° is **not** in the on-demand ReadMe, as `notes/confusion_check.md` says; it is the pre-filled value of the
   request form. The same form applies an "Auto bright-source exclusion" with a "minimum exclusion radius" of 1.0°,
   which the paper's explanation of the GS 1354−64 event does not mention.

---

## Item 17 (EIC W9): novelty statement; did the cited compilations test decay time against period?

**(a) Verified**

| Paper | Read | Decay time vs orbital period? |
|---|---|---|
| Yan & Yu 2015 | full text, arXiv:1408.5146v2 TeX source | **Yes, tested; null.** Results: rise–period Spearman "0.51, 0.63, and 0.29 at a significance of 3.15σ, 3.99σ, and 1.45σ ... but no correlation between the e-folding decay timescale and the orbital period was found." Discussion: "We have checked for this but did not find a positive correlation between orbital period and e-folding decay timescale for the data where τ_decay is below 40 days." **No coefficient, p-value or figure is given for the decay relation** (their Fig. 8 is rise time only). |
| Saraswati et al. 2025 | abstract (OpenAlex, verbatim) + body through a summarising fetch tool (OUP page, both halves) | **Statement only.** Abstract does not mention orbital period. Body (short quotes returned by the tool): "there was no decay time-scale saturation"; "it indeed increased with the orbital period (Table 2)". The tool found no coefficient, p-value, fit or figure for decay time vs period; their Fig. 9 is total radiated energy vs period. Not read from the PDF directly (HTTP 403). |
| Tetarenko et al. 2016 (WATCHDOG) | full text, arXiv:1512.00778 TeX source | **No.** The phrases "e-fold", "decay time", "decay timescale" occur once (a remark on one source). Period is tested against the mean mass-transfer rate (their §"relationship between average mass transfer rate and orbital period") and the peak luminosity (fits of log(L_bol,peak/L_Edd) against log P_orb), and used for recurrence times. |
| Chen, Shrader & Livio 1997 | full text, arXiv:astro-ph/9707138 TeX source | **No.** "orbital period"/"binary period" occur five times, none with the decay time. Their own tests: "there is no correlation between the outburst magnitude, duration and decay timescale". |
| Maheshwari et al. 2026 | abstract + full text, arXiv:2602.20988 TeX source | **No.** "orbital period", "e-fold" and "decay time" do not occur in the text. Hardness and outburst durations only. |
| Tetarenko et al. 2018 (Nature), 2018b (MNRAS) | abstracts (arXiv:1801.07203, 1807.01360) | Abstracts: α from Bayesian fits of 21 outbursts; irradiation from light curves. No period test in either abstract (bodies not read). |

URLs: https://arxiv.org/abs/1408.5146 · https://arxiv.org/abs/1512.00778 · https://arxiv.org/abs/astro-ph/9707138 ·
https://arxiv.org/abs/2602.20988 · https://doi.org/10.1093/mnras/staf042 (abstract via https://api.openalex.org/works/https://doi.org/10.1093/mnras/staf042)

**(b) Verdict.** The paper's description of the five works is correct. One sharpening is available: Yan & Yu report the
decay result in words only, with no coefficient or figure. The search is real but undescribed in the paper, and it did
not use ADS; the paper must say so.

**(c) Replacement for the sentence "We have found no published study that tests ... post-2016 outbursts."**

```latex
What this paper adds to the null result of \citet{YanYu2015} is an upper limit on the slope, with measurement errors, intrinsic scatter, a model comparison and a power estimate, on a sample that includes the outbursts after 2016. We searched for earlier tests on 2026 November 25 and 29: we scanned the titles and abstracts of the works that cite \citet{KingRitter1998}, \citet{Shahbaz1998}, \citet{Chen1997}, \citet{YanYu2015}, \citet{Saraswati2025} and \citet{Tetarenko2018a}, as listed by OpenAlex (about 1200 records, with second lists from Semantic Scholar and INSPIRE for some), and ran keyword searches of arXiv titles and abstracts. We did not search NASA ADS, and a test reported only in the body of a paper would be missed. We found no sample test of decay time against orbital period other than that of \citet{YanYu2015}, who give the result in words, without a coefficient or a figure.
```

Add after the sentence on Maheshwari et al. (or in the same paragraph):

```latex
The compilations that we use elsewhere did not test this relation either: \citet{Chen1997} list decay times for outbursts before 1996 and \citet{Tetarenko2016} relate the orbital period to the peak luminosity and the mean mass-transfer rate, but neither compares decay time with period. \citet{Tetarenko2018a,Tetarenko2018b} model the decays to derive $\alpha$ and the strength of irradiation; their abstracts report no test against period.
```

Check before pasting: "about 1200" is the sum of the OpenAlex lists in `notes/novelty.md` (335 + 88 + 2 + 117 + 93 + 592 = 1227);
state the number you prefer.

---

## Item 28 (R2 W5): attributions to Shahbaz, Charles & King (1998)

**(a) Verified** in the full TeX source of arXiv:astro-ph/9807174 (https://arxiv.org/abs/astro-ph/9807174); DOI
10.1046/j.1365-8711.1998.01991.x resolves on Crossref to MNRAS 301(2), 382–388, same title and authors. Equation
numbers below are those of the **preprint** (counted in the source); the journal version was not opened.

| Attribution in the paper | What the source says | Verdict |
|---|---|---|
| "The e-folding time of King & Ritter (1998), in the form given by Shahbaz et al. (1998)", τ ≃ R_h²/3ν | Their eq. (11): "τ = R_h²/3ν", in §2.3 "Exponential decays", with ν "the kinematic viscosity near the edge of the heating front". | Correct |
| "Tides limit this radius to a fixed fraction of the Roche lobe of the accretor (who use 80 per cent)" | "the tidal radius R_T of the disc (we use 80 per cent of the Roche lobe of the primary in the applications in this paper, but it should be noted that the fraction can vary between 70 and 90 per cent)". | Correct. See nuance below. |
| "Once the luminosity falls below the value needed to ionize the disc to its edge ... the decay becomes linear" (§1) | "If the peak observed luminosity ... is larger than the relevant value of L_crit, the initial decline of the outburst is expected to be exponential, becoming linear as the luminosity declines through L_crit. Outbursts in which L_p is less than the relevant L_crit should be entirely linear (see KR)." | Correct |
| "if the peak luminosity is too low to ionize the whole disc, R_h is set by the luminosity rather than by the orbit" (§2) and "reaches a lower peak, ionizes a smaller region, and its decay is then set by the peak luminosity" (§7.1) | Linear case, their eq. (9): "R_h(0)² = B_1 L_p / η c²", and eq. (6): "ν = B_1 L_p / 6 η t_1/2", i.e. t_1/2 = B_1 L_p / 6ην. | Correct. "starts with less mass in the disc" is our reading (their factor f, the ratio of disc mass to the maximum, enters L_p = ηc²R_hνρf); it is not stated in those words. |

**Nuance worth one clause.** Shahbaz et al. do **not** say that the hot radius of an exponential decay equals the tidal
radius. They argue that it is smaller: "R_out ≃ 1.36 R_circ ∼ 0.7 R_T", "the values of R_h(0) we find for exponential
decays should be significantly smaller than R_T", and their abstract: "For exponential decays, R_h is found to be
comparable to the circularization radius". Both radii are fixed fractions of the separation at a given mass ratio, so
the slope with period is unchanged; only the normalisation moves (0.7^{5/4} ≈ 0.64 in the King & Ritter scaling,
my arithmetic). This bears on the paper's own estimate of where the break lies.

**(b) Verdict:** all Shahbaz attributions hold. One clause should be added.

**(c)** Replace "Tides limit this radius to a fixed fraction of the Roche lobe of the accretor \citep[][who use 80 per cent]{Shahbaz1998}." with

```latex
Tides limit this radius to a fixed fraction of the Roche lobe of the accretor: \citet{Shahbaz1998} take 80 per cent, and note that the fraction can lie between 70 and 90 per cent. They also argue that the hot disc at the start of an exponential decay is smaller than this limit, about 0.7 of it. Both radii scale with the orbit in the same way, so this changes the level of the relation and not its slope.
```

Not re-checked here: King & Ritter (1998), which the author has read in full.

---

## Item 29 (R2 W6): whose proposal is H3?

**(a) Verified.** The proposal is the project's own. `PROPOSAL.md`, hypothesis table: "H3 | At short P_orb, τ_d does
not depend on peak L/L_Edd; at long P_orb it increases with it (irradiated radius R_h grows with L) | Exploratory;
check the physics with the mentor". `results/analysis_plan_extended_v1.md` repeats it: "H3 as proposed (no dependence
at short periods, positive at long periods)". No published paper is named in either file. The physics behind the
long-period half is in Shahbaz et al. (1998), verified under item 28: for a decay that is linear from the start,
R_h(0)² = B_1 L_p/ηc² and t_1/2 = B_1 L_p/6ην (preprint eqs 9 and 6), so the decay time rises with peak luminosity at
fixed viscosity. King & Ritter place such decays at long periods (author's own reading; not re-checked here).

The short-period half is **not** what §2 of the paper derives. §2 gives τ ∝ R_h L^{−1/4} for an irradiation-dominated,
fully ionized disc, a weak negative dependence. R2 is right that "no dependence" is stated nowhere before §6.5, and
that −0.06 (−0.37 to 0.32) cannot tell 0 from −0.25.

**(b) Verdict:** state the origin (our own hypothesis, written before the test), give the reason with the citation,
and correct the short-period expectation. Deleting the phrase alone would hide that the plan named a decision rule.

**(c)** Replace "The pattern goes the way that was proposed: no dependence at short periods and a positive one at long periods." with

```latex
The hypothesis was our own, written in the project proposal and in the frozen plan before the test: no dependence at short periods and a positive one at long periods. Its basis is the irradiated-disc model. Where the peak luminosity is too low to ionize the whole disc, as expected at long periods, the hot radius is set by the luminosity, $R_{\rm h}^2\propto L_{\rm pk}$, and the half-time of the linear decay is proportional to $L_{\rm pk}/\nu$ \citep{KingRitter1998,Shahbaz1998}. Where the disc is fully ionized, the radius is set by the orbit, and Section~\ref{sec:theory} gives at most a weak negative dependence, $\taud\propto L^{-1/4}$; the plan simplified this to no dependence. The measured slopes have the proposed signs, but the short-period interval cannot tell a slope of zero from $-1/4$.
```

(The next sentence, "But no interval excludes zero ...", can stay.) The citation of King & Ritter for the linear case
rests on Shahbaz et al.'s statement "(using eqn 23 of KR)"; the author has the King & Ritter text and should confirm.

---

## Item 30 (R2 W8): non-exponential decays and α from light curves

Already in `references.bib` (no action): `Tetarenko2018a` (Nature), `Tetarenko2018b`, `Dubus2001`, `Dubus2019`.

Six additions, each with DOI metadata confirmed on Crossref and content confirmed from the abstract (arXiv, or
OpenAlex for Cannizzo et al.). Exception: Lipunova & Shakura (2000) has **no DOI** (A&A of that year); its journal
reference is the one given on the arXiv record, not checked on ADS or Crossref.

| Key | Abstract says (short quote) | Where it fits |
|---|---|---|
| `LipunovaShakura2000` | "Fully analytical solutions are obtained, characterized by power-law variations of accretion rate with time ... while the disk is fully ionized. The X-ray flux ... is obtained as varying quasi-exponentially." | §2, after the three cases: a fully ionized disc with a fixed outer radius decays as a power law in accretion rate, so an exponential is not the only viscous solution. Also §7.1 (decay shapes). |
| `LipunovaMalanchev2017` | 4U 1543−47, 2002: "the shape of the Ṁ(t) curve is much better explained in a model with a shrinking high-viscosity zone ... the radius of the ionized disk is variable and controlled by irradiation"; α = 0.5–1.5. | §7.1, with the sentence on Tetarenko et al.: α from a modelled decay of a sample member, with a hot zone that shrinks during the decay (supports the Yan & Yu explanation quoted there). |
| `Cannizzo1995` | Step-function α gives "faster-than-exponential decays, in contrast to the observations"; exponential decays need α ∝ (h/r)^n with n = 1.5. | §1 or §2: before irradiation was included, exponential decays needed a special viscosity law. |
| `Powell2007` | "the time-scale of the decay light curve and its luminosity at a characteristic time are linked to the radius of the accretion disc"; "broken exponential decay" of SAX J1808.4−3658. | §6.4 (neutron stars) and §7.1: disc radii from decay time and "knee" luminosity; SAX J1808.4−3658 is in the neutron-star sample. |
| `Heinke2015` | "using the exponential and linear decay formalism of King and Ritter (1998). The decay timescales and brink luminosities suggest orbital periods of order 1 hour." | §1, novelty paragraph: an example of the relation being assumed, not tested (same logic as the exclusion of MAXI J0637−430). |
| `Campana2013` | 20 outbursts of Aql X-1; "exponential and/or linear decays ... constraints on the outer disk radius ... viscosity"; viscosity "larger than ... other, shorter orbital period, transients". | §5.6/§7.1: many outbursts of one system; Aql X-1 is in the neutron-star sample. |

Verified but left out as marginal: Tetarenko et al. 2020 (MNRAS 495, 3666, doi:10.1093/mnras/staa1367; abstract is
about the strength of irradiation in GX 339−4 over ~15 yr, not about decay times). Not verified, so not offered:
van Paradijs 1996; King, Kolb & Burderi 1996; Coriat et al. 2012; Maccarone 2003; Dunn et al. 2010.

```bibtex
@ARTICLE{LipunovaShakura2000,
  author = {{Lipunova}, G.~V. and {Shakura}, N.~I.},
  title = {New solution to viscous evolution of accretion disks in binary systems},
  journal = {A\&A}, year = 2000, volume = 356, pages = {363-372},
  eprint = {astro-ph/0103274}}
% no DOI exists; volume and pages are from the arXiv journal reference, not from Crossref or ADS

@ARTICLE{LipunovaMalanchev2017,
  author = {{Lipunova}, G.~V. and {Malanchev}, K.~L.},
  title = {Determination of the turbulent parameter in accretion discs: effects of self-irradiation in 4U 1543--47 during the 2002 outburst},
  journal = {MNRAS}, year = 2017, volume = 468, pages = {4735-4747},
  doi = {10.1093/mnras/stx768}, eprint = {1610.01399}}

@ARTICLE{Cannizzo1995,
  author = {{Cannizzo}, J.~K. and {Chen}, W. and {Livio}, M.},
  title = {The accretion disk limit cycle instability in black hole X-ray binaries},
  journal = {ApJ}, year = 1995, volume = 454, pages = {880},
  doi = {10.1086/176541}}

@ARTICLE{Powell2007,
  author = {{Powell}, C.~R. and {Haswell}, C.~A. and {Falanga}, M.},
  title = {Mass transfer during low-mass X-ray transient decays},
  journal = {MNRAS}, year = 2007, volume = 374, pages = {466-476},
  doi = {10.1111/j.1365-2966.2006.11144.x}, eprint = {astro-ph/0610108}}

@ARTICLE{Heinke2015,
  author = {{Heinke}, C.~O. and {Bahramian}, A. and {Degenaar}, N. and {Wijnands}, R.},
  title = {The nature of very faint X-ray binaries: hints from light curves},
  journal = {MNRAS}, year = 2015, volume = 447, pages = {3034-3043},
  doi = {10.1093/mnras/stu2652}, eprint = {1412.4097}}

@ARTICLE{Campana2013,
  author = {{Campana}, S. and {Coti Zelati}, F. and {D'Avanzo}, P.},
  title = {Mining the Aql X-1 long-term X-ray light curve},
  journal = {MNRAS}, year = 2013, volume = 432, pages = {1695-1700},
  doi = {10.1093/mnras/stt604}, eprint = {1304.4033}}
```

Draft sentences (each claim is from the abstract quoted above; adjust to taste):

```latex
% Section 2, after the list of three cases
An exponential is also not the only viscous solution: for a fully ionized disc with a fixed outer radius, \citet{LipunovaShakura2000} find analytically that the accretion rate declines as a power law in time.
% Section 7.1, after the sentence on Tetarenko et al. (2018a)
\citet{LipunovaMalanchev2017} modelled the 2002 decay of 4U~1543$-$47, a system in our sample, and found that it is best explained by a hot zone that shrinks during the decay, with a radius controlled by irradiation and $\alpha\simeq0.5$--$1.5$. Disc radii have also been derived from the decay time and the luminosity at the break of the light curve \citep{Powell2007}, and decay times have been used with the model to infer orbital periods \citep{Heinke2015}; these studies assume the relation that we test.
```

---

## Item 31 (R2 W9, R3 W14): the 4U 1630−47 rows and MAXI J1631−479

**(a) What the project files say**

- The one flagged 4U 1630−47 window (`data/outburst_windows.yaml`, `flag_peaks: 58490`) is, in
  `results/timescales_maxi.csv` and `results/outburst_table.csv`: **window MJD 58458.5–58645.5 (2018 Dec 6 – 2019 Jun 11),
  peak MJD 58490.5 (2019 Jan 7), 2.00 Crab**. The file of MAXI J1631−479 has the matching window MJD 58458.5–58640.5,
  peak 58490.5, 1.41 Crab.
- The Table 2 row is a **different, later window: MJD 58651.5–58818.5 (2019 Jun 17 – Dec 1), peak MJD 58687.5
  (2019 Jul 23), 0.164 Crab, not flagged**. It starts six days after the flagged window ends. The file of
  MAXI J1631−479 has a window MJD 58648.5–58759.5 peaking at 58696.5 (0.10 Crab).
- So "the 2019 outburst of 4U 1630−47" in §7.4 is ambiguous: both windows peak in 2019.

**(a) What the literature says about MAXI J1631−479** (all read in arXiv TeX source unless noted)

- Discovery: MAXI/GSC alert 2018 Dec 21, ATel #12320 (Kobayashi et al.; read through a summarising tool:
  209 ± 27 mCrab in 4–10 keV, first attributed to the pulsar AX J1631.9−4752). NuSTAR, 2018 Dec 28: "MAXI J1631-479 is
  a new X-ray transient", ATel #12340 (Miyasaka et al.; same tool). https://www.astronomerstelegram.org/?read=12320 , ?read=12340
- Xu et al. 2020, ApJ 893, 30 (arXiv:2003.03465): NuSTAR "confirmed that the enhanced X-ray emission came from a
  bright uncatalogued X-ray transient at a flux of about 0.8 Crab (2.0–10.0 keV)".
- Rout et al. 2021, MNRAS 505, 1213 (arXiv:2105.08426): "The peak of the outburst is on 2019 January 07"; the source
  "went into outburst on 2018 December 21 and remained active for about seven months". **2019 Jan 7 = MJD 58490, the
  peak of our flagged "4U 1630−47" window.**
- Fiocchi et al. 2020, MNRAS 492, 3657 (arXiv:2001.03034): INTEGRAL, 2019 Jan 21–23, 265.2 ± 3.7 mCrab in 22–60 keV.
- Monageng et al. 2021, MNRAS 501, 5776 (arXiv:2101.01569v1, Table 1; the paper writes "MAXI J1631−472"): Swift/XRT
  1–10 keV fluxes of MAXI J1631−479 in 10⁻¹⁰ erg cm⁻² s⁻¹: hard state, 2.36 (MJD 58642), 0.430 (58650), 0.740 (58658),
  3.47 (58664); then **soft state, 36.7 (58678), 46.1 (58686), 49.5 (58691), 44.6 (58699), 38.2 (58705)**. Abstract:
  "both high- and low-luminosity hard states bracketed by extended soft states". Swift/XRT separates the two sources
  (they are 0.62° apart; astropy). Table read in the preprint only.
- No report of an outburst of 4U 1630−47 in mid-2019 was found (one web search; not an ATel or ADS query).

**My own check of the two MAXI files (not in `results/`; must be redone in `src/` before it is quoted).** Through-origin
slope of (file of MAXI J1631−479)/(file of 4U 1630−47), daily 2–10 keV points with the 4U file above 0.05 Crab, bootstrap
95 per cent range; `load_maxi('J1631-478')`, `load_maxi('J1634-473')`:

| Window (peak MJD) | n | ratio | 95% |
|---|---|---|---|
| 2009–10, 2011–13, 2015, 2016 (57669.5), 2018 (58334.5), 2020 (58965.5), 2021–22, 2022–23, 2025, 2026 | 16–506 | 0.45–0.52 | all within 0.43–0.55 |
| **flagged window (58490.5)** | 123 | **0.66** | 0.63–0.69 |
| **Table 2 row (58687.5)** | 38 | **0.68** | 0.64–0.73 |

Ten windows in which 4U 1630−47 is the active source give 0.45–0.52. The window of the confirmed MAXI J1631−479
outburst gives 0.66, and the 58687.5 window gives the same. BAT at the position of 4U 1630−47 is consistent with zero
through MJD 58651–58818 (median −0.001 Crab, 120 days), which does not decide for a soft state. Note also that in the
flagged window the file of 4U 1630−47 is the brighter one (2.00 against 1.41 Crab) although MAXI J1631−479 was the
active source.

**(b) Verdict**

- R2 and R3 are right on both points. The flagged window is the one peaking at MJD 58490.5; the 58687.5 row is a
  different window.
- "simply repeats that of its neighbour" (§5.1) and "has the same outburst history as" (§7.4) are wrong for the
  2018–19 outburst: there MAXI J1631−479 is the real source and the 4U 1630−47 file is the contaminated one.
- **The 58687.5 row should not stand as an outburst of 4U 1630−47.** Swift/XRT shows MAXI J1631−479 bright and soft at
  that time, and the MAXI flux ratio matches. This is probable, not proven: nothing read here rules out that
  4U 1630−47 was also active. Neither source is in any period test, so no test result changes. If the row is flagged,
  the catalogue has 21 bright unflagged outbursts of 12 sources (4U 1630−47 keeps seven), and the counts, the median
  decay time, the shape and fit counts and Fig. 4 need regenerating. The flag file is fingerprinted, so this needs a
  dated amendment like amendment 3. That is the author's decision.

**(c) Replacement text**

§5.1, replace "Thirteen of these belong to MAXI~J1631$-$479, whose MAXI light curve simply repeats that of its neighbour 4U~1630$-$47." with

```latex
Thirteen of these belong to MAXI~J1631$-$479, 0.6\degr\ from 4U~1630$-$47. MAXI does not separate the two: outside the one real outburst of MAXI~J1631$-$479, in 2018--19 \citep{Xu2020,Rout2021}, its light curve repeats that of 4U~1630$-$47 at about half the flux.
```

§7.4, replace "Similarly, the MAXI light curve of MAXI~J1631$-$479 has the same outburst history as 4U~1630$-$47, 0.6\degr\ away. We flag all its windows, and the 2019 outburst of 4U~1630$-$47, which overlapped with the outburst of MAXI~J1631$-$479." with

```latex
Similarly, MAXI~J1631$-$479 lies 0.6\degr\ from 4U~1630$-$47, and their standard MAXI light curves copy each other. MAXI~J1631$-$479 had one real outburst: it was discovered on 2018 December 21, was shown by NuSTAR to be a new source, and peaked on 2019 January 7 \citep{Xu2020,Rout2021}. In that outburst the contamination runs from MAXI~J1631$-$479 into the light curve of 4U~1630$-$47, which even reads the higher flux of the two (2.0 against 1.4\,Crab at the peak). In all other windows it runs the other way. We flag every window of MAXI~J1631$-$479, although the one of 2018--19 is its own outburst, and the window of 4U~1630$-$47 that peaks at MJD 58490.5 (MJD 58458.5--58645.5).
```

If the author accepts the finding on the 58687.5 row, add (and mark the row in Table 2 as was done for H1743−322):

```latex
The next window of 4U~1630$-$47 (MJD 58651.5--58818.5, peak MJD 58687.5, 0.16\,Crab) is probably also light from MAXI~J1631$-$479. Swift observations, which separate the two sources, show that MAXI~J1631$-$479 returned to a bright soft state between MJD 58678 and 58705 \citep{Monageng2021}, and in this window the ratio of the two MAXI light curves is that of the 2018--19 outburst (0.68) and not that of the outbursts of 4U~1630$-$47 (0.45--0.52). We did not notice this before the analysis.
```

The ratios 0.68 and 0.45–0.52 are from the check above and need a script and a results file first.
The audit sentence "The brighter light curve is probably that of the active source." should be removed or qualified:

```latex
The brighter light curve need not be that of the active source: in the 2018--19 outburst of MAXI~J1631$-$479 the light curve of its neighbour 4U~1630$-$47 reads the higher flux. The attribution of the 2026 event therefore rests on the absence of a BAT detection at H1743$-$322 and remains probable, not certain.
```

```bibtex
@ARTICLE{Xu2020,
  author = {{Xu}, Y. and {Harrison}, F.~A. and {Tomsick}, J.~A. and {Walton}, D.~J. and {Barret}, D. and {Garc{\'\i}a}, J.~A. and {Hare}, J. and {Parker}, M.~L.},
  title = {Studying the reflection spectra of the new black hole X-ray binary candidate MAXI J1631--479 observed by NuSTAR: a variable broad iron line profile},
  journal = {ApJ}, year = 2020, volume = 893, pages = {30},
  doi = {10.3847/1538-4357/ab7dc0}, eprint = {2003.03465}}

@ARTICLE{Rout2021,
  author = {{Rout}, S.~K. and {M{\'e}ndez}, M. and {Belloni}, T.~M. and {Vadawale}, S.},
  title = {Spectral and timing evolution of MAXI J1631--479 during the 2018--19 outburst with NICER},
  journal = {MNRAS}, year = 2021, volume = 505, pages = {1213-1222},
  doi = {10.1093/mnras/stab1341}, eprint = {2105.08426}}

@ARTICLE{Monageng2021,
  author = {{Monageng}, I.~M. and {Motta}, S.~E. and {Fender}, R. and {Yu}, W. and {Woudt}, P.~A. and {Tremou}, E. and {Miller-Jones}, J.~C.~A. and {van der Horst}, A.~J.},
  title = {Radio flaring and dual radio loud/quiet behaviour in the new candidate black hole X-ray binary MAXI J1631--472},
  journal = {MNRAS}, year = 2021, volume = 501, pages = {5776-5781},
  doi = {10.1093/mnras/stab043}, eprint = {2101.01569}}
% CHECK BEFORE USE: Crossref holds only a placeholder for this DOI ("OUP accepted manuscript", no volume or pages).
% Title and DOI are from the arXiv record; volume, pages and the first eight authors are from OpenAlex; author
% initials are my rendering and the list may be incomplete. The title really says "J1631-472".
```

Also verified, if wanted: Fiocchi et al. 2020, "Evolution of MAXI J1631–479 during the January 2019 outburst observed by
INTEGRAL/IBIS", MNRAS 492, 3657–3661, doi:10.1093/mnras/staa068 (Crossref).

---

## Item 32 (R2 W10): names, one period, one period reference

| Point | Verified | Verdict | Change |
|---|---|---|---|
| (a) MAXI J1659−152, 0.1004 d | Kuulkers et al. 2013 abstract (arXiv:1204.5840): "The absorption dips recur with a period of 2.414+/-0.005 hrs". `data/literature_porb.csv` has 2.41 h (the value tabulated by Yan & Yu); `results/h1_sources_primary.csv` has 0.100417 d. 2.414 h = 0.10058 d. | **R2 is right.** The table shows the compilation value rounded to two decimals in hours, 0.17 per cent low. Same kind of difference as XTE J1650−500, which the paper already reports. | Table 1: keep 0.1004 (it is the value used) and extend footnote *a*, or print 0.1006. Text below. |
| (b) A1524−62 vs A 1524−61 | Yanes-Rizo et al. 2024 title (arXiv:2311.08480, Crossref): "Evidence for a black hole in the historical X-ray transient A 1524-61 (=KY TrA)". Chen et al. 1997 text: "XN 1524--62". HEASARC Ariel V file: `3a1524s617`. | Both names exist; the paper follows Chen et al. | First mention: `A~1524$-$61 (= KY~TrA; listed as 1524$-$62 by \citealt{Chen1997})`, then one form throughout. |
| (c) Cen X-4 period cited to Baglio et al. 2014 | Baglio abstract (arXiv:1404.4051): "about the 30% of the 15.1 hours orbital period" (a polarimetry paper that quotes the period). Casares et al. 2007 (arXiv:0705.3350, text): "the discovery of the 15.1 hr orbital period, through photometric modulations (Chevalier et al. 1989)" and "P = 0.6290522 ± 0.0000004 d"; reference list: "Chevalier C., Ilovaisky S.A., van Paradijs J., Pedersen H., van der Klis M. 1989, A&A, 210, 114". | **R2 is right.** 0.6290522 d = 15.0973 h; the 15.1 h used differs by 0.02 per cent. | Cite `Casares2007` (verified, BibTeX below). Chevalier et al. 1989 is the discovery paper, but I could not open it (no DOI on Crossref, ADS unreachable): cite it only after checking the ADS record. |
| (d) Cen X-2 and GS 1354−64 | Kitamoto et al. 1990, ApJ 361, 590, doi:10.1086/169222 (Crossref title): "Outburst, identification, and X-ray light curve of GS 1354 - 64 (= MX 1353 - 64?, Centaurus X-2?)". Only the title was read. | The tentative association is in the title of the discovery paper of the 1987 outburst. The years (1966–67 for Cen X-2, 1971–72 for MX 1353−64) are from R2 and from memory, **not verified**. | Add a clause without years. Text below. |
| (e) "the Eddington rate, the largest rate that the black hole can accept" | Physics wording; no source needed. | R2 is right. | Text below. |

```latex
% (a) add to footnote a of Table 1
For MAXI~J1659$-$152 the value used is the 2.41\,h tabulated by \citet{YanYu2015}; \citet{Kuulkers2013} measure $2.414\pm0.005$\,h (0.1006\,d).
% (d) in item (v) of Section 7.4
its recorded outbursts are those of 1987, 1997, 2015 and 2025--26 (two earlier transients, Cen~X-2 and MX~1353$-$64, have been tentatively identified with it; \citealt{Kitamoto1990}).
% (e) Section 2
the Eddington rate, the rate at which the luminosity reaches the Eddington limit.
```

```bibtex
@ARTICLE{Casares2007,
  author = {{Casares}, J. and {Bonifacio}, P. and {Gonz{\'a}lez Hern{\'a}ndez}, J.~I. and {Molaro}, P. and {Zoccali}, M.},
  title = {The isotopic $^6$Li/$^7$Li ratio in Centaurus X-4 and the origin of Li in X-ray binaries},
  journal = {A\&A}, year = 2007, volume = 470, pages = {1033-1041},
  doi = {10.1051/0004-6361:20066875}, eprint = {0705.3350}}

@ARTICLE{Kitamoto1990,
  author = {{Kitamoto}, S. and {Tsunemi}, H. and {Pedersen}, H. and {Ilovaisky}, S.~A. and {van der Klis}, M.},
  title = {Outburst, identification, and X-ray light curve of GS 1354--64 (= MX 1353--64?, Centaurus X-2?)},
  journal = {ApJ}, year = 1990, volume = 361, pages = {590},
  doi = {10.1086/169222}}
```

In §6.1 replace `the pre-1996 outbursts of Cen~X-4 \citep{Baglio2014}` by `... \citep[period $0.6290522(4)$\,d;][]{Casares2007}`.
`data/extended_periods.csv` is a frozen input and keeps its Baglio reference; say so in the limitations if the paper cites Casares.

---

## Item 33 (R3 W5): derivation of the JEM-X limit

**(a) Reconstruction.** From `notes/confusion_check.md` (update of 2026-11-29, §1) and `results/confusion/jemx_request.py`:

- Request: MMODA, `instrument=jemx`, `jemx_num=1`, 3–20 keV, OSA 11.2, centre RA 207.053, Dec −63.274 (MAXI J1348−630),
  `radius=2.4`, `T1=2019-02-08`, `T2=2019-02-12`, **`max_pointings=15`**, `integral_data_rights='public'`,
  `detection_threshold=5.0`. The mosaic therefore holds 15 pointings (MJD 58522.1–58525.1 per the notes) because the
  request capped the number of pointings, not because the other 88 were examined and rejected.
- Arithmetic of the limit (notes): largest pixel value within ±2 pixels of the position, 0.0015 counts cm⁻² s⁻¹, plus
  three times the quoted error, 3 × 0.0004, gives 0.0027; 0.0027/0.2347 = 0.0115, quoted as 1.2 per cent.
  Scaled by the MAXI flux of MAXI J1348−630 at that time (3.1 Crab in our 2–10 keV data; about 4 Crab in 2–20 keV,
  Tominaga et al. 2020): 0.036–0.046 Crab, quoted as "about 0.05 Crab". Recomputed here; the arithmetic is right.
- What can be checked on disk: only `jemx_3_20_catalog.csv`. It lists MAXI J1348−630 at significance 992 and six
  "NEW SOURCE" entries at 26.6–28.7σ; the nearest to GS 1354−64 is 1.47° away (recomputed with astropy), so no source
  is listed within 1.4°, as the notes say.
- **What cannot be checked:** the pixel values (−0.0020 ± 0.0004, the 0.0015 maximum), the flux 0.2347 ± 0.0005, the
  exposure 14.6 ks and the count of 103 pointings. Their file (`jemx_gs1354_summary.json`) is missing and the mosaic
  FITS is git-ignored. `oda_api` is not installed in `.venv`, so the request was not repeated here. The off-axis angles
  of GS 1354−64 in the 15 pointings are not recorded anywhere (all are within 2.4° of the axis by the request).

**(b) Verdict.** The derivation is simple and can be stated in two sentences. It is a rough limit, not a statistical
one: it uses the largest of 25 neighbouring pixels instead of an annulus at the same distance from the bright source,
and the conversion to Crab assumes that the two sources share a spectrum over 3–20 keV. Before the paper states it,
re-run `jemx_request.py`, save the image values to `results/confusion/`, and correct the audit row in `paper/notes.md`.

**(c)** Replace "Allowing for the image noise that surrounds so bright a source, GS~1354$-$64 was below 1.2 per cent of MAXI~J1348$-$630, or about 0.05\,Crab, in a soft band, against the 1.92\,Crab listed." with

```latex
The flux at the position is negative at five times its formal error, so the formal error does not describe the noise that the coded mask leaves around so bright a source. As an upper limit we therefore took the largest value among the pixels within two pixels of the position, 0.0015, and added three times the formal error, which gives 0.0027\,counts\,cm$^{-2}$\,s$^{-1}$, or 1.2 per cent of MAXI~J1348$-$630. MAXI~J1348$-$630 was then at 3--4\,Crab (3.1\,Crab in our 2--10\,keV data), so GS~1354$-$64 was below about 0.05\,Crab in 3--20\,keV if the two spectra were alike, against the 1.92\,Crab listed. The mosaic holds 15 of the 103 pointings because our request to the service was limited to 15 pointings; GS~1354$-$64 is within 2.4\degr\ of the axis in all of them.
```

---

## Item 34 (R3 W6): instrument facts of the archival remeasurements; the 0.10 dex

**(a) Facts**, from `results/extended/timescales_archival.csv` (window, peak, points, gap, Monte Carlo range) and from the
raw HEASARC files in `data/raw/archival/` read with `src.archival.read_raw` (native sampling; computed here, not in `results/`).
Peak fluxes of Chen et al. are those typed into `src/extended_sample.py` (`CSL` list).

| Outburst | Instrument, band | Peak MJD | Native points, peak → 10% | Native spacing (median; largest) | Daily bins / span | Largest gap | τ_d (MC 16–84%) | F_pk ours / C97 |
|---|---|---|---|---|---|---|---|---|
| A0620−00 1975 | Ariel V ASM, 3–6 keV | 42657.5 | 107 | 0.39 d; 13.6 d | 49 / 70 d | 13 d | 31.5 (30.5–31.8) | 26 / 45 Crab |
| GS 2000+25 1988 | Ginga ASM, 1–20 keV | 47278.5 | 32 | 1.07 d; 12.6 d | 27 / 62 d | 13 d | 29.0 (28.8–29.7) | 9.7 / 12 |
| GS 1124−68 1991 | Ginga ASM, 1–20 keV | 48271.5 | 22 | 2.9 d; 14.7 d | 22 / 91 d | 15 d | 40.8 (40.4–41.4) | 6.2 / 8 |
| 4U 1543−47 1971 | Vela 5B, 3–12 keV | 41161.5 | 26 | 4.67 d; 9.3 d | 26 / 121 d | 10 d | 53.2 (52.1–58.0) | 2.3 / 2.1 |

Neutron-star tier, same code: Cen X-4 1969 (Vela 5B, 23 points, 2.34 d spacing), Cen X-4 1979 (Ariel V, 21 native, 11 daily),
4U 1608−52 1979 (Ariel V, 50 native, 28 daily), Aql X-1 1978 (Ariel V, 112 native, 52 daily).

Consequences for the text:

- R3's suspicion is correct. The Vela 5B and Ginga products are sampled more coarsely than one day (4.67 d for the
  Vela 5B file of 4U 1543−47, 2.34 d for that of Cen X-4, 1–3 d for Ginga). "Binned to one day" changes nothing for
  them, and "at least eight daily points" means at least eight native points. GS 1124−68 passes the gap rule at its
  limit (15.0 d against "no gap longer than 15 d").
- The A0620−00 peak of 26 Crab is ours (daily mean, Ariel V 3–6 keV, normalised by the mean Ariel V Crab rate);
  Chen et al. list 45 Crab in the project's transcription. R3 remembered a higher value correctly.
- Fields of view and a confusion statement per outburst: **not available in the project files** and not looked up here.
  R3's point about 4U 1608−52 near 4U 1543−47 in Vela 5B is unchecked.

**The 0.10 dex has no derivation.** It appears once in the code (`src/extended_sample.py`: `SIGMA_ARCH = 0.10  # dex, added
to archival remeasurements (other instrument and band)`) and once in the frozen plan ("Monte Carlo error with 0.10 dex
added in quadrature (other instrument and band)"). No file gives a calculation. It is a chosen value, fixed before the
test. What can honestly be said around it, all from existing files:

- the paper's own band test gives standard deviations of 0.05 dex (2–20 keV), 0.10 dex (2–4 keV) and 0.17 dex (4–10 keV)
  against 2–10 keV, so 0.10 dex is within that range but below its top;
- after the fact, the four remeasurements differ from the Chen et al. values by +0.08, −0.02, +0.16 and +0.10 dex
  (root mean square 0.10 dex, mean +0.08; my arithmetic from Table 5). This mixes a method difference with the
  instrument difference and was not known when 0.10 was chosen, so it is a consistency check, not a derivation;
- the result does not depend on it: with the Chen et al. values instead (σ = 0.19 dex) B = 0.14 (−0.11, 0.39), and with
  0.27 dex added to every outburst B = 0.18 (−0.08, 0.43) (`results/extended/extended_results.json`, robustness).

**(c)** Replace "Because the instrument and the energy band differ from MAXI, we added 0.10\dex\ to its error." with

```latex
Because the instrument and the energy band differ from MAXI, we added 0.10\dex\ in quadrature to its error. This value was chosen when the plan was written and is not derived. It lies within the spread that we find between MAXI bands (0.05 to 0.17\dex, Section~\ref{sec:robust}), and afterwards the four remeasured times were found to differ from the catalogued ones by 0.10\dex\ (root mean square). The result does not depend on it: with the catalogued values and their 0.19\dex\ instead, $B=0.14$ ($-0.11$ to $0.39$).
```

and replace "light curves from HEASARC were binned to one day, converted to Crab units ..." by adding after that sentence

```latex
Only the Ariel~V data are sampled more often than once a day (median spacing 0.4\,d). The Ginga monitor returned to a source every one to three days and the Vela~5B light curve of 4U~1543$-$47 has one point every 4.7\,d, so for these instruments a daily point is a single native measurement. Between the peak and the 10 per cent point the four decays that we remeasured have 107 (A0620$-$00), 32 (GS~2000+25), 22 (GS~1124$-$68) and 26 (4U~1543$-$47) native points, with largest gaps of 13, 13, 15 and 10\,d. We did not check these light curves for confusion with neighbouring sources, and the fields of view of these monitors are wider than that of MAXI.
```

Optional column for Table 5 (peak fluxes of Chen et al., as transcribed in the code): A1524−62 0.83, A0620−00 45,
GS 2000+25 12, GS 1124−68 8, 4U 1543−47 2.1, V404 Cyg 21 Crab. Check these six against the printed Table of Chen et al.
before printing; I verified only that they are what the code holds.

---

## Item 35 (R3 W7): Crab conversion factors

**(a) Verified**

- MAXI: README of the public data, https://maxi.riken.jp/top/readme.html (read 2026-11-29), "Product notes":
  "1 Crab equals 3.8 ph/s/cm2 in the total (2-20 keV) band, and 2.2, 1.25, 0.40 ph/s/cm2 for 2-4, 4-10, 10-20 keV band,
  respectively in versions v7.7L, v7Lrkn, and v6m." Also: "The Crab spectrum is assumed in the efficiency correction
  for each band. Therefore generally the value in 2-20 keV is not equal to the sum of the three bands." and
  "The flux in the 2-4 keV band has a larger uncertainty for an unsufficeint calibration of window absorption".
  The page asks users to cite Matsuoka et al. (2009); that paper is not the source of the numbers (change log:
  "2011.12.5. one Crab numbers are written").
- BAT: Krimm et al. 2013, full text (arXiv:1309.0755 TeX source), sensitivity section: "For the BAT 15-50 keV band,
  1 mCrab is 0.00022 ct cm⁻² s⁻¹, which using a power-law spectral index Γ = 2.15 ... corresponds to
  1.26 × 10⁻¹¹ erg cm⁻² s⁻¹." The monitor page says the same: "(1 mCrab = 0.000220 ct/cm2/sec)",
  https://swift.gsfc.nasa.gov/results/transients/ (read 2026-11-29).
- Independent use of the same two factors: Fiocchi et al. 2020 (arXiv:2001.03034): "1mCrab∼0.00022 ct cm⁻² s⁻¹ and
  1Crab∼3.8 ph cm⁻² s⁻¹ for Swift/BAT and MAXI".
- The two BAT intervals removed "with known problems" (also asked for in R3 W9) are on the same BAT page: "a temporary
  loss of data communication on March 29 and March 30, 2019, which causes the BAT transient monitor to produce data
  with zeros" and "BAT went into an spontaneous reboot on Sept 10, 2019 ... no data are available for the BAT transient
  monitor from Sept. 10 to Sept. 20." (MJD 58571–58572 and 58736–58746.)

**(b) Verdict:** all three numbers are correct and now have a source. The sum 2.2 + 1.25 = 3.45 for 2–10 keV is the
project's own construction (the README gives no 2–10 keV value); say so. The request to show the MAXI Crab light
curve reduced with the same code, and the test of the other group's flux scale, are new analysis and were not done.

**(c)** Replace "We convert rates to Crab units with the MAXI team's Crab rates (2.2 and 1.25 ... in 2--10\,keV)." with

```latex
We convert rates to Crab units with the Crab rates given in the README of the MAXI public data\footnote{\url{http://maxi.riken.jp/top/readme.html}, read 2026 November 29: 1\,Crab is 2.2, 1.25 and 0.40\,ph\,cm$^{-2}$\,s$^{-1}$ in the 2--4, 4--10 and 10--20\,keV bands and 3.8 in 2--20\,keV, for product versions v7.7L, v7Lrkn and v6m.} for the 2--4 and 4--10\,keV bands. Their sum, 3.45\,ph\,cm$^{-2}$\,s$^{-1}$, is our value of 1\,Crab in 2--10\,keV; the README gives none for this band.
```

and in the BAT sentence

```latex
(1\,Crab $=0.220$\,count\,cm$^{-2}$\,s$^{-1}$; \citealt{Krimm2013}). We keep only points with data flag 0 and remove two intervals that the monitor's web page reports as faulty: 2019 March 29--30 (zeros after a loss of data communication; MJD 58571--58573) and 2019 September 10--20 (no data after a reboot of the instrument; MJD 58736--58747).
```

No new BibTeX is needed (`Krimm2013`, `Matsuoka2009` exist).

---

## Item 37 (R3 W9): list of the manual decisions

Built from `data/outburst_windows.yaml` **as it stands after commit 59f232e (amendment 3, today)** and
`data/outburst_windows_extended.yaml`. Window limits and peak fluxes of flagged windows are from
`results/timescales_maxi.csv`. Windows that were *removed* are not in any results file; their peaks below come from
running `src.outbursts.detect` on the raw light curves here, so regenerate them in `src/` before printing.
Dates of the decisions: file header ("Decisions made from results/overview/*.png on 2026-11-22"), amendment 1
(the MJD 58560 flag, added after the first result), the extended plan (4U 1755−338, before the extended test) and
amendment 3 (H1743−322, after all results). That the other decisions preceded the first run of the test rests on the
file header and on amendment 1; no independent time stamp exists.

Found while listing: the paper says of Swift J1727.8−1613 that "earlier windows are noise". The rule removes eight
windows, seven earlier and **one later** (peak MJD 61025.5, 0.09 Crab), and the earliest (MJD 55054.5) reads 0.21 Crab
in the first weeks of MAXI data. The two "short spikes" are MAXI J1727−203 at MJD 60186.5 (0.07 Crab) and
MAXI J1810−222 at MJD 61307.5 (0.22 Crab). The first falls during the rise of Swift J1727.8−1613 (8 Crab at MJD 60206.5,
about 4° away by its catalogue name); leakage is a possible cause that I did not test.

```latex
\appendix
\section{Manual decisions on outburst windows}
\label{app:manual}

Table~\ref{tab:manual} lists every decision in the override files (\texttt{data/outburst\_windows.yaml} and \texttt{data/outburst\_windows\_extended.yaml}). A removed window is absent from the catalogue; a flagged window is listed there but used in no statistic and no test.

\begin{table*}
\centering
\caption{All manual decisions. Peak MJD and peak flux (2--10\,keV) identify the window. `When' gives the date of the decision relative to the tests: A, 2026 November 22, before the first test; B, the same day, after the first result (amendment 1); C, 2026 November 29, before the extended test; D, 2026 November 29, after all results (amendment 3).}
\label{tab:manual}
\begin{tabular}{llp{3.0cm}p{7.6cm}l}
\toprule
Source & Peak MJD (flux, Crab) & Decision & Reason & When \\
\midrule
Swift J1727.8$-$1613 & 55054.5 (0.21); 58004.5, 58800.5, 59163.5, 59219.5, 59585.5, 59889.5, 61025.5 (0.07--0.10) & eight windows removed; windows peaking in MJD 60100--60500 kept & Noise in a noisy MAXI light curve; BAT confirms only the 2023--24 outburst. & A \\
Swift J1753.5$-$0127 & 55146.5 (0.08), 55603.5 (0.07) & source removed from the MAXI measurement & Only the end of the 2005--2017 outburst is in the MAXI data; no later outburst is seen in MAXI or BAT. & A \\
MAXI J1727$-$203 & 60186.5 (0.07) & window removed & Short spike, not an outburst. & A \\
MAXI J1810$-$222 & 61307.5 (0.22) & window removed & Short flare ($\tau<1$\,d), probably an artefact or another source. & A \\
MAXI J1631$-$479 & all 19 windows (13 in 2016--2026) & flagged & Not separated from 4U~1630$-$47, 0.6\degr\ away, in the MAXI data. & A \\
4U 1630$-$47 & 58490.5 (2.00) & flagged & MAXI~J1631$-$479 was in outburst at the same time. & A \\
GS 1354$-$64 & 58537.5 (0.56) & flagged & MAXI~J1348$-$630, 1.8\degr\ away, peaked at MJD 58523.5; BAT shows no outburst of GS~1354$-$64. & A \\
GS 1354$-$64 & 58560.5 (0.18) & flagged & Tail of the same event, split off by the detector as a re-flare. & B \\
4U 1755$-$338 & 61281 (0.37) & flagged & Suspected artefact: a 12\,d ramp that ends in a data gap, repeated twice. & C \\
H1743$-$322 & 60016.5 (0.26) & flagged & SLX~1746$-$331, 1.2\degr\ away, was the active source; BAT shows at most 0.012\,Crab at H1743$-$322. & D \\
H1743$-$322 & 61279.5 (1.00) & flagged & Probable confusion with MAXI~J1750$-$327, 0.9\degr\ away; BAT has no data at the peak. & D \\
\bottomrule
\end{tabular}
\end{table*}
```

In §3.2 replace "A short override file, kept with the code, records every manual decision with its reason. These cover ..." opening by

```latex
Two short override files, kept with the code, record every manual decision with its reason; Table~\ref{tab:manual} lists all of them (five decisions that remove windows or a source, and flags on 25 windows of five sources).
```

Count check: flags = 19 (MAXI J1631−479) + 1 + 2 + 1 + 2 = 25 windows; in 2016–2026, 13 + 1 + 2 + 2 = 18, as the paper now
says, plus the 4U 1755−338 window of the extended source list. If the 58687.5 window of 4U 1630−47 is flagged (item 31),
add a row and raise the counts by one. The MAXI J1631−479 reason is worded to agree with item 31.

---

## Item 38 (R3 W10): source for the on-demand default

**(a) Verified**

- ReadMe of the on-demand service, https://maxi.riken.jp/mxondem/readme (read 2026-11-29; archived copy of 2023-12-10
  at web.archive.org is the same in these lines): "2. The method described in Nakahira et al. 2012, PASJ, 64, 13 is
  implemented in this software." · "3. Please check confusion of other sources in the source region and the background
  region by viewing the created image." · "4. ... We recommend 1-1.5 degrees radius for dim sources, 2.0 degrees for
  bright sources." **The ReadMe does not state a default radius.**
- The default is the pre-filled value of the request form, https://maxi.riken.jp/mxondem/ (read 2026-11-29):
  source radius 1.6, background radius 3, "minimum exclusion radius" 1 (degrees). Archived forms of 2023-06-05 and
  2024-05-24 (web.archive.org/web/20240524031631/http://maxi.riken.jp/mxondem/) show the same values under the
  heading "radius with with Auto bright-source exclusion": source 1.6, background 3.0, minimum exclusion radius 1.0.
  The ReadMe change log has "2025 Jul 28: Frontend updated, data processing remains unchanged."
- A published description of the same defaults: Xu et al. 2020 (ApJ 893, 30): "We extracted source counts from a
  circular region with a radius of 1.6° centered on the source position ..., using auto bright-source exclusion with a
  minimum exclusion radius of 1°."
- Nakahira et al. 2012: Crossref, doi:10.1093/pasj/64.1.13, "A Spectral Study of the Black Hole Candidate XTE J1752−223
  in the High/Soft State with MAXI, Suzaku, and Swift", PASJ 64(1), article 13. Only the title was checked; the paper
  was not opened, so I cannot say what it states about apertures.
- Saraswati et al. (through the summarising tool): "We retrieved MAXI Gas Slit Camera (GSC) 2–12 keV band light curve"
  "via on-demand process page on MAXI website"; the tool found no statement of their source radius.

**(b) Verdict.** The default radius (1.6°) and the wording of the request to check for other sources are confirmed.
Two corrections: the radius comes from the form, not from the documentation; and the form applies an automatic
exclusion of bright sources, which the paper does not mention. I do not know how that exclusion treats a source that
was new in 2019, nor what settings Saraswati et al. used. The paper's sentence "A circle of that size around
GS 1354−64 reaches to within 0.2° of MAXI J1348−630" is geometry and stays true, but the mechanism is less simple
than the paragraph implies.

**(c)** Replace "By default this service adds up the X-rays inside a circle of 1.6\degr\ radius around the chosen position (aperture photometry). Its documentation asks users to check the image for other sources in the source and background regions." with

```latex
This service does aperture photometry with the method of \citet{Nakahira2012}. Its request form\footnote{\url{https://maxi.riken.jp/mxondem/}, read 2026 November 29; archived copies of 2023 and 2024 show the same values.} is filled in advance with a source circle of 1.6\degr\ radius, a background region of 3\degr\ and an automatic exclusion of bright sources with a minimum radius of 1\degr. Its documentation\footnote{\url{https://maxi.riken.jp/mxondem/readme}, read 2026 November 29.} recommends 1--1.5\degr\ for dim sources and asks users to `check confusion of other sources in the source region and the background region by viewing the created image'. \citet{Saraswati2025} do not state the radius they used, and we do not know how the automatic exclusion treated MAXI~J1348$-$630, which was a new source in 2019.
```

```bibtex
@ARTICLE{Nakahira2012,
  author = {{Nakahira}, S. and {Koyama}, S. and {Ueda}, Y. and {Yamaoka}, K. and {Sugizaki}, M. and {Mihara}, T. and {Matsuoka}, M. and {Yoshida}, A. and others},
  title = {A spectral study of the black hole candidate XTE J1752--223 in the high/soft state with MAXI, Suzaku, and Swift},
  journal = {PASJ}, year = 2012, volume = 64, pages = {13},
  doi = {10.1093/pasj/64.1.13}}
```

Also correct `notes/confusion_check.md` (update of 2026-11-29, §3), which attributes the 1.6° default and the 3°
background to the ReadMe.

---

## What was not reached or not done

- NASA ADS: not readable. Chevalier et al. 1989 (Cen X-4) and the journal reference of Lipunova & Shakura 2000 are
  therefore unconfirmed beyond what later papers and arXiv say.
- Saraswati et al. 2025: abstract verbatim; body only through a summarising tool.
- ATels #12320 and #12340: through the same tool (it refused a verbatim copy of #12340).
- Published versions of Shahbaz et al. 1998 (equation numbers) and Monageng et al. 2021 (Table 1): preprints only.
- JEM-X image values: not reproducible here (no result file, no `oda_api`).
- No new analysis was run for the paper. The flux-ratio check under item 31, the native-sampling numbers under item 34
  and the list of removed windows under item 37 were computed read-only from existing files and are not in `results/`.
