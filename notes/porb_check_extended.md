# Check of the periods of the added systems against original papers (2026-11-29, after the extended test)

A correction check, not a new test. No period differs from the value used by more than 1%, so nothing was rerun.
The frozen input `data/extended_periods.csv` was left unchanged (its fingerprint is in the freeze).

| System | Used (h) | Original | In hours | Source read | Difference |
|---|---|---|---|---|---|
| A0620−00 | 7.752340 | 0.32301415(7) d | 7.752340 | González Hernández, Rebolo & Casares 2014, MNRAS 438, L21 (arXiv:1311.5412 source, table) | none |
| GS 2000+25 | 8.258095 | "8.3-h orbital period" | 8.3 | Casares, Charles & Marsh 1995, MNRAS 277, L45 (abstract, ADS scan) | 0.5% (the 7-digit value is BlackCAT's; not found in an original text) |
| GS 1124−68 | 10.38252 | 0.43260249(9) d | 10.38246 | Wu et al. 2016, ApJ 825, 46 (arXiv:1601.00616 source; value from Wu et al. 2015) | 6 × 10⁻⁶ |
| Aql X-1 | 18.95 | 0.7895126(10) d | 18.9483 | Mata Sánchez et al. 2017, MNRAS 464, L41, as quoted in arXiv:1711.04775 | 0.01% |
| 4U 1608−52 | 12.89 | "possible period" 0.5370 ± 0.0015 d | 12.888 | Wachter et al. 2002, ApJ 568, 901 (arXiv:astro-ph/0112465 source) | 0.02%; photometric, could be a superhump, authors say "possible" |
| GRO J1744−28 | 284.02 | 11.8337 ± 0.0013 d | 284.009 | Finger et al. 1996, Nature 381, 291, as quoted in arXiv:astro-ph/0703692 | 0.004% |
| 1A 1744−361 | 1.62 | "∼97 min" | 1.617 | Bhattacharyya et al. 2006, ApJ 652, 603 (arXiv:astro-ph/0607475 source, quoting their earlier paper) | 0.2%; approximate value |

Consequences: none for the numbers. One caveat added to the paper: the period of 4U 1608−52 is only "possible";
without that system the neutron-star slope is 0.34 (0.08, 0.55) (already in `POSTHOC_NS_leave_one_out`).
Not opened directly: Finger et al. 1996 and Mata Sánchez et al. 2017 (values taken from later papers that quote them).
