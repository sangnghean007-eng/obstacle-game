"""Grey sheet F (four Brazil fans, hands apart and hands together) -> one transparent picture each in fig/. Run after cut_sheet.py."""
import cv2, numpy as np, sys
sys.argv = ['x']; src = open('cut_sheet.py').read().split("HA = [")[0]; exec(src)
S = {'F': matte(cv2.imread('F.png'))}
exec('def take' + open('cut_sheet.py').read().split('def take')[1].split("\ntake('A'")[0])
for i in range(4):
    y = [20, 960, 1935, 2790, 3830]
    take('F', 'fan%d' % (i + 1), 0, y[i], 1090, y[i + 1]); take('F', 'fan%dc' % (i + 1), 1150, y[i], 2160, y[i + 1])
