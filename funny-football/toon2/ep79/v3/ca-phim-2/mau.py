from PIL import Image, ImageDraw
import numpy as np
S=Image.new('RGB',(1568,744),(236,236,236))
def o(n,c,r,h,x,y,cols=3,rows=2):
    im=Image.open(f'/tmp/v6/{n}.jpg').convert('RGB'); W,H=im.size
    b=im.crop((int(W*c/cols),int(H*r/rows),int(W*(c+1)/cols),int(H*(r+1)/rows)))
    a=np.asarray(b).astype(int); k=(a[...,0]-a[...,1]>70)&(a[...,2]-a[...,1]>70)
    m=Image.fromarray((~k*255).astype('uint8')); bb=m.getbbox(); 
    ys,xs=np.where(~k); bb=(np.percentile(xs,.2),np.percentile(ys,.1),np.percentile(xs,99.8),np.percentile(ys,99.9)); bb=tuple(map(int,bb))
    b=b.crop(bb);m=m.crop(bb); s=h/b.height; z=(int(b.width*s),h); S.paste(b.resize(z,3),(x,y),m.resize(z,3)); return z[0]
for f,x in (('1-mat-goc-co-ao',0),('3-gam',400)):
    g=Image.open(f'/mnt/project-files/kho/ronaldo-mat-goc/{f}.png').convert('RGBA'); bg=Image.new('RGBA',g.size,(236,236,236,255)); bg.alpha_composite(g); g=bg.convert('RGB'); g.thumbnail((400,372)); S.paste(g,(x,0))
x=820
x+=o('r1',1,0,350,x,10)+20
x+=o('r1',1,1,350,x,10)+10
x=20
for a in (('k',3,0,4,1),('dd',1,1,3,2),('tm',0,0,3,2),('h',1,0,6,1)):
    x+=o(a[0],a[1],a[2],350,x,385,a[3],a[4])+40
print(x)
S.save('mau.png')
