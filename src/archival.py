"""Archival (pre-RXTE) light curves, remeasured with the same code as the MAXI data.

Sources of the files (HEASARC, downloaded 2026-11-29 into data/raw/archival/):
  Ariel V ASM, 3-6 keV, per-orbit points:  https://heasarc.gsfc.nasa.gov/FTP/ariel5/asm/data/
  Ginga ASM, 1-20 keV (3rd extension):     https://heasarc.gsfc.nasa.gov/FTP/ginga/data/asmlc/rate_fits/
  Vela 5B, channel 1 (3-12 keV):           https://heasarc.gsfc.nasa.gov/FTP/vela5b/data/
Each light curve is binned to one day (inverse-variance weighted mean) and divided by the
weighted mean rate of the Crab light curve of the same instrument, so fluxes are in Crab units.
Outburst windows, baseline, two-point timescales and Monte Carlo errors then use the functions
of src/outbursts.py and src/timescales.py without change.

Blinding: this script measures timescales only; it does not read orbital periods.
Output: results/extended/timescales_archival.csv and QC plots in results/extended/qc_archival/.
Usage: nice .venv/bin/python -m src.archival
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits

from src import config
from src.outbursts import detect, local_baseline
from src.timescales import monte_carlo, smoothed, spike_mask, yan_yu

ARC = config.RAW / "archival"
OUT = config.ROOT / "results" / "extended"
FILES = {  # source: [(instrument, file)]
    "A0620-00": [("Ariel5/ASM 3-6 keV", "ariel5_3a0620s003.lc"), ("Vela5B 3-12 keV", "vela5b_x0620_ch1_bin.lc")],
    "GS 2000+25": [("Ginga/ASM 1-20 keV", "ginga_asm_gs2000p25.lc")],
    "GS 1124-68": [("Ginga/ASM 1-20 keV", "ginga_asm_gs1124m684.lc")],
    "GS 1354-64": [("Ginga/ASM 1-20 keV", "ginga_asm_gs1354m64.lc")],
    "V404 Cyg": [("Ginga/ASM 1-20 keV", "ginga_asm_gs2023p338.lc")],
    "4U 1543-47": [("Vela5B 3-12 keV", "vela5b_4u1543-4_ch1_map.lc"), ("Ariel5/ASM 3-6 keV", "ariel5_3u1543s47.lc")],
    "A1524-62": [("Ariel5/ASM 3-6 keV", "ariel5_3a1524s617.lc")],
    "H 1705-250": [("Ariel5/ASM 3-6 keV", "ariel5_3a1705s250.lc"), ("Vela5B 3-12 keV", "vela5b_nova_oph_ch1_map.lc")],
    "Cen X-4": [("Vela5B 3-12 keV", "vela5b_cenx4_ch1_bin.lc"), ("Ariel5/ASM 3-6 keV", "ariel5_x1455s314.lc")],
    "4U 1608-52": [("Vela5B 3-12 keV", "vela5b_4u1608_ch1_map.lc"), ("Ariel5/ASM 3-6 keV", "ariel5_x1608s522.lc"),
                   ("Ginga/ASM 1-20 keV", "ginga_asm_1h1608m522.lc")],
    "Aql X-1": [("Vela5B 3-12 keV", "vela5b_aqlx1_ch1_map.lc"), ("Ariel5/ASM 3-6 keV", "ariel5_3u1908n00.lc"),
                ("Ginga/ASM 1-20 keV", "ginga_asm_aqlx1.lc")],
}
CRAB = {"Ariel5": "ariel5_3u0531n21.lc", "Ginga": "ginga_asm_crab.lc", "Vela5B": "vela5b_crab_ch1_map.lc"}


def read_raw(fname: str) -> pd.DataFrame:
    h = fits.open(ARC / fname)
    e = h[3] if fname.startswith("ginga") else h[1]   # Ginga: third extension = 1-20 keV
    d = e.data
    t = np.asarray(d["TIME"], float)
    if fname.startswith("ginga"):
        t = t + float(e.header["MJDREF"])
    df = pd.DataFrame({"mjd": t, "rate": np.asarray(d["RATE"], float), "err": np.asarray(d["ERROR"], float)})
    if "DQF" in e.columns.names:
        df = df[np.asarray(d["DQF"]) == 0]
    return df[np.isfinite(df.rate) & np.isfinite(df.err) & (df.err > 0)].sort_values("mjd")


def daily(df: pd.DataFrame) -> pd.DataFrame:
    day = np.floor(df.mjd.values)
    w = 1 / df.err.values ** 2
    g = pd.DataFrame({"day": day, "w": w, "rw": df.rate.values * w})
    a = g.groupby("day").sum()
    return pd.DataFrame({"mjd": a.index.values + 0.5, "rate": (a.rw / a.w).values, "err": (1 / np.sqrt(a.w)).values})


def crab_rate(inst: str) -> float:
    c = read_raw(CRAB[inst.split("/")[0].split()[0]])
    return float(np.sum(c.rate / c.err ** 2) / np.sum(1 / c.err ** 2))


def load(inst: str, fname: str) -> pd.DataFrame:
    d = daily(read_raw(fname))
    cr = crab_rate(inst)
    return pd.DataFrame({"mjd": d.mjd, "flux": d.rate / cr, "err": d.err / cr})


def main():
    (OUT / "qc_archival").mkdir(parents=True, exist_ok=True)
    rows = []
    for src, lst in FILES.items():
        for inst, fname in lst:
            df = load(inst, fname)
            wins = detect(df)
            for w in wins:
                d = df[(df.mjd >= w["start"]) & (df.mjd <= w["end"])].copy()
                if len(d) < 10:
                    continue
                base = local_baseline(df, w, wins)
                d["flux"] = d.flux - base
                res = yan_yu(d.mjd.values, d.flux.values, d.err.values)
                ip = d.flux.values.argmax()
                pe = d.err.values[ip]
                rec = {"source": src, "instrument": inst, "file": fname, "win_start": w["start"], "win_end": w["end"],
                       "win_note": w.get("note", ""), "baseline": base, **res, "peak_err": pe,
                       "bright": bool(res["f_peak"] > 0.1 and res["f_peak"] - 0.1 > 3 * pe)}
                dec = d[(d.mjd >= res["t_peak"]) & (d.mjd <= (res["t10_decay"] if np.isfinite(res["t10_decay"]) else d.mjd.max()))]
                rec["n_decay_points"] = len(dec)
                rec["max_gap_decay_d"] = float(np.max(np.diff(dec.mjd.values))) if len(dec) > 1 else np.nan
                rec.update(smoothed(d.mjd.values, d.flux.values, d.err.values))
                rec.update(monte_carlo(d.mjd.values, d.flux.values, d.err.values, n=300))
                rows.append(rec)
                fig, ax = plt.subplots(figsize=(8, 3.6))
                ax.errorbar(d.mjd, d.flux, d.err, fmt=".", ms=3, lw=0.5, color="0.3")
                bad = spike_mask(d.flux.values, d.err.values)
                ax.plot(d.mjd[bad], d.flux[bad], "x", color="red")
                for lv, c in ((90, "tab:green"), (50, "tab:blue"), (10, "tab:purple")):
                    tt = res.get(f"t{lv}_decay")
                    if tt is not None and np.isfinite(tt):
                        ax.axvline(tt, color=c, lw=0.8)
                    ax.axhline(lv / 100 * res["f_peak"], color=c, lw=0.5, alpha=0.4)
                ax.set_yscale("symlog", linthresh=0.02)
                ax.set_title(f"{src}  {inst}  peak MJD {res['t_peak']:.0f}  {res['f_peak']:.2f} Crab  "
                             f"tau_d = {res['tau_decay_10_90']:.1f} d  n_decay = {len(dec)}", fontsize=8)
                fig.tight_layout()
                fig.savefig(OUT / "qc_archival" / f"{src.replace(' ', '_').replace('+', 'p')}_{inst.split("/")[0].split()[0]}_{res['t_peak']:.0f}.png", dpi=100)
                plt.close(fig)
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "timescales_archival.csv", index=False)
    cols = ["source", "instrument", "t_peak", "f_peak", "bright", "win_note", "n_decay_points", "max_gap_decay_d",
            "tau_decay_10_90", "tau_decay_10_90_lo", "tau_decay_10_90_hi", "shape_ratio_decay"]
    with pd.option_context("display.width", 250, "display.max_rows", 300):
        print(out[cols].round(2).to_string())
    for k in CRAB:
        print("Crab rate", k, crab_rate(k))


if __name__ == "__main__":
    main()
