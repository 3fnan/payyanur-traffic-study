from PIL import Image, ImageDraw, ImageFont
S=1.4076
img=Image.open("payyanur_base_z16.png").convert("RGBA")
ov=Image.new("RGBA",img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f=ImageFont.truetype(F,30); fl=ImageFont.truetype(F,26)
pts=[(1,"Railway station",336,1690),(2,"Station approach jn",280,1490),
(3,"Approach rd meets Main Rd",650,1185),(4,"Central Bazaar jn",840,1165),
(5,"Old bus stand",742,1205),(6,"New bus stand",992,1124),
(7,"Perumba jn (NH66)",1170,1060),(8,"Perumba bridge - old NH66 (approx)",1215,1095),
(9,"New 6-lane NH66 bridge (approx)",1300,1050),(10,"Kandoth",1028,444),
(11,"Town bypass rd meets NH66",1085,935)]
for n,l,x,y in pts:
  X,Y=x*S,y*S; r=24
  d.ellipse([X-r,Y-r,X+r,Y+r],fill=(200,30,60,235),outline="white",width=4)
  t=str(n); w=d.textlength(t,font=f); d.text((X-w/2,Y-18),t,font=f,fill="white")
img=Image.alpha_composite(img,ov)
# legend box
d=ImageDraw.Draw(img); bx,by=40,40
d.rectangle([bx,by,bx+640,by+30+len(pts)*38],fill=(255,255,255,235),outline=(40,40,40),width=3)
for i,(n,l,x,y) in enumerate(pts): d.text((bx+16,by+16+i*38),f"{n}. {l}",font=fl,fill=(20,20,20))
d.text((20,img.size[1]-40),"Map data (c) OpenStreetMap contributors, ODbL. Markers placed by hand; bridge points approximate.",font=ImageFont.truetype(F,22),fill=(20,20,20))
img.convert("RGB").save("payyanur_corridor_annotated.png")
img.convert("RGB").resize((1024,1408)).save("payyanur_corridor_small.jpg",quality=82)
