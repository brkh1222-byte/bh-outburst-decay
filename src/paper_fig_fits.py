"""Figure 5 of the paper: four decays with the three fitted models (results/decay_fits.csv).

Curves use the posterior median of each parameter. Run after src.fit_decay:
    .venv/bin/python -m src.paper_fig_fits
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import config
from src.fit_decay import PNAMES, decay_data, model, select_outbursts

C = {"exp": "#0072B2", "linear": "#E69F00", "broken": "#D55E00"}
LAB = {"exp": "exponential", "linear": "linear", "broken": "exponential, then linear"}
PICKS = [("Swift J1727.8-1613", 60206.5), ("MAXI J1820+070", 58306.5), ("4U 1543-47", 59379.5), ("GX 339-4", 60560.5)]


def main():
    plt.rcParams.update({"font.size": 9, "xtick.direction": "in", "ytick.direction": "in",
                         "xtick.top": True, "ytick.right": True, "savefig.dpi": 300})
    fits = pd.read_csv(config.RESULTS / "decay_fits.csv")
    rows = select_outbursts()
    ids = {r.source: r.maxi_id for _, r in pd.read_csv(config.SAMPLE_CSV).iterrows() if isinstance(r.maxi_id, str)}
    fig, axes = plt.subplots(2, 2, figsize=(6.97, 4.6))
    for ax, (src, tp) in zip(axes.flat, PICKS):
        row = rows[(rows.source == src) & (abs(rows.t_peak - tp) < 1)].iloc[0]
        t, f, e = decay_data(row, ids[src])
        ax.errorbar(t, f, e, fmt=".", ms=2.5, lw=0.4, color="0.45", zorder=1)
        tt = np.linspace(0, t.max(), 500)
        g = fits[(fits.source == src) & (abs(fits.t_peak - tp) < 1)].set_index("model")
        for kind in ("exp", "linear", "broken"):
            p = [g.loc[kind, f"{n}_med"] for n in PNAMES[kind]]
            ax.plot(tt, model(kind, p, tt), color=C[kind], lw=1.2,
                    label=f"{LAB[kind]} ($\\Delta$BIC = {g.loc[kind, 'dBIC']:.0f})")
        ax.set_yscale("log"); ax.set_ylim(0.008, 2)
        ax.set_title(src.replace("-", "$-$") + f"  (peak MJD {tp:.0f})", fontsize=8.5)
        ax.legend(fontsize=6.5, loc="lower left", frameon=False)
    for ax in axes[1]:
        ax.set_xlabel("days since peak")
    for ax in axes[:, 0]:
        ax.set_ylabel("2--10 keV flux / peak")
    fig.tight_layout()
    out = config.ROOT / "paper" / "figures"
    fig.savefig(out / "fig5_decay_fits.pdf"); fig.savefig(out / "fig5_decay_fits.png", dpi=150)


if __name__ == "__main__":
    main()
