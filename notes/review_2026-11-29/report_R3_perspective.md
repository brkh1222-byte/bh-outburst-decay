contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "a stated implication for a neighbouring field goes beyond the evidence presented without a caveat"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Peer Reviewer 3 (perspective seat, R3). Identity as configured: instrument and archive scientist for X-ray all-sky monitors, with a practical-reuse view of catalogues and pipelines. I do not judge the statistical inference or the disc theory. Calibration status of this review: `NOT_CALIBRATED`.

### Coverage

criteria_binding_unavailable

Read:

- `main.tex`, all 704 lines: header comments, abstract, §1 to §8, Acknowledgements, AI-use, funding and ethics statements, Data Availability, Tables 1 to 6 and all six figure captions.
- Fig. 1 to Fig. 6: the PDF file of each figure was viewed (`fig1_lightcurves.pdf`, `fig2_validation.pdf`, `fig3_tau_porb.pdf`, `fig4_shapes.pdf`, `fig5_decay_fits.pdf`, `fig6_extended.pdf`). No PNG was used.
- `references.bib`, all 67 entries. I read the entries; I did not check any of them against ADS or Crossref (no network access).
- `git log` of the repository, metadata only: hashes, author and committer dates, messages, file names, branch decorations. No file contents were shown.
- The sprint contract, my card and my Phase 1 output.

Not read:

- The compiled `main.pdf`. The page renderer was not available in this session, so I did not view the typeset layout, table fit or float placement. Nothing below depends on it.
- Any file of the data release (plan, amendment, override file, code, result tables, QC plots). I saw file names in the commit record only.
- Any cited paper. Statements below about what Saraswati et al. (2025), Yan and Yu (2015), Chen et al. (1997) or the MAXI documentation say are not checked. Where a finding depends on such a statement, it is worded as a request to verify.
- Whether the repository is public, which branch is its default, and when any commit was pushed.

No instruction-like text addressed to reviewers or to AI agents was found in the manuscript.

### Summary assessment

The manuscript is unusually easy to follow for a reader outside the specialty. Terms, units and statistical concepts are defined where they first appear, and the limits of the result are stated. On accessibility alone D4 would pass.

The warn comes from two statements that reach into instrument and archive practice and are worded more firmly than the evidence shown supports. The first is the correction of another group's published 2019 outburst of GS 1354-64. The evidence chain is good and I think the identification is probably right, but the abstract and the conclusions state it as established while §7.4 says that the original light curve was not reproduced and that a flux factor of about 4 is unexplained. The claim has no figure. The second is the "public commit before the test" statement. The commit record is consistent with it, but a commit date is not a timestamp that a reader can check independently.

Beyond these, the catalogue has no systematic neighbour audit, one hand exclusion that moves the headline upper limit lacks an independent instrument diagnosis, and the archival remeasurements are described without the facts an archive user needs (native cadence, field of view, confusion). None of these invalidates the main result. The main result remains understandable and the interdisciplinary claims are mostly supported.

Counts: 4 Major, 11 Minor, 0 Critical.

### Check of the public-freeze statement against the commit record (Review Focus item 7)

What the commit record shows:

- Commit `a3f88ab` has author and committer date 2026-11-29 15:53:14 +08:00, which is 07:53:14 UTC. This agrees with the manuscript's "07:53 UTC". Its message is "FREEZE: analysis plan, inputs and code of the extended test (before running it)". The files listed include the extended plan and its SHA-256 file, the input tables, the extended override file, the measurement and test scripts, and the power results.
- The next commit, `0844dd7`, is dated 15:59:12 +08:00 (07:59:12 UTC), about six minutes later. Its message is "Extended test run after the public freeze: result and paper update". It is the first commit whose file list contains `results/extended/extended_results.json`, the run log, the chains and Fig. 6.
- So the order (plan commit, then result commit) and the stated time are consistent with the manuscript.

What the commit record cannot show:

