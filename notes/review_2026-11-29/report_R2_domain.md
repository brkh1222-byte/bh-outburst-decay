contract_role: domain

## Dimension Scores

### D1: methodology_rigor

score: not_assessed

### D2: domain_accuracy

score: block
trigger: "A domain claim that supports a headline conclusion is factually wrong or contradicts established evidence without acknowledgement"
block_class: repairable

### D3: argumentative_coherence

score: not_assessed

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: not_assessed

### D6: venue_fit_and_contribution

score: not_assessed

## Review Body

Peer Reviewer 2 (domain seat, R2). Identity as configured in the card: accretion-disc theory and observation for low-mass X-ray binaries, disc instability model with irradiation and winds. Calibration status: `NOT_CALIBRATED`.

### Coverage

criteria_binding_unavailable

Read in full: `main.tex` lines 1-704 (abstract, §1-§8, all six tables, all captions, acknowledgements, AI-use, funding, ethics, Data Availability); `references.bib` (all entries, 405 lines); the sprint contract; my card and my Phase 1 output; my agent file.

Figures viewed as the PDF itself: Fig. 1, Fig. 3, Fig. 4, Fig. 5, Fig. 6. Not viewed: Fig. 2 (validation; outside my checklist). No PNG was used.

Not read: the compiled `main.pdf`; the skill reference files; anything else in the repository.

`git log` (hashes, dates, subjects only): commit `a3f88ab` is dated 2026-11-29 15:53:14 +08:00, which is 07:53 UTC as the manuscript states, and the result commit `0844dd7` follows it at 15:59 +08:00. I make no further use of this; it belongs to another seat.

Checks that I could not complete, because I have no network access and cannot open the cited papers: the wording and equation number attributed to King and Ritter (1998); the "80 per cent" attributed to Shahbaz et al. (1998); the description of Yan and Yu (2015), Saraswati et al. (2025), Maheshwari et al. (2026), Wu et al. (2010), Dubus et al. (2019) and Alabarta et al. (2021); every outburst dated after mid-2026 and the 2025-26 outburst of GS 1354-64. Where a finding depends on one of these, it is worded as a request to verify.

Checks that I did complete from my own knowledge and arithmetic: the algebra of §2; the orbital periods and classifications in Tables 1 and 5 and in §6.1; the two angular separations in §7.4; the disc radii that go with the quoted King and Ritter scaling.

Reference date: 2026-11-29 (the latest date the manuscript states for this version, in §6, the public freeze; the source header gives revision 3, 2026-11-28). Coverage date: 2026-11-29.

### Summary Assessment

The manuscript asks a well-posed question and the domain facts it rests on are mostly right. I re-derived the three slopes of §2, the luminosity variant and the mass scaling, and all are algebraically correct under the stated assumptions. The orbital periods, methods and classifications of all 18 black-hole systems and the neutron-star systems agree with the values I know, to within the precision that matters here. The contamination case for GS 1354-64 is sound in its geometry and its logic.

Two headline statements go further than the physics supports, and they are the reason for the D2 score.

First, the statement that the fitted plateau "is as predicted" does not follow from the model as §2 writes it. With the quoted scaling of 40 d at a hot radius of 10^11 cm, a black hole of about 10 solar masses reaches that radius at a period near 0.2 d, not 1 d. At 1 d the same scaling gives about 160 d. So the measured level of 35-39 d is four times below what the manuscript's own formula gives at the stated break (W1).

Second, the abstract and conclusions assign a probability of 10^-4 to "slopes which simple disc models give", while §5.8 itself says that the measured two-point time is in many cases not a viscous time (W3).

Neither point touches the measured null result: no increase of the two-point decay time with period is detected, and that stands. The repair is rewording plus one feasible added comparison. The remaining findings are Minor.

### Strengths

### S1: The expected-slope algebra is correct and its provenance is stated honestly

**Evidence Anchor**: text: §2 "the other two values are our own estimates"

I re-derived each step. Eq. 1 follows from the alpha prescription. With R proportional to period^(2/3): an irradiation temperature falling as R^(-1/2) gives slope 2/3; the Kramers gas-pressure solution with viscosity rising as R^(3/4) gives 5/6; a fixed edge temperature gives 1/3. The variant 2/3 - s/4 is right, and so are the mass scaling M^(2/3) at fixed mass ratio, 0.20 dex for a factor of two, and 0.52 dex for a factor of six. The manuscript says plainly which numbers are its own and that the cited paper quotes no slope in period.

