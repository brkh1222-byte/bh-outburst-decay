import sys, json, warnings
warnings.filterwarnings('ignore')
from oda_api.api import DispatcherAPI
inst, prod, e1, e2, tag = sys.argv[1:6]
disp=DispatcherAPI(url='https://www.astro.unige.ch/mmoda/dispatch-data', instrument='mock', wait=True)
kw=dict(instrument=inst, product=prod, T1='2019-02-08T00:00:00', T2='2019-02-12T00:00:00', RA=207.053, DEC=-63.274, radius=2.4, osa_version='OSA11.2', E1_keV=float(e1), E2_keV=float(e2), max_pointings=15, product_type='Real', integral_data_rights='public', detection_threshold=5.0)
if inst=='jemx': kw['jemx_num']=1
data=disp.get_product(**kw)
print('products:', data.as_list() if hasattr(data,'as_list') else dir(data))
for name in dir(data):
    if 'catalog' in name:
        cat=getattr(data,name)
        try:
            t=cat.table; t.write(f'oda/{tag}_catalog.csv',format='ascii.csv',overwrite=True); print(name); print(t)
        except Exception as e: print('cat err',e)
for name in dir(data):
    if 'mosaic' in name or 'image' in name:
        try: getattr(data,name).write_fits_file(f'oda/{tag}_{name}.fits',overwrite=True); print('saved',name)
        except Exception as e: print('img err',name,str(e)[:80])