- Git stores the dates that the committing machine supplies. They can be set by the user. Git does not record when a commit was pushed. I could not check the hosting service (no network access). I therefore cannot confirm that `a3f88ab` was on a public host before the test was run, and neither can a reader who has only the repository.
- The local branch `research-plan` and its remote copy hold all commits after 2026-11-24, including the freeze. The local `main` and `origin/main` stop at commit `ba38f87` of 2026-11-24. I could not check which branch the public repository shows by default. If it is `main`, a visitor will not see the freeze commit or the released tables without knowing the branch name.
- The file list of `a3f88ab` includes measured timescale tables for the added data. This agrees with the manuscript's own statement that the decay times had been seen before the plan was fixed.

### Stakeholder check (Review Focus item 8)

Who the manuscript assumes will use the work. Three groups: people who build outburst catalogues from MAXI light curves (§7.4 last sentence), people who merge two-point timescales from several groups (§7.3 recommendations), and people who compare disc-instability predictions with data (§7.1). The recommendations in §7.3 are practical and cheap to follow. The catalogue user is served by the released selected-point dates, but not yet by a per-window list of manual decisions (W9) or a neighbour audit (W3).

Who is affected by the correction claim and the flux discrepancies.

- Saraswati et al. (2025). The manuscript says that one of their events belongs to another source, that their post-2015 peak fluxes are 1.6 to 2.0 times the present ones, that they gave no fit or figure for their period relation, and that they used the on-demand service with its default aperture. I could not check any of these against their paper. The manuscript does not say that these authors were contacted (W10). The flux discrepancy is attributed to their scaling, while the present conversion factors carry no citation (W7).
- Yan and Yu (2015). Their values enter as published, with an added method error. The manuscript's result agrees with theirs. The treatment looks fair. The +0.16 dex offset against the present MAXI values is reported, and it matters most for the system with the shortest period (W8).
- The MAXI team. The manuscript implies that the on-demand default aperture, used without inspecting the image, produced the event. The default radius and the documentation text are stated without a citation or URL (W10).
- Users of other compilations that may have taken the 2019 event from the published table. They are served by the correction, if it is confirmed.

Which systems and outbursts fall outside the sample by construction. The manuscript states several: systems without an independent period, neutron stars, events below 0.1 Crab in 2 to 10 keV (which removes most hard-state outbursts, as §7.5 says), globular-cluster sources, and outbursts with a catalogued plateau or a limit. It does not state these:

- Outbursts shorter than about one to two weeks. The detector needs a seven-day running median above 0.05 Crab, and it found no window for the 2015 outburst of V404 Cyg (W11).
- Sources that a neighbour dominates. All 13 windows of MAXI J1631-479 are flagged, so this black-hole candidate drops out entirely, whatever its own outbursts were.
- The 3 of 27 table entries with no MAXI standard light curve. They are counted but not named.
- Outbursts that do not return to quiescence (Swift J1753.5-0127 is removed from the MAXI set for this reason) and long-plateau events (H 1705-250, GRS 1716-249 in 1993). Both exclusions remove long decays. The manuscript reports them but does not discuss their direction.
- The two sources that supply 11 of the 24 catalogue rows, 4U 1630-47 and H1743-322, have no period and so play no part in the test. A reader of the abstract could take "24 unconfused bright outbursts of 13 sources" to be the test sample. §5.1 corrects this, the abstract does not.

### Strengths

### S1: Units and terms are defined for an outside reader
**Evidence Anchor**: text: §3 "that is, as a fraction of the brightness of the Crab Nebula in the same instrument and energy band"
Crab units, MJD, dex, e-folding time, window, source confusion, prior, posterior and power are each explained in one sentence at first use. A reader from another field can follow what was measured.

### S2: The contamination case uses instruments that can separate the two positions
**Evidence Anchor**: text: §7.4 "BAT makes sharper images than MAXI and separates the two positions."
The chain goes from the MAXI light-curve correlation to two coded-mask instruments with far better angular resolution, and then to a search for pointed observations. This is the right kind of evidence for a confusion claim. The manuscript also names its two open points itself.

### S3: The released table carries the selected points
**Evidence Anchor**: text: §7.3 "report the dates and fluxes of the selected 90, 50 and 10 per cent points"
This is the single most useful thing for a downstream user of two-point timescales, and the manuscript does what it recommends.

