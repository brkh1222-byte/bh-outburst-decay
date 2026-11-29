"""More post hoc checks for the simulated review of 2026-11-29 (minor items 22, 36, 40). Output: results/review_checks2.json.

a. Item 36. MAXI J1659-152, the shortest-period system, enters with our MAXI value (14.2 d); Yan & Yu (2015) give
   7.2 d from RXTE/ASM for the same outburst. The extended fit is repeated with their value and with the mean of the logs
   (grid integration, as in src/review_checks.py).
b. Item 40. Injection-recovery with decays that are not exponential: a linear decline to zero, and an exponential
   that turns linear when the flux has fallen to 40 per cent of the peak (the King & Ritter sequence). The measured
   two-point time is compared with the two-point time of the noiseless shape (for these shapes there is no single
   "true" e-folding time). Same quiet fields, noise model and code as src/validate.py.
c. Item 22. Power of the extended test for other values of the intrinsic scatter than the 0.24 dex of the plan.
Usage: nice .venv/bin/python -m src.review_checks2
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from src import config
from src import extended_test as et
from src import review_checks as rc
from src import tau_vs_porb as tp
from src import validate as va
from src.lightcurves import load_maxi
from src.timescales import yan_yu

OUT = config.RESULTS / "review_checks2.json"


def item36():
    o = et.table()
    lit = pd.read_csv(config.DATA / "literature_timescales.csv")
    r = lit[(lit.source == "MAXI J1659-152") & (lit.paper == "Yan & Yu 2015")].iloc[0]
    yy = np.log10(r.tau_decay_10_90)
    yy_sig = np.hypot(max(r.tau_decay_10_90_err / r.tau_decay_10_90 / np.log(10), 0.02), 0.19)
    res = {"YanYu_tau_d": float(r.tau_decay_10_90), "ours_tau_d": float(o[o.source == "MAXI J1659-152"].tau_d.iloc[0])}
    for label, (val, sig) in {"our MAXI value (as in the test)": (None, None), "Yan & Yu ASM value": (yy, yy_sig),
                              "mean of the two logs": ("mean", None)}.items():
        oo = o.copy()
        m = oo.source == "MAXI J1659-152"
        if val == "mean":
            oo.loc[m, "logtau"] = 0.5 * (oo.loc[m, "logtau"] + yy)
            oo.loc[m, "sig"] = 0.5 * np.hypot(oo.loc[m, "sig"], yy_sig)
        elif val is not None:
            oo.loc[m, "logtau"], oo.loc[m, "sig"] = val, sig
        _, x, y, s = et.xs(oo)
        res[label] = {"single power law": rc.summary(rc.grid_post(x, y, s)), "break fixed at 1 d": rc.summary(rc.grid_post(x, y, s, xb=0.0))}
    oo = o[o.source != "MAXI J1659-152"]
    _, x, y, s = et.xs(oo)
    res["without MAXI J1659-152"] = {"single power law": rc.summary(rc.grid_post(x, y, s)), "break fixed at 1 d": rc.summary(rc.grid_post(x, y, s, xb=0.0))}
    return res


def shape(kind, t, t0, f_peak, tau_r, tau):
    """kind 'linear': F = Fp (1 - dt/T) with T chosen so that the 10-90 two-point time equals tau.
    kind 'broken': exponential with e-folding time tau until F = 0.4 Fp, then linear with the slope at that point."""
    dt = t - t0
    rise = f_peak * np.exp(np.minimum(dt, 0) / tau_r)
    if kind == "linear":
        T = tau * np.log(9) / 0.8
        dec = f_peak * np.clip(1 - dt / T, 0, None)
    else:
        tb = tau * np.log(1 / 0.4)
        dec = np.where(dt < tb, f_peak * np.exp(-dt / tau), np.clip(0.4 * f_peak * (1 - (dt - tb) / tau), 0, None))
    return np.where(dt < 0, rise, dec)


def item40(n_per=12, seed=11):
    rng = np.random.default_rng(seed)
    rows = []
    for mid, lo, hi in va.QUIET:
        q = load_maxi(mid)
        q = q[(q.mjd >= lo) & (q.mjd <= hi)]
        base = np.median(q.flux.values)
        for kind in ("linear", "broken"):
            for f_peak in (0.1, 0.3, 1.0, 3.0):
                for tau in (5, 10, 20, 40, 80):
                    for _ in range(n_per):
                        tau_r = rng.uniform(2, 15)
                        t0 = rng.uniform(lo + 6 * tau_r + 20, hi - 6 * tau - 20)
                        w = q[(q.mjd > t0 - 6 * tau_r - 15) & (q.mjd < t0 + 5 * tau + 15)]
                        if len(w) < 20:
                            continue
                        t = w.mjd.values
                        model = shape(kind, t, t0, f_peak, tau_r, tau)
                        extra = 0.02 * model
                        flux = w.flux.values + model + rng.normal(0, 1, len(w)) * extra
                        r = yan_yu(t, flux - base, np.hypot(w.err.values, extra))
                        tt = np.arange(t0 - 6 * tau_r - 15, t0 + 5 * tau + 15, 0.02)   # noiseless, finely sampled
                        ref = yan_yu(tt, shape(kind, tt, t0, f_peak, tau_r, tau), np.full(len(tt), 1e-6))
                        rows.append({"kind": kind, "field": mid, "f_peak": f_peak, "tau": tau, "meas": r["tau_decay_10_90"],
                                     "ref": ref["tau_decay_10_90"], "sr_meas": r["shape_ratio_decay"], "sr_ref": ref["shape_ratio_decay"]})
    df = pd.DataFrame(rows)
    df.to_csv(config.RESULTS / "injection_recovery_shapes.csv", index=False)
    res = {}
    for (kind, fp), g in df.groupby(["kind", "f_peak"]):
        d = np.log10(g.meas / g.ref)
        ok = np.isfinite(d)
        med = float(np.median(d[ok]))
        res[f"{kind}, peak {fp} Crab"] = {"N": int(len(g)), "recovered_fraction": round(float(ok.mean()), 3), "median_dex": round(med, 3),
                                          "robust_scatter_dex": round(float(1.4826 * np.median(np.abs(d[ok] - med))), 3),
                                          "median_shape_ratio_meas": round(float(np.nanmedian(g.sr_meas)), 2),
                                          "median_shape_ratio_ref": round(float(np.nanmedian(g.sr_ref)), 2)}
    return res


def item22(nsim=300):
    _, x, y, s = et.xs(et.table())
    res = {"n_sim": nsim}
    for sig in (0.15, 0.20, 0.24, 0.30, 0.40):
        r = {}
        for b in (0.0, 0.3, 0.5, 2 / 3):
            rng = np.random.default_rng(5)
            hits = 0
            for _ in range(nsim):
                yy = 1.5 + b * x + rng.normal(0, np.sqrt(s ** 2 + sig ** 2))
                ch = tp.mcmc(x, yy, s, "M1", nwalk=16, nstep=1200, seed=int(rng.integers(1e9)))
                hits += np.percentile(ch[:, 1], 2.5) > 0
            r[f"B_{b:.2f}"] = round(hits / nsim, 3)
        res[f"sigma_int_{sig:.2f}"] = r
        print(sig, r, flush=True)
    return res


def main():
    res = {"note": "post hoc; see the module docstring of src/review_checks2.py"}
    res["item36_MAXI_J1659"] = item36(); print(json.dumps(res["item36_MAXI_J1659"], indent=1), flush=True)
    OUT.write_text(json.dumps(res, indent=1))
    res["item40_injection_shapes"] = item40(); print(json.dumps(res["item40_injection_shapes"], indent=1), flush=True)
    OUT.write_text(json.dumps(res, indent=1))
    res["item22_power_vs_scatter"] = item22()
    OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
