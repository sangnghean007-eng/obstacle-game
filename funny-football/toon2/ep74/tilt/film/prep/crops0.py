import cv2,numpy as np
def get(s,i,P=8,min_a=9000):   # component i of sheet s, untouched
    R=cv2.imread(f'r{s}.png',-1); k,l,st,_=cv2.connectedComponentsWithStats((R[...,3]>40).astype(np.uint8)); x,y,w,h=st[i][:4]; m=cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))>0; R[~m,3]=0; return R[max(0,y-P):y+h+P,max(0,x-P):x+w+P].copy()
