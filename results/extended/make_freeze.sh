#!/bin/sh
# Writes results/analysis_plan_extended_v1.sha256: SHA-256 of the plan, the frozen inputs and the code.
# Run from the repository root BEFORE `python -m src.extended_test --run`.
cd "$(dirname "$0")/../.." || exit 1
OUT=results/analysis_plan_extended_v1.sha256
shasum -a 256 \
  results/analysis_plan_extended_v1.md notes/extended_plan_summary.md \
  data/extended_outbursts.csv data/extended_periods.csv data/luminosity_params.csv \
  data/sample_extended.csv data/outburst_windows_extended.yaml data/literature_porb.csv data/sample.csv \
  results/h1_outbursts_primary.csv results/extended/timescales_maxi.csv results/extended/timescales_archival.csv \
  results/extended/power.json \
  src/extended_test.py src/extended_sample.py src/extended_measure.py src/archival.py src/tau_vs_porb.py \
  src/outbursts.py src/timescales.py src/lightcurves.py src/config.py > "$OUT"
echo "frozen $(date -u +%Y-%m-%dT%H:%M:%SZ) (UTC), before the extended test was run" >> "$OUT"
cat "$OUT"