### S2: Orbital periods and classifications are accurate and the weak ones are flagged

**Evidence Anchor**: table: Table 5 (added outbursts and its caption)

The periods of A0620-00, GS 2000+25, GS 1124-68, V404 Cyg, A1524-62 and 4U 1543-47 match the values I know. In Table 1 the same holds for all 13 systems. The manuscript marks GRS 1716-249 and Swift J1753.5-0127 as lacking a radial-velocity orbit of the companion, reports the nine-system radial-velocity subsample separately, and names the two dip-period candidates. This is the right level of care.

### S3: The GS 1354-64 contamination argument is physically convincing

**Evidence Anchor**: text: §7.4 "BAT makes sharper images than MAXI and separates the two positions."

I recomputed the separations from the catalogue positions I know: about 1.82 degrees between GS 1354-64 and MAXI J1348-630, and about 0.6 degrees between MAXI J1631-479 and 4U 1630-47. Both agree with the text. The chain of evidence (coincident peak, tracking light curve, non-detection in two imaging instruments, no reported activity) is the one a specialist would ask for.

### S4: Circular period estimates are excluded

**Evidence Anchor**: text: §3.3 "because using it would make the test circular"

Excluding MAXI J0637-430, whose period was inferred from its own decay, is correct and is easy to overlook.

### Weaknesses

### W1: The plateau level is not "as predicted" for black holes under the scaling the manuscript quotes

**Severity**: Major
**Evidence Anchor**: text: §7.1 "A shallow one is not ruled out, and the plateau itself is as predicted."
**Confidence**: 4 - disc-size arithmetic is standard and I ran it; the exact wording of King and Ritter (1998) could not be opened

What is wrong. §2 quotes the scaling tau = 40 (R_h / 10^11 cm)^(5/4) d and says it applies while the whole disc is ionized, up to periods of about a day. I computed the disc radius (80 per cent of the Eggleton Roche lobe of the accretor) for a 10 solar-mass black hole with a 1 solar-mass donor:

| Period (d) | Disc radius (10^11 cm) | tau from the quoted scaling (d) |
|---|---|---|
| 0.1 | 0.65 | 23 |
| 0.2 | 1.0 | 42 |
| 0.3 | 1.35 | 58 |
| 1.0 | 3.0 | 159 |
| 2.6 | 5.7 | 352 |

So a rise that follows the quoted law up to a break at 1 d would level off near 160 d, not 40 d. A plateau of 40 d corresponds to a hot radius of 10^11 cm, which a black-hole disc reaches at a period near 0.2 d. For a 1.4 solar-mass neutron star the same calculation gives 59 d at 1 d, so the pair "40 d, about a day" fits a neutron-star accretor much better than a black hole. The manuscript's own mass scaling (§2, used in §6.4 to explain a 0.5 dex offset between neutron stars and black holes) says the same thing: one plateau value cannot be the prediction for both.

The measured level of 35-39 d is therefore about four times below the quoted scaling at 1 d, and the observed values at 0.3-0.7 d (15-36 d for all but one system) are two to three times below it. That is a real and interesting result, but it is the opposite of agreement.

Where. Abstract ("close to the predicted 40 d"), §5.5, §6.3, §7 summary ("is what the model predicts"), §7.1, §8 item 3.

Proposed fix. (a) Open King and Ritter (1998) and check what the 40 d refers to, for which accretor mass, and what limits the hot radius; I could not do this. (b) Unless the source states a mass-independent 40 d plateau for black holes, remove the agreement claim from the abstract, the summary and conclusion 3, and say instead that the level is consistent with a hot radius near 10^11 cm. (c) Add the comparison the data already allow: compute the disc radius of each system from its period, mass and mass ratio, and plot measured tau against the tau the scaling gives. The ratio is a direct estimate of the effective viscosity and can be set beside the alpha values of Tetarenko et al. (2018a). This tests the normalisation as well as the slope.

### W2: The three slopes assume a viscosity that is constant in time, which two of the three cases contradict

**Severity**: Minor
**Evidence Anchor**: equation: Eq. 1 (§2) with the three bullet cases
**Confidence**: 4 - standard thin-disc theory

