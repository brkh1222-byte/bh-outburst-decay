contract_role: eic

## Dimension Scores

### D1: methodology_rigor

score: not_assessed

### D2: domain_accuracy

score: not_assessed

### D3: argumentative_coherence

score: not_assessed

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: warn
trigger: "The manuscript is followable but has repeated or misplaced material"

### D6: venue_fit_and_contribution

score: warn
trigger: "its scope or length exceeds what the delivered result warrants"

## Review Body

Seat: Journal-Fit Reviewer (dispatch role `eic`), configured as a senior scientific editor in high-energy astrophysics. This seat scores D5 and D6 only and has no decision authority; this card gives no editorial decision. Calibration status: `NOT_CALIBRATED`.

### Coverage

criteria_binding_unavailable

No venue is bound. D6 is judged on field-general originality, significance and readership relevance only. I make no claim about whether the manuscript meets the scope, length or format rules of any journal. Where I comment on length or on the abstract, I describe what is on the page and do not compare it with a venue limit.

Read in full:

- `main.tex`, all 704 lines: header comments, abstract, Sections 1 to 8, Acknowledgements, the AI-use, funding and ethics statements, Data Availability, Tables 1 to 6 and all six figure captions.
- `references.bib`: the key, author, title, journal, year and DOI fields of all 67 entries. I did not check any entry against ADS or Crossref (no network access), and I did not read any cited paper.
- Compiled `main.pdf`: 19 pages. `pdftoppm` is not installed, so I rendered the pages to PNG with the macOS PDF library and extracted the page text. I viewed pages 1, 4, 5, 8, 9, 10, 12, 14, 18 and 19 as images. These pages hold the abstract, all six tables, all six figures, the declarations and the reference list. I read the first lines of the extracted text of pages 2, 3, 6, 7, 11, 13, 15, 16 and 17 but did not view those pages as images; they hold running text only.
- Figures: Fig. 1 to Fig. 6 were viewed from the PDFs as they are typeset inside `main.pdf` (pages 5, 8, 12 and 14). I also rendered the six stand-alone figure PDFs but did not open those renderings. I did not use the PNG siblings.
- `git log` (metadata only: hash, date, subject of the 25 most recent commits).

Not read: any other file of the repository (no notes, code, results, data, plan or amendment files), the public GitHub repository, and any other seat's output. The harness placed the text of the project `CLAUDE.md` in my context without my asking for it; I did not open that file and I do not rely on it.

Limits of what I checked:

- The freeze claim. The local log shows commit `a3f88ab` dated 2026-11-29 15:53:14 +08:00, which is 07:53 UTC as the manuscript says, and the result commit `0844dd7` six minutes later. The order agrees with the manuscript. Commit dates are set by the author's machine, and a local log cannot show when a commit was pushed. I therefore confirm the order and the stated time, not the public push.
- Statements about what cited papers contain are taken as written. Where a comment below depends on a cited paper, I say so and word it as a request to verify.
- I did not re-derive any statistic and I did not judge the physics or the instrument details. Those belong to other seats.

I found no text in the manuscript that tries to instruct a reviewer or an AI agent.

### Summary assessment

The manuscript asks whether the decay time of black-hole X-ray transient outbursts grows with orbital period, as the irradiated-disc picture predicts. It builds a MAXI catalogue for 2016 to 2026, validates a two-point estimator, and runs a planned test twice: on 13 systems and then on 18. Neither test detects a slope. The paper reports an upper limit, a plateau level that matches the prediction, a neutron-star comparison, a luminosity test, decay-shape fits, a reproducibility finding and a source-confusion finding.

The question is clear and of real interest to people who work on accretion in X-ray binaries. A null result with a stated power and an upper limit is a useful contribution to this field, and it is framed with unusual care about what was and was not fixed in advance. The data release adds value. The contribution is real but incremental: it is a more formal repeat, on a modestly larger sample, of a null result that an earlier study already reported.

The main problems in my remit are of proportion and packaging. The paper carries at least seven separate results at near-equal weight in the conclusions, while the introduction lists four aims and the title names one test. The abstract gives the strongest number without the limits that the body attaches to it. The plain-language openers repeat the specialist text that follows them and add to an already long paper. The AI-use declaration is incomplete and does not agree with the source header. All of these can be repaired without new analysis. I score D5 `warn` and D6 `warn`.

### Strengths

### S1: The status of each analysis plan is stated plainly

**Evidence Anchor**: text: §4.4 "We do not describe the analysis as pre-registered, for four reasons."

