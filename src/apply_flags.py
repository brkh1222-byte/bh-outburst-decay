"""Re-apply the flags of data/outburst_windows.yaml to the existing measurement tables WITHOUT remeasuring.

Used on 2026-11-29 (analysis_plan_amendment_3.md) when two windows of H1743-322 were flagged for source confusion
after the results were known. A flag is only a label: it does not change any measured value. Re-running
src.outbursts would redo the Monte Carlo and could move other numbers, so this script changes the `flag` column
only, checks that every other cell is unchanged, removes the newly flagged outbursts from results/decay_fits.csv
and rewrites results/decay_fits_summary.md.  Usage: .venv/bin/python -m src.apply_flags
Then run: python -m src.catalogue ; python -m src.audit_numbers ; figure 4 from src.paper_figures.
"""
from __future__ import annotations

import pandas as pd
import yaml

from src import config
from src import fit_decay as fd
from src.outbursts import decide


def main():
    ov = yaml.safe_load(open(config.WINDOWS_YAML))
    newly = []
    for name in ("timescales_maxi.csv", "timescales_maxi_raw.csv"):
        path = config.RESULTS / name
        raw = pd.read_csv(path, dtype=str, keep_default_na=False)
        new = raw.copy()
        for i, r in raw.iterrows():
            keep, flag = decide(r.source, float(r.t_peak), ov)
            assert keep, f"{r.source} {r.t_peak}: the yaml now drops a window that is in the table; remeasure instead"
            if flag != r.flag:
                print(f"{name}: {r.source} {r.t_peak}: flag '{r.flag}' -> '{flag}'")
                new.at[i, "flag"] = flag
                newly.append((r.source, float(r.t_peak)))
        assert raw.drop(columns="flag").equals(new.drop(columns="flag"))
        new.to_csv(path, index=False)
    newly = sorted(set(newly))
    fits = pd.read_csv(config.RESULTS / "decay_fits.csv")
    drop = pd.Series(False, index=fits.index)
    for s, tp in newly:
        drop |= (fits.source == s) & ((fits.t_peak - tp).abs() < 0.6)
    print("decay_fits.csv: rows removed:", int(drop.sum()), "of", len(fits))
    fits = fits[~drop]
    txt = pd.read_csv(config.RESULTS / "decay_fits.csv", dtype=str, keep_default_na=False)   # keep the text of every cell
    txt[~drop.values].to_csv(config.RESULTS / "decay_fits.csv", index=False)
    (config.RESULTS / "decay_fits_summary.md").write_text(fd.summary(fits))


if __name__ == "__main__":
    main()
