# Builds the Geddes page from page.html + map_data.json.
#   python3 src/geddes/build.py          writes src/geddes/draft.html (local preview, not committed)
# map_data.json is made by the scripts in scripts/ from OSM exports that are not in the repo (see README.md).
import os,sys
H=os.path.dirname(os.path.abspath(__file__))
page=open(os.path.join(H,'page.html'),encoding='utf-8').read();data=open(os.path.join(H,'map_data.json'),encoding='utf-8').read()
out=os.path.join(H,'draft.html')
prices=open(os.path.join(H,'prices.json'),encoding='utf-8').read()   # made by scripts/prices/model.py
open(out,'w',encoding='utf-8').write(page.replace('/*DATA*/','var D='+data+';D.prices='+prices+';'))
print('wrote',out)