The paper separates planned from unplanned work in the text and in Tables 4 and 6. It lists its own deviations. A reader can tell what weight each number deserves. This is rare in this literature and it supports the value of a null result.

### S2: Choices that could favour the result are reported both ways

**Evidence Anchor**: table: Table 6, row With the 4U 1755-338 event

The row that weakens the headline upper limit is in the main results table, not in a footnote. The same holds for the late confusion flag in Table 4.

### S3: The decision rule and the power are given before the result

**Evidence Anchor**: text: §4.4 "H1 is supported if the 95 per cent credible interval of"

The reader learns what would have counted as support, and how likely the test was to find a slope of a given size, before reading the outcome. This is what makes the null result informative.

### S4: The reproducibility finding is useful to the field beyond this paper

**Evidence Anchor**: text: §7.3 "The definition does not say which peak counts as the peak, or where a re-flare ends."

Two groups, one definition and one data set give decay times that differ by a large factor for complex outbursts. The three recommendations that follow are concrete and cheap for others to adopt.

### S5: The conclusions end with their own limits

**Evidence Anchor**: text: §8 "These conclusions rest on 18 systems, 13 of them analysed twice, and on plans of which only the second was fixed verifiably."

The closing paragraph matches the evidence that the body reports as limited. See W2 and W10 for two places where the wording above it does not.

### S6: The two main result figures are readable at print size

**Evidence Anchor**: figure: Fig. 3, panel (a), as typeset on page 8 of main.pdf

Data, per-system means, fitted line and band are all distinguishable, and the caption says that the error bars exclude the intrinsic scatter. All six tables fit the page width in the compiled PDF.

### Weaknesses

### W1: Seven results at near-equal weight; the title, the aims and the conclusions do not describe the same paper

**Severity**: Major
**Evidence Anchor**: text: §1 "This paper makes that test. Our aims are:" and §8 "Catalogues built from MAXI light curves need confusion checks."
**Confidence**: 4 — long editorial experience with observational papers of this type; no venue rule applied

What is wrong. The introduction lists four aims: a catalogue, a validation, the first test and the extended test. The conclusions list seven items of similar length. Items 4 to 7 (neutron stars, within-system scatter and rise times, reproducibility and decay-shape fits, source confusion) answer to no stated aim. The luminosity test (H3) appears first in §6.5 and is absent from the aims, the abstract and the numbered conclusions. The rise-time test (H2) is absent from the abstract. The title names "the MAXI era", yet the headline result rests on a sample that includes five systems observed between 1971 and 1991. A reader sees two papers in one: a catalogue-and-methods paper (catalogue, validation, reproducibility, confusion) and a hypothesis test (first test, extended test, saturating form).

Why it matters. This is the D6 warn condition: the scope and length (17236 words, 19 typeset pages, 6 tables of which Table 4 has 36 rows) exceed what a non-detection on 18 systems needs. The single clear result is harder to find than it should be.

Proposed fix. Choose one of two routes and say which. (a) Keep one paper, with the period test as the single stated contribution. Rewrite the aims to match the conclusions. Move the confusion case, the decay-shape fits and the luminosity test to appendices or to short subsections marked as secondary, and cut conclusions 4 to 7 to one or two lines each. (b) Split the confusion case and the reproducibility lesson into a short separate note, and keep this paper for the catalogue and the test. In either case change the title so that it covers the pre-1996 data, or drop "in the MAXI era".

### W2: The abstract gives the strongest number without the limits the body attaches to it

**Severity**: Major
**Evidence Anchor**: text: Abstract "and we fixed the analysis plan by a public commit before running the test" and §6 "Three choices could have been influenced by this knowledge."
**Confidence**: 4 — I compared the abstract with §6, §6.3, §7.5 and §8; I did not re-derive the probability

What is wrong. The abstract states that slopes of 2/3 to 5/6 have a probability of 10^-4 and that the plan was fixed by a public commit. The body qualifies both. It says that the decay times and periods of the added systems had been seen before the plan was written (§6). It says that one event was set aside by hand, and that with it the upper limit on the slope is 0.62 and not 0.37 (§6.3, §7.5). It says that the test reuses the 13 systems of the first test and that the five new systems alone constrain little (§7.1). It says that the 10^-4 applies to a single power law, while the predicted form has a break, for which the probability is 0.008 (§6.3). None of these four limits is in the abstract. The abstract does carry the limit on the neutron-star result ("but this depends on one system"), so the treatment is uneven. Conclusion 2 repeats the 10^-4 with the same omission, although the closing paragraph of §8 partly repairs it.

Why it matters. Most readers take the claim from the abstract. As written, the abstract's claim is stronger than the body's own reading of the same evidence. The body is careful; the abstract should be as careful.