The exponential decay of King and Ritter (1998) needs a viscosity at the hot edge that does not change during the decay. In the irradiation case of §2 the viscosity falls as L^(1/4), and in the Kramers case as the accretion rate to the power 3/10. Both then give decays that slow down with time and are not exponential; the Kramers case with a fixed outer radius gives a power law in time (Lipunova and Shakura 2000). Between the 90 and 10 per cent points the instantaneous e-folding time changes by a factor of about 1.8 in the irradiation case. So "at a given luminosity" is not a harmless qualifier for a two-point time measured over a factor of nine in flux.

The slopes also hold only at fixed mass and mass ratio. The proper regressor is the disc radius, not the period.

Proposed fix. State these two assumptions in §2, cite the non-exponential solutions, and add the radius-based regression suggested under W1.

### W3: The headline probability is attached to the model, but the observable is acknowledged not to be a viscous time

**Severity**: Major
**Evidence Anchor**: text: §5.8 "In each of these cases the two-point time describes the shape of the light curve, not a viscous time."
**Confidence**: 4 - spectral-state behaviour of black-hole transients

What is wrong. The body is candid: ten of 24 shape ratios are below 1, a single exponential is preferred in 3 of 24 fits, and the manuscript says the two-point time often is not a viscous time. The abstract and conclusion 2 nevertheless state that slopes "which simple disc models give" have a probability of 10^-4. That number is the probability that the band-limited two-point time has such a slope. It becomes a statement about the model only if the two-point time tracks the viscous time, which the manuscript's own §5.8 and §5.9 say it often does not.

Three physical effects make the mismatch systematic and not just noise:

1. For a bright outburst the 10 per cent point falls near the soft-to-hard transition, which occurs at about 2 per cent of the Eddington luminosity (Maccarone 2003). Fig. 1 shows this for MAXI J1820+070, where the 10 per cent point sits on the steep drop at the transition. The lower point of the two-point time is then set by the state change.
2. In the soft state the 2-10 keV flux falls faster than the bolometric flux as the disc cools, by an amount that depends on the peak disc temperature and so on mass and Eddington ratio.
3. In the hard state the flow is generally taken to be radiatively inefficient, so the X-ray luminosity falls faster than the accretion rate. Hard-state-only outbursts (GRS 1716-249, Swift J1753.5-0127, GS 1354-64) are in the sample, and GRS 1716-249 is the most influential system.

The manuscript notes the band and state issue in general terms (§2 last paragraph, §7.1 fourth paragraph), so this is not an omission. The problem is that the caveat is absent from the two places most readers will see.

Proposed fix. In the abstract and conclusion 2, say that the excluded quantity is the slope of the 2-10 keV two-point decay time, and that this tests the model only to the extent that this time traces the viscous time. If feasible, add a subsample of outbursts with a soft state whose 90-to-50 per cent interval lies wholly in the soft state, and report it as exploratory. Cite Maccarone (2003) and Dunn et al. (2010) for the transition luminosity and the state-dependent band fraction.

### W4: Random differences in alpha add scatter; they do not hide a slope

**Severity**: Minor
**Evidence Anchor**: text: §7.1 "of a factor of a few would hide a slope of the size predicted"
**Confidence**: 4 - follows from Eq. 1 and the manuscript's own power analysis

A slope of 2/3 over the 1.8 dex period range is a factor of about 16 in decay time. Differences in alpha or irradiation of a factor of a few that are unrelated to period add 0.3-0.5 dex of scatter. The fit already has an intrinsic-scatter term (0.20 dex measured), and the power analysis says such a slope would be detected in essentially every simulation. To flatten the slope from 2/3 to the measured 0.13, alpha times the edge temperature must rise systematically with period, roughly as period^0.5, a factor of about nine across the sample. The other route is that the hot radius does not scale with the disc radius. The sentence that the result "can also be read as evidence" that these quantities differ between systems should be replaced by one of these two specific statements. A systematic rise of alpha with disc size is a strong claim and should be compared with the alpha values of Tetarenko et al. (2018a), which were derived from the same kind of decay with radii from the orbit.

### W5: Three attributions to the two founding papers need to be checked against the source

**Severity**: Minor
**Evidence Anchor**: text: §1 "state the prediction in this form: the decay time should on average increase with orbital period, but level off at about"
**Confidence**: 2 - I could not open either paper; this is a request to verify

