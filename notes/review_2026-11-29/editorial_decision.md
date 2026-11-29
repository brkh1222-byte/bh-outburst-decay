# Editorial decision (simulated review, brief synthesis)

Manuscript: "Do larger discs decay more slowly? Outburst timescales of black hole X-ray transients in the MAXI era and a statistical test against orbital period" (`paper/main.tex`).
Date: 2026-11-29. Sources: the five committed seat reports in this folder (EIC, R1, R2, R3, DA). This file adds no finding of its own. Every point names the seat it comes from.

## 1. Decision: Major revision

- The seat scores are: D1 warn (R1); D2 block, repairable (R2); D3 block, repairable (DA) and warn (R1); D4 warn (R3); D5 warn and D6 warn (EIC). No seat declared a fatal block. Two repairable blocks and no fatal block give "major revision" under the skill's mechanical rule. The checker script for this step was not run.
- No seat disputes the measured result: no increase of decay time with orbital period is detected in this sample (R1, R2, DA say so directly).
- The blocks are narrow. The abstract and Conclusions 2, 3 and 5 say more than the body supports (R2 basis for D2; DA summary). The body text is more careful than the abstract.
- Most of the major items can be closed by rewording. A few need a check against a source or an independent instrument, and one needs new work (the neighbour audit).
- The Devil's Advocate raised no CRITICAL finding. Its CRITICAL table is empty, so there was nothing to adjudicate. It raised 7 MAJOR rows and 7 minor issues.

### Disagreements between seats, and how they are resolved

| Topic | Positions | Resolution | Reason |
|---|---|---|---|
| Conclusion 5 ("set mainly by the conditions of that outburst") | R1 W3 Major, DA M4 Major, EIC W10 Minor | Treat as Major | The seats that judge evidence and argument (R1, DA) rate it Major. EIC judged it as a writing point. All three agree on the substance. |
| Public freeze | R3 W2 Major, DA M6 Major, R1 W10 Minor | Treat as Major, wording first | The claim stands in the abstract and a section title. All three agree the commit order is confirmed (R1 S7, R3 S6, DA git check) and that the push time is not shown. They differ only on weight. |
| GS 1354-64 contamination | R2 S3 calls the argument physically convincing; R3 W1 Major says it is stated as established with two checks open; DA m5 Minor | Keep R3's Major | No real conflict. R3 also thinks the identification is probably right. The issue is the strength of the wording against the open checks, which the paper itself lists in §7.4. |
| 10^-4 probability: sampling limit | R1 W1 Major; DA m1 Minor | Keep within Major item 2 | Same point. DA marks part of its version as its own inference from file sizes. |

No seat contradicts another on a matter of fact. The manuscript was not consulted for this synthesis; no disagreement needed it.

## 2. Revision roadmap

Order: seat order EIC, R1, R2, R3, DA, and W-number order inside each seat. A merged item sits where it first appears. This order is not a priority ranking.

Type: **W** = wording or presentation only. **C** = needs a check against a source, a record or an instrument, or another action without new analysis. **A** = needs new analysis.

Consensus labels count the four non-DA seats. "Multi-seat" items here are raised by two non-DA seats at most, on sub-claims that overlap but are not identical, so none is labelled CONSENSUS-3 or CONSENSUS-4.

### Major items