Proposed fix. In the abstract, state the probability together with its condition (single power law over the full period range), give the value for the predicted broken form beside it, and add one sentence that the extended sample is not independent of the first and that one hand-excluded event would raise the upper limit to 0.62. Pay for the space by cutting the first five background sentences (see W11). Make the same change in conclusion 2.

### W3: The AI-use declaration is incomplete and disagrees with the source header

**Severity**: Major
**Evidence Anchor**: text: Acknowledgements "It wrote and debugged the analysis scripts, edited." and source line 2 "Authorship and the AI-use statement are placeholders."
**Confidence**: 4 — both passages read in the source and the declaration confirmed on page 18 of the compiled PDF

What is wrong. The sentence that describes what the AI assistant did breaks off after "edited" and has no object. The source header says that the manuscript was "Drafted by an AI assistant for the researcher to edit" and that authorship and the AI-use statement are placeholders. The declaration does not say that the assistant drafted the text. So the two passages in the same file give different accounts of who wrote the paper, and the header says that the byline is not final. The header also names a different draft state ("revision 3, 2026-11-28") from the content, which includes work dated 2026 November 29. The paper has one author and uses "we", "our notes" and "an internal review" throughout, which leaves it unclear who besides the author took part.

Why it matters. I rate this Major by its effect on handling, not by the effort to fix it. A declaration of authorship and AI use must be complete and must agree with the facts before any venue can process a paper. The effort to repair it is small. It does not touch the scientific claims.

Proposed fix. The author should decide the byline, then write a complete statement that lists each task the assistant performed (code, analysis, drafting of text, editing, literature search if any) and each task the author performed. Remove or update the header comment. Either keep "we" and say once what it stands for, or use "I".

### W4: Section openers repeat the specialist paragraph that follows them

**Severity**: Minor
**Evidence Anchor**: text: §4.3 "We made four checks of the measurement before running the test." and §4.3 "Before running the test of H1, we compared our measurements with both literature samples"
**Confidence**: 4 — pattern checked in every section and subsection of the source

What is wrong. Every section and almost every subsection opens with a plain-language paragraph, and the next paragraph then says the same thing in specialist terms. Clear cases are §4.3, §4.5, §5.5 and §6, where two consecutive paragraphs make the same statement. AIC and BIC are explained in §4.4 and again at the start of §5.3. The first-test result is given in the abstract, §5.3, Table 4, Table 6, the §7 summary, §7.1 and conclusion 1. The last bullet of §7.5 restates the plan-status paragraph of §4.4 almost in full. The openers also define terms that the paper's specialist readers know (light curve, orbital period, MJD, dex as a factor of ten). One opener judges its own text ("It also explains honestly").

Why it matters. The openers help a reader from a neighbouring field, and I do not ask for them to be removed for that reason. As placed, they duplicate the text and lengthen a paper that is already long for its result. Table 4 has the same problem in table form: 36 rows, most of which say the same thing.

Proposed fix. Keep one version of each statement. Either merge each opener into the paragraph it precedes, or collect the definitions in one short glossary paragraph or box near the start and drop them from the section heads. Move the post-plan rows of Table 4 to an appendix table and keep the primary row and the planned checks in the main text.

### W5: The source-confusion result sits in the Discussion and is used by forward reference

**Severity**: Minor
**Evidence Anchor**: text: §7.4 "Here we show that one published outburst is such a case, and we describe the evidence."
**Confidence**: 4 — cross-references traced in the source

What is wrong. §7.4 presents new evidence in five numbered points. It is a result, not discussion. Sections 3.2, 4.3, 4.5 and 5.1 all depend on it and point forward to §7.4 for a rule that decides which windows enter the sample. The reader meets the exclusion four times before meeting its justification.

Proposed fix. Move the confusion evidence to §3 (as part of sample definition) or to a Results subsection before §5.3, and keep only its consequences in the Discussion.

### W6: Labels and legends cover data in three figures

**Severity**: Minor
**Evidence Anchor**: figure: Fig. 6, panels (a) and (b), system labels printed over symbols and error bars; Fig. 1, top-left panel legend; Fig. 2, panel (a) annotation
**Confidence**: 4 — viewed as typeset in the compiled PDF