Please verify, with page or equation: (a) that King and Ritter (1998) state the saturating prediction in the words given, and whether "about a day" and "40 d" are theirs for black holes or for a generic accretor; my recollection is that their abstract quotes an exponential timescale of 20-40 d, which would make 40 d a typical value and not a plateau level; (b) that the scaling with R^(5/4) is their equation (34), a high number for a seven-page letter; (c) that Shahbaz et al. (1998) take the disc at 80 per cent of the Roche lobe. Finding W1 depends on (a).

### W6: The luminosity test compares with a proposal that the manuscript does not state

**Severity**: Minor
**Evidence Anchor**: text: §6.5 "The pattern goes the way that was proposed: no dependence at short periods and a positive one at long periods."
**Confidence**: 4 - checked against §2 of the manuscript

§2 predicts a weak negative dependence on luminosity where the disc is fully ionized (tau falls as L^(-1/4), or as the accretion rate to the power -3/10), and a positive one only where the hot radius is set by the luminosity. "No dependence at short periods" is not stated anywhere before §6.5. The measured short-period slope, -0.06 (-0.37 to 0.32), cannot tell zero from -0.25. Please state where the proposal was made (the frozen plan, presumably) and give the expected values.

Two smaller points in the same test. The Crab conversion of 2.12e-8 erg per cm^2 per s is cited to a paper that worked in 2-12 keV, while it is applied to 2-10 keV fluxes; please confirm the band. A Crab-unit conversion assumes a Crab-like spectrum, which a soft-state disc spectrum is not, so the band-limited Eddington ratios of soft and hard peaks are not on one scale. I checked one value: 4U 1543-47 at 9.96 Crab, 7.5 kpc and 9.4 solar masses gives a ratio near 1.2, consistent with the stated upper end of the range.

### W7: The neutron-star sample is not like-for-like, and the mass argument selects one of three cases

**Severity**: Minor
**Evidence Anchor**: figure: Fig. 6b
**Confidence**: 3 - knowledge of the individual systems; no check of the 71 measurements

The manuscript already calls this sample descriptive and flags GRO J1744-28. Three further points. (a) Three more of the seven are accreting pulsars (SAX J1808.4-3658, MAXI J1816-195, and GRO J1744-28 itself), whose decays are known to show a sharp drop that is usually attributed to the magnetosphere or to the cooling front, not to the viscous time. (b) 1A 1744-361, at the shortest period, lies a factor of about five above the fitted line in Fig. 6b, so the two short-period points disagree with each other and the slope rests on SAX J1808.4-3658 at one end and GRO J1744-28 at the other. (c) The offset of 0.49 dex is compared with 0.52 dex from the edge-pinned case, which §2 calls a limiting case; the other two cases give different mass exponents (between about 7/12 and 5/6 at fixed mass ratio by my derivation), and at fixed period the donor mass, not the mass ratio, is the same in the two classes. With the donor mass held fixed I get about 0.54 dex for the edge-pinned case, so the number survives, but the text should say that it is one of several possible values. Irradiation is also stronger for a neutron star at a given accretion rate, which the comparison ignores.

### W8: Theory and observation of decay shapes and of alpha from light curves are thinly covered

**Severity**: Minor
**Evidence Anchor**: absence: §1, §2, §7.1 and references.bib — expected citation of work on non-exponential viscous decays, alpha from X-ray light curves, the irradiation stability criterion and the transition luminosity; checked main.tex lines 1-704 and every entry of references.bib
**Confidence**: 4 - I know this literature; the listed works are ones I am confident exist

The bibliography covers the two founding papers, two reviews, the Tetarenko et al. and Dubus et al. series and the two prior timescale compilations. That is adequate for the central comparison. Missing, and directly relevant to §2 and §7.1: the analytic viscous-decay solutions that are not exponential (Lipunova and Shakura 2000); alpha from a modelled black-hole light curve with self-irradiation (Lipunova and Malanchev 2017, on 4U 1543-47, a sample member); the need for a radius-dependent alpha to get exponential decays (Cannizzo, Chen and Livio 1995); decay "knees" and disc radii from light curves in both black-hole and neutron-star transients (Powell, Haswell and Falanga 2007), which bears on the neutron-star comparison; the irradiation stability criterion that sets which systems are transient (van Paradijs 1996; King, Kolb and Burderi 1996; Coriat, Fender and Dubus 2012); and the state-transition luminosity (Maccarone 2003; Dunn et al. 2010). The irradiation-driven wind model applied to GX 339-4 outburst by outburst (Tetarenko et al. 2020) is relevant to the within-system scatter of §5.6.

