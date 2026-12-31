import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/kx/xuong-that'); from khoac import va_lo_tu_to
D='/mnt/project-files/lampard-2010/gemini/dang-nguyen-nguoi/cat/'
def crop(im): y,x=np.nonzero(im[...,3]>128); return im[y.min():y.max()+1,x.min():x.max()+1].copy()
for n in ['n-055','n-030','n-013','n-010','n000','n008','n015','n022','n030','l025','l020','l013','l005']:
    cv2.imwrite(f'an/{n}.png',crop(cv2.imread(f'f/{n}.png',-1)))
for n in ['LP1_1','LY1_1','LP1_2','LY1_4','LY2_1','LY2_2','LY2_3']:
    im=crop(cv2.imread(D+n+'.png',-1)); va_lo_tu_to(n,im); cv2.imwrite(f'an/{n}.png',im)
ns=sys.argv[1:]
