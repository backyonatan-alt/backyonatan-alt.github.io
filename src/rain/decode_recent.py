# Decodes the compact METAR day list copied from the Iowa Environmental Mesonet ASOS/METAR archive
# (mesonet.agron.iastate.edu/cgi-bin/request/asos.py, data=metar, local time), parsed in the browser with the same
# wet rule as fetch_isd.py. Token: YYMMDD[:obs_mask][/wet_mask], obs defaults to all 24 hours, wet to 0.
# python3 src/rain/decode_recent.py <ICAO> <txt> -> data/hours_<ICAO>_recent.csv
import sys, os
st, src = sys.argv[1], sys.argv[2]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', f'hours_{st}_recent.csv')
rows = []
for t in open(src).read().split():
    d, _, w = t.partition('/'); d, _, o = d.partition(':')
    rows.append(f'20{d[:2]}-{d[2:4]}-{d[4:]},{o or 16777215},{w or 0}')
open(out, 'w').write('date,obs_mask,wet_mask\n' + '\n'.join(rows) + '\n'); print(out, len(rows))