### S4: Hand decisions that could favour the result are reported both ways
**Evidence Anchor**: table: Table 6, row "With the 4U 1755-338 event"
The effect of the hand exclusion is shown with its full interval, and §7.5 repeats that the upper limit would be 0.62 with the event.

### S5: The band dependence of the decay time was measured, not assumed
**Evidence Anchor**: table: Table 4, rows "Our outbursts in MAXI 2--20 keV" to "Our outbursts in BAT 15--50 keV"
The same windows were remeasured in three MAXI bands and in BAT. This tells a user how far a decay time from one band can be carried to another.

### S6: The commit order agrees with the stated freeze
**Evidence Anchor**: dataset: git log of the repository, commits a3f88ab (07:53:14 UTC) and 0844dd7 (07:59:12 UTC)
The plan commit precedes the first commit that contains extended-test results, and its time matches the manuscript. The limits of this check are given above and in W2.

### Weaknesses

### W1: The correction of another group's event is stated as established while two checks remain open and no figure shows it
**Severity**: Major
**Evidence Anchor**: text: §7.4 "Two points remain open. We have not reproduced their light curve."
**Confidence**: 4 — construction and confusion checking of all-sky-monitor light curves

What is wrong. The abstract says "We also show that a published 2019 outburst of GS 1354-64 is contamination", and conclusion 7 says the same. §7.4 says that the published light curve was not reproduced and that the published peak is about 4 times the present one for this source in 2015 as well as in 2019. In 2015 MAXI J1348-630 was not active, so contamination cannot explain that factor. An unexplained factor that is specific to this source means that the published GS 1354-64 light curve is not yet understood. The sentence "Neither affects the identification" is an assertion, not a demonstration.

Three further gaps. (a) No figure supports the claim: no overlay of the two MAXI light curves, no BAT light curve of GS 1354-64, no JEM-X image. This is one of the headline results. (b) The abstract and conclusion 7 say that Swift/BAT "images" show no source. §7.4 item (iii) uses the BAT transient-monitor light curve; no BAT image is described. (c) The Pearson coefficient of 0.84 is lower than I would expect for pure leakage from a source of several Crab. It may be noise at low flux, but the manuscript does not say.

Proposed fix. Request the on-demand light curve of GS 1354-64 with the default settings for 2019 and for 2015, and show whether it reproduces the published 1.92 Crab peak and the factor of 4. Add one figure with the two MAXI light curves, the BAT light curve of GS 1354-64, and the JEM-X mosaic with both positions marked. Add a simple expected-leakage estimate for a 1.6 degree aperture at 1.82 degrees from a source with the GSC point-spread function, and compare it with the ratio of the published peak to the peak of MAXI J1348-630 on the same flux scale. Replace "images" by "light curve" for BAT, or inspect the BAT survey image and say so. Until the reproduction is done, word the abstract as "we find that ... is most likely contamination" and name the open point there.

### W2: The public-freeze timestamp is not independently checkable as described
**Severity**: Major
**Evidence Anchor**: text: §7.5 "which is a timestamp others can check"
**Confidence**: 4 — public release and versioning of catalogues and pipelines; commit metadata inspected directly

What is wrong. The abstract, §6 and conclusion 2 rest the standing of the extended test on a plan "fixed publicly beforehand". The commit record is consistent with this (see the check above). But commit dates are supplied by the author's machine, git records no push time, and the result commit follows the freeze commit by six minutes. A reader who clones the repository sees an order of commits, not a public timestamp. The hosting service's own push record may exist, but the manuscript does not cite it and such records are not permanent. The freeze cannot be made verifiable after the fact, so the wording must match what can be shown.

Proposed fix. State exactly what evidence exists: the commit hash, its date as recorded by git, and any host-side record of the push time, with how a reader can retrieve it. Deposit the repository at the freeze commit and at the final commit in an archive that assigns its own deposit date and a DOI, and cite both. State which branch holds the release. Change "a timestamp others can check" to a statement of what can and cannot be checked. Add the timestamps of the run log to the release so that the six-minute interval can be seen to contain the run.