The characterisation of the two prior studies reads as fair and specific, and matches what I recall of Yan and Yu (2015). I could not check the description of Saraswati et al. (2025).

### W9: MAXI J1631-479 had a real outburst, and one 4U 1630-47 row sits oddly with the confusion flag

**Severity**: Minor
**Evidence Anchor**: table: Table 2, row 4U 1630-47 with peak MJD 58687.5
**Confidence**: 3 - the 2018-19 outburst of MAXI J1631-479 is well documented; the 2019 activity of 4U 1630-47 I cannot confirm

§5.1 says the MAXI light curve of MAXI J1631-479 "simply repeats" that of 4U 1630-47, and conclusion 7 says it is "dominated by" it. MAXI J1631-479 had a genuine, bright outburst from late 2018 into 2019, confirmed by pointed instruments, during which it was the brighter of the two. The statement is right for the other windows and wrong for that one; the direction of contamination then is from MAXI J1631-479 into 4U 1630-47, as §7.4 half says. Please reword. Also, §7.4 says the 2019 outburst of 4U 1630-47 is flagged, yet Table 2, which lists only unconfused outbursts, has a 4U 1630-47 row peaking at MJD 58687.5 (2019 July). Please say whether this is a different event and how it was separated from the tail of MAXI J1631-479. Neither source is in the period test, so the result is not affected.

### W10: Small inconsistencies in source names, one period and one period reference

**Severity**: Minor
**Evidence Anchor**: table: Table 1, row MAXI J1659-152
**Confidence**: 3 - values from memory of the cited papers

(a) The dip period of MAXI J1659-152 that I know is 2.414 h, which is 0.1006 d; the table has 0.1004. The difference is 0.2 per cent and immaterial, but the footnote says the value was compared with the original. (b) The source is "A1524-62" in the text and Table 5 and "A 1524-61" in the title of the cited paper; pick one and give the alias. (c) The period of Cen X-4 is cited to a polarimetry paper; cite the original period measurement. (d) §7.4 lists the outbursts of GS 1354-64 as 1987, 1997, 2015 and 2025-26; an earlier event (Cen X-2, 1966-67) has been tentatively associated with it and could be mentioned as uncertain. (e) "the Eddington rate, the largest rate that the black hole can accept" (§2) is not correct as physics; accretion above that rate is possible, and V404 Cyg in the sample is a likely example. Say "the rate at which the luminosity reaches the Eddington limit".

### Detailed Comments

**Literature review.** Reference date 2026-11-29, stated in §6. Integration quality is good for the two prior studies: the manuscript explains why they disagree and tests each explanation. The research gap (no formal test with intrinsic scatter on a sample including post-2016 outbursts) is plausible; I know of no such study, though Tetarenko et al. (2018a) used the same relation in the other direction to derive alpha, and that link deserves more than one sentence.

**Theoretical framework.** Appropriate, and applied with more depth than is usual for a timescale compilation. The limitation is that the framework is used for its slope only. Its normalisation, which the manuscript quotes, is a stronger test and gives a different answer (W1).

**Argument accuracy.** No factual error found in the system parameters. The physical reading of the null result needs tightening (W1, W3, W4). The GX 339-4 trend with date is properly labelled a hint; Fig. 4b shows it clearly, with the 2010 MAXI point as the exception.

**Contribution.** Empirical and incremental: an upper limit on the slope of the two-point decay time against period (0.37 at 95 per cent in the extended test), a measurement of within-system scatter in GX 339-4, a reproducibility estimate for the two-point method, and the retraction of one published outburst. The claim that the model slopes are excluded is the part at risk of overclaiming.

#### Missing Key References

