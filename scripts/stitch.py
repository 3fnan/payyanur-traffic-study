import math, sys
from PIL import Image, ImageDraw, ImageFont
z=16; X0,X1,Y0,Y1=46455,46462,30541,30551
img=Image.new("RGB",((X1-X0+1)*256,(Y1-Y0+1)*256))
for x in range(X0,X1+1):
  for y in range(Y0,Y1+1):
    img.paste(Image.open(f"tiles/{z}_{x}_{y}.png").convert("RGB"),((x-X0)*256,(y-Y0)*256))
def px(lat,lon):
  n=2**z; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
  return (x-X0)*256,(y-Y0)*256
img.save("payyanur_base_z16.png")
print(img.size)