| # | Issue | Location | Seats | Type | Minimum fix |
|---|---|---|---|---|---|
| 1 | Reads as two papers. Seven conclusions against four aims. Luminosity test absent from aims, abstract, conclusions. Title says "MAXI era" but the sample includes 1971-1991 outbursts. | Title; §1; §8 | EIC W1 (single seat) | W | Choose one route and say which: one paper with the period test as the stated contribution and the rest marked secondary, or split. Make aims, title and conclusions agree. |
| 2 | The 10^-4 probability for slope of 2/3 or more is overstated. It holds only for a single power law; the saturating form gives 0.008 with the break fixed at 1 d. About 4600 effective samples cannot resolve 10^-4. The abstract gives it without the body's limits. | Abstract; §6.3; §7.1; §8 item 2 | EIC W2, R1 W1, DA M1 (DA m1) | C, maybe A | Report the draw count above 2/3 and the effective sample size. State the number as a bound the sampling supports. Give the 0.008 value beside it in the abstract and §8. Run longer chains only if the exact value is kept. |
| 3 | AI-use statement is incomplete (sentence breaks off at "edited.") and disagrees with the source header. | Acknowledgements; `main.tex` line 2 | EIC W3 (DA m7) | W | Complete the sentence. Make the statement match what was done, task by task. |
| 4 | The headline upper limit depends on one hand-removed event. With the 4U 1755-338 event the limit is 0.62, not 0.37. The removal rests on suspicion, with no independent instrument check. | §6.1; §6.3; Table 6; Abstract; §8 | R1 W2, R3 W4, DA M5 | W at minimum; C requested | Give both limits (0.37 and 0.62) in the abstract and §8. Check BAT or another instrument for the event, or say that no check exists. |
| 5 | Conclusion 5 goes beyond the evidence. The within-system scatter comes almost wholly from GX 339-4; the between-system scatter sits at its prior bound. | §8 item 5; §5.6 | R1 W3, DA M4, EIC W10 | W at minimum | Limit the statement to what the variance evidence shows and name GX 339-4 as its main basis. R1 also asks for the result without GX 339-4 (that part is A). |
| 6 | The plateau is not "as predicted". The scaling quoted in §2 gives about 160 d for 10 solar masses at 1 d, not 40 d (R2). The constant model fits as well or better, so the data show a level, not a break (DA). | Abstract; §5.5; §6.3; §7.1; §8 item 3 | R2 W1, DA M7 (R2 W5 for the source check) | C | Open King & Ritter (1998) and verify what plateau it states and for what mass. R2 could not open it. Then reword "as predicted" to match. |
| 7 | The two-point decay time is not shown to measure the model's viscous time. §5.8 itself says it often describes light-curve shape. | §4.1; §5.8; Abstract; §8 item 2 | R2 W3, DA M3 | W at minimum | Say in the abstract and §8 that the test is of the two-point time, and that its link to the viscous time is assumed. DA asks for the slope on exponential-preferred decays only (that part is A). |
| 8 | The GS 1354-64 contamination is stated as established while two checks remain open: the published light curve is not reproduced, and a flux factor of about 4 is unexplained. No figure supports it. | §7.4; Abstract; §8 item 7 | R3 W1 (DA m5; R2 S3 supports the physics) | A or W | Either reproduce the published light curve and add a figure, or state the claim as probable and list the two open checks where the claim is made. |
| 9 | The "public freeze" claim is stronger than can be checked. The git log confirms the order (freeze `a3f88ab`, result `0844dd7` about 6 minutes later). Commit dates are local-clock values and nothing shows the push time. The freeze commit already held the decay times and periods. | §6 opening; §7.5; Abstract | R3 W2, DA M6, R1 W10 | C, else W | Cite a third-party record of the push time if one exists. If not, say what the record does and does not show. |
| 10 | The catalogue has no systematic check of its own sources for confusion with neighbours, although the paper recommends one to others. | §3.2; §5.1; §7.4 | R3 W3 (single seat) | A | List, per source, the bright neighbours within the MAXI point-spread function and the outcome of a confusion check. |
| 11 | The "predicted" slopes of 2/3 to 5/6 are the author's own estimates at fixed luminosity. The lower part of the paper's own range (1/3 to about 0.5) is not excluded. | §2; Abstract; §8 | DA M2 (single seat; R2 W2 is related) | W | Say that the rejected slopes are the paper's own estimates, and that the shallow end of the range is not excluded. |

### Minor items

For these rows the synthesizer read each seat's heading and evidence anchor, not the full proposed fix. See the named report for the seat's exact wording.

