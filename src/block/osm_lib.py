import math, xml.etree.ElementTree as ET
def load(path):
    root=ET.parse(path).getroot()
    nodes={n.get('id'):(float(n.get('lat')),float(n.get('lon'))) for n in root.iter('node')}
    ways={}
    for w in root.iter('way'):
        ways[w.get('id')]={'id':w.get('id'),'nd':[x.get('ref') for x in w.findall('nd')],'t':{t.get('k'):t.get('v') for t in w.findall('tag')},'ts':w.get('timestamp')}
    rels=[]
    for r in root.iter('relation'):
        rels.append({'id':r.get('id'),'m':[(m.get('type'),m.get('ref'),m.get('role')) for m in r.findall('member')],'t':{t.get('k'):t.get('v') for t in r.findall('tag')}})
    return nodes,ways,rels
LAT0,LON0=32.0752,34.7770
def meters(lat,lon):
    return ((lon-LON0)*math.cos(math.radians(LAT0))*111320.0,(LAT0-lat)*110574.0)