### W3: The catalogue has no systematic neighbour audit, although the manuscript recommends one to others
**Severity**: Major
**Evidence Anchor**: absence: §3.2, §5.1 and §7.4 — expected a per-source list of bright catalogued neighbours within the MAXI point-spread function with the outcome of a confusion check for each; checked §3.1 to §3.3, §5.1, §7.4, Table 1, Table 2, Data Availability
**Confidence**: 3 — source confusion in slit-camera monitors; I did not inspect the light curves

What is wrong. §7.4 ends by telling catalogue builders to check every outburst of a source with a bright neighbour within about 2 degrees. The manuscript describes confusion checks for two pairs only (GS 1354-64 with MAXI J1348-630, and MAXI J1631-479 with 4U 1630-47). One confused window was found only after the first results (§4.5). That is a sign that the screening was case by case. Several catalogue sources lie in crowded Galactic-bulge and plane fields (H1743-322, EXO 1846-031, MAXI J1727-203, GRS 1716-249, MAXI J1803-298, 4U 1630-47). Table 2 calls its 24 outbursts "not affected by source confusion", but the manuscript shows this for a few of them only. BAT is said to be used to confirm identity "of sources that may be confused", without a list of which windows were checked and with what result.

Proposed fix. For every source in the source table, list the catalogued neighbours within about 3 degrees and their flux range during each window. For each of the 24 bright windows, give the BAT (or other) confirmation and its outcome in a table column or in the release. State the rule that decides a confusion flag, so that it can be applied by others.

### W4: The hand exclusion of the 4U 1755-338 event has no independent instrument diagnosis
**Severity**: Major
**Evidence Anchor**: text: §6.1 "because we suspect that it is not real but an effect of the instrument"
**Confidence**: 3 — MAXI data artefacts in general; I did not see this light curve

What is wrong. With this event the 95 per cent upper limit on the slope is 0.62; without it, 0.37. The headline constraint on steep slopes therefore depends on a manual decision, and the manuscript says that the decision was made with knowledge of the event's decay time and period. The reason given is a description of the light-curve shape (a 12-day climb, a gap, a low flux after the gap, repeated twice). No check against a second instrument, the scan geometry or a neighbouring source is reported. The manuscript is open about the effect, which I credit (S4), but the diagnosis itself is a suspicion.

Proposed fix. Test the artefact hypothesis with information that does not involve the decay time: the BAT light curve of 4U 1755-338 over the same days; the MAXI hardness (2 to 4 against 4 to 10 keV) during the climb; the light curves of the nearest bright catalogued sources on the same days; and the spacing of the three repeats compared with the precession period of the ISS orbit (about 70 days, from memory; please verify), since artefacts tied to Sun angle or scan coverage tend to recur on that period. Report all windows of this source and their status. If the event cannot be shown to be instrumental, the primary result should be given with both limits side by side in the abstract.

### W5: The JEM-X upper limit is given without its derivation
**Severity**: Minor
**Evidence Anchor**: text: §7.4 "Allowing for the image noise that surrounds so bright a source"
**Confidence**: 3 — coded-mask imaging in general, not JEM-X analysis in detail

The measured flux at the position of GS 1354-64 is negative at five times its quoted error. So the quoted error does not describe the real noise near a bright source, as the manuscript implies. The step from there to "below 1.2 per cent" is not described. The conclusion is safe by a wide margin (the published peak would need tens of per cent of MAXI J1348-630), so this is a matter of documentation. Please state how the limit was derived (for example the scatter of pixel values in an annulus at the same distance from MAXI J1348-630), the off-axis angles of GS 1354-64 in the pointings used, and why the mosaic covers three days and not all 103 pointings. Add the mosaic request script and the product to the release.

### W6: The archival remeasurements lack the instrument facts a user needs, and the added 0.10 dex is not derived
**Severity**: Minor
**Evidence Anchor**: text: §6.1 "Because the instrument and the energy band differ from MAXI, we added"
**Confidence**: 3 — archival monitor data in general; instrument details below are from memory

