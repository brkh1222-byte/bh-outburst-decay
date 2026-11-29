contract_role: methodology

## Dimension Scores

### D1: methodology_rigor

score: warn
trigger: "The core analysis is sound and traceable but reporting is incomplete in a way that revision can repair"

### D2: domain_accuracy

score: not_assessed

### D3: argumentative_coherence

score: warn
trigger: "individual claims are worded more strongly than their evidence allows"

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: not_assessed

### D6: venue_fit_and_contribution

score: not_assessed

## Review Body

### Coverage

Read in full: `paper/main.tex` (all 704 lines: abstract, Sections 1 to 8, Tables 1 to 6, all figure captions, acknowledgements, AI-use, funding, ethics and data statements); the sprint contract; my Phase 1 output; my configuration card; my agent file; `references/statistical_reporting_standards.md`.

Figures: Fig. 2 (`fig2_validation.pdf`), Fig. 3 (`fig3_tau_porb.pdf`) and Fig. 6 (`fig6_extended.pdf`) were viewed as PDF in this call. Fig. 1, Fig. 4 and Fig. 5 were not opened in this call; no finding below relies on them.

Git log: metadata only (hashes, dates, messages, `--stat` file names and byte sizes) for all 26 commits. No diff and no file content from the repository was read.

Not read: `paper/references.bib` (no citation was checked; I make no claim about what any cited paper says); the compiled `paper/main.pdf`; the external GitHub repository and its push record (no network access); every other file of the repository, including the plan files, results, code and notes.

criteria_binding_unavailable

Calibration status of this review: NOT_CALIBRATED.

No instruction-like text addressed to reviewers was found in the manuscript.

### Summary assessment

The paper asks whether the decay time of black-hole transient outbursts rises with orbital period, and answers with a regression of one point per system with fitted intrinsic scatter, first on 13 systems and then on 18. The central finding, that no increase is detected and that the interval of the slope includes zero in every variant, is traceable and survives every check the authors report. The design choices that matter most (one point per system, intrinsic scatter, a decision rule stated in advance, a power estimate, injection tests in real data) are sound, and the record of what was and was not fixed in advance is unusually candid.

The weaknesses concern how far the quantitative statements go beyond "not detected". Three are material. (1) The very small tail probabilities for steep slopes, which the abstract and conclusions lead with, are not supported by the stated Monte Carlo sample sizes and are conditional on the model and on analyst choices. (2) The extended-test upper limit of 0.37, called a robust result, moves to 0.62 if one event that was removed by hand, with partial knowledge of the data, is restored; the abstract and the numbered conclusions do not say this. (3) The conclusion that decay time is set mainly by the conditions of each outburst rests on a variance split that the data cannot make outside one system, and the within-system scatter also contains estimator and instrument differences. These can be repaired by rewording and a modest amount of re-analysis; none invalidates the null result.

I recomputed what the reported numbers allow: AICc and BIC from AIC for N = 13 and N = 18; Kendall coefficients against integer pair counts and exact or normal-approximation p-values; normal-approximation tail probabilities from the quoted intervals; binomial errors of the power values; and counts, medians and ranges in Tables 1, 2, 4 and 6. Almost all agree. The exceptions are listed in W8.

### Strengths

### S1: Planned and unplanned work are separated openly

**Evidence Anchor**: text: §4.4 "We do not describe the analysis as pre-registered, for four reasons."

The four reasons, the two late clarifications, the late confusion flag and the three choices made with partial knowledge are all stated, each with the result both ways. Checks added after the plan are listed separately (§4.5) and are not used for the decision.

### S2: The unit of analysis and the scatter model fit the question

**Evidence Anchor**: text: §4.4 "ten outbursts of one system are not ten independent tests of the period"

Averaging per system avoids pseudo-replication from GX 339-4, and a fitted intrinsic scatter prevents the small measurement errors from fixing the slope uncertainty.

### S3: Information criteria are internally consistent

**Evidence Anchor**: table: Table 4, upper block (model comparison)

With k = 2, 3 and 4 parameters and N = 13, the reported AIC values reproduce the reported AICc (5.46, 7.58, 10.60) and BIC (5.39, 6.61, 7.86) to 0.01. The extended-test AICc values in §6.3 (1.13, 2.65, 2.82, 2.44) reproduce from the AIC values with N = 18 and k = 2, 3, 4, 3 to 0.01.

### S4: Rank statistics are arithmetically consistent

