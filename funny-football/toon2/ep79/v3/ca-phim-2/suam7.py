from suam5 import *
o=D('H-4')
def loctia(o,P):
    u=o.clip(0,255).astype(np.uint8); md=cv2.medianBlur(u,31).astype(np.float32); m=(da_giac(P,.5)[...,0]>.5)&((o.mean(2)-md.mean(2))>14); m=cv2.dilate(m.astype(np.uint8),np.ones((7,7))); q=cv2.inpaint(u,m*255,5,cv2.INPAINT_TELEA).astype(np.float32); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; return o*(1-a)+q*a
o=loctia(o,[(300,700),(560,700),(560,900),(836,1000),(836,1145),(280,1145),(290,1020)])
P=da_giac([(834,300),(834,1020),(600,1020),(480,900),(470,700),(500,560),(560,440),(700,330)],4); P[:,836:]=0
q=cv2.warpAffine(o,np.float32([[-1,0,860],[0,1,8]]),(1080,1920),borderMode=cv2.BORDER_REFLECT); o=o*(1-P)+q*P
P=da_giac([(836,430),(955,430),(955,1030),(836,1030)],3); P[:,:834]=0; q=np.roll(o,-660,0); o=o*(1-P)+q*P
P=da_giac([(500,800),(500,1022),(330,1022),(400,900)],10); P[1024:]=0; q=np.roll(o,-330,1); o=o*(1-P)+q*P
ghi('H-5',o)