Four of the six added decay times come from Ariel V, Ginga and Vela 5B monitor data. The manuscript says they were "binned to one day". To my memory the public Vela 5B light curves have a native sampling of 56 hours or longer, and the Ginga monitor observed each source at intervals of a day or more; please verify and state the native cadence of each product. If the native sampling is coarser than a day, the acceptance rule "at least eight daily points" means something different from what it means for MAXI. These instruments also had fields of view of several degrees (a fan beam for Ginga), far wider than MAXI's. The manuscript's own confusion advice is not applied to them. For Vela 5B in 1971, 4U 1543-47 has the recurrent transient 4U 1608-52 at roughly 6 degrees (my estimate; please verify), and the same monitor data are used for that source in the neutron-star sample. The 0.10 dex is a stated number with no basis given, while the manuscript's own band test shows a scatter of 0.17 dex between 2 to 10 and 4 to 10 keV. The injection test was not repeated at archival cadence and noise. The result does not change when catalogue values replace the remeasurements, so the test is not at risk. Please add: native cadence and field of view per instrument, a confusion statement per remeasured outburst, a derivation of the added error, and the peak fluxes of Chen et al. (1997) beside the remeasured ones in Table 5 as a calibration check (the 26 Crab given for A0620-00 is lower than the value I remember being quoted for that outburst; I could not check this).

### W7: The Crab conversion factors have no source, and the flux-scale difference is assigned to the other group without a test
**Severity**: Minor
**Evidence Anchor**: text: §7.2 "This points to a difference in how the fluxes were scaled to the Crab, or in the energy band."
**Confidence**: 3 — Crab normalisation across monitors and bands

§3.1 gives "the MAXI team's Crab rates" with no citation or URL, and `references.bib` has no entry for them. §7.2 and §7.4 then report that published peak fluxes are 1.6 to 2.0 times the present ones and suggest the cause lies in the other group's scaling. A factor of 1.85 in flux scale decides which events pass a 0.1 Crab cut, so it matters for anyone merging the samples. The manuscript shows no independent check of its own scale. Please cite the source of the Crab rates, show the MAXI Crab light curve reduced with the same code (it should sit at 1), and compare a few peak fluxes with values published by the MAXI team for the same outbursts. Note also that a source softer than the Crab has a different Crab fraction in 2 to 10 and 2 to 12 keV; say how large this is for a soft-state spectrum.

### W8: The shortest-period system enters with a value that depends on the instrument by about a factor of two
**Severity**: Minor
**Evidence Anchor**: figure: Fig. 2a, the three circles (this work against Yan and Yu) at reference values of about 7 to 11 d
**Confidence**: 2 — read from the figure; I cannot tell which circle is which outburst

In Fig. 2a the three faint 2010 outbursts have present values of 14 to 16 d against published ASM values of about 7 to 11 d. §5.2 names MAXI J1659-152 among them and attributes the difference to noise in the ASM data. MAXI J1659-152 is the system with the shortest period and one of the two most influential systems (§5.4: the slope is 0.06 without it). The check "ASM values shifted by +0.16 dex" moves the other systems, not this one. Please report the slope with the published ASM value for MAXI J1659-152 in place of the MAXI value, and show both light curves with the selected points so that a reader can see which 10 per cent point is the reliable one.

### W9: The manual decisions are summarised, not listed
**Severity**: Minor
**Evidence Anchor**: text: §3.2 "the removal of two short spikes"
**Confidence**: 4 — catalogue documentation practice

The override file is said to record every manual decision with its reason, but the manuscript does not say how many decisions it holds, and it does not identify the two spikes (source and date) or the two BAT intervals' "known problems" (no reference). Data Availability does not list the override file by name. A short appendix table (source, MJD range, decision, reason, date of the decision relative to the first run) would let a catalogue user see exactly which windows were touched by hand.

### W10: The manuscript does not say that the authors of the corrected sample were contacted, and gives no source for the on-demand default
**Severity**: Minor
**Evidence Anchor**: absence: §7.4, Acknowledgements and Data Availability — expected a statement that the authors of the corrected sample were contacted, and a citation or URL for the on-demand default aperture and its documentation; checked §7.2, §7.4, §8, Acknowledgements, Data Availability, references.bib
**Confidence**: 3 — practice for corrections to published catalogue entries

