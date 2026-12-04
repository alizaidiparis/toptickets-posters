import random
from PIL import Image, ImageDraw
random.seed(79)
W,H,C=996,372,12
im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
# sky bands
sky=[(246,226,184),(241,206,150),(236,184,120),(226,160,104)]
for i,c in enumerate(sky): d.rectangle([0,i*75,W,(i+1)*75],fill=c)
d.ellipse([140,40,220,120],fill=(255,244,214))  # sun
# plume
for k,(x,y,r) in enumerate([(640,150,30),(655,115,38),(675,80,44),(700,50,48),(735,28,46),(780,20,40),(820,24,32)]):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(122,108,100) if k%2 else (140,126,116))
# Vesuvius two humps
d.polygon([(380,300),(520,170),(600,150),(640,170),(700,140),(760,150),(900,300)],fill=(70,58,58))
d.polygon([(600,150),(640,170),(700,140),(690,175),(640,195),(610,180)],fill=(110,44,36))
d.polygon([(520,170),(560,160),(540,220),(470,260)],fill=(92,78,76))
# ground
d.rectangle([0,296,W,H],fill=(196,150,92))
d.rectangle([0,330,W,H],fill=(176,128,76))
# temple podium + columns left
d.rectangle([40,262,360,300],fill=(236,226,206))
d.rectangle([40,292,360,300],fill=(160,140,120))
for i,(x,h) in enumerate([(56,150),(110,186),(164,120),(218,186),(272,96),(326,160)]):
    top=262-h
    d.rectangle([x,top,x+24,262],fill=(244,236,220))
    d.rectangle([x+16,top,x+24,262],fill=(206,190,166))
    d.rectangle([x-6,top-10,x+30,top],fill=(236,226,206))
d.rectangle([104,64,248,78],fill=(236,226,206))  # surviving architrave
# Apollo statue hint
d.rectangle([20,200,34,262],fill=(60,90,70)); d.ellipse([18,186,36,204],fill=(60,90,70))
# arch right
d.rectangle([800,150,980,300],fill=(170,62,46))
d.ellipse([838,190,942,290],fill=(236,184,120)); d.rectangle([838,240,942,300],fill=(236,184,120))
d.rectangle([800,140,980,158],fill=(140,48,36))
# cypress
for x in (420,456,760):
    d.ellipse([x-14,200,x+14,300],fill=(52,82,58))
# road stones
for x in range(0,W,60): d.rectangle([x+6,336,x+40,346],fill=(150,106,66))
# palette quantize
pal=[(246,226,184),(241,206,150),(236,184,120),(226,160,104),(255,244,214),(122,108,100),(140,126,116),(70,58,58),(110,44,36),(92,78,76),(196,150,92),(176,128,76),(236,226,206),(160,140,120),(244,236,220),(206,190,166),(60,90,70),(170,62,46),(140,48,36),(52,82,58),(150,106,66)]
def q(c): return min(pal,key=lambda p:sum((a-b)**2 for a,b in zip(p,c)))
out=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="#3a2f2b"/>']
for gy in range(H//C):
    for gx in range(W//C):
        c=q(im.getpixel((gx*C+C//2,gy*C+C//2)))
        v=random.randint(-12,12); c=tuple(max(0,min(255,x+v)) for x in c)
        jx=random.uniform(-.8,.8); jy=random.uniform(-.8,.8); r=random.uniform(-6,6)
        x=gx*C+1.2+jx; y=gy*C+1.2+jy; s=C-2.4
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="1.2" fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}" transform="rotate({r:.1f} {x+s/2:.1f} {y+s/2:.1f})"/>')
out.append('</svg>')
open('mosaic.svg','w').write(''.join(out))
print(len(out))
