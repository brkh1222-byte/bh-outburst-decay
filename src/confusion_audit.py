"""Post hoc source-confusion audit of our own MAXI catalogue (answer to the simulated review, item 10).

For every bright, unflagged main outburst measured with MAXI (results/timescales_maxi.csv), list the sources of the
MAXI/GSC source list (http://maxi.riken.jp/top/slist.html) within RADIUS degrees, and for each neighbour give, inside
the interval used for the decay time (peak - 10 d to the 10 per cent point + 5 d):
  * its highest 5-day median 2-10 keV flux, in Crab and as a fraction of the target's peak;
  * the Pearson correlation of the two daily light curves over the whole outburst window.
Caveat that limits the audit: the standard MAXI light curves of two sources closer than about 2 deg contaminate EACH
OTHER, so a bright "neighbour" may itself be leakage from the target. The audit therefore does not decide which
source is active; it lists the cases where that question exists. BAT, whose images separate the positions, is used
as the independent check (peak BAT flux of the target in the same outburst, from the catalogue).
Verdicts:  clear       no neighbour reaches 10 per cent of the target's peak;
           BAT-confirmed  a neighbour does, but BAT detects the target's outburst (>= 0.03 Crab);
           unresolved  a neighbour does and there is no BAT confirmation.
Output: results/confusion_audit.csv (one row per outburst and neighbour) and results/confusion_audit.md.
Usage: nice .venv/bin/python -m src.confusion_audit
"""
from __future__ import annotations

import re
import time

import numpy as np
import pandas as pd
import requests

from src import config
from src import lightcurves as lc

RADIUS = 3.5
SLIST = "http://maxi.riken.jp/top/slist.html"
HEAD = {"User-Agent": "python-requests"}


def source_list() -> pd.DataFrame:
    cache = config.RAW_MAXI / "slist.html"
    if not cache.exists():
        cache.write_text(requests.get(SLIST, headers=HEAD, timeout=60).text)
    rows = re.findall(r"<tr><td>([^<]+)</td><td[^>]*>\s*([-+\d.]+),\s*([-+\d.]+)</td><td[^>]*><a href=\"\.\./star_data/([^/]+)/", cache.read_text())
    return pd.DataFrame(rows, columns=["name", "ra", "dec", "maxi_id"]).astype({"ra": float, "dec": float})


def sep(ra1, dec1, ra2, dec2):
    a1, d1, a2, d2 = map(np.radians, (ra1, dec1, ra2, dec2))
    c = np.sin(d1) * np.sin(d2) + np.cos(d1) * np.cos(d2) * np.cos(a1 - a2)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


def get_lc(mid):
    dest = config.RAW_MAXI / f"{mid}_1day.dat"
    if not dest.exists():
        r = requests.get(config.MAXI_URL.format(id=mid, binning="1day"), headers=HEAD, timeout=60)
        if r.status_code != 200 or r.text.lstrip().startswith("<"):
            return None
        dest.write_text(r.text)
        time.sleep(1.0)
    try:
        return lc.load_maxi(mid)
    except Exception:
        return None


