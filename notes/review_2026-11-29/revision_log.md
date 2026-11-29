# Revision log: what was done about the 43 roadmap items (2026-11-29)

Item numbers are those of `editorial_decision.md`. New numbers come from `src/review_checks.py` → `results/review_checks.json`
(post hoc, labelled so in the paper). The paper compiles (`cd paper && tectonic main.tex`, 20 pages).

## Major items

| # | Status | What was done |
|---|---|---|
| 1 | Partly | §1 now names the period test as the main contribution and the extended result as the one to cite; H3, neutron stars and confusion are called secondary; §8 says which conclusions are main. **Left for the author:** the title still says "in the MAXI era" although the sample includes 1971–1991 outbursts; and whether to split the paper. |
| 2 | Done | The run was repeated with the same seed: 22 of 192 000 draws at or above 2/3; autocorrelation about 39 steps; about 4900 effective samples. A grid integration without sampling noise gives 1.0e-4 (and 0.048 for 1/3, 0.002 for 1/2). So the number is correct, but it is now given as "about 1e-4, if the relation is a single power law", in the abstract, §6.3, §7.1 and §8, with the break-model values beside it (break at 2 d: 0.0005; 1 d: 0.007; 0.5 d: 0.15). |
| 3 | Partly | The stale header comment is corrected. **The broken sentence ("...analysis scripts, edited.") is untouched**: the author wrote that paragraph and must complete it. |
| 4 | Done | Both limits (0.37 and 0.62) and both probabilities (1e-4 and 0.015) are in the abstract, §7 and §8. BAT was checked (`data/raw/bat/H1755-338.lc.txt`): no good BAT data on MJD 61262–61297 (the main event); on MJD 61298–61300 BAT is consistent with zero, which decides nothing for a soft source. §6.1 says this, says that no rule would have removed the event, and adds the neighbour H1743−322 (3.0°, r = 0.65), which was in the override file but not in the paper. |
| 5 | Done | Conclusion 5 is limited to GX 339−4. New check: hierarchical model without GX 339−4 gives σ_out = 0.29 (0.17–0.49), σ_sys < 0.27, from only four within-system comparisons (§5.6). |
| 6 | Done | King & Ritter (1998) was read in full (ADS scan). Abstract: τ saturates at "∼40 d for orbital periods longer than about a day". Text (p. L47): the scalings change for R_11 ≳ 1–2, where the critical rate exceeds Eddington even for a 10 M_sun black hole; R_11 then "stabilizes", "so that τ should be constant at a value ∼40–80 d for the longest-period transients", and they cite V404 Cyg (∼40 d) as agreeing. Eq. 34: τ ≈ 40 R_11^{5/4} d with R_11 the maximal hot radius. So the reviewer's 160 d (eq. 34 at the full disc radius of a 10 M_sun system at 1 d) is arithmetically right but is not the model's plateau, which is set by the Eddington-limited hot radius. **New point found on the way (our estimate, needs the mentor's read):** with the disc at 0.8 of the Roche lobe, R = 1–2e11 cm is reached at about 0.2–0.5 d for a 10 M_sun black hole (0.6–1.8 d for a neutron star). The break for black holes may therefore lie near 0.5 d, where the slope is not constrained (0.40, −0.13 to 0.92; P(≥2/3) = 0.15). "As predicted" is replaced by "compatible with"; the text says that a constant fits as well and that V404 Cyg, which King & Ritter used as an example, is in our sample. |
| 7 | Wording done | Abstract, §7.1, limitations and §8 now say that the test is of the two-point time and that its link to the viscous time is assumed. The test on exponential-preferred decays only was not run: only 3 of 24 decays qualify (stated). |
| 8 | Wording done | "Is contamination" is now "did not take place (direct evidence: JEM-X, BAT) and is most probably contamination (inference)"; the two open checks are stated where the claim is made; no figure was added; the paper says the authors were not contacted. |
| 9 | Done | The push time has a third-party record: GitHub's activity log gives 07:53:18 UTC for the freeze commit and 07:59:15 UTC for the result commit. §6 says what this shows and what it does not. Copy of the log: `results/extended/github_activity_log.tsv`. |
| 10 | Done, with a finding | `src/confusion_audit.py` → `results/confusion_audit.csv`, `.md`: 35 bright unflagged MAXI outbursts checked against all MAXI-list sources within 3.5°. 11 clear, 16 confirmed by BAT, 8 looked at by hand. **Two events listed under H1743−322 are probably not its outbursts:** 2023 March (BAT ≤ 0.012 Crab at H1743−322 against 0.13–0.18 in its six real outbursts; SLX 1746−331, 1.2° away, was the active source) and 2026 (MAXI J1750−327, 0.9° away, reads 2.0 Crab against 1.0; BAT has no data at the peak). Neither is in the period test (H1743−322 has no period). The paper marks them in Table 2 and gives the catalogue counts both ways (24 of 13 sources, or 22 of 12). **Not done, needs the author's OK:** flag them in `data/outburst_windows.yaml` (a fingerprinted file, so it needs a dated amendment) and regenerate the catalogue statistics, shape and fit counts and figures. The same audit explains the 4U 1755−338 event as probable leakage from MAXI J1750−327 (2.1° away). |
| 11 | Done | Abstract, §2 and §8 say that the slopes are our own reading of the model and that 1/3–1/2 is not excluded. |

## Minor items (state after the second pass, 2026-11-29 night)

| # | Status | What was done |
|---|---|---|
| 12 | Done | Six paragraphs that repeated their plain-language opener were merged; three pure signpost sentences removed. The other openers stay (the author's plain-language choice). |
| 13 | Pointer | §5.1 now sends the reader to §7.4 where confusion is first used. The section was not moved. |
| 14 | Done | Fig. 1 legend moved below the panels; Fig. 6a labels moved off the symbols with leader lines. Fig. 2 and 3 were checked and left. |
| 15, 16 | Done | See first pass. |
| 17 | Done | Search described with dates and limits (no ADS search); the five compilations checked: only Yan & Yu tested the relation, in words only. |
| 18 | Done | Abstract rewritten, about 250 words. Title no longer says "MAXI era". |
| 19 | **Author** | Needs a Zenodo deposit (a DOI for a fixed version). Not something the assistant can do. |
| 20 | Done | §4.4 says that the planned per-system error formula conflicts with the hierarchical result and names the consistent variant (upper limits 0.53 and 0.43). |
| 21 | Stated | §4.2 says the Monte Carlo half-width is not a strict standard deviation and gives the two checks that bound the effect. |
| 22 | Done when the run ends | Power for intrinsic scatter 0.15–0.40 dex (`results/review_checks2.json`). |
| 23 | Done | §6.3: order depends on the criterion; extended plan named AIC, AICc, BIC and no leave-one-out score. |
| 24–27 | Done | See first pass. |
| 28 | Done | All Shahbaz et al. attributions verified in the preprint; one clause added (hot radius about 0.7 of the tidal radius). |
| 29 | Done | H3 is our own hypothesis; its basis and the L^-1/4 expectation at short periods are now stated. |
| 30 | Done | Four verified papers added where they fit (Lipunova & Shakura 2000; Lipunova & Malanchev 2017; Powell et al. 2007; Heinke et al. 2015). |
| 31 | Done, with a finding | The flagged 4U 1630−47 window is the one peaking at MJD 58490.5. The Table 2 row at 58687.5 was a different window and is probably MAXI J1631−479 again; it is now flagged (amendment 3, §6). "Simply repeats" corrected. |
| 32 | Done | MAXI J1659−152 period note; Cen X-4 period cited to Casares et al. 2007; Cen X-2 note; Eddington wording. The A1524−62 / A 1524−61 naming is left as it is (Chen et al.'s form). |
| 33 | Done | Derivation of the JEM-X limit stated; the image values were regenerated and saved (`results/confusion/jemx_gs1354_summary.json`). |
| 34 | Done | Native sampling facts given; the 0.10 dex is called a chosen value. |
| 35 | Done | MAXI README and Krimm et al. 2013 cited for the Crab factors; the 3.45 sum is called ours. |
| 36 | Done | MAXI J1659−152 with the RXTE value: 0.12 (−0.13 to 0.39). |
| 37 | Withdrawn | An appendix table of every manual decision was added and then removed at the author's request (2026-11-29). The decisions are in the two override files of the data release; a ready table is in `source_checks.md`, item 37. |
| 38 | Done | On-demand defaults attributed to the request form; automatic bright-source exclusion mentioned; authors not contacted (stated). |
| 39, 41–43 | Done | See first pass. |
| 40 | Done | Injections with linear and exponential-to-linear decays: no bias (≤ 0.003 dex). |

Left for the author: 19 (Zenodo), the AI-use sentence, a check of the Monageng et al. 2021 reference against the journal page
(Crossref has only a placeholder), the Chevalier et al. 1989 reference for Cen X-4 (not opened, not cited), and whether to
write to Saraswati et al.

## Also noticed
- Reviewer R2 could not open King & Ritter (1998); the copy read here is the ADS scan of the published article.
- `notes/review_2026-11-29/source_checks.md` holds the quotes and URLs behind items 17 and 28–38.