**Evidence Anchor**: text: §5.3 "Kendall's rank correlation is"

Every reported Kendall coefficient corresponds to an integer concordant-minus-discordant count of the right parity for its N (for example 24 of 78 pairs for 0.31 at N = 13; 37 of 153 for 0.24 at N = 18; minus 29 of 45 for the ten GX 339-4 outbursts), and the quoted p-values agree with exact or normal-approximation values within the stated permutation noise.

### S5: Injection and recovery in real data

**Evidence Anchor**: figure: Fig. 2b

The estimator is tested on synthetic decays placed in real MAXI data with real gaps and noise. The figure shows medians within a few hundredths of a dex of zero. The authors state its limit (single exponentials only).

### S6: Robustness and influence analysis is broad and reports unfavourable variants

**Evidence Anchor**: table: Table 4, lower block (variants)

Leave-one-out, leave-two-out, bootstrap, alternative priors, heavy-tailed residuals, other bands and the undoing of each late clarification are reported, including variants that move the slope most. The system and outburst counts of the rows agree with Table 1 (for example 11/24, 10/23, 9/22, 8/8, 5/18).

### S7: The order of freeze and result commits agrees with the manuscript

**Evidence Anchor**: dataset: git log of the manuscript repository, commits a3f88ab and 0844dd7

The freeze commit is dated 2026-11-29 15:53:14 +08:00, which is 07:53 UTC as the manuscript says, and it contains the plan, the input tables, the power output and the test script. The result commit follows it at 15:59:12 +08:00. See W10 for what this does and does not establish.

### Weaknesses

### W1: Tail probabilities for steep slopes are quoted beyond what the sampling and the model support

**Severity**: Major
**Evidence Anchor**: text: §6.3 "The posterior probabilities are 0.86 for"
**Confidence**: 4 — Bayesian regression and MCMC error estimation are my core area; the chain length is inferred, not read

What is wrong. The abstract, §7.1 and conclusion 2 give a probability of 10^-4 for a slope of 2/3 or more, and §5.4 gives 0.006 and 0.001 for the first test. The only stated sample size is "about 4600 effective samples" per run for the first test. With 4600 effective samples, 0.006 rests on about 28 draws (relative error about 19 per cent), 0.001 on about 5 draws (about 47 per cent), and 10^-4 on less than one draw. No effective sample size is given for the extended test. The git log lists the stored extended chain at 230528 bytes, which would be about 9600 draws of three parameters if it is a plain array of doubles; if that is the chain used, 10^-4 is about one draw. I could not open the file, so this is an inference to be confirmed. The value is also strongly model-dependent: a normal approximation to the quoted interval gives about 10^-5, a heavier-tailed posterior gives a few times 10^-4, and the manuscript's own variants change it by orders of magnitude (0.008 with a break fixed at 1 d, 0.19 with a break at 0.5 d in the first test, and, by my normal approximation to the interval the manuscript reports with the 4U 1755-338 event restored, about 0.01). The abstract also words it as the probability of "slopes of 2/3 to 5/6", while the number is the cumulative probability of 2/3 or more.

Why it matters. This number is the strongest quantitative claim against the simple disc scalings, and it is the one readers will quote.

Proposed fix. Run chains long enough that the smallest quoted probability rests on at least a few hundred effective draws, or compute the tail by a method suited to rare events, and give a Monte Carlo error. Otherwise quote a bound ("below 0.001"). State in the abstract and in conclusion 2 that the probability is conditional on a single power law over the whole period range, on the stated priors and on the sample choices, and give the range across the planned variants next to it.

### W2: The headline upper limit depends on one hand-removed event, and the abstract and conclusions do not say so

**Severity**: Major
**Evidence Anchor**: text: §6.3 "The conclusion does not change, but this one event would make the upper limit much weaker."
**Confidence**: 4 — the dependence is stated by the authors; my judgement concerns its weight

What is wrong. The 2026 event of 4U 1755-338 was removed by hand before the freeze, at a time when, by the authors' account, decay times and periods had both been seen. With it the slope is 0.27 (−0.09 to 0.62) and the slope below 1 d is 0.44 (−0.10 to 0.96); without it, 0.13 (−0.12 to 0.37). The evidence for calling the event instrumental is one qualitative paragraph (§6.1). §7.5 then states "The upper limits on B are the robust results". An upper limit that moves from 0.37 to 0.62 on one manual decision is not robust in the ordinary sense, and with the event restored a slope of 2/3 is no longer far outside the interval. The removal rule is not one of the fixed rules of §3.2 or §6.1; it is a judgement about a single window.