| # | Issue | Location | Seats | Type | Minimum fix |
|---|---|---|---|---|---|
| 12 | Section openers repeat the paragraph that follows. | §4.3 and others | EIC W4 | W | Cut the repeats. |
| 13 | The confusion result sits in the Discussion and is used by forward reference. | §7.4 | EIC W5 | W | Move it or point to it where first used. |
| 14 | Labels and legends cover data points. | Figs 1, 2, 3, 6 | EIC W6, R3 W15 | W | Replot with clear labels. |
| 15 | Two different 2024 outbursts of GX 339-4 carry the same label. | Fig. 1 and Fig. 5 captions | EIC W7 | W | Give distinct labels. |
| 16 | Text and tables disagree: 0.21 (-0.24, 0.67) in Table 4 and §5.5 against 0.22 (-0.24, 0.68) in Table 6; 19 sources in §3.3 against 17 in §5.1. | Tables 4, 6; §3.3; §5.1; §5.5 | EIC W8, R1 W8 | C | Check each value against the result files and correct. |
| 17 | The novelty statement rests on stacked qualifiers and an undescribed search. | §1 | EIC W9 | C | Describe the search and its date. Check whether the cited compilations tested the relation. |
| 18 | The abstract opens with textbook background. | Abstract | EIC W11 | W | Shorten the opening. |
| 19 | The data release has no fixed version or DOI and omits several inputs. | Data Availability | EIC W12, R3 W13 | C | Archive a fixed version and name the commit. |
| 20 | The per-system error formula conflicts with the hierarchical result. The consistent variant gives an upper limit of 0.43. | Eq. 3; §4.4 | R1 W4 | A | Report the consistent variant. |
| 21 | Monte Carlo errors are not valid standard deviations for a discontinuous estimator. | §4.2; Table 2 | R1 W5 | A | Give intervals that fit the estimator, or state the limit. |
| 22 | The power analyses fix the intrinsic scatter at a value taken from the decay times. | §6.2 | R1 W6 | A | Vary the scatter, or state the dependence. |
| 23 | The model comparison supports only "not distinguishable"; the criteria reported differ between the two tests. | §6.3; Tables 4, 6 | R1 W7 | W | Say no more than that, and state which criteria each plan named. |
| 24 | The neutron-star comparison is not like-for-like. Its interval is tighter than seven points support. The mass argument picks one scaling of three. | §6.4; Fig. 6b | R1 W9, R2 W7, DA m4 | A | Soften the claim. R1 asks for a leave-one-system-out range. |
| 25 | Sampler settings and convergence evidence are not reported. | §4.4; §5.3; §6.3 | R1 W11 | C | Report walkers, chain length, burn-in, a convergence measure, effective sample size and interval type. |
| 26 | The three slopes assume a viscosity constant in time, which two of the three cases contradict. | §2, Eq. 1 | R2 W2 | W | State the assumption. |
| 27 | Random differences in alpha add scatter; they do not hide a slope. | §7.1 | R2 W4 | W | Correct the sentence. |
| 28 | Three attributions to the two founding papers need checking against the source. | §1 and others | R2 W5 | C | Open the papers and verify. |
| 29 | The luminosity test compares with a proposal the manuscript does not state. | §6.5 | R2 W6 | C | State the proposal and cite it. |
| 30 | Thin coverage of non-exponential decays and of alpha from light curves. | §1; §2; §7.1 | R2 W8 | C | Add the missing work after checking it. No suggested reference was verified in this review. |
| 31 | MAXI J1631-479 had a real outburst; one 4U 1630-47 row (MJD 58687.5) sits oddly with the confusion flag and cannot be identified from the text. | Table 2 | R2 W9, R3 W14 | C | Check the row and say which window is flagged. |
| 32 | Small inconsistencies in source names, one period and one period reference. | Table 1 | R2 W10 | C | Check against the sources and correct. |
| 33 | The JEM-X upper limit is given without its derivation. | §7.4 | R3 W5 | C | Give the derivation. |
| 34 | The archival remeasurements lack instrument facts; the added 0.10 dex is not derived. | §6.1 | R3 W6 | C | Give cadences and point counts; derive or justify 0.10 dex. |
| 35 | The Crab conversion factors have no source; the flux-scale difference is assigned to the other group without a test. | §7.2 | R3 W7 | C | Cite the factors; test or soften. |
| 36 | The shortest-period system enters with a value that depends on the instrument by about a factor of two. | Fig. 2a; primary sample | R3 W8 | A | Show the effect on the result, or state it. |
| 37 | Manual window decisions are summarised, not listed. | §3.2 | R3 W9 | C | List them. |
| 38 | No statement that the authors of the corrected sample were contacted; no source for the on-demand default. | §7.4; Acknowledgements | R3 W10 | C | State it; cite the documentation. |
| 39 | The detector excludes short outbursts by construction; not listed among the limits. | §3.2 | R3 W11 | W | Add to the limits. |
| 40 | The injection test covers single exponentials only. | §5.2 | R3 W12 | A | Inject other shapes, or state the limit. |
| 41 | V404 Cyg is the only point above 3 d and uses a different estimator. Already disclosed (limit 0.43 without it). | §6 | DA m2 | W | Keep the disclosure near the headline value. |
| 42 | The Discussion says the relation was tested twice; it is one test and an update. | §7 | DA m3 | W | Reword as §6 and §8 do. |
| 43 | Systems below 1 d have one outburst each; systems with several lie above 1 d. Recurrence and brightness may confound. | §5; §6 | DA m6 | W | State as a limit; see the DA report. |

