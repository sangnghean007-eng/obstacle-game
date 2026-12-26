src=open('/tmp/w/ai/comp.py').read().split("import sys\nL=")[0]
head,calls=src.split("make('w_grin'")
head=head.replace("def base(","def _b(")
exec(head)
# two layers on one canvas: body+neck, and heads cut along the jaw. The body goes on 45 px under the head, so a nod never opens a gap.
PAD=60
def layers(fig,name,cut):
    a=rd(fig);H,W=a.shape[:2];m=poly(a.shape,cut,0)>.5
    h=PM(a)*poly(a.shape,cut,1.2)[...,None]
    body=(a[...,3]>128)&~m; ker=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91)); ext=(cv2.dilate(body.astype(np.uint8),ker)>0)&m&(a[...,3]>128)&(cv2.distanceTransform(cv2.copyMakeBorder((a[...,3]>128).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]>34)
    # paint the strip from the cloth and skin next to it (not from the face)
    from scipy import ndimage as nd
    src=cv2.erode(body.astype(np.uint8),np.ones((9,9)))>0; idx=nd.distance_transform_edt(~src,return_distances=False,return_indices=True); f0=a[...,:3][idx[0],idx[1]]; f=cv2.GaussianBlur(f0,(0,0),3)
    k=3; small=cv2.resize(a[...,:3],None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA); hole=cv2.resize((m|(a[...,3]<128)).astype(np.uint8),(small.shape[1],small.shape[0]),interpolation=cv2.INTER_NEAREST); hole=cv2.dilate(hole,np.ones((3,3)))
    pass
    al=(a[...,3]/255.)*(1-poly(a.shape,cut,1.2)); al=np.maximum(al,(a[...,3]/255.)*np.clip(cv2.GaussianBlur((ext|body).astype(np.float32),(0,0),2)*1.0,0,1)*(cv2.dilate(ext.astype(np.uint8),np.ones((13,13)))>0)); mu=m.astype(np.uint8); near=(cv2.dilate(mu,np.ones((61,61)))>0)&~m; op=cv2.morphologyEx(((al>.5)&~(m&~ext)).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); op=cv2.GaussianBlur(cv2.dilate(op,np.ones((3,3))).astype(np.float32),(0,0),1.2); al=np.where(near|m,al*np.clip(op*1.3,0,1),al); skin=(f[...,2].astype(int)>f[...,0].astype(int)+45)&(f[...,2]>120); al=np.where(m&(poly(a.shape,cut,0)>.5)&~cv2.dilate(skin.astype(np.uint8),np.ones((7,7))).astype(bool),0,al); col=np.where((m&(cv2.dilate(ext.astype(np.uint8),np.ones((13,13)))>0))[...,None],f,a[...,:3])
    save(name+'_body',np.dstack([col*al[...,None],al])); save(name+'_calm',h)
def save(n,p):
    p=cv2.copyMakeBorder(p.astype(np.float32),PAD,0,0,0,cv2.BORDER_CONSTANT) if n.split('_')[-1] in('body','calm') else p
    al=p[...,3:]; c=np.where(al>0,p[...,:3]/np.maximum(al,1e-4),0); cv2.imwrite(O+n+'.png',np.dstack([c.clip(0,255),al*255]).round().astype(np.uint8))
def expr(name,fig,ex,pf,pe,jaw,fe=4):
    a=rd(fig);e=rd(ex);H,W=a.shape[:2];M=sim(pf,pe);E=PM(e)*poly(e.shape,jaw,fe)[...,None];M=M.copy();M[1,2]+=PAD
    save(name,cv2.warpAffine(E.astype(np.float32),M,(W,H+PAD),flags=cv2.INTER_AREA))
def lids(name,eyes):   # eyes shut: skin from the cheek below, a lash line
    a=cv2.imread(O+name+'.png',-1);g=a.copy()
    for (x,y,rx,ry,rot) in eyes:
        y+=PAD; sk=np.median(a[y+ry+6:y+ry+16,x-6:x+7,:3].reshape(-1,3),0); m=np.zeros(a.shape[:2],np.uint8);cv2.ellipse(m,(x,y),(rx,ry),rot,0,360,255,-1);m=(cv2.GaussianBlur(m,(0,0),2.2)/255.)[...,None]
        sh=np.clip((np.mgrid[0:a.shape[0],0:a.shape[1]][0]-(y-ry))/(2*ry),0,1)[...,None]; g[...,:3]=(g[...,:3]*(1-m)+(sk*(.95+.05*sh))*m).astype(np.uint8)
        cv2.ellipse(g,(x,y+2),(rx-1,int(ry*.62)),rot,15,165,(24,22,38,255),4,cv2.LINE_AA)
    cv2.imwrite(O+name+'_shut.png',g)
CW=[(300,-9),(300,330),(350,400),(400,418),(430,418),(470,410),(520,385),(543,352),(590,362),(640,330),(720,200),(720,-9)]
CR=[(100,-9),(100,480),(215,492),(262,488),(330,465),(388,420),(405,378),(462,385),(500,330),(580,200),(580,-9)]
CM=[(150,-9),(150,360),(285,372),(318,440),(355,462),(420,438),(480,390),(510,322),(530,340),(570,260),(620,180),(620,-9)]
CL=[(380,-9),(380,430),(450,455),(520,450),(580,428),(640,392),(668,352),(720,420),(760,430),(830,250),(830,-9)]
CX=[(x-285,y) for x,y in CL]; CX=[(max(x,-9),y) for x,y in CX]
CP=[(60,-9),(60,440),(215,452),(260,448),(330,418),(385,372),(402,326),(440,335),(520,200),(520,-9)]
CH=[(280,-9),(280,480),(350,512),(420,525),(500,505),(560,455),(590,402),(625,470),(700,470),(800,300),(800,-9)]
for f,n,c in(('wave','w',CW),('run','r',CR),('hide','m',CM),('low','l',CL),('lowx','lx',CX),('lahm','p',CP),('hum','h',CH)): layers(f,n,c)
expr('w_grin','wave','s_grin',wave['pf'],s_grin['pe'],s_grin['jaw']);expr('w_dead','wave','s_dead',wave['pf'],s_dead['pe'],s_dead['jaw']);expr('r_grin','run','s_grin',run['pf'],s_grin['pe'],s_grin['jaw'])
MF=dict(pf=[(505,320),(530,205),(215,180),(568,180)],pe=[(425,540),(500,365),(25,220),(592,250)],jaw=[(B,B),(B,730),(120,722),(210,720),(310,690),(385,630),(425,555),(470,560),(520,520),(700,400),(700,B)])
expr('m_fake','hide','m_fake',MF['pf'],MF['pe'],MF['jaw'])
WN=dict(pe=[(470,525),(520,410),(20,330),(690,290)],jaw=[(B,B),(B,770),(200,765),(290,745),(380,680),(440,610),(468,540),(515,600),(570,665),(640,640),(720,500),(720,B)])
pl=[(672,350),(692,278),(405,200),(797,200)]
expr('l_no','low','w_no',pl,WN['pe'],WN['jaw']);expr('lx_no','lowx','w_no',[(x-285,y) for x,y in pl],WN['pe'],WN['jaw'])
lids('p_calm',[(246,266,27,15,0),(186,264,13,13,0)]);lids('h_calm',[(438,296,30,15,0),(367,293,14,13,0)]);lids('m_calm',[(362,264,28,15,0),(281,275,19,14,0)])
lids('lx_calm',[(238,243,26,15,0),(157,246,17,12,0)]);lids('l_calm',[(525,243,26,15,0),(443,246,17,12,0)]);lids('w_calm',[(418,246,24,16,0),(366,232,10,13,0)]);lids('r_calm',[(242,288,24,17,0),(182,286,11,14,0)])
def show(n,hd,x0,y0,x1,y1,dy=0,rot=0):
    b=PM(cv2.imread(O+n+'_body.png',-1));h=PM(cv2.imread(O+n+'_'+hd+'.png',-1)).astype(np.float32);
    if rot: c={'w':(540,410),'r':(410,430),'m':(505,380),'l':(665,410),'lx':(270,410),'p':(400,385),'h':(595,460)}[n];h=cv2.warpAffine(h,cv2.getRotationMatrix2D(c,rot,1),(h.shape[1],h.shape[0]))
    r=h+b*(1-h[...,3:]);r=r[y0:y1,x0:x1];r=(r[...,:3]+185*(1-r[...,3:])).clip(0,255).astype(np.uint8);r=cv2.resize(r,(int(r.shape[1]*560/r.shape[0]),560),interpolation=cv2.INTER_AREA);return r
V=[('p','calm',100,0,640,600),('h','calm',300,0,820,700),('m','calm',190,0,700,620),('lx','calm',0,0,565,640),('w','calm',300,0,760,620)]
cv2.imwrite('/tmp/w/zoom1/c2.jpg',np.vstack([np.hstack([show(n,'calm',*q[2:],rot=r) if s=='' else show(n,'calm_shut',*q[2:],rot=r) for q in V for n in[q[0]]])[:,:2200] for r,s in((0,'_shut'),(7,''),(-7,''))]),[1,90])