Where. §6.1 "MAXI era", §6.3, Table 6 row "With the 4U 1755-338 event", §7.5 "Independence". The abstract and conclusions 2 and 3 give only the 0.37 result.

Proposed fix. Either support the exclusion with evidence that does not depend on the analyst (for example the light curve, the scan or exposure history, and an independent instrument over the same dates), or report the two results side by side wherever the upper limit is quoted, including the abstract and conclusion 2. Remove or qualify the sentence that calls the upper limits robust. Say whether an automatic rule (for example the gap criterion already used for the archival data) would have removed the event.

### W3: The claim that each outburst's conditions dominate goes beyond the variance evidence

**Severity**: Major
**Evidence Anchor**: text: §8 "The decay time of an outburst is therefore set mainly by the conditions of that outburst, with the orbit at most a minor factor."
**Confidence**: 4 — variance components in small hierarchical samples are within my expertise

What is wrong. Three things separate the evidence from the claim.

First, the between-system scatter is not measured. §5.6 says its posterior piles up at the lower prior bound and that the upper limit changes with the prior (0.24 against 0.35 dex). Nine of 13 systems have one outburst, and nine of the 13 within-system comparisons come from GX 339-4. §5.6 says so plainly ("They do not prove that all systems are alike"), but conclusion 5 and the last sentence of the abstract generalise from what is in effect one system.

Second, the within-system scatter of 0.27 dex is called real scatter between outbursts, yet it also contains measurement-method scatter that the error model does not carry. The authors' own MAXI values carry only the Monte Carlo error (often at the 0.02 dex floor), although §5.9 finds a scatter of 0.11 to 0.14 dex between two-point and fitted times for the same data. The GX 339-4 set mixes ASM literature values and MAXI values, with a measured offset of +0.16 dex between the two, and §7.1 reports a trend of decay time with date in this system that "mixes two instruments". Literature values for multi-peaked outbursts disagree by up to a factor of 4.6.

Third, the primary model interprets its 0.24 dex of intrinsic scatter as differences between systems (§4.4), while the hierarchical model attributes the scatter to outbursts. The manuscript uses both readings without reconciling them.

Proposed fix. Restrict conclusion 5 and the abstract sentence to what is shown: within GX 339-4 the spread is as large as the spread of system means, and the data cannot separate the two components elsewhere. Refit the hierarchical model with a method term on the authors' own measurements and with an instrument offset, report how much of 0.27 dex remains, and show the result without GX 339-4.

### W4: The per-system error formula is inconsistent with the hierarchical result, and the consistent variant gives wider limits

**Severity**: Minor
**Evidence Anchor**: equation: Eq. 3 with the per-system error formula of §4.4
**Confidence**: 4 — standard result for the variance of a group mean

The variance of a system mean in Eq. 3 is the intrinsic scatter plus the summed measurement variances divided by n_k squared. This treats all intrinsic scatter as between systems, so a system with ten outbursts and a system with one receive the same intrinsic term. The hierarchical fit says the opposite split is preferred. The variant with an added outburst term gives 0.23 (−0.09 to 0.53) in the first test and 0.18 (−0.08 to 0.43) in the extended test, so the upper limit is 0.43 rather than 0.37 under the variance model the authors' own data favour. The power simulations generate data under the primary model, so the quoted power is conditional on it. Because the primary model was fixed in the plan it should stay primary, but the consistent variant belongs next to it in the abstract-level summary, and the power should be recomputed under the hierarchical generator.

### W5: The per-outburst uncertainties are not valid standard deviations for a discontinuous estimator

**Severity**: Minor
**Evidence Anchor**: table: Table 2, rows GRS 1716-249, MAXI J1535-571, EXO 1846-031, 4U 1630-47 at MJD 58965.5 and GX 339-4 at MJD 60560.5
**Confidence**: 4 — resampling theory; impact on the slope judged from the authors' own variants

In these five rows the measured value lies outside its own 16 to 84 per cent range (a sixth, stated in §4.2, is not identifiable at the printed precision; two rows sit exactly on a bound). Resampling adds noise to data that already contain noise, so the resampled distribution describes a noisier light curve and is shifted. Half the width of that distribution, centred on a point outside it, is not a standard deviation of the estimate: for GX 339-4 at MJD 60560.5 the adopted error is about 0.026 dex while the measured value is 0.016 dex outside the range, and for MAXI J1803-298 the range is strongly one-sided (14.5 to 30.9 d around 15.6 d). No method term is applied to the authors' own values, although the same point-selection ambiguity applies to them. The error assigned to the nine averaged duplicate literature values is not stated. The method term of 0.19 dex comes from a comparison with N = 5, and the sentence that plain standard deviations are larger does not hold for that comparison (0.18 against 0.20 in Table 3).