Count: 43 items. 17 are wording or presentation only (5 major, 12 minor). 26 need a check or new analysis (6 major, 20 minor).

## 3. Strengths the seats named

- The paper refuses to call the first plan pre-registered and gives its reasons (EIC S1, R1 S1, DA).
- Choices that could favour the result are reported both ways, including the 4U 1755-338 case that weakens its own limit (EIC S2, R1 S6, R3 S4, DA).
- The decision rule and the power are stated before the result; the paper admits a shallow slope would be missed about half the time (EIC S3, DA).
- The unit of analysis and the scatter model fit the question (R1 S2). Information criteria and rank statistics are internally consistent (R1 S3, S4). Injection and recovery were done in real data (R1 S5).
- The expected-slope algebra is correct and its origin is stated honestly (R2 S1). Periods and classifications are accurate and weak ones are flagged (R2 S2). Circular period estimates are excluded (R2 S4).
- The contamination case uses instruments that separate the two positions (R2 S3, R3 S2, DA).
- The band dependence of the decay time was measured, not assumed (R3 S5). The released table carries the selected points (R3 S3). Units are defined for an outside reader (R3 S1).
- The commit order agrees with the stated freeze (R1 S7, R3 S6).
- The reproducibility finding and its three recommendations are useful beyond this paper (EIC S4). The conclusions end with their own limits (EIC S5).

## 4. Questions the author should be able to answer

1. How many posterior draws lie above 2/3 in the extended single-power-law chain, and what is the effective sample size? (R1 Q1, DA Q2)
2. What is P(slope of 2/3 or more) for breaks at 0.5 d and 2 d, and with the 4U 1755-338 event included? (DA Q1)
3. Is there a BAT or other independent light curve for the 2026 event of 4U 1755-338? Would any automatic rule have removed it? (R1 Q2, R3 Q3, DA Q3)
4. For which accretor mass does the 40 d plateau of King & Ritter (1998) follow, and what does their scaling give for each system? (R2 Q1)
5. What is the hierarchical result without GX 339-4? (R1 Q7)
6. What slope results if the test is limited to decays for which an exponential is preferred? (DA Q6)
7. What third-party record gives the push time of `a3f88ab`? (R1 Q5, R3 Q2, DA Q4)
8. Which one result should a reader cite, and what did the AI assistant do, task by task? (EIC Q1, Q4)

## 5. Limits of this review

- This is a simulated review. All five seats and this synthesis ran on one model family, so their errors may be correlated. Agreement between seats is not independent confirmation.
- No cited paper was opened by any seat (no network). No reference was checked against its source. Every statement about King & Ritter (1998) and other cited work rests on the manuscript's own description. Items 6, 17 and 28 depend on that check.
- No seat read the repository's code, data, results or plan files, or the public host. The git check covered hashes, dates and messages only. The compiled PDF was viewed by the EIC seat only (10 of 19 pages). Some figures were not viewed by some seats.
- Seat isolation was not technically enforced; each seat stated it did not look at the others.
- The seats are `NOT_CALIBRATED`. Criteria binding was unavailable.
- This synthesis was done briefly. The synthesis checker, the three advisory attachments (suggested references, reviewer claims, acronyms) and the author letter were not produced. The sub-claim inventory of the skill was not built in full; consensus is given by listing seats. For minor items the fix column is a short reading of the seat's heading and anchor, not its full text. The type tags (W, C, A) and the mapping of severity disagreements are the synthesizer's reading.
- The decision is an indication for the author's own revision. It is not a journal's decision.
