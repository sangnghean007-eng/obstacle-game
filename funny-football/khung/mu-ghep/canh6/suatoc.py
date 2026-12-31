import cv2,numpy as np,os
D='/tmp/c6/nv/roi/'
# đa giác lọn tóc ngoài cổ, đường viền cổ/hàm vẽ lại
P={'rashford-hut_1':[[(305,108),(331,111),(338,118),(337,141),(305,141)]],
'rashford-hut_2':[[(212,120),(228,121),(234,126),(241,128),(241,156),(212,158)]],
'rashford-hut_3':[[(188,122),(204,122),(210,126),(213,130),(213,155),(205,158),(188,161)]],
'rashford-hut_4':[[(174,126),(186,124),(192,128),(194,134),(194,158),(174,163)],[(286,126),(296,121),(313,126),(313,158),(300,161),(284,157),(283,140)]]}
for n,Q in P.items():
    s='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/roi/'+n+'.png'; i=cv2.imread(s,-1); m=np.zeros(i.shape[:2],np.uint8)
    for q in Q: cv2.fillPoly(m,[np.int32(q)],255)
    i[m>0,3]=0
    os.remove(D+n+'.png'); cv2.imwrite(D+n+'.png',i)
i=cv2.imread(D+'rashford-hut_3.png',-1); cv2.imwrite(D+'rashford-hut_3L.png',i[:,::-1])
r=[]
for n,x in(('rashford-hut_1',300),('rashford-hut_2',190),('rashford-hut_3L',230),('rashford-hut_4',150)):
    i=cv2.imread(D+n+'.png',-1)[0:210,x:x+180];a=i[...,3:]/255.;r.append(cv2.resize((i[...,:3]*a+np.array((90,190,90))*(1-a)).astype(np.uint8),None,fx=2.6,fy=2.6,interpolation=2))
cv2.imwrite('/tmp/c6/z3.jpg',np.hstack(r))
