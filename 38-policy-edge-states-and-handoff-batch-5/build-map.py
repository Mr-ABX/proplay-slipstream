"""Render a small OSM extract as an editable geographic preview, not directions."""
from pathlib import Path
import xml.etree.ElementTree as ET
import math, json

root = Path(__file__).resolve().parent
doc = ET.parse(root / 'assets/cota-osm-source.osm').getroot()
nodes = {n.attrib['id']: (float(n.attrib['lon']), float(n.attrib['lat'])) for n in doc.findall('node')}
W, H = 318, 152
west, south, east, north = -97.661, 30.122, -97.620, 30.145
def merc(lat): return math.log(math.tan(math.pi/4+math.radians(lat)/2))
def xy(lon,lat): return ((lon-west)/(east-west)*W,(merc(north)-merc(lat))/(merc(north)-merc(south))*H)
layers=[[],[],[]]
for way in doc.findall('way'):
    tags = {t.attrib['k']: t.attrib['v'] for t in way.findall('tag')}
    pts = [xy(*nodes[n.attrib['ref']]) for n in way.findall('nd') if n.attrib['ref'] in nodes]
    if len(pts)<2: continue
    if not any(-10<x<W+10 and -10<y<H+10 for x,y in pts): continue
    d='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    if tags.get('leisure')=='sports_centre' or tags.get('landuse') in ['forest','grass','meadow','recreation_ground']:
        layers[0].append(f'<path d="{d} Z" fill="#202C2B" fill-opacity="0.62"/>')
    if tags.get('waterway'):
        layers[0].append(f'<path d="{d}" fill="none" stroke="#253943" stroke-width="1.2"/>')
    hw=tags.get('highway')
    if hw and hw not in ['raceway','footway','path','steps','cycleway','construction']:
        sw={'motorway':3.2,'trunk':3,'primary':2.8,'secondary':2.6,'tertiary':2.2,'unclassified':1.5}.get(hw,0.8)
        layers[1].append(f'<path d="{d}" fill="none" stroke="#4E5965" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    if hw=='raceway' and tags.get('name') not in ['Pit Lane','Short Course 1','Short Course 2']:
        layers[2].append(f'<path d="{d}" fill="none" stroke="#D9898E" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><clipPath id="clip"><rect width="318" height="152" rx="10"/></clipPath></defs><g clip-path="url(#clip)"><rect width="318" height="152" fill="#171D24"/>'+''.join(sum(layers,[]))+'</g></svg>'
(root/'assets/cota-map-native.svg').write_text(svg)
pin=xy(-97.6411,30.1328)
metadata={'type':'static geographic design preview; not navigation or an official entrance location','source':'https://api.openstreetmap.org/api/0.6/map?bbox=-97.661,30.122,-97.620,30.145','licence':'ODbL 1.0; OpenStreetMap contributors','copyright':'https://www.openstreetmap.org/copyright','accessed':'2026-10-23','bounds':[west,south,east,north],'pin':{'lon':-97.6411,'lat':30.1328,'x':pin[0],'y':pin[1]},'dimensions':[W,H],'render':'Native paths from the actual extract; simplified roads/track/sports area. No tiles or generated map image.'}
(root/'assets/map-source.json').write_text(json.dumps(metadata,indent=2))
print(json.dumps({'paths':sum(map(len,layers)),'pin':pin,'svgBytes':len(svg)}))
