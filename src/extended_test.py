"""Extended confirmatory test of decay time against orbital period (plan: results/analysis_plan_extended_v1.md).

  --power   power simulation. Uses ONLY the orbital periods and the measurement errors of the extended
            sample (never the decay times). Writes results/extended/power.json. Run BEFORE the freeze.
  --run     the test itself, exactly as planned. Writes results/extended/extended_results.json and
            results/extended/fig_extended.png. Run only AFTER the plan, inputs and code are pushed.
Usage: nice .venv/bin/python -m src.extended_test --power | --run
"""
from __future__ import annotations

import json
import sys

import emcee
import numpy as np
import pandas as pd
from scipy import optimize

from src import config
from src import tau_vs_porb as tp

EXT = config.ROOT / "results" / "extended"
SIGMA_INT_SIM = 0.24     # dex: posterior median of the original 13-system fit
L_EDD = 1.26e38          # erg/s per solar mass
CRAB_2_12 = 2.12e-8      # erg/cm2/s for 1 Crab in 2-12 keV (Yan & Yu 2015, from Kirsch et al. 2005)
KPC = 3.0857e21


# ------------------------------------------------------------------ sample
def periods(quality=("A", "B")) -> dict:
    """source -> (P in days, quality, class). Original systems keep the periods used in plan v1."""
    P = {k: (v[0], "A" if v[1] == "dynamical" else "B", "BH") for k, v in tp.periods().items()}
    # quality of the original systems, by method (see Table 1 of the paper)
    for s in ("GRS 1716-249", "MAXI J1659-152", "MAXI J1803-298", "Swift J1753.5-0127"):
        if s in P:
            P[s] = (P[s][0], "B", "BH")
    e = pd.read_csv(config.DATA / "extended_periods.csv")
    for _, r in e.iterrows():
        if np.isfinite(r.porb_h):
            P[r.source] = (r.porb_h / 24.0, r.porb_quality, r["class"])
    return {k: v for k, v in P.items() if v[1] in quality}


def table(tiers=("primary",), quality=("A", "B"), cls="BH") -> pd.DataFrame:
    o = pd.read_csv(config.DATA / "extended_outbursts.csv")
    o = o[o.tier.isin(tiers) & (o["class"] == cls) & np.isfinite(o.logtau) & np.isfinite(o.sig)].copy()
    P = periods(quality)
    o = o[o.source.isin(P)]
    o["porb_d"] = o.source.map(lambda s: P[s][0])
    o["status"] = o.source.map(lambda s: P[s][1])
    return o


def xs(o):
    ps = tp.per_source(o)
    return ps, ps.x.values, ps.logtau.values, ps.sig.values