The effect on the slope is small, as the variants with a method term of 0 and 0.3 dex show, because the fitted intrinsic scatter dominates. The effect on the within-system scatter is not small (see W3). Proposed fix: use the root-mean-square deviation of the resampled values about the measured value, or a parametric bootstrap from a smoothed light curve, keep asymmetric errors where they are asymmetric, and add an estimator term to the authors' own values.

### W6: The power analyses fix the intrinsic scatter at a value taken from the decay times

**Severity**: Minor
**Evidence Anchor**: text: §6.2 "The simulation used only the periods and the error bars, not the decay times"
**Confidence**: 4 — simulation-based power for regression with scatter

The scatter of 0.23 dex in the first power analysis is the scatter of the literature-only decay times, which are half of the test sample, and the 0.24 dex in the extended analysis is the posterior of the first test. The quoted sentence is therefore not exact: the decay times enter through the scatter. Power is given at a single scatter value, while the posterior of the scatter spans 0.15 to 0.41 dex in the first test; at the upper end the power for a slope of 0.5 would be much lower than 0.84. The simulations count intervals that "excluded zero" (two-sided), while the decision rule requires the interval to lie above zero; the quoted false-positive rate of 0.03 from 200 simulations (six events, binomial error about 0.012) is for the two-sided event. The values 0.48 and 0.99 are correctly labelled as computed afterwards. My normal-approximation check of the quoted power values (0.84, 0.39, 0.48, 0.54) agrees with them. Proposed fix: give power as a band over the plausible scatter range, use the decision rule itself in the count, raise the number of simulations, and correct the sentence.

### W7: The model comparison cannot support more than "not distinguishable", and the criteria reported differ between the two tests

**Severity**: Minor
**Evidence Anchor**: text: §6.3 "The four models cannot be told apart."
**Confidence**: 4 — information criteria at small N

The statement follows from the numbers, and I agree with it. Three points need attention. In the first test "All the criteria put the constant model first" is correct, but in the extended test AIC puts the free-break model first (−0.25) and AICc puts the constant first (1.13); the text should say that the order changes with the criterion. The first plan ranked models by BIC and by leave-one-system-out scores; the extended test reports neither, and it is not said whether the extended plan dropped them. The plug-in leave-one-out score is dominated by one system because it ignores parameter uncertainty; the authors explain this and add a posterior-predictive version, which should be the reported one. The free-break model in the first test has its best fit at the edge of the break range, so its AIC penalty of four parameters is nominal. No simulation shows how often these criteria would prefer the true model at N = 13 or 18, so "cannot be told apart" should not be read as support for the constant model.

### W8: Text and tables disagree in several places

**Severity**: Minor
**Evidence Anchor**: table: Table 6, row First test alone, column for the slope below 1 d, against Table 4, row Slope below a break fixed at 1 d
**Confidence**: 5 — direct comparison of printed values

- The fixed-break slope of the first test is 0.21 (−0.24 to 0.67) in §5.5 and Table 4, and 0.22 (−0.24 to 0.68) in Table 6.
- The slope of the "this work only" subsample is (−0.29 to 0.70) in Table 4 and (−0.29 to 0.69) in §5.9.
- §3.3 says 19 sources show at least one window; §5.1 says the 55 windows come from 17 sources. The difference (windows before 2016, or sources removed by the override file) is not explained.
- §4.2 says six of 24 measured values lie outside their own range; Table 2 shows five at the printed precision.
- Table 3 labels a column MAD, while the caption defines it as 1.4826 times the MAD.
- The factor of 4.6 for XTE J1550-564 is 4.7 from the rounded values 19 and 89 d.
- The source header says revision 3 of 2026-11-28, while §6 reports work dated 2026-11-29.

The first two are at the level of the stated Monte Carlo precision (about 0.01) and show that the same quantity was drawn from two different runs. Proposed fix: take each number from one run and one file, and state the Monte Carlo precision once.

### W9: The neutron-star regression interval is much tighter than a seven-point rank test allows one to trust

