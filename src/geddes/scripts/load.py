import math, glob, pickle, xml.etree.ElementTree as ET
LAT0,LON0=32.085,34.778
def meters(lat,lon): return ((lon-LON0)*math.cos(math.radians(LAT0))*111320.0,(lat-LAT0)*110574.0)
nodes={};ways={};rels={}
for f in sorted(glob.glob('osm/*.osm')):
    for ev,e in ET.iterparse(f):
        if e.tag=='node': nodes[e.get('id')]=meters(float(e.get('lat')),float(e.get('lon')));e.clear()
        elif e.tag=='way':
            ways[e.get('id')]={'nd':[x.get('ref') for x in e.findall('nd')],'t':{t.get('k'):t.get('v') for t in e.findall('tag')}};e.clear()
        elif e.tag=='relation':
            rels[e.get('id')]={'m':[(m.get('type'),m.get('ref'),m.get('role')) for m in e.findall('member')],'t':{t.get('k'):t.get('v') for t in e.findall('tag')}};e.clear()
pickle.dump((nodes,ways,rels),open('work/osm.pkl','wb'))
import collections
print(len(nodes),len(ways),len(rels))
print(collections.Counter(w['t'].get('highway') for w in ways.values() if 'highway' in w['t']).most_common(14))
print('buildings',sum(1 for w in ways.values() if 'building' in w['t']),'parks',sum(1 for w in ways.values() if w['t'].get('leisure') in('park','garden','playground')))