A correction to a named group's table is normally preceded by a message to that group. They can confirm the extraction settings in minutes, which would also close the first open point of W1. The statements that they used the on-demand service, that its default radius is 1.6 degrees and that its documentation asks users to inspect the image are given without a reference. I could not check them. Please contact the authors and the MAXI help desk, state the outcome, and cite the documentation with an access date.

### W11: The detector excludes short outbursts by construction, and this is not listed among the limits
**Severity**: Minor
**Evidence Anchor**: text: §3.2 "A seven-point (seven-day) running median must exceed"
**Confidence**: 3 — transient detection in daily monitor data

§6.1 reports that no window was found for the short 2015 outburst of V404 Cyg, which reached very high fluxes for about two weeks. A seven-day median threshold cannot start a candidate on an event with few bright days. V404 Cyg is the only system above 3 d and enters with a 1989 catalogue value only. Together with the set-aside 4U 1755-338 event (a two-point time of 1.9 d), the two shortest candidate events both end up outside the sample. Short events at long periods would lower the fitted plateau and the slope, so the omission does not help the manuscript's main conclusion, but it bears on the statement that the plateau agrees with 40 d. Please add this to §7.5, give the detector's completeness against duration from the injection test, and report what the estimator gives for V404 Cyg in 2015 when a window is set by hand.

### W12: The injection test does not cover the decay shapes that dominate the real sample
**Severity**: Minor
**Evidence Anchor**: text: §5.2 "The artificial outbursts are single exponentials only."
**Confidence**: 4 — injection-recovery validation of light-curve pipelines

The manuscript states this limit. Its weight is larger than the text suggests: §5.8 finds that a single exponential is preferred for 3 of 24 real decays. The test therefore validates the estimator on the rarest shape. It also does not say whether the injected outbursts passed through the window finder, the splitting rules and the baseline subtraction, or only through the estimator, and all four host sources are free of a bright neighbour as far as the manuscript says. Please inject scaled copies of real light curves (for example the MAXI J1820+070 and 4U 1543-47 decays) and exponential-then-linear shapes, state which pipeline stages the injections pass through, and add one host with a known bright neighbour.

### W13: The release as described has no fixed version and omits several inputs
**Severity**: Minor
**Evidence Anchor**: text: Data Availability "all code needed to reproduce the figures and tables are available at"
**Confidence**: 4 — reuse of public catalogues and pipelines

The statement gives a repository address with no commit hash, tag or DOI for the version that matches the manuscript. It does not list snapshots of the downloaded light curves with download dates; the MAXI standard products are revised over time and the study window ends in the month of writing, so a later download may not reproduce the table. It does not list the HEASARC archival light curves, the JEM-X products, the extended plan, or the override files. It points to MAXI and BAT pages but not to the archival and INTEGRAL sources. Please archive a tagged release with a DOI, include the input light curves as downloaded (or checksums and dates if redistribution is not allowed), and name every file class in the statement.

### W14: One flagged window cannot be identified from the text
**Severity**: Minor
**Evidence Anchor**: table: Table 2, row 4U 1630-47 with peak MJD 58687.5
**Confidence**: 3 — reading of the tables against §7.4

§7.4 says that "the 2019 outburst of 4U 1630-47" is flagged because it overlapped with MAXI J1631-479. Table 2, which holds unflagged outbursts only, contains a 4U 1630-47 outburst that peaked at MJD 58687.5, which is in 2019. Presumably a different 2019 window is meant. Please give the MJD range of each of the 16 flagged windows.

### W15: Legends and labels cover data points in three figures
**Severity**: Minor
**Evidence Anchor**: figure: Fig. 2a, legend box at upper right, which covers three plotted points
**Confidence**: 5 — the figure PDFs were viewed

