"""Build the frozen input table of the EXTENDED test: data/extended_outbursts.csv.

Follows results/analysis_plan_extended_v1.md, section "Sample". It attaches NO orbital periods and
computes no statistic; periods live in data/extended_periods.csv and data/literature_porb.csv and are
joined only by src/extended_test.py. Prints counts only.

Tiers
  primary   black holes, soft X-ray band: the 26 outbursts of the original primary sample (unchanged),
            plus pre-RXTE outbursts (archival remeasurement or Chen, Shrader & Livio 1997), plus any
            new MAXI-era window that passes the same cuts.
  hard      black-hole outbursts known only from hard X-ray monitors (BATSE, WATCH): robustness only.
  ns        neutron-star comparison sample (Yan & Yu 2015, this work's MAXI windows, archival).
  flagged   windows set aside by hand before the test (data/outburst_windows_extended.yaml): robustness only.
  excluded  listed with the reason, for the record.
Usage: .venv/bin/python -m src.extended_sample
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

import yaml

from src import config
from src.lightcurves import load_maxi

SIGMA_METHOD = 0.19   # dex, as in plan v1
SIGMA_ARCH = 0.10     # dex, added to archival remeasurements (other instrument and band)
ERR_FLOOR = 0.02
EXT = config.ROOT / "results" / "extended"
FLAGS = yaml.safe_load((config.DATA / "outburst_windows_extended.yaml").read_text()) or {}

# Chen, Shrader & Livio (1997, ApJ 491, 312) Table 7, transcribed from the arXiv source (astro-ph/9707138).
# (source, class, year, month, morphology, instrument code, peak Crab, tau_d [d] or None, limit flag, T_obs [d])
CSL = [
    ("A0620-00", "BH", 1975, 8, "F", "AA", 45, 26.3, False, 231),
    ("GS 1124-68", "BH", 1991, 1, "F", "GA", 8, 28.3, False, 261),
    ("GS 2000+25", "BH", 1988, 5, "F", "GA", 12, 30.1, False, 169),
    ("V404 Cyg", "BH", 1989, 5, "F", "GL", 21, 38.8, False, 178),
    ("A1524-62", "BH", 1974, 11, "F", "AA", 0.83, 57.4, False, 148),
    ("4U 1543-47", "BH", 1971, 8, "F", "U", 2.1, 42.7, False, 507),
    ("4U 1543-47", "BH", 1983, 8, "F'", "T", 10, 17.9, True, 185),
    ("GS 1354-64", "BH", 1987, 2, "Pl", "GA", 0.087, 46.4, False, 199),
    ("H 1705-250", "BH", 1977, 8, "Ps", "H1", 2.2, 334.8, False, 37),
    ("GRO J0422+32", "BH", 1992, 8, "F", "CB", 3, 40.4, False, 228),
    ("GRS 1009-45", "BH", 1993, 9, "V", "GW", 0.9, 88.2, False, 139),
    ("GRO J1655-40", "BH", 1994, 8, "M", "CB", 1.7, 5.1, False, 166),
    ("4U 1543-47", "BH", 1992, 4, "T", "CB", 1.04, 1.6, False, 9),
    ("GRS 1716-249", "BH", 1993, 10, "Pl", "GW", 5.5, 387.4, False, 84),
    ("Cen X-4", "NS", 1969, 7, "F'", "V", 29.6, 36.9, False, 80),
    ("Cen X-4", "NS", 1979, 5, "Ps", "AA", 4, 4.8, False, 33),
    ("4U 1608-52", "NS", 1970, 9, "T", "VB", 0.78, 15.2, False, 78),
    ("4U 1608-52", "NS", 1971, 6, "F", "VB", 0.71, 13.1, False, 42),
    ("4U 1608-52", "NS", 1971, 9, "F", "VB", 0.80, 17.0, False, 53),
    ("4U 1608-52", "NS", 1977, 7, "Pl", "S", 1.4, 24.5, False, 198),
    ("4U 1608-52", "NS", 1979, 2, "T", "AA", 0.6, 20.4, False, 37),
    ("4U 1608-52", "NS", 1979, 4, "Ps", "AA", 0.5, 13.4, False, 43),
    ("Aql X-1", "NS", 1971, 9, "T?", "U", 0.85, 17.2, False, 279),
    ("Aql X-1", "NS", 1973, 1, "T?", "U", 0.82, 5.6, False, 54),
    ("Aql X-1", "NS", 1975, 6, "F", "AA", 0.99, 23.6, False, 45),
    ("Aql X-1", "NS", 1976, 6, "Ps", "AA", 0.76, 29.7, False, 54),
    ("Aql X-1", "NS", 1978, 6, "F", "AS", 1.1, 22.3, False, 66),
]
HARD_INSTRUMENTS = {"CB", "GW", "GS", "B", "MH"}
NS_YY = {"4U 1608-522": "4U 1608-52", "GRO J1744-28": "GRO J1744-28", "1A 1744-361": "1A 1744-361",
         "2S 1803-245": "2S 1803-245", "Aql X-1": "Aql X-1"}
NS_MAXI = ["Aql X-1", "4U 1608-52", "MAXI J1816-195", "SAX J1808.4-3658", "Cen X-4"]
BH_MAXI_NEW = ["V404 Cyg", "MAXI J1305-704", "Swift J1910.2-0546", "4U 1755-338", "XTE J1118+480"]


def mjd_mid(year, month):
    return float(pd.Timestamp(year=year, month=month, day=15).to_julian_date() - 2400000.5)


def mc_sigma(r, extra=0.0):
    lo, hi = r.get("tau_decay_10_90_lo"), r.get("tau_decay_10_90_hi")
    if not (np.isfinite(lo) and np.isfinite(hi) and lo > 0):
        return np.nan
    return float(np.hypot(max(0.5 * (np.log10(hi) - np.log10(lo)), ERR_FLOOR), extra))


def main():
    rows = []

    def add(source, cls, t_peak, tau, sig, origin, tier, note="", fpk=np.nan):
        rows.append({"source": source, "class": cls, "t_peak": t_peak, "tau_d": tau, "f_peak_crab": fpk,
                     "logtau": np.log10(tau) if tau and np.isfinite(tau) and tau > 0 else np.nan,
                     "sig": sig, "origin": origin, "tier": tier, "note": note})

    # 1. original primary sample, unchanged
    ours0 = pd.read_csv(config.RESULTS / "timescales_maxi.csv")
    lit0 = pd.read_csv(config.DATA / "literature_timescales.csv")
    for _, r in pd.read_csv(config.RESULTS / "h1_outbursts_primary.csv").iterrows():
        if r.origin == "this work":
            m = ours0[(ours0.source == r.source) & (abs(ours0.t_peak - r.t_peak) < 0.6)]
            fpk = float(m.f_peak.iloc[0]) if len(m) else np.nan
        else:  # literature: prefer the Yan & Yu flux (RXTE/ASM); Saraswati MAXI-era fluxes are on another scale
            m = lit0[(lit0.source == r.source) & (abs(lit0.t_peak_mjd - r.t_peak) < 16)]
            y = m[m.paper == "Yan & Yu 2015"]
            fpk = float(y.f_peak_crab.iloc[0]) if len(y) else (float(m.f_peak_crab.iloc[0]) if len(m) else np.nan)
        add(r.source, "BH", r.t_peak, 10 ** r.logtau, r.sig, r.origin, "primary", "original primary sample", fpk)

    # 2. pre-RXTE outbursts: archival remeasurement if it passes the quality rule, else CSL value
    arch = pd.read_csv(EXT / "timescales_archival.csv")
    for src, cls, yr, mon, morph, inst, fpk, tau, limit, tobs in CSL:
        t0 = mjd_mid(yr, mon)
        tier = ("hard" if inst in HARD_INSTRUMENTS else "primary") if cls == "BH" else "ns"
        reason = None
        if fpk <= 0.1:
            reason = "peak below 0.1 Crab"
        elif morph.startswith("Pl"):
            reason = "long-plateau event: CSL decay time describes the plateau"
        cand = arch[(arch.source == src) & (abs(arch.t_peak - t0) <= 60) & arch.bright
                    & (arch.n_decay_points >= 8) & (arch.max_gap_decay_d <= 15)
                    & np.isfinite(arch.tau_decay_10_90) & (arch.tau_decay_10_90 > 0)].copy()
        cand["sig"] = [mc_sigma(r, SIGMA_ARCH) for _, r in cand.iterrows()]
        cand = cand[np.isfinite(cand.sig)]
        insts = cand.instrument.nunique()
        if len(cand) and not reason and inst not in HARD_INSTRUMENTS:
            # one instrument may give only one window; if several instruments, take the one with most decay points
            best = cand.sort_values("n_decay_points", ascending=False)
            per_inst = best.groupby("instrument").size()
            if (per_inst > 1).any():
                pass  # ambiguous match: fall through to the CSL value
            else:
                b = best.iloc[0]
                add(src, cls, b.t_peak, b.tau_decay_10_90, b.sig, f"this work (archival {b.instrument})", tier,
                    f"CSL97 {yr}/{mon:02d} {inst}: tau_d = {tau}; remeasured, n_decay = {int(b.n_decay_points)}", fpk)
                continue
        if not reason and limit:
            reason = "CSL decay time is an upper limit"
        if not reason and tau >= tobs:
            reason = "CSL decay time not shorter than the observed duration"
        if reason:
            add(src, cls, t0, tau, np.nan, "Chen et al. 1997", "excluded", f"{yr}/{mon:02d} {inst}: {reason}", fpk)
        else:
            add(src, cls, t0, tau, SIGMA_METHOD, "Chen et al. 1997", tier, f"{yr}/{mon:02d} {inst} morphology {morph}", fpk)

    # 3. new MAXI-era windows (black holes not in the original source table; neutron stars)
    ts = pd.read_csv(EXT / "timescales_maxi.csv")
    ids = pd.read_csv(config.DATA / "sample_extended.csv").set_index("source").maxi_id
    cache = {}
    for _, r in ts.iterrows():
        cls = "BH" if r.source in BH_MAXI_NEW else ("NS" if r.source in NS_MAXI else None)
        if cls is None:
            continue
        reflare = "re-flare" in [p.strip() for p in str(r.win_note).split(";")]
        ok = bool(r.bright) and not reflare and np.isfinite(r.tau_decay_10_90) and r.tau_decay_10_90 > 0
        if not ok:
            continue
        if r.source not in cache:
            cache[r.source] = load_maxi(ids[r.source])
        d = cache[r.source]
        n_dec = int(((d.mjd >= r.t_peak) & (d.mjd <= r.t10_decay)).sum()) if np.isfinite(r.t10_decay) else 0
        sig = mc_sigma(r)
        tier = "primary" if cls == "BH" else "ns"
        flag = None
        for pk, why in ((FLAGS.get(r.source) or {}).get("flag_peaks") or {}).items():
            if abs(r.t_peak - float(pk)) <= 5:
                flag = why
        if flag:
            add(r.source, cls, r.t_peak, r.tau_decay_10_90, sig, "this work", "flagged", f"n_decay = {n_dec}; " + flag[:60])
        elif n_dec < 5:
            add(r.source, cls, r.t_peak, r.tau_decay_10_90, sig, "this work", "excluded", f"decay unresolved: {n_dec} daily points between peak and the 10 per cent point")
        elif not np.isfinite(sig):
            add(r.source, cls, r.t_peak, r.tau_decay_10_90, np.nan, "this work", "excluded", "no Monte Carlo error")
        else:
            add(r.source, cls, r.t_peak, r.tau_decay_10_90, sig, "this work", tier, "MAXI 2-10 keV, extended source list", float(r.f_peak))

    # 4. Yan & Yu neutron stars with a tabulated period; our MAXI value wins if the peak lies in one of our windows
    t8 = pd.read_csv(config.DATA / "literature_raw" / "yanyu2015_table8.csv").iloc[1:].copy()
    t8["Source"] = t8.Source.ffill()
    win = ts[["source", "win_start", "win_end"]].values.tolist()
    col_t, col_tau = t8.columns[1], t8.columns[6]
    for _, r in t8.iterrows():
        if r.Source not in NS_YY:
            continue
        src = NS_YY[r.Source]
        m = re.match(r"\s*([0-9.]+)\s*\\pm\s*([0-9.]+)", str(r[col_tau]))
        try:
            t0 = float(r[col_t])
        except (TypeError, ValueError):
            continue
        if not m:
            continue
        if any(s == src and a <= t0 <= b for s, a, b in win):
            continue
        v, e = float(m.group(1)), float(m.group(2))
        sig = float(np.hypot(max(e / (v * np.log(10)), ERR_FLOOR), SIGMA_METHOD))
        add(src, "NS", t0, v, sig, "Yan & Yu 2015", "ns", "RXTE/ASM 2-12 keV")

    out = pd.DataFrame(rows)
    out.to_csv(config.DATA / "extended_outbursts.csv", index=False)
    print(out.groupby(["tier", "class"]).agg(outbursts=("source", "size"), systems=("source", "nunique")).to_string())
    print("\nexcluded:")
    print(out[out.tier == "excluded"][["source", "class", "origin", "note"]].to_string(index=False))
    print("\nnew primary systems:", sorted(set(out[(out.tier == "primary")].source) - set(pd.read_csv(config.RESULTS / "h1_sources_primary.csv").source)))
    print("hard-tier systems:", sorted(set(out[out.tier == "hard"].source)))
    print("NS systems:", out[out.tier == "ns"].groupby("source").size().to_dict())
    print("origins (primary additions):", out[(out.tier == "primary") & (out.note != "original primary sample")][["source", "origin"]].values.tolist())


if __name__ == "__main__":
    main()