def main():
    sl = source_list()
    print(len(sl), "sources in the MAXI list")
    ids = pd.read_csv(config.SAMPLE_CSV).set_index("source").maxi_id.to_dict()
    t = pd.read_csv(config.RESULTS / "timescales_maxi.csv")
    t = t.rename(columns={"t_peak": "t_peak_mjd", "f_peak": "f_peak_crab_2_10keV"})
    t["reflare"] = t.win_note.fillna("").apply(lambda s: "re-flare" in [p.strip() for p in s.split(";")])
    t = t[t.bright.astype(bool) & ~t.reflare & t.flag.isna() & np.isfinite(t.tau_decay_10_90)]
    out = []
    for _, r in t.iterrows():
        mid = ids[r.source]
        me = sl[sl.maxi_id == mid]
        if me.empty:
            out.append(dict(source=r.source, t_peak=r.t_peak_mjd, verdict="not in MAXI list")); continue
        me = me.iloc[0]
        tgt = lc.load_maxi(mid)
        d = sep(me.ra, me.dec, sl.ra.values, sl.dec.values)
        nb = sl[(d < RADIUS) & (sl.maxi_id != mid)].assign(sep=d[(d < RADIUS) & (sl.maxi_id != mid)])
        t0, t1 = r.t_peak_mjd - 10, (r.t10_decay if np.isfinite(r.t10_decay) else r.win_end) + 5
        bat = r.bat_f_peak if "bat_f_peak" in r and np.isfinite(r.bat_f_peak) else np.nan
        rows = []
        for _, n in nb.iterrows():
            L = get_lc(n.maxi_id)
            if L is None:
                rows.append(dict(neighbour=n["name"], sep_deg=round(n.sep, 2), note="no light curve")); continue
            w = L[(L.mjd >= t0) & (L.mjd <= t1)]
            mx = float(w.flux.rolling(5, center=True, min_periods=3).median().max()) if len(w) >= 3 else np.nan
            a = tgt[(tgt.mjd >= r.win_start) & (tgt.mjd <= r.win_end)].assign(d=lambda x: np.floor(x.mjd))
            b = L[(L.mjd >= r.win_start) & (L.mjd <= r.win_end)].assign(d=lambda x: np.floor(x.mjd))
            m = a.merge(b, on="d")
            cc = float(np.corrcoef(m.flux_x, m.flux_y)[0, 1]) if len(m) > 10 else np.nan
            rows.append(dict(neighbour=n["name"], sep_deg=round(n.sep, 2), nb_max_crab=round(mx, 3),
                             nb_over_peak=round(mx / r.f_peak_crab_2_10keV, 3), pearson_r=round(cc, 2)))
        big = [x for x in rows if x.get("nb_over_peak", 0) >= 0.10]
        verdict = "clear" if not big else ("BAT-confirmed" if np.isfinite(bat) and bat >= 0.03 else "unresolved")
        base = dict(source=r.source, t_peak=r.t_peak_mjd, f_peak=round(r.f_peak_crab_2_10keV, 3), tau_d=round(r.tau_decay_10_90, 1),
                    bat_peak=round(bat, 3) if np.isfinite(bat) else np.nan, n_neighbours=len(nb), verdict=verdict)
        for x in (rows or [{}]):
            out.append(base | x)
        print(r.source, r.t_peak_mjd, verdict, [(x["neighbour"], x["sep_deg"], x.get("nb_over_peak"), x.get("pearson_r")) for x in big], flush=True)
    df = pd.DataFrame(out)
    df.to_csv(config.RESULTS / "confusion_audit.csv", index=False)
    s = df.drop_duplicates(["source", "t_peak"])
    with open(config.RESULTS / "confusion_audit.md", "w") as f:
        f.write("# Source-confusion audit of the MAXI catalogue (post hoc; see src/confusion_audit.py)\n\n")
        f.write(f"Outbursts audited: {len(s)}. Verdicts: {s.verdict.value_counts().to_dict()}. Search radius {RADIUS} deg.\n\n")
        f.write("| Source | Peak MJD | Peak (Crab) | BAT peak (Crab) | Verdict | Neighbours reaching 10% of the peak (separation, flux/peak, r) |\n|---|---|---|---|---|---|\n")
        for (src, tp_), g in df.groupby(["source", "t_peak"], sort=False):
            big = g[g.nb_over_peak >= 0.10] if "nb_over_peak" in g else g.iloc[:0]
            txt = "; ".join(f"{x.neighbour} ({x.sep_deg} deg, {x.nb_over_peak}, r={x.pearson_r})" for x in big.itertuples()) or "none"
            f.write(f"| {src} | {tp_} | {g.f_peak.iloc[0]} | {g.bat_peak.iloc[0]} | {g.verdict.iloc[0]} | {txt} |\n")


if __name__ == "__main__":
    main()
