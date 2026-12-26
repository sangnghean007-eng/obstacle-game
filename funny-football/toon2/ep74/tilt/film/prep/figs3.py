# back views and Marcelo from the flat cut-outs (cutouts.py) -> m/*.png with normal maps. In the work folder: python3 figs3.py <tilt folder>
import cv2,sys
sys.argv=[sys.argv[0],sys.argv[1],'none']
import figs2
for n in ('marc_set','l_back','cb_set','cb_dive_r'): figs2.nrm(n,cv2.imread(f'b/{n}.png',-1))
