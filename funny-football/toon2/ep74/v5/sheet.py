import sys;from PIL import Image
o,n,w,*f=sys.argv[1:];n=int(n);w=int(w);h=w*16//9;S=Image.new('RGB',(n*w,-(-len(f)//n)*h))
for i,p in enumerate(f):S.paste(Image.open(p).resize((w,h),1),((i%n)*w,i//n*h))
S.save(o,quality=88)
