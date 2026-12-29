import sys
from PIL import Image
I=[Image.open(f) for f in sys.argv[2:]]; h=700; I=[i.resize((int(i.width*h/i.height),h)) if i.height<=1000 else i.resize((int(i.width*1400/i.height),1400)) for i in I]
rows=[];r=[];w=0
for i in I:
    if w+i.width>2100 and r: rows.append(r); r=[];w=0
    r.append(i);w+=i.width
rows.append(r); S=Image.new('RGB',(max(sum(i.width for i in r) for r in rows),sum(max(i.height for i in r) for r in rows)));y=0
for r in rows:
    x=0
    for i in r: S.paste(i,(x,y)); x+=i.width
    y+=max(i.height for i in r)
S.thumbnail((1900,1900)); S.save(sys.argv[1],quality=82)