**Severity**: Minor
**Evidence Anchor**: figure: Fig. 6b
**Confidence**: 3 — the leverage reading is from the figure; I did not have the data

The interval 0.17 to 0.52 from seven systems corresponds to a slope about four standard deviations from zero, while Kendall's coefficient has p = 0.37. The figure shows why: two systems with 35 and 29 outbursts have very small error bars and sit together near 0.5 to 0.8 d, the fit is fixed at the ends by SAX J1808.4-3658 (one outburst, small error bar) and GRO J1744-28, and 1A 1744-361 lies far above the line with a large error bar. The authors report the dependence on GRO J1744-28 and call the result a hint; that wording is proportionate, and the abstract carries the caveat. Two gaps remain. The joint fit (0.05 to 0.39) excludes zero, which under the paper's own decision rule would count as support, yet no leave-one-system-out result is given for it. And the probability of 0.001 for a slope of 2/3 or more from seven systems has the problem described in W1. Proposed fix: give the leave-one-out range for the joint fit, the fitted intrinsic scatter of the neutron-star fit, and the result with the outburst term in the per-system variance.

### W10: What the public freeze establishes is narrower than the section title suggests

**Severity**: Minor
**Evidence Anchor**: text: §6 "pushed on 2026 November 29 at 07:53 UTC; the test was run afterwards"
**Confidence**: 3 — based on local commit metadata only; the remote push record was not checked

The local git log supports the stated order: the freeze commit a3f88ab is dated 07:53:14 UTC and the result commit 0844dd7 is dated 07:59:12 UTC, 5 min 58 s later. Three limits apply. Commit dates come from the local clock and are not independent evidence; the push time on the remote is what a reader can check, and I could not check it. The interval of six minutes covers the run, the figure and a 124-line change to the manuscript in one commit; the authors should give the start and end times from the run log so that readers can see the run did begin after the push. Most important, the freeze commit itself contains the input table with all decay times and periods, and 26 of 32 outbursts had already been analysed, so the result was largely predictable when the plan was fixed. The authors say this in §6 and §7.5. The abstract ("we fixed the analysis plan by a public commit before running the test") and conclusion 2 should carry the same qualification, and the test should be described as a time-stamped re-analysis with five new systems, not as a confirmatory test.

### W11: Sampler settings and convergence evidence are not reported for the regression fits

**Severity**: Minor
**Evidence Anchor**: absence: §4.4, §5.3 and §6.3 — expected number of walkers, chain length, burn-in, a convergence diagnostic and the effective sample size for the extended fits, and the type of interval; checked §4.4, §4.5, §5.3, §5.6, §6.2, §6.3 and the captions of Tables 4 and 6
**Confidence**: 5 — direct check of the text

Only the first test gives an effective sample size (about 4600), and only for the primary fit. Missing for all fits: walkers, steps, burn-in, autocorrelation time or another convergence measure, whether the 95 per cent interval is equal-tailed (the stated equivalence with P(B>0) > 0.975 needs that), the base of the logarithm in the prior on the scatter, and how many of the many variant fits passed a convergence check. §5.9 reports that 14 of 105 light-curve fits fall short of 50 autocorrelation times; no equivalent statement exists for the period fits. The software versions and the seeds are said to be in the release but are not in the text.

### Questions for the authors

1. What is the effective sample size behind 10^-4, and what is its Monte Carlo error?
2. Would any automatic rule have removed the 4U 1755-338 event? Is there independent evidence (another instrument, exposure history) that it is instrumental?
3. Why is the 2015 outburst of GS 1354-64, which is used in the validation, not in the primary sample (Table 1 lists one outburst for this system)?
4. What error is assigned to the mean of two discrepant literature values in the primary fit?
5. What are the start and end times of the extended run, and what does the remote record give as the push time of a3f88ab?
6. Did the extended plan specify AIC and AICc only, or also BIC and leave-one-system-out scores?
7. What is the hierarchical result without GX 339-4, and with a method term on the MAXI values?
8. For the joint black-hole and neutron-star fit, what is the range of the slope interval when each system is left out in turn?

## Arithmetic Receipts

no_recomputable_statistics: the manuscript reports posterior medians and credible intervals, posterior tail probabilities, Kendall coefficients with permutation p-values, one Pearson coefficient without a p-value, information criteria and simulation-based power; I found no t, z, F or chi-square statistic with degrees of freedom and no mean or SD of discrete-scale data, so none of the four bounded procedures applies
