"""eight whole poses of a man on one hip-fixed canvas, flat teal, in the order of the stride"""
import cv2, numpy as np
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'; BG=np.array([139.,146.,2.])
VQ={'VB':dict(ST=[[1,2,3,4],[5,6,7,8]],air=[1,5],P={1:[207,182,30],2:[133,107,32],3:[93,41,-7],4:[133,-102,5],5:[200,175,16],6:[123,95,22],7:[98,16,1],8:[130,-95,5]},h=490,lead=16),
 'VI':dict(ST=[[2,3,4,5],[6,7,8,1]],air=[2,6],P={1:[128,-101,26],2:[128,120,27],3:[131,99,33],4:[115,-29,18],5:[129,-100,14],6:[130,124,18],7:[144,110,18],8:[73,40,7]},h=495,lead=18)}
CW,CH,HX,GY=1536,1280,768,1240
def key(t,i,face='',src=M):
    a=cv2.imread(f'{src}{t}{face}_{i}.png',-1).astype('f4'); h,w=a.shape[:2]; hx=VQ[t]['P'][i][0]/.45; c=np.zeros((CH,CW,3),'f4')+BG; al=np.zeros((CH,CW),'f4')
    M2=np.float32([[1,0,HX-hx],[0,1,GY-h]]); a[...,:3]*=a[...,3:]/255; q=cv2.warpAffine(a,M2,(CW,CH),flags=cv2.INTER_LINEAR); A=q[...,3:]/255; return (q[...,:3]+BG*(1-A)).clip(0,255).astype('u1')
if __name__=='__main__':
    for t in VQ: cv2.imwrite(f'/tmp/fi/k_{t}.jpg',cv2.resize(np.hstack([key(t,i)[:,200:1336] for s in VQ[t]['ST'] for i in s]),None,fx=.22,fy=.22,interpolation=3))
