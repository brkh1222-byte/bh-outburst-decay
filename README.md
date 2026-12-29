# bh-outburst-decay

Do X-ray outbursts fade more slowly in black hole systems with longer orbits? The first 13 systems gave a slope of 0.17 (95% interval −0.17 to 0.52). The extended test, planned publicly in advance, gave 0.13 (−0.12 to 0.37) across 18 systems. Neither test detected a clear increase. A weaker trend remains possible.

[Read the manuscript](paper/main.pdf)

## Author contributions and AI disclosure

Berkh Jadamba selected the research question and methodology, directed the computational investigation, interpreted the findings, prepared the initial rough draft, and reviewed the manuscript. Claude (Anthropic) implemented and debugged the analysis scripts and assisted with sample selection and reporting decisions. Claude prepared a full manuscript draft. Claude and ChatGPT (OpenAI) assisted with revising and preparing the manuscript. ChatGPT wrote the explanation of the method choice. The author takes full responsibility for the research and its conclusions.

## Project details

Does disc size set the decay? This repo measures outburst timescales of black hole X-ray transients in the MAXI era (2016–2026) and tests the decay-time vs orbital-period relation.

📄 **Read the research proposal:** [PROPOSAL.md](PROPOSAL.md) · **Tasks:** [TASKS.md](TASKS.md)

## Plan

Outburst sample and system parameters → MAXI + Swift/BAT light curves → rise/decay fits → Eddington-scaled peaks → τ_decay vs P_orb (combined with the RXTE-era literature)

## Status

The main paper covers both samples. Current state: [notes/STATUS.md](notes/STATUS.md). Integrity record of the analysis plan: [results/analysis_plan_amendment_1.md](results/analysis_plan_amendment_1.md).

## Data credit

MAXI/GSC (RIKEN, JAXA, MAXI team); Swift/BAT Transient Monitor (NASA GSFC); BlackCAT.