def sample(lnprob, p0, nwalk=32, nstep=8000, seed=0):
    np.random.seed(seed % 2 ** 32)
    rng = np.random.default_rng(seed)
    p = np.array(p0) + 1e-3 * rng.standard_normal((nwalk, len(p0)))
    s = emcee.EnsembleSampler(nwalk, len(p0), lnprob)
    s.run_mcmc(p, nstep, progress=False)
    return s.get_chain(discard=nstep // 4, flat=True)


def lp_break(x, y, s, xb=0.0):
    def lp(p):
        A, B, lsig = p
        if not (-1 <= A <= 4 and -3 <= B <= 3 and -3 <= lsig <= 0.5):
            return -np.inf
        var = s ** 2 + (10 ** lsig) ** 2
        r = y - (A + B * np.minimum(x, xb))
        return float(-0.5 * np.sum(r ** 2 / var + np.log(2 * np.pi * var)))
    return lp


def q(v):
    return [round(float(a), 3) for a in np.percentile(v, [2.5, 50, 97.5])]


def fit_M1(x, y, s, seed=0, nstep=8000):
    ch = tp.mcmc(x, y, s, "M1", nstep=nstep, seed=seed)
    return {"B": q(ch[:, 1]), "A": q(ch[:, 0]), "sigma_int": q(10 ** ch[:, 2]),
            "P_B_gt_0": round(float(np.mean(ch[:, 1] > 0)), 4), "P_B_ge_1_3": round(float(np.mean(ch[:, 1] >= 1 / 3)), 4),
            "P_B_ge_2_3": round(float(np.mean(ch[:, 1] >= 2 / 3)), 4), "P_B_ge_5_6": round(float(np.mean(ch[:, 1] >= 5 / 6)), 4)}, ch


def fit_break(x, y, s, xb=0.0, seed=0, nstep=8000):
    ch = sample(lp_break(x, y, s, xb), [float(np.mean(y)), 0.2, -0.7], nstep=nstep, seed=seed)
    return {"B_below_break": q(ch[:, 1]), "plateau_d": q(10 ** ch[:, 0]), "sigma_int": q(10 ** ch[:, 2]),
            "P_B_gt_0": round(float(np.mean(ch[:, 1] > 0)), 4), "P_B_ge_1_3": round(float(np.mean(ch[:, 1] >= 1 / 3)), 4),
            "P_B_ge_2_3": round(float(np.mean(ch[:, 1] >= 2 / 3)), 4)}, ch


# ------------------------------------------------------------------ power (periods and errors only)
def power_single(x, s, b, nsim=300, seed=5):
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(nsim):
        y = 1.5 + b * x + rng.normal(0, np.sqrt(s ** 2 + SIGMA_INT_SIM ** 2))
        ch = tp.mcmc(x, y, s, "M1", nwalk=16, nstep=1200, seed=int(rng.integers(1e9)))
        hits += np.percentile(ch[:, 1], 2.5) > 0
    return hits / nsim


def power_break(x, s, b, nsim=300, seed=6, fit="break"):
    """Truth: slope b below 1 d, flat above. fit='break': fixed-break model; fit='single': single power law."""
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(nsim):
        y = 1.55 + b * np.minimum(x, 0) + rng.normal(0, np.sqrt(s ** 2 + SIGMA_INT_SIM ** 2))
        if fit == "break":
            ch = sample(lp_break(x, y, s), [1.55, 0.3, -0.7], nwalk=16, nstep=1200, seed=int(rng.integers(1e9)))
        else:
            ch = tp.mcmc(x, y, s, "M1", nwalk=16, nstep=1200, seed=int(rng.integers(1e9)))
        hits += np.percentile(ch[:, 1], 2.5) > 0
    return hits / nsim


def run_power():
    out = {"sigma_int": SIGMA_INT_SIM, "n_sim": 300, "note": "uses orbital periods and measurement errors only"}
    for label, o in (("extended primary", table()), ("original 13 systems", table().query("note == 'original primary sample'"))):
        ps, x, y, s = xs(o)
        r = {"N_systems": int(len(ps)), "N_outbursts": int(len(o)), "porb_min_d": float(10 ** x.min()), "porb_max_d": float(10 ** x.max()),
             "N_below_1d": int((x < 0).sum()), "N_above_1d": int((x >= 0).sum())}
        for b in (0.2, 0.3, 0.5, 2 / 3):
            r[f"single_power_law_B_{b:.2f}"] = power_single(x, s, b)
        for b in (1 / 3, 2 / 3, 5 / 6):
            r[f"saturating_truth_B_{b:.2f}_fixed_break_fit"] = power_break(x, s, b)
        r["saturating_truth_B_0.67_single_power_law_fit"] = power_break(x, s, 2 / 3, fit="single")
        r["false_positive_rate_B_0"] = power_single(x, s, 0.0)
        out[label] = r
        print(label, json.dumps(r), flush=True)
    o = table(tiers=("ns",), cls="NS")
    ps, x, y, s = xs(o)
    out["neutron stars"] = {"N_systems": int(len(ps)), "N_outbursts": int(len(o)), "porb_min_d": float(10 ** x.min()),
                            "porb_max_d": float(10 ** x.max()), "single_power_law_B_0.50": power_single(x, s, 0.5),
                            "single_power_law_B_0.67": power_single(x, s, 2 / 3)}
    print("NS", json.dumps(out["neutron stars"]), flush=True)
    (EXT / "power.json").write_text(json.dumps(out, indent=1))


# ------------------------------------------------------------------ the test
def aic_table(x, y, s):
    n = len(x)
    comp = tp.compare(x, y, s)
    out = {k: {"AIC": round(v["AIC"], 2), "BIC": round(v["BIC"], 2),
               "AICc": round(v["AIC"] + 2 * (tp.NPAR[k] + 1) * (tp.NPAR[k] + 2) / (n - tp.NPAR[k] - 2), 2)} for k, v in comp.items()}
    def nll(p):
        lpv = lp_break(x, y, s)(p)
        return 1e10 if not np.isfinite(lpv) else -lpv
    best = min((optimize.minimize(nll, [np.mean(y), b, -1], method="Nelder-Mead", options={"maxiter": 20000, "xatol": 1e-6, "fatol": 1e-8})
                for b in (-0.5, 0, 0.5, 1)), key=lambda r: r.fun)
    k = 3
    out["M2_break_1d"] = {"AIC": round(2 * k + 2 * best.fun, 2), "BIC": round(k * np.log(n) + 2 * best.fun, 2),
                          "AICc": round(2 * k + 2 * best.fun + 2 * k * (k + 1) / (n - k - 1), 2)}
    return out


def run_test():
    res = {}
    o = table()
    ps, x, y, s = xs(o)
    ps.to_csv(EXT / "extended_sources_primary.csv", index=False)
    res["N"] = {"systems": int(len(ps)), "outbursts": int(len(o)), "porb_min_d": float(10 ** x.min()), "porb_max_d": float(10 ** x.max())}
    # ---- primary (H1e) and secondary (H1e-b)
    res["H1e_single_power_law"], ch = fit_M1(x, y, s)
    res["H1e_supported"] = bool(res["H1e_single_power_law"]["B"][0] > 0)
    res["H1eb_break_1d"], chb = fit_break(x, y, s)
    res["H1eb_supported"] = bool(res["H1eb_break_1d"]["B_below_break"][0] > 0)
    res["kendall"] = dict(zip(["tau", "p_perm"], tp.kendall_perm(x, y)))
    res["model_comparison"] = aic_table(x, y, s)
    print(json.dumps({k: res[k] for k in ("N", "H1e_single_power_law", "H1e_supported", "H1eb_break_1d", "H1eb_supported", "kendall", "model_comparison")}, indent=1), flush=True)

    # ---- planned robustness
    def variant(label, oo, seed=0):
        pss, xx, yy, ss = xs(oo)
        if len(pss) < 4:
            res["robustness"][label] = {"N_systems": int(len(pss)), "note": "too few systems"}
            return
        a, _ = fit_M1(xx, yy, ss, seed=seed)
        b, _ = fit_break(xx, yy, ss, seed=seed) if (xx < 0).sum() >= 3 and (xx >= 0).sum() >= 1 else ({"B_below_break": None}, None)
        res["robustness"][label] = {"N_systems": int(len(pss)), "N_outbursts": int(len(oo)), "B": a["B"], "P_B_ge_2_3": a["P_B_ge_2_3"],
                                    "B_below_break_1d": b["B_below_break"]}
        print(label, res["robustness"][label], flush=True)
    res["robustness"] = {}
    orig = o.note == "original primary sample"
    variant("original 13 systems (as published in plan v1 analysis)", o[orig])
    variant("new systems only (independent of the first test)", o[~o.source.isin(o[orig].source)])
    variant("new outbursts only (all outbursts not in the first test)", o[~orig])
    variant("+ hard-band outbursts (BATSE, WATCH)", table(tiers=("primary", "hard")))
    variant("period quality A only (radial velocities)", table(quality=("A",)))
    variant("without V404 Cyg", o[o.source != "V404 Cyg"])
    variant("with the flagged 4U 1755-338 window", table(tiers=("primary", "flagged")))
    lit = pd.read_csv(config.DATA / "extended_outbursts.csv")
    csl = {r.source: (np.log10(float(r.note.split("tau_d = ")[1].split(";")[0])), 0.19) for _, r in lit.iterrows() if "remeasured" in str(r.note) and r.tier == "primary"}
    o2 = o.copy()
    for i, r in o2.iterrows():
        if "archival" in str(r.origin) and r.source in csl:
            o2.loc[i, ["logtau", "sig"]] = csl[r.source]
    variant("Chen et al. values instead of archival remeasurements", o2)
    o3 = o.copy(); o3["sig"] = np.hypot(o3.sig, 0.27)   # outburst-to-outburst scatter from the first analysis
    variant("per-outburst scatter 0.27 dex added", o3)
    loo = {}
    for src in ps.source:
        a, _ = fit_M1(*xs(o[o.source != src])[1:], nstep=4000)
        loo[src] = a["B"]
    res["leave_one_out"] = loo
    med = {k: v[1] for k, v in loo.items()}
    print("LOO median range", min(med.values()), max(med.values()), "lower>0 in", sum(v[0] > 0 for v in loo.values()), flush=True)

    # ---- neutron stars and combined
    on = table(tiers=("ns",), cls="NS")
    psn, xn, yn, sn = xs(on)
    psn.to_csv(EXT / "extended_sources_ns.csv", index=False)
    res["NS"] = {"N_systems": int(len(psn)), "N_outbursts": int(len(on)), **fit_M1(xn, yn, sn)[0],
                 "kendall": dict(zip(["tau", "p_perm"], tp.kendall_perm(xn, yn)))}
    xa, ya, sa = np.r_[x, xn], np.r_[y, yn], np.r_[s, sn]
    isn = np.r_[np.zeros(len(x)), np.ones(len(xn))]
    def lpc(p):
        A, B, C, lsig = p
        if not (-1 <= A <= 4 and -3 <= B <= 3 and -3 <= C <= 3 and -3 <= lsig <= 0.5):
            return -np.inf
        var = sa ** 2 + (10 ** lsig) ** 2
        r = ya - (A + B * xa + C * isn)
        return float(-0.5 * np.sum(r ** 2 / var + np.log(2 * np.pi * var)))
    chc = sample(lpc, [1.5, 0.2, -0.3, -0.7])
    res["BH_plus_NS_common_slope"] = {"N_systems": int(len(xa)), "B": q(chc[:, 1]), "NS_offset_dex": q(chc[:, 2]),
                                      "P_B_gt_0": round(float(np.mean(chc[:, 1] > 0)), 4), "P_B_ge_2_3": round(float(np.mean(chc[:, 1] >= 2 / 3)), 4)}
    print("NS", res["NS"], "\ncombined", res["BH_plus_NS_common_slope"], flush=True)

    # ---- H3: decay time against band-limited peak Eddington ratio
    lum = pd.read_csv(config.DATA / "luminosity_params.csv").set_index("source")
    def h3(use=("yes",)):
        oo = o[o.source.isin(lum[lum.h3_use.isin(use)].index) & np.isfinite(o.f_peak_crab)].copy()
        d, m = oo.source.map(lum.dist_kpc), oo.source.map(lum.mass_msun)
        oo["loglam"] = np.log10(4 * np.pi * (d * KPC) ** 2 * oo.f_peak_crab * CRAB_2_12 / (L_EDD * m))
        out = {"N_outbursts": int(len(oo)), "N_systems": int(oo.source.nunique()), "loglam_range": [round(float(oo.loglam.min()), 2), round(float(oo.loglam.max()), 2)]}
        for label, sel in (("all", oo.porb_d > 0), ("P<1d", oo.porb_d < 1), ("P>=1d", oo.porb_d >= 1)):
            g = oo[sel]
            if len(g) < 4:
                out[label] = {"N": int(len(g)), "note": "too few outbursts"}
                continue
            xx = g.loglam.values - np.mean(oo.loglam.values)
            chh = tp.mcmc(xx, g.logtau.values, g.sig.values, "M1", nstep=8000)
            out[label] = {"N": int(len(g)), "N_systems": int(g.source.nunique()), "slope_c": q(chh[:, 1]),
                          "P_c_gt_0": round(float(np.mean(chh[:, 1] > 0)), 3)}
        return out, oo
    res["H3"], oo = h3()
    oo[["source", "t_peak", "f_peak_crab", "loglam", "logtau", "sig", "porb_d", "origin"]].to_csv(EXT / "h3_outbursts.csv", index=False)
    res["H3_with_GX339"] = h3(("yes", "sensitivity"))[0]
    res["H4"] = "not run: no soft-to-hard transition luminosities were measured (see plan)"
    print("H3", json.dumps(res["H3"]), "\nH3 + GX 339-4", json.dumps(res["H3_with_GX339"]), flush=True)

    (EXT / "extended_results.json").write_text(json.dumps(res, indent=1))
    np.save(EXT / "chain_M1.npy", ch[::20]); np.save(EXT / "chain_break.npy", chb[::20])
    o.to_csv(EXT / "extended_outbursts_primary_with_periods.csv", index=False)


if __name__ == "__main__":
    if "--power" in sys.argv:
        run_power()
    elif "--run" in sys.argv:
        run_test()
    else:
        print(__doc__)
