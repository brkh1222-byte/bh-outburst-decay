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

## Minor items

Done in the text: 15 (figure captions name the two 2024 outbursts of GX 339−4), 16 (19 vs 17 sources is correct and is now explained; 0.21 vs 0.22 are two sampling runs of one fit, explained in the caption of Table 6 with the grid value), 24 (softened; reasons given), 25 (walkers, discard, interval type; diagnostics for the extended run), 26, 27, 39, 41, 42, 43, part of 38 (authors not contacted).

Not done: 12, 13, 18 (style; the plain-language openers were the author's choice), 14 (replot figures), 17, 19 (needs a Zenodo deposit by the author), 20, 21, 22, 23, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 40.

## Also noticed

- The abstract has about 430 words; MNRAS allows 250.
- Reviewer R2 could not open King & Ritter (1998); the copy read here is the ADS scan of the published article.
