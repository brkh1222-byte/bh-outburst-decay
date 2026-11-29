# The extended test in one page (plain language)

Written 2026-11-29, before the test was run. Full plan: `results/analysis_plan_extended_v1.md`.

**Why.** The first test had only 13 black-hole systems and its plan was not frozen in a way others can check.
A referee will say: too few systems, and analysed after looking.

**What is added.**
- Five more black-hole systems, from the years before 1996: A0620−00 (1975), GS 2000+25 (1988), GS 1124−68 (1991),
  V404 Cyg (1989) and A1524−62 (1974); plus one more old outburst of 4U 1543−47 (1971). For four of these six
  outbursts we downloaded the original light curves (Ariel V, Ginga, Vela 5B satellites) and measured the decay
  with our own program; for V404 Cyg and A1524−62 the old data are too sparse and we take the published value
  (Chen, Shrader & Livio 1997).
- Result: **18 systems, 32 outbursts**, orbital periods from 0.10 to 6.5 days (before: 13 systems, up to 2.6 days).
- A separate neutron-star group (8 systems, 7 of them with a good enough period; about 70 outbursts) as a comparison, never mixed into the main test.

**What is fixed in advance.**
- Main question, same rule as before: is the slope of decay time against orbital period above zero
  (95% range entirely above zero)?
- Second question: the shape King & Ritter predicted (rising up to about one day, flat above).
- Which outbursts count, which periods are good enough, how old and new measurements are combined, and ten
  robustness checks, are all written down in the plan.
- The plan, the input tables and the program are pushed to GitHub **before** the test is run, so the order can be
  checked by anyone (commit hash and fingerprints in `results/analysis_plan_extended_v1.sha256`).

**What we already knew when writing the plan (honest limits).**
- The 13 old systems are part of the 18, so this is not a fully new test. The five new systems alone are
  reported as the only independent check; five is very few.
- I had seen the new decay times and the new periods separately while building the tables, but never compared them.
- Three judgement calls are run both ways: one suspicious MAXI event of 4U 1755−338 set aside as an instrument
  artefact; our own re-measurements versus the published values; with and without V404 Cyg (the only system
  with a very long period).

**How strong the test is (computer simulation, uses periods and error bars only).**
- If the true slope were 0.5, the new test would find it 91 times out of 100 (old test: 84).
- If the true slope were 0.3, it would find it 54 times out of 100 (old test: 39). Still weak for shallow slopes.
- If the truth were the King & Ritter shape with a slope of 2/3 below one day, it would find it 87 times out of 100.
- If there were no relation at all, it would wrongly claim one 3 times out of 100.
- Neutron-star group (7 usable systems): 70 out of 100 for a slope of 0.5.

**Luminosity questions (H3, H4).** H3 (does the decay time depend on how bright the outburst was, relative to the
black hole's limit?) is tested in a simple, exploratory way on the systems with known distance and mass, without
a bolometric correction. H4 (the brightness at which the source turns hard) is not tested: the needed
measurements do not exist in this project.

**What happens after.** The result is reported whichever way it comes out, and the paper is updated.
