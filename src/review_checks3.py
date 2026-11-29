"""Post hoc checks from notes/review_2026-11-29/source_checks.md (items 31 and 34). Output: results/review_checks3.json.

a. 4U 1630-47 and MAXI J1631-479 are 0.62 deg apart and their standard MAXI light curves copy each other. For every
   window of 4U 1630-47 in results/timescales_maxi.csv: the ratio (file of MAXI J1631-479)/(file of 4U 1630-47), as the
   through-origin slope of the daily 2-10 keV fluxes where the 4U 1630-47 file is above 0.05 Crab, with a bootstrap
   95 per cent range. In the NuSTAR-confirmed 2018-19 outburst of MAXI J1631-479 the ratio is higher than in the
   outbursts of 4U 1630-47; the ratio therefore indicates which of the two is active.
b. Native sampling of the archival light curves used for the four remeasured decays (points and largest gap between
   the peak and the 10 per cent point), from the raw HEASARC files.
Usage: .venv/bin/python -m src.review_checks3
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from src import archival as ar
from src import config
from src.lightcurves import load_maxi


def ratios():
    a, b = load_maxi("J1634-473"), load_maxi("J1631-478")
    m = a.assign(d=np.floor(a.mjd)).merge(b.assign(d=np.floor(b.mjd)), on="d", suffixes=("_4u", "_mx"))
    t = pd.read_csv(config.RESULTS / "timescales_maxi.csv")
    rng = np.random.default_rng(0)
    out = []
    for _, r in t[t.source == "4U 1630-47"].sort_values("t_peak").iterrows():
        w = m[(m.d >= r.win_start) & (m.d <= r.win_end) & (m.flux_4u > 0.05)]
        if len(w) < 10:
            continue
        x, y = w.flux_4u.values, w.flux_mx.values
        s = float((x * y).sum() / (x * x).sum())
        bs = []
        for _ in range(2000):
            i = rng.integers(0, len(x), len(x))
            bs.append((x[i] * y[i]).sum() / (x[i] * x[i]).sum())
        out.append({"t_peak": float(r.t_peak), "win_start": float(r.win_start), "win_end": float(r.win_end), "f_peak_4U": round(float(r.f_peak), 3),
                    "win_note": r.win_note, "flag": "" if pd.isna(r.flag) else str(r.flag)[:40], "n": int(len(w)), "ratio": round(s, 3),
                    "lo": round(float(np.percentile(bs, 2.5)), 3), "hi": round(float(np.percentile(bs, 97.5)), 3)})
    return out


def sampling():
    t = pd.read_csv(config.RESULTS / "extended" / "timescales_archival.csv")
    out = []
    for _, r in t.iterrows():
        raw = ar.read_raw(r.file)
        tcol = raw.columns[0]
        t10 = r.t10_decay if "t10_decay" in r and np.isfinite(r.t10_decay) else r.win_end
        w = raw[(raw[tcol] >= r.t_peak - 0.5) & (raw[tcol] <= t10 + 0.5)][tcol].values
        if len(w) < 2:
            continue
        d = np.diff(np.sort(w))
        out.append({"source": r.source, "instrument": r.instrument, "t_peak": float(r.t_peak), "native_points_peak_to_10pct": int(len(w)),
                    "median_spacing_d": round(float(np.median(d)), 2), "largest_gap_d": round(float(d.max()), 1)})
    return out


def main():
    res = {"ratio_MAXIJ1631_over_4U1630": ratios()}
    for r in res["ratio_MAXIJ1631_over_4U1630"]:
        print(r)
    try:
        res["archival_sampling"] = sampling()
        for r in res["archival_sampling"]:
            print(r)
    except Exception as e:   # the raw files are not in git
        res["archival_sampling_error"] = repr(e); print("sampling:", e)
    (config.RESULTS / "review_checks3.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