In Fig. 2a the legend lies over three points near 100 to 140 d, including the two largest values. In Fig. 1 (first panel) the legend covers the 10 per cent rise point. In Fig. 6a the label "A0620-00" overlaps two symbols. For a validation figure the covered points are the ones a reader most wants to see. Move the legends outside the axes.

### Questions for the authors

1. Does the on-demand light curve of GS 1354-64 with default settings reproduce the published 2019 peak, and the published 2015 peak? If the 2015 factor of 4 has a cause unrelated to MAXI J1348-630, what is it?
2. What push-time evidence from the hosting service exists for commit `a3f88ab`, and on which branch does the public repository show it?
3. For 4U 1755-338: what do BAT and the neighbouring MAXI sources show on the days of the 12-day climb, and what is the spacing of the three repeats?
4. Which windows of the 24 in Table 2 were checked against BAT for identity, and which could not be (five have no BAT decay time)?
5. What are the native cadences of the Ariel V, Ginga and Vela 5B products used, and how many independent points lie between the peak and the 10 per cent point of each remeasured decay?
6. Where do the Crab rates of 2.2 and 1.25 photons per square centimetre per second come from, and does the Crab reduced with your code sit at 1?
7. Were Saraswati et al. and the MAXI team told of the GS 1354-64 finding before submission?
8. Did the injected outbursts pass through the window finder and the baseline subtraction?
9. What are the "known problems" in the two removed BAT intervals, and what is the reference?

### Reading suggestions

These are instrument and archive references that would support the fixes above. I did not check them in this session; details that I am unsure of are marked.

- Sugizaki et al. (2011), in-orbit performance of the MAXI Gas Slit Camera: the point-spread function and calibration, for W1 and W3.
- Hori et al. (2018), the 7-year MAXI/GSC catalogue of the low-Galactic-latitude sky: a source list for the neighbour audit of W3.
- Negoro et al. (2016), the MAXI/GSC nova-alert system: how the instrument team detects transients, for W11.
- Kirsch et al. (2005), the Crab as a standard candle across X-ray instruments: for W7.
- Tsunemi et al. (1989), the Ginga All Sky Monitor: field of view and sampling, for W6 (page and volume from memory, uncertain).
- Kaluzienski et al. (1977), Ariel V All-Sky Monitor observations of the decay of A0620-00: an independent published decay for the Table 5 comparison in W6.
- Nosek et al. (2018), on preregistration: what counts as a verifiable plan, for W2. This is from outside astronomy.

~~~yaml suggested-references
- title: "In-Orbit Performance of MAXI Gas Slit Camera (GSC) on ISS"
  authors: ["Sugizaki, M.", "Mihara, T.", "Serino, M."]
  year: "2011"
  doi: null
  arxiv_id: null
- title: "The 7-year MAXI/GSC Source Catalog of the Low-Galactic-latitude Sky (3MAXI)"
  authors: ["Hori, T.", "Shidatsu, M.", "Ueda, Y."]
  year: "2018"
  doi: null
  arxiv_id: null
- title: "The MAXI/GSC Nova-Alert System and results of its first 68 months"
  authors: ["Negoro, H."]
  year: "2016"
  doi: null
  arxiv_id: null
- title: "Crab: the standard x-ray candle with all (modern) x-ray satellites"
  authors: ["Kirsch, M. G."]
  year: "2005"
  doi: null
  arxiv_id: null
- title: "All Sky Monitor on Board the GINGA Satellite and its Main Results"
  authors: ["Tsunemi, H.", "Kitamoto, S.", "Manabe, M.", "Miyamoto, S.", "Yamashita, K."]
  year: "1989"
  doi: null
  arxiv_id: null
- title: "All-Sky Monitor observations of the decay of A0620-00 (Nova Monocerotis 1975)"
  authors: ["Kaluzienski, L. J.", "Holt, S. S.", "Boldt, E. A.", "Serlemitsos, P. J."]
  year: "1977"
  doi: null
  arxiv_id: null
- title: "The preregistration revolution"
  authors: ["Nosek, B. A.", "Ebersole, C. R.", "DeHaven, A. C.", "Mellor, D. T."]
  year: "2018"
  doi: null
  arxiv_id: null
~~~
