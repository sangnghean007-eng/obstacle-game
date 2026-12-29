from mk2 import *; from ron import *; from xuong import *
def mm(im,o,g):
    im=im.copy(); s0=1/1.6; U=lambda P:[(X*s0-120,Y*s0+1290) for X,Y in P]; c1=(478*s0-120+g*3.5,217*s0+1290); c2=(536*s0-120+g*3,217*s0+1290)
    mat(im,o,U([(455,212),(466,203),(482,202),(498,210)]),U([(455,220),(470,230),(486,230),(498,222)]),c1,5.2,.05,(70,115,170),6); mat(im,o,U([(520,209),(532,202),(544,203),(554,211)]),U([(520,222),(532,230),(544,229),(554,220)]),c2,5.0,.05,(70,115,170),6); return im
if __name__=='__main__':
    KO,DO,BO=bo_koul(L),bo_dong(L),bo_bounou(L,mm); C=[]
    im,al,o=L['KT']; print('KT',im.shape,o)
    for r,k,d,f in [(KO,.95,Do('Jog_Backward',110),4),(KO,.95,Do('Shove_Reaction',110),32),(BO,2.2,Do('Goalkeeper_Idle_2',0),20),(BO,2.2,Do('Goalkeeper_Sidestep_2',0),2),(DO,1.1,Do('Walking',10),8)]:
        F=np.full((1700,1100,3),205,'f4'); J=r.khop(d.at(f),k); r.ve(F,J,(550,850),k); C.append(cv2.resize(F,(495,765),interpolation=cv2.INTER_AREA).astype('u1'))
    im=im*al[...,None]+205*(1-al[...,None]); print(im.shape); im=cv2.resize(im,(300,300*im.shape[0]//im.shape[1]))[:765]; c=np.full((765,300,3),205.); c[:im.shape[0]]=im; C.append(c)
    cv2.imwrite('t1.jpg',np.hstack(C))
