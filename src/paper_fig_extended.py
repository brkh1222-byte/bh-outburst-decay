"""Figure 6 of the paper: the extended test (run only after src.extended_test --run).

Left: black holes, per-system mean decay time against orbital period (filled: systems of the first test;
open: added systems), with the single power law (median and 95% band) and the fixed-break model (median).
Right: the neutron-star comparison sample with its power-law fit.
    .venv/bin/python -m src.paper_fig_extended
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import config
from src import tau_vs_porb as tp
from src.extended_test import EXT, table, xs


def main():
    plt.rcParams.update({"font.size": 9, "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True,
                         "ytick.right": True, "savefig.dpi": 300})
    ps = pd.read_csv(EXT / "extended_sources_primary.csv")
    orig = set(pd.read_csv(config.RESULTS / "h1_sources_primary.csv").source)
    ch, chb = np.load(EXT / "chain_M1.npy"), np.load(EXT / "chain_break.npy")
    fig, axes = plt.subplots(1, 2, figsize=(6.97, 3.3), sharey=True)
    ax = axes[0]
    xx = np.linspace(-1.15, 1.0, 200)
    lines = ch[:, 0][:, None] + ch[:, 1][:, None] * xx
    lo, mid, hi = np.percentile(lines, [2.5, 50, 97.5], axis=0)
    ax.fill_between(10 ** xx, 10 ** lo, 10 ** hi, color="#0072B2", alpha=0.15, lw=0)
    ax.plot(10 ** xx, 10 ** mid, color="#0072B2", lw=1.3, label="power law (95% band)")
    bl = np.median(chb[:, 0][:, None] + chb[:, 1][:, None] * np.minimum(xx, 0), axis=0)
    ax.plot(10 ** xx, 10 ** bl, color="#D55E00", lw=1.2, ls="--", label="break fixed at 1 d")
    for new, mfc, lab in ((False, "k", "first test (13)"), (True, "white", "added systems")):
        g = ps[~ps.source.isin(orig)] if new else ps[ps.source.isin(orig)]
        ax.errorbar(g.porb_d, 10 ** g.logtau, yerr=[10 ** g.logtau - 10 ** (g.logtau - g.sig), 10 ** (g.logtau + g.sig) - 10 ** g.logtau],
                    fmt="o", ms=5, color="k", mfc=mfc, capsize=2, lw=0.8, label=lab, zorder=5)
        if new:
            # labels sit clear of all symbols, joined to their points by thin lines
            off = {"A1524-62": (-46, 14), "A0620-00": (-62, -58), "GS 2000+25": (14, -46), "GS 1124-68": (16, 16), "V404 Cyg": (-46, -28)}
            for _, r in g.iterrows():
                ax.annotate(r.source, (r.porb_d, 10 ** r.logtau), fontsize=6, xytext=off.get(r.source, (4, 4)), textcoords="offset points",
                            arrowprops=dict(arrowstyle="-", lw=0.4, color="0.4", shrinkA=0, shrinkB=3))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$P_{\rm orb}$ (d)"); ax.set_ylabel(r"$\tau_{\rm d,10-90}$ (d)")
    ax.set_title("(a) black holes, extended sample", fontsize=9)
    ax.legend(fontsize=6.5, loc="lower right", frameon=False)
    ax = axes[1]
    pn = pd.read_csv(EXT / "extended_sources_ns.csv")
    chn = tp.mcmc(pn.x.values, pn.logtau.values, pn.sig.values, "M1", nstep=8000)
    xx = np.linspace(pn.x.min() - 0.2, pn.x.max() + 0.2, 200)
    lines = chn[::20, 0][:, None] + chn[::20, 1][:, None] * xx
    lo, mid, hi = np.percentile(lines, [2.5, 50, 97.5], axis=0)
    ax.fill_between(10 ** xx, 10 ** lo, 10 ** hi, color="#009E73", alpha=0.15, lw=0)
    ax.plot(10 ** xx, 10 ** mid, color="#009E73", lw=1.3)
    ax.errorbar(pn.porb_d, 10 ** pn.logtau, yerr=[10 ** pn.logtau - 10 ** (pn.logtau - pn.sig), 10 ** (pn.logtau + pn.sig) - 10 ** pn.logtau],
                fmt="s", ms=5, color="k", mfc="white", capsize=2, lw=0.8)
    off = {"4U 1608-52": (-30, 9), "Aql X-1": (6, -10), "Cen X-4": (4, 18), "MAXI J1816-195": (-20, -12), "GRO J1744-28": (-62, 6)}
    for _, r in pn.iterrows():
        ax.annotate(f"{r.source} ({int(r.n_outbursts)})", (r.porb_d, 10 ** r.logtau), fontsize=6, xytext=off.get(r.source, (5, 4)), textcoords="offset points")
    ax.set_xscale("log"); ax.set_xlabel(r"$P_{\rm orb}$ (d)")
    ax.set_title("(b) neutron stars (comparison)", fontsize=9)
    fig.tight_layout()
    out = config.ROOT / "paper" / "figures"
    fig.savefig(out / "fig6_extended.pdf"); fig.savefig(out / "fig6_extended.png", dpi=150)


if __name__ == "__main__":
    main()
