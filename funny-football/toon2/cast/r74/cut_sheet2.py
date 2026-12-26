"""Grey sheets C (Lahm, Hummels, Löw twice) and E (eight heads) -> one transparent picture each in fig/. Run after cut_sheet.py."""
import cv2, numpy as np, sys
sys.argv = ['x']; src = open('cut_sheet.py').read().split("HA = [")[0]; exec(src)
S = {'C': matte(cv2.imread('C.png')), 'E': matte(cv2.imread('E.png'))}
exec('def take' + open('cut_sheet.py').read().split('def take')[1].split("\ntake('A'")[0])
take('C', 'lahm', 0, 240, 990, 1700); take('C', 'hum', 960, 60, 2160, 1740); take('C', 'low', 0, 1760, 1330, 3680); take('C', 'lowx', 1360, 1760, 2160, 3720)
for i, n in enumerate(['p_horror', 'p_shh', 'p_yawn', 'h_horror', 'h_shout', 'h_yawn', 'w_no', 'w_horror']):
    r, c = divmod(i, 2); y = [60, 930, 1830, 2700, 3700]; take('E', n, 1130 * c, y[r], 1130 + 1030 * c, y[r + 1])