- Lipunova and Shakura (2000): non-exponential viscous decay with fixed outer radius.
- Lipunova and Malanchev (2017): alpha from the 2002 light curve of 4U 1543-47 with self-irradiation.
- Cannizzo, Chen and Livio (1995): exponential decays and the alpha law in black-hole transients.
- Powell, Haswell and Falanga (2007): decay knees and disc radii in transient decays.
- van Paradijs (1996); King, Kolb and Burderi (1996); Coriat, Fender and Dubus (2012): the irradiation stability criterion.
- Maccarone (2003); Dunn et al. (2010): transition luminosity and state-dependent spectra.
- Tetarenko et al. (2020): irradiation by thermal winds in GX 339-4, outburst by outburst. I am confident of the paper and less sure of the exact title wording.

All of these were published well before the coverage date.

#### Later Work the Authors May Want to Note

None.

~~~yaml suggested-references
- title: "New solution to viscous evolution of accretion disks in binary systems"
  authors: ["Lipunova, G. V.", "Shakura, N. I."]
  year: "2000"
  doi: null
  arxiv_id: null
- title: "Determination of the turbulent parameter in accretion discs: effects of self-irradiation in 4U 1543-47 during the 2002 outburst"
  authors: ["Lipunova, G. V.", "Malanchev, K. L."]
  year: "2017"
  doi: null
  arxiv_id: null
- title: "The Accretion Disk Limit Cycle Instability in Black Hole X-Ray Binaries"
  authors: ["Cannizzo, J. K.", "Chen, W.", "Livio, M."]
  year: "1995"
  doi: null
  arxiv_id: null
- title: "Mass transfer during low-mass X-ray transient decays"
  authors: ["Powell, C. R.", "Haswell, C. A.", "Falanga, M."]
  year: "2007"
  doi: null
  arxiv_id: null
- title: "On the Accretion Instability in Soft X-Ray Transients"
  authors: ["van Paradijs, J."]
  year: "1996"
  doi: null
  arxiv_id: null
- title: "Black Hole Binaries and X-Ray Transients"
  authors: ["King, A. R.", "Kolb, U.", "Burderi, L."]
  year: "1996"
  doi: null
  arxiv_id: null
- title: "Revisiting a fundamental test of the disc instability model for X-ray binaries"
  authors: ["Coriat, M.", "Fender, R. P.", "Dubus, G."]
  year: "2012"
  doi: null
  arxiv_id: null
- title: "Do X-ray binary spectral state transition luminosities vary?"
  authors: ["Maccarone, T. J."]
  year: "2003"
  doi: null
  arxiv_id: null
- title: "A global spectral study of black hole X-ray binaries"
  authors: ["Dunn, R. J. H.", "Fender, R. P.", "Körding, E. G.", "Belloni, T.", "Cabanac, C."]
  year: "2010"
  doi: null
  arxiv_id: null
- title: "Thermally driven disc winds as a mechanism for X-ray irradiation heating in black hole X-ray binaries: the case study of GX339-4"
  authors: ["Tetarenko, B. E.", "Dubus, G.", "Marcel, G.", "Done, C.", "Clavel, M."]
  year: "2020"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors

1. For which accretor mass, and from which limit on the hot radius, does the 40 d plateau of King and Ritter (1998) follow? What does their scaling give for each of your systems when the disc radius is computed from the period, mass and mass ratio?
2. Which of the 32 outbursts in the extended sample reached the soft state, and for which of them does the 10 per cent point fall after the return to the hard state?
3. Do the masses in your source table correlate with period in this sample? If the long-period systems are also the more massive ones, the expected slope is steeper than 2/3 and the tension grows; if the reverse, it shrinks.
4. Where was the "no dependence at short periods, positive at long periods" pattern for the luminosity test proposed, and with what expected slopes?
5. Is the 4U 1630-47 row at MJD 58687.5 in Table 2 distinct from the flagged 2019 outburst?
6. The 2025-26 outburst of GS 1354-64 and the 2026 outbursts in Table 2 are later than anything I can check. Are there published reports (for example telegrams) that can be cited for them?

### Basis for the D2 score

The block is repairable and narrow. It rests on W1 and W3 together: two statements in the abstract and conclusions (the plateau "close to the predicted 40 d", and the 10^-4 probability attached to model slopes) say more than the physics in the manuscript supports. The measured null result, the upper limit on the slope, the within-system scatter and the contamination case are not in question. If the source check requested in W5 shows that King and Ritter (1998) do state a 40 d plateau for black-hole accretors, W1 reduces to a request to reconcile that statement with their own R^(5/4) scaling, and the remaining issue would be W3 alone.
