"""Build a Google Earth KML of the study nodes and measurement checkpoints.
Positions are hand-traced from the OSM base map (display px, scale 1.4076), so they are
approximate (~10-20 m). Drag the pins in Google Earth to correct them."""
import math, csv
S=1.4076; Z=16; X0,Y0=46455,30541
def ll(x,y):
    tx=X0+x*S/256; ty=Y0+y*S/256; n=2**Z
    lon=tx/n*360-180; lat=math.degrees(math.atan(math.sinh(math.pi*(1-2*ty/n))))
    return round(lat,6),round(lon,6)
P=[ # id, name, display x,y, what to measure
("N1","Railway station entrance",336,1690,"Width of the station approach road at the entrance; pickup/drop space available"),
("N2","Station approach junction",280,1490,"Carriageway width of each arm; junction type"),
("N4","Central Bazaar junction",840,1165,"Width of each arm; corner radius; distance to next junction"),
("B2","Bypass-road junction (old NH66)",1085,935,"NH66 width here; space for a right-turn pocket (needs ~3 m extra over 30-45 m); bypass-road width"),
("B1","Perumba junction (old NH66 x Main Road)",1170,1060,"NH66 width; Main Road width at mouth; corner radii; distance to bridge"),
("B3","Perumba bus stop",1099,1005,"Distance from B1 and B2; space for a bus bay (needs ~3 m x ~30 m)"),
("BR-N","Perumba bridge, north end (old NH66)",1210,1090,"Bridge deck width; bridge length (N to S end)"),
("BR-S","Perumba bridge, south end (old NH66)",1245,1115,"Confirm bridge end; distance B1 -> bridge end"),
("K","Kandoth (school)",1028,444,"NH66 width; start of the slow zone"),
("W1","NH66 width check 1",1050,640,"Carriageway width; shoulder width; parked vehicles visible?"),
("W2","NH66 width check 2",1068,800,"Carriageway width; shoulder width; parked vehicles visible?"),
("M1","Main Road +100 m from Perumba",1110,1080,"Carriageway width; parked vehicles visible in imagery"),
("M2","Main Road +200 m from Perumba",1050,1100,"Carriageway width; parked vehicles visible in imagery"),
("T1","Town bypass road midpoint",960,945,"Carriageway width (needed for Concept A and the B2 entry)"),
("T2","North-south link road",658,1070,"Carriageway width (Concept A loop)"),
("OB","Old bus stand",742,1205,"Entry/exit points onto Main Road"),
("NB","New bus stand",992,1124,"Entry/exit points onto Main Road"),
("MG","Municipal ground (park-and-walk?)",965,1185,"Area and access point for possible parking"),
]
pm=[]
for i,n,x,y,w in P:
    la,lo=ll(x,y)
    pm.append(f"""  <Placemark><name>{i} {n}</name><description>{w}</description><styleUrl>#{'j' if i[0] in 'BN' else 'w'}</styleUrl><Point><coordinates>{lo},{la},0</coordinates></Point></Placemark>""")
line=" ".join(f"{ll(x,y)[1]},{ll(x,y)[0]},0" for x,y in [(1028,444),(1045,560),(1060,620),(1070,720),(1085,935),(1170,1060),(1215,1095),(1240,1110),(1300,1200)])
kml=f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2"><Document>
<name>Payyanur traffic study - measurement points</name>
<description>Approximate positions traced from OpenStreetMap. Drag pins to the true spot, then measure with the Ruler tool.</description>
<Style id="j"><IconStyle><color>ff3c1ec8</color><scale>1.2</scale></IconStyle></Style>
<Style id="w"><IconStyle><color>ff00d2ff</color><scale>0.9</scale></IconStyle></Style>
<Style id="nh"><LineStyle><color>ff00a5ff</color><width>4</width></LineStyle></Style>
<Placemark><name>Old NH66 corridor (Kandoth to past Perumba bridge)</name><styleUrl>#nh</styleUrl><LineString><tessellate>1</tessellate><coordinates>{line}</coordinates></LineString></Placemark>
{chr(10).join(pm)}
</Document></kml>"""
open("map/payyanur_measurement_points.kml","w").write(kml)
with open("data/templates/google_earth_measurements.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["point_id","point_name","what_to_measure","value","unit","imagery_date","measured_by","notes"])
    for i,n,x,y,m in P: w.writerow([i,n,m,"","m","","",""])
    for r in [("D1","Kandoth -> B2 along NH66","distance"),("D2","B2 -> B1 along NH66","distance"),("D3","B1 -> bridge north end","distance"),("D4","Bridge length","distance"),("D5","B1 -> bus stop","distance")]:
        w.writerow([r[0],r[1],r[2]+" (Ruler > Path)","","m","","",""])
print(ll(1170,1060),ll(1085,935),ll(1028,444))
