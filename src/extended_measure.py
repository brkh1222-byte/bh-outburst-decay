"""Measure outbursts of the EXTENDED sample (data/sample_extended.csv) with the unchanged pipeline.

Blinding: this script measures timescales only. It does not read orbital periods and must not be
combined with them until the extended analysis plan is approved (see notes/extended_plan_summary.md).
Outputs go to results/extended/ (timescales_maxi.csv, timescales_maxi_raw.csv, qc/).
Usage: nice .venv/bin/python -m src.extended_measure [--download]
"""
import sys

from src import config

config.SAMPLE_CSV = config.DATA / "sample_extended.csv"
config.WINDOWS_YAML = config.DATA / "outburst_windows_extended.yaml"
config.RESULTS = config.ROOT / "results" / "extended"
config.QC = config.RESULTS / "qc"
config.RESULTS.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    if "--download" in sys.argv:
        from src import download
        sys.argv = [sys.argv[0]]
        download.main()
    from src import outbursts
    for sub in (False, True):
        r = outbursts.run(None, True, sub)
        print("baseline-subtracted" if sub else "raw", len(r), "windows")
    cols = ["source", "era", "t_peak", "f_peak", "bright", "win_note", "tau_decay_10_90", "shape_ratio_decay"]
    print(r[cols].round(2).to_string())