What is wrong. In Fig. 6(a) the label of A0620-00 is struck through by data points and the cluster near 0.3 d cannot be resolved. In Fig. 6(b) three labels overlap error bars. In Fig. 1 (MAXI J1820+070 panel) the legend covers the start of the light curve and one of the rise points. In Fig. 2(a) one annotation overlaps a data point and the identity line, and two pale diamonds at the upper right are not explained in the caption. In Fig. 3(a) the label of system 9 is hidden by the fitted line and the label of system 13 touches the frame. The panel title of Fig. 2(b) and the y-axis label of Fig. 5 contain a typed double hyphen. Fig. 6(a) does not use the system numbers of Table 1, so its points cannot be matched to Fig. 3(a). In Table 3 the column headed MAD holds 1.4826 times the MAD according to its caption.

Proposed fix. Move legends outside the data area, offset labels with leader lines or use the Table 1 numbers in Fig. 6 as in Fig. 3, explain or remove the pale symbols, replace the double hyphens with en dashes, and rename the Table 3 column.

### W7: Two different outbursts carry the same label, with opposite descriptions

**Severity**: Minor
**Evidence Anchor**: figure: Fig. 1 caption and bottom-right panel, against Fig. 5 caption and bottom-right panel, the 2024 outbursts of GX 339-4
**Confidence**: 4 — panel values compared with Table 2

What is wrong. Both captions refer to "GX 339-4 (2024)". The Fig. 1 panel shows the outburst with a decay time of 19.4 d and a shape ratio of 2.23 (peak MJD 60351 in Table 2), and its caption says that it decays faster as time goes on. The Fig. 5 panel shows the outburst with peak MJD 60560, and its caption says that it is close to exponential. Table 2 confirms that these are two outbursts in the same year. A reader who compares the captions sees one outburst described in two incompatible ways.

Proposed fix. Give the peak MJD or the month in both captions and in the Fig. 1 panel title.

### W8: The same quantity has different values in two tables

**Severity**: Minor
**Evidence Anchor**: table: Table 6, row First test alone, column for the slope below 1 d, against Table 4, last row
**Confidence**: 4 — values compared directly; the cause was not investigated

What is wrong. The slope below a break fixed at 1 d for the first-test sample is 0.21 (-0.24, 0.67) in Table 4 and in §5.5, and 0.22 (-0.24, 0.68) in Table 6. The paper says elsewhere that interval limits are precise to about 0.01, which probably explains the difference, but neither table says that the two rows come from separate runs. A second point may be a mismatch or may not: §3.3 says that 19 sources show at least one outburst window, and §5.1 says that the 55 windows come from 17 sources. The second count is restricted to 2016 to 2026, so both may be right, but the text does not connect them.

Proposed fix. Quote one value for one quantity, or add a table note that the rows come from independent sampling runs and agree within the stated precision. Add a clause in §5.1 that links 19 and 17.

### W9: The novelty statement rests on five stacked qualifiers and an undescribed search

**Severity**: Minor
**Evidence Anchor**: text: §1 "We have found no published study that tests the decay-time--period relation formally, with measurement errors,"
**Confidence**: 3 — I know the field's literature in outline; I could not search it or read the cited papers in this call

What is wrong. The claim of novelty is true only with all of its conditions together: a formal test, with measurement errors, intrinsic scatter, model comparison, a power estimate, and a sample that includes post-2016 outbursts. The earlier null result that the paper cites used rank correlations on a larger sample, so the new element is the formalism and a modest extension of the sample. The statement does not say how the search was made (which databases, which terms, which date). The paragraph on prior tests names two studies. Work that the paper cites later is not placed in that paragraph: the pre-1996 compilation used in §6.1, and the light-curve modelling papers cited in §7.1 that the manuscript itself says used disc radii based on orbital periods. I cannot say from the manuscript whether those works examined decay time against period; please verify and state it either way.

Why it matters. The contribution is real, so this does not threaten originality. A reader should be able to check the novelty claim, and should see it stated as what it is: a more rigorous repeat and extension of a known null result, with an upper limit and a power estimate that were missing before.

Proposed fix. State the novelty in one positive sentence (what this paper adds to the earlier null result). Add one sentence on how the literature search was made. Say in §1 what the pre-1996 compilation and the light-curve modelling papers did and did not test.

### W10: Conclusion 5 generalises from one system

**Severity**: Minor
**Evidence Anchor**: text: §8 "The decay time of an outburst is therefore set mainly by the conditions of that outburst, with the orbit at most a minor factor."
**Confidence**: 4 — conclusion compared with §5.6 and §7.1

What is wrong. The body says that most of the information on within-system scatter comes from GX 339-4, that the between-system scatter cannot be measured and has only an upper limit, and that the data "do not prove that all systems are alike" (§5.6). It also reports a long-period plateau at the predicted level and does not rule out a shallow slope. The conclusion states a general cause ("set mainly by") for all outbursts. The §7 summary has the same strength ("The largest effect in the data is not the orbit at all").

