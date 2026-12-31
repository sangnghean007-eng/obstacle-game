from PIL import Image
im=Image.open('/tmp/v8/m1b.png')
for n,(l,r,y) in dict(A=(8,656,240),B=(686,1328,345),C=(1358,2001,215),D=(2032,2680,175)).items():
    h=round((r-l)*16/9); im.crop((l,y,r,y+h)).resize((1080,1920),Image.LANCZOS).save(f'm1/M1-{n}.png')
