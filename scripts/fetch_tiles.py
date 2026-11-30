import math, os, time, urllib.request, sys
def tile(lat, lon, z):
    n = 2**z; x = (lon+180)/360*n
    y = (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
    return x, y
z=int(sys.argv[1]); out=sys.argv[2]
S,N,W,E = 12.086, 12.138, 75.186, 75.228
x0,y0 = tile(N,W,z); x1,y1 = tile(S,E,z)
xs=range(int(x0),int(x1)+1); ys=range(int(y0),int(y1)+1)
print(len(xs)*len(ys),"tiles", xs, ys)
for x in xs:
  for y in ys:
    p=f"{out}/{z}_{x}_{y}.png"
    if os.path.exists(p): continue
    req=urllib.request.Request(f"https://tile.openstreetmap.org/{z}/{x}/{y}.png",headers={"User-Agent":"payyanur-traffic-study/0.1 (one-off research map)"})
    open(p,"wb").write(urllib.request.urlopen(req,timeout=30).read()); time.sleep(0.3)
