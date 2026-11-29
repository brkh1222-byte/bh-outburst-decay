"""Read the JEM-X mosaic returned by jemx_request.py and write results/confusion/jemx_gs1354_summary.json.

Usage: python jemx_summary.py <mosaic.fits> <out.json>   (needs astropy; the FITS file is not kept in git)
Positions (ICRS): GS 1354-64 = BW Cir, 13 58 09.70 -64 44 05.8; MAXI J1348-630, 207.053 -63.274 (the request centre).
"""
import json, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

POS = {"GS 1354-64": (209.540417, -64.734944), "MAXI J1348-630": (207.053, -63.274)}
h = fits.open(sys.argv[1])
ext = {}
for x in h[1:]:
    if getattr(x, "data", None) is not None and getattr(x.data, "ndim", 0) == 2:      # image extensions only
        ext[str(x.header.get("IMATYPE", x.name)).strip()] = x
first = next(iter(ext.values()))
out = {"file": sys.argv[1].split("/")[-1], "extensions": {k: [v.header.get("E_MIN"), v.header.get("E_MAX"), v.header.get("BUNIT")] for k, v in ext.items()},
       "header": {k: first.header.get(k) for k in ("TSTART", "TSTOP", "DATE-OBS", "DATE-END", "TELAPSE", "INSTRUME", "ONTIME", "EXPOSURE") if k in first.header}}
for name, (ra, dec) in POS.items():
    r = {}
    for k, x in ext.items():
        w = WCS(x.header)
        px, py = w.all_world2pix(ra, dec, 0)
        i, j = int(round(float(py))), int(round(float(px)))
        d = x.data
        r[k] = float(d[i, j])
        box = d[i - 2:i + 3, j - 2:j + 3]
        r[k + "_max_within_2pix"] = float(np.nanmax(box)); r[k + "_min_within_2pix"] = float(np.nanmin(box))
    out[name] = r
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
