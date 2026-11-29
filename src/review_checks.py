"""Post hoc checks made in answer to the simulated review of 2026-11-29 (notes/review_2026-11-29/).

None of this was in a plan. Nothing here replaces a planned number. Output: results/review_checks.json.

1. Tail probabilities P(B >= b) without sampling noise. The posterior of the slope is integrated on a grid:
   the level A is integrated analytically (the likelihood is Gaussian in A; the flat prior on [-1, 4] is far
   wider than the posterior), and B and log sigma_int are integrated numerically over their prior ranges.
   Done for the single power law and for breaks fixed at 0.5, 1 and 2 d, with and without the 4U 1755-338
   event, and for the first-test sample.
2. The sampling run of the extended test repeated with the same seed: number of draws above 2/3,
   integrated autocorrelation time and effective sample size.
3. The hierarchical model of the first test without GX 339-4.
Usage: nice .venv/bin/python -m src.review_checks
"""
from __future__ import annotations

import json

import emcee
import numpy as np

from src import config
from src import extended_test as et
from src import hierarchical as hi
from src import tau_vs_porb as tp

BG = np.linspace(-3, 3, 12001)
LG = np.linspace(-3, 0.5, 1401)


def grid_post(x, y, s, xb=None):
    """Marginal posterior of B on BG (flat priors as in the plan), A integrated analytically."""
    xx = x if xb is None else np.minimum(x, xb)
    lp = np.empty((len(LG), len(BG)))
    for i, ls in enumerate(LG):
        w = 1.0 / (s ** 2 + (10 ** ls) ** 2)
        W = w.sum()
        r = y[None, :] - BG[:, None] * xx[None, :]
        chi = (w * r ** 2).sum(1) - (w * r).sum(1) ** 2 / W
        lp[i] = -0.5 * chi + 0.5 * np.log(w).sum() - 0.5 * np.log(W)
    p = np.exp(lp - lp.max()).sum(0)
    return p / p.sum()


def summary(pb):
    c = np.cumsum(pb)
    out = {"B": [round(float(np.interp(q, c, BG)), 3) for q in (0.025, 0.5, 0.975)]}
    for name, b in (("P_B_gt_0", 0.0), ("P_B_ge_1_3", 1 / 3), ("P_B_ge_0.5", 0.5), ("P_B_ge_2_3", 2 / 3), ("P_B_ge_5_6", 5 / 6)):
        out[name] = float(f"{pb[BG >= b - 1e-12].sum():.3g}")
    return out


def main():
    res = {"note": "post hoc; see the module docstring of src/review_checks.py"}
    o = et.table()
    samples = {"extended primary (18 systems)": o,
               "with the 4U 1755-338 event (19 systems)": et.table(tiers=("primary", "flagged")),
               "first test (13 systems)": o[o.note == "original primary sample"],
               "without V404 Cyg (17 systems)": o[o.source != "V404 Cyg"]}
    res["grid"] = {}
    for label, oo in samples.items():
        _, x, y, s = et.xs(oo)
        d = {"N_systems": int(len(x)), "single power law": summary(grid_post(x, y, s))}
        for pb_d in (0.5, 1.0, 2.0):
            d[f"break fixed at {pb_d} d"] = summary(grid_post(x, y, s, xb=float(np.log10(pb_d))))
        res["grid"][label] = d
        print(label, json.dumps(d, indent=1), flush=True)

    # ---- the planned sampling run again (same seed and length), with diagnostics
    _, x, y, s = et.xs(o)
    p_ml, _ = tp.fit_ml(x, y, s, "M1")
    np.random.seed(0)
    rng = np.random.default_rng(0)
    p0 = p_ml + 1e-3 * rng.standard_normal((32, 3))
    lp = lambda p: (tp.logprior(p, "M1") + tp.loglike(p, x, y, s, "M1")) if np.isfinite(tp.logprior(p, "M1")) else -np.inf
    sm = emcee.EnsembleSampler(32, 3, lp)
    sm.run_mcmc(p0, 8000, progress=False)
    ch = sm.get_chain(discard=2000, flat=True)
    tau = sm.get_autocorr_time(discard=2000, quiet=True)
    res["extended_M1_sampling"] = {
        "walkers": 32, "steps": 8000, "discarded": 2000, "draws": int(len(ch)),
        "draws_B_ge_2_3": int((ch[:, 1] >= 2 / 3).sum()), "draws_B_ge_5_6": int((ch[:, 1] >= 5 / 6).sum()),
        "autocorr_time_steps": [round(float(t), 1) for t in tau],
        "effective_samples_B": int(len(ch) / tau[1]),
        "acceptance": round(float(sm.acceptance_fraction.mean()), 3),
        "B": et.q(ch[:, 1])}
    print(json.dumps(res["extended_M1_sampling"], indent=1), flush=True)

    # ---- hierarchical model of the first test without GX 339-4
    ob = tp.outburst_table()
    res["hierarchical_first_test"] = {}
    for label, sel in (("all 13 systems", ob), ("without GX 339-4", ob[ob.source != "GX 339-4"])):
        groups = [(np.log10(g.porb_d.values), g.logtau.values, g.sig.values) for _, g in sel.groupby("source")]
        np.random.seed(0)
        rng = np.random.default_rng(0)
        p0 = np.array([1.5, 0.2, -0.8, -0.8]) + 1e-3 * rng.standard_normal((32, 4))
        sm = emcee.EnsembleSampler(32, 4, hi.logpost, args=(groups,))
        sm.run_mcmc(p0, 20000, progress=False)
        c = sm.get_chain(discard=5000, flat=True)
        res["hierarchical_first_test"][label] = {
            "N_systems": len(groups), "N_outbursts": int(len(sel)),
            "N_systems_with_2plus": int(sum(len(g[0]) > 1 for g in groups)),
            "B": et.q(c[:, 1]), "sigma_out_dex": et.q(10 ** c[:, 3]), "sigma_sys_dex": et.q(10 ** c[:, 2]),
            "sigma_sys_97.5_upper": round(float(np.percentile(10 ** c[:, 2], 97.5)), 3),
            "sigma_out_97.5_upper": round(float(np.percentile(10 ** c[:, 3], 97.5)), 3),
            "P_sigma_out_lt_0.05": round(float(np.mean(10 ** c[:, 3] < 0.05)), 3)}
        print(label, res["hierarchical_first_test"][label], flush=True)

    with open(config.ROOT / "results" / "review_checks.json", "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
