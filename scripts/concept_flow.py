"""Draw the Concept A circulation plan on the OSM base map. All coordinates are in
display pixels (base image / 1.4076), traced by hand from the base map."""
import math
from PIL import Image, ImageDraw, ImageFont
S=1.4076
img=Image.open("map/payyanur_base_z16.png").convert("RGBA")
# fade the base so the overlay reads
img=Image.alpha_composite(img,Image.new("RGBA",img.size,(255,255,255,110)))
ov=Image.new("RGBA",img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,22)
P=lambda pts:[(x*S,y*S) for x,y in pts]
def arrows(pts,col,w=14,every=110):
    pts=P(pts); d.line(pts,fill=col,width=w,joint="curve")
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0); a=math.atan2(y1-y0,x1-x0); n=max(1,int(L//(every*S)))
        for i in range(1,n+1):
            t=i/(n+1); cx,cy=x0+(x1-x0)*t,y0+(y1-y0)*t; s=26
            tri=[(cx+s*math.cos(a),cy+s*math.sin(a)),(cx+s*math.cos(a+2.5),cy+s*math.sin(a+2.5)),(cx+s*math.cos(a-2.5),cy+s*math.sin(a-2.5))]
            d.polygon(tri,fill="white")
def dashed(pts,col,w=12,on=24,off=16):
    pts=P(pts)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0); k=0
        while k<L:
            e=min(k+on,L); d.line([(x0+(x1-x0)*k/L,y0+(y1-y0)*k/L),(x0+(x1-x0)*e/L,y0+(y1-y0)*e/L)],fill=col,width=w); k+=on+off
def tag(x,y,txt,bg):
    X,Y=x*S,y*S; w=d.textlength(txt,font=fs)
    d.rounded_rectangle([X,Y,X+w+20,Y+34],8,fill=bg); d.text((X+10,Y+5),txt,font=fs,fill="white")
def dot(x,y,col,r=20,t=""):
    X,Y=x*S,y*S; d.ellipse([X-r,Y-r,X+r,Y+r],fill=col,outline="white",width=4)
    if t: w=d.textlength(t,font=f); d.text((X-w/2,Y-16),t,font=f,fill="white")
GREEN=(0,140,90,235); BLUE=(30,90,200,235); ORANGE=(235,120,0,235); RED=(200,30,60,235); PURPLE=(120,60,170,235)
# 1. Old NH66 keeps all through traffic (grey, drawn first). New NH66 bypass NOT used.
GREY=(90,90,90,200)
d.line(P([(1000,0),(1020,170),(1040,280),(1045,420),(1060,620),(1070,720),(1085,935),(1170,1060),(1240,1110),(1300,1200),(1455,1340)]),fill=GREY,width=22,joint="curve")
tag(1075,560,"Old NH66: through traffic stays here",(90,90,90,240))
tag(1050,300,"Kandoth",(90,90,90,240))
dot(1085,935,RED,22,"J"); tag(1105,880,"Bypass rd / NH66 jn",(200,30,60,240))
dot(1215,1095,(90,90,90,235),20,"="); tag(1235,1130,"Perumba bridge (old)",(90,90,90,240))
# 2. One-way loop: Main Road eastbound, town bypass road westbound
arrows([(650,1185),(740,1180),(840,1165),(992,1124),(1170,1060)],GREEN)
arrows([(1085,935),(960,945),(848,950),(760,957),(660,962)],BLUE)
arrows([(660,962),(658,1070),(652,1180)],BLUE)   # back down to Main Rd (node 3)
arrows([(1170,1060),(1130,1000),(1085,935)],GREEN) # NH66 stretch closes the loop
tag(400,1250,"Main Road one-way east + no parking",(0,140,90,240))
tag(690,895,"Town bypass road one-way west",(30,90,200,240))
# 3. Junction treatments
dot(840,1165,RED,26,"J"); tag(640,1070,"Central Bazaar: turn rules / signal",(200,30,60,240))
dot(1170,1060,RED,26,"J"); tag(1190,1000,"Perumba jn redesign",(200,30,60,240))
# 4. Bus bays at stands
for x,y in [(742,1205),(992,1124)]: dot(x,y,PURPLE,20,"B")
tag(700,1300,"Bus bays set back off Main Rd",(120,60,170,240))
# 5. Park-and-walk
dot(965,1185,(20,20,20,235),22,"P"); tag(1000,1245,"Park-and-walk (municipal ground?)",(20,20,20,230))
dot(1100,1010,(20,20,20,235),22,"P")
# 6. Station pickup zone
dot(336,1690,PURPLE,22,"S"); tag(360,1680,"Station pickup / drop zone",(120,60,170,240))
dot(280,1490,RED,22,"J")
img=Image.alpha_composite(img,ov)
d=ImageDraw.Draw(img)
d.rectangle([30,30,1120,250],fill=(255,255,255,240),outline=(20,20,20),width=3)
d.text((50,45),"CONCEPT A (town-only, no new NH66) - hypothesis, NOT validated",font=f,fill=(200,30,60))
for i,t in enumerate(["Grey: old NH66 carries through traffic (new bypass ignored)",
  "Green / Blue: candidate one-way loop (Main Rd east, bypass rd west)",
  "J: junction treatment   B: bus bay   P: parking   S: station zone",
  "Road widths, volumes and turning counts NOT yet measured."]):
    d.text((50,90+i*38),t,font=fs,fill=(20,20,20))
d.text((20,img.size[1]-40),"Base map (c) OpenStreetMap contributors, ODbL. Overlay hand-drawn, schematic.",font=fs,fill=(20,20,20))
img.convert("RGB").save("map/concept_A_flow_plan.png")
img.convert("RGB").resize((1024,1408)).save("/tmp/conceptA_small.jpg",quality=80)