Proposed fix. Word conclusion 5 as what was measured: in the one system with many outbursts, decay times vary as much as the system means vary across the sample, and no extra between-system scatter is required. Drop "therefore set mainly", or mark it as an interpretation that rests on one system.

### W11: The abstract spends its opening on textbook background

**Severity**: Minor
**Evidence Anchor**: text: Abstract "Some black holes in binary systems are faint for years and then brighten in X-rays for weeks to months."
**Confidence**: 4 — abstract read in the source and on page 1 of the compiled PDF

What is wrong. The abstract is one paragraph of about 300 words and 21 sentences (311 tokens counted in the source, including LaTeX). The first five sentences define an outburst and restate the standard model for a general reader. The decay-shape fits, the rise-time test and the luminosity test are not mentioned, while the confusion case takes the last two lines. I make no statement about any venue's limit; whichever venue is chosen, an abstract of this length should be checked against its rule.

Proposed fix. Cut the background to one sentence. Use the space for the limits named in W2. Decide which secondary results belong in the abstract by the same choice made for W1.

### W12: The data release has no fixed, citable version

**Severity**: Minor
**Evidence Anchor**: text: Data Availability "and all code needed to reproduce the figures and tables are available at"
**Confidence**: 3 — statement read; the repository itself was not opened

What is wrong. The statement gives a repository address only. It names no release, tag or commit for the version that matches the paper, and no archived copy with a persistent identifier. The paper's claims about the plan depend on that repository staying as it is. §6 names the freeze commit, but the Data Availability statement does not, and the commit of the final analysis is named nowhere.

Proposed fix. Archive a tagged release with a DOI, cite it in the Data Availability statement, and give there both the freeze commit and the commit that produced the reported numbers.

### Detailed comments on my checklist

1. Novelty (card item 1). Supported in substance, weak in form. See W9.
2. One contribution or several (item 2). Several, loosely joined. See W1. On the question in my card: a reader in the field would see material for two papers.
3. Register and length (item 3). The compiled PDF has 19 pages: the text ends near the top of page 18 and the reference list ends early on page 19. The openers help non-specialists but duplicate the text. See W4.
4. Abstract (item 4). Viewed as typeset. It states the main result but not its limits in proportion. See W2 and W11.
5. Declarations (item 5). The AI-use paragraph is incomplete and disagrees with the header. See W3. The funding and ethics statements are present and adequate. The Data Availability statement is present but not versioned. See W12. The local commit log is consistent with the stated freeze time and order (limits given under Coverage).
6. Strength of conclusions (item 6). The closing paragraph is proportionate (S5). Conclusion 2 and conclusion 5 are stronger than the body. See W2 and W10. On the question in my card: yes, the null result is framed as an upper limit with honest scope in the body and in §7.5; the abstract is where the scope is lost.

### Scores in brief

D5 `warn`: the paper can be followed from start to end, and no headline table or figure is missing, unreadable or in conflict with the text. The warn rests on repeated material (W4), misplaced material (W5), figure and label defects (W6, W7) and one small numerical mismatch (W8).

D6 `warn`: the contribution is real and is identified against prior work, so the block condition is not met. I considered whether W2 reaches the block condition (a claimed contribution materially larger than the body delivers) and judged that it does not: the body, the limitations list and the closing paragraph of the conclusions state the limits, and the abstract can be brought into line without reframing the paper. The warn rests on scope and length beyond what the result warrants (W1), with W2, W9 and W10 as further D6 matters. W3 and W12 are declaration matters that I report under my card's item 5; they do not drive either score.

### Questions for the authors

1. Which is the one result you want a reader to cite: the upper limit on a single power-law slope, the plateau at the predicted level, or the within-system scatter? The title, abstract and conclusions should then give that result first place.
2. How was the literature search behind the novelty statement made, and on what date?
3. Did the pre-1996 compilation used in §6.1, or the light-curve modelling papers cited in §7.1, examine decay time against orbital period? If so, what did they find?
4. What did the AI assistant do, task by task, and what is the final byline? What should the truncated sentence in the AI-use paragraph say?
5. Why is the 10^-4 probability given in the abstract without the 0.62 upper limit that the hand-excluded event would give?
6. Are the 19 sources of §3.3 and the 17 sources of §5.1 counted over different date ranges?
7. Will the release be archived with a persistent identifier, and which commit produced the numbers in the paper?
8. Can the confusion case stand as a separate short note? If it stays, why is it in the Discussion and not in the sample definition?
