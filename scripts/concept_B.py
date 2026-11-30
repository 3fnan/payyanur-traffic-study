"""Concept B: old NH66 corridor turn management (Kandoth - Perumba - bridge) + town entry.
Coordinates are display px (base / 1.4076), traced by hand. Output is a zoomed crop."""
import math
from PIL import Image, ImageDraw, ImageFont
S=1.4076
img=Image.open("map/payyanur_base_z16.png").convert("RGBA")
img=Image.alpha_composite(img,Image.new("RGBA",img.size,(255,255,255,120)))
ov=Image.new("RGBA",img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,21)
P=lambda pts:[(x*S,y*S) for x,y in pts]
def line(pts,col,w): d.line(P(pts),fill=col,width=w,joint="curve")
def arrow(pts,col,w=12):
    line(pts,col,w); (x0,y0),(x1,y1)=P(pts[-2:]); a=math.atan2(y1-y0,x1-x0); s=30
    d.polygon([(x1+s*math.cos(a),y1+s*math.sin(a)),(x1+s*math.cos(a+2.4),y1+s*math.sin(a+2.4)),(x1+s*math.cos(a-2.4),y1+s*math.sin(a-2.4))],fill=col)
def dot(x,y,col,t,r=22):
    X,Y=x*S,y*S; d.ellipse([X-r,Y-r,X+r,Y+r],fill=col,outline="white",width=4)
    w=d.textlength(t,font=f); d.text((X-w/2,Y-16),t,font=f,fill="white")
def tag(x,y,txt,bg):
    X,Y=x*S,y*S; w=d.textlength(txt,font=fs)
    d.rounded_rectangle([X,Y,X+w+18,Y+32],8,fill=bg); d.text((X+9,Y+4),txt,font=fs,fill="white")
def cross(x,y,col):
    X,Y=x*S,y*S; r=20; d.line([X-r,Y-r,X+r,Y+r],fill=col,width=9); d.line([X-r,Y+r,X+r,Y-r],fill=col,width=9)
RED=(200,30,60,235); GREY=(80,80,80,215); GREEN=(0,140,90,235); BLUE=(30,90,200,235); PURPLE=(120,60,170,235); AMBER=(220,130,0,235)
# B4: no-stopping corridor on old NH66 Kandoth -> node 11 -> 7 -> bridge
nh=[(1028,444),(1045,560),(1060,620),(1070,720),(1085,935),(1170,1060),(1215,1095),(1240,1110),(1300,1200)]
line(nh,GREY,26); line(nh,(255,210,0,230),6)
# Town entry routes
arrow([(1040,520),(1060,700),(1080,900),(1060,940),(960,947),(900,950)],BLUE,10)        # Kandoth -> town via node 11
arrow([(1300,1200),(1225,1105),(1170,1062),(1080,1092),(1000,1120)],GREEN,10)          # bridge -> town via node 7 (left turn)
cross(1150,1035,RED)   # banned: Kandoth -> Main Rd right turn at node 7
# B5 town entry no-parking first ~200 m of Main Road
line([(1170,1060),(1110,1080)],(200,30,60,160),30)
# Nodes
dot(1085,935,RED,"B2"); dot(1170,1060,RED,"B1"); dot(1099,1005,PURPLE,"B3")
dot(1215,1095,AMBER,"B6"); dot(1050,640,GREY,"B4"); dot(1130,1075,(150,20,45,235),"B5",18)
dot(1028,444,GREY,"K",18)
tag(1050,430,"Kandoth",GREY)
tag(880,905,"Kandoth -> town",BLUE); tag(880,1150,"Bridge -> town",GREEN)
img=Image.alpha_composite(img,ov)
x0,y0,x1,y1=[int(v*S) for v in (840,380,1455,1260)]
out=img.crop((x0,y0,x1,y1)); dd=ImageDraw.Draw(out)
dd.rectangle([15,15,780,165],fill=(255,255,255,240),outline=(20,20,20),width=3)
dd.text((30,25),"CONCEPT B - old NH66 corridor (no new NH66)",font=f,fill=(200,30,60))
dd.text((30,65),"Hypothesis, NOT validated. Turn counts at B1/B2 decide.",font=fs,fill=(20,20,20))
dd.text((30,95),"Yellow-grey: no-stopping corridor Kandoth -> bridge",font=fs,fill=(20,20,20))
dd.text((30,125),"Red X: banned right turn (Kandoth -> Main Rd at Perumba)",font=fs,fill=(20,20,20))
dd.text((15,out.size[1]-34),"Base (c) OpenStreetMap contributors, ODbL. Schematic overlay.",font=fs,fill=(20,20,20))
LEG=["B1 Perumba jn: ban right turn in from Kandoth; left-in from bridge;",
"     signal or police phase for town -> bridge right turn",
"B2 Bypass-road jn: right-turn pocket; main town entry from Kandoth",
"B3 Move Perumba bus stop away from the junction into a bay",
"B4 Kandoth -> bridge: no stopping/parking, consolidate side accesses",
"B5 Town entry: first ~200 m of Main Road no parking, no auto stand",
"B6 Keep-clear zone so junction queues never back onto the bridge"]
full=Image.new("RGB",(out.size[0],out.size[1]+40+len(LEG)*34),"white")
full.paste(out.convert("RGB"),(0,0)); g=ImageDraw.Draw(full)
for i,t in enumerate(LEG): g.text((20,out.size[1]+20+i*34),t,font=fs,fill=(20,20,20))
full.save("map/concept_B_nh66_corridor.png"); full.save("/tmp/cb.jpg",quality=80)
