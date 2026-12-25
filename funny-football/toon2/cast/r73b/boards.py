# Reference boards for the two v10 sheets: who they are on the left, four poses on the right (red = the player's own RIGHT limbs, blue = his LEFT limbs).
import cv2, numpy as np
R, L, K = (40, 40, 220), (220, 90, 30), (40, 40, 40)
def paste(B, a, x, y, w):
    s = w / a.shape[1]; a = cv2.resize(a, None, fx=s, fy=s, interpolation=3); h, w = a.shape[:2]; al = a[..., 3:] / 255. if a.shape[2] == 4 else np.ones((h, w, 1)); B[y:y + h, x:x + w] = B[y:y + h, x:x + w] * (1 - al) + a[..., :3] * al
def man(B, k, hip, neck, head, rl, ll, ra, la, nose, near='L', note=''):
    ox, oy = 870 + 565 * ((k - 1) % 2), 5 + 795 * ((k - 1) // 2); q = lambda P: [(ox + x, oy + y) for x, y in P]
    def limb(p, c, w=20):
        for a, b in zip(p, p[1:]): cv2.line(B, a, b, c, w, cv2.LINE_AA)
    r, l = lambda: (limb(q([hip] + rl), R), limb(q([neck] + ra), R)), lambda: (limb(q([hip] + ll), L), limb(q([neck] + la), L)); (r if near == 'L' else l)(); limb(q([hip, neck]), K, 30); (l if near == 'L' else r)()
    c = (ox + head[0], oy + head[1]); cv2.circle(B, c, 78, (205, 205, 205) if nose else (90, 90, 90), -1); cv2.circle(B, c, 78, (60, 60, 60), 8, cv2.LINE_AA)
    if nose: cv2.line(B, (c[0] + 76 * nose, c[1] + 6), (c[0] + 112 * nose, c[1] + 18), (60, 60, 60), 12)
    cv2.putText(B, f'{k} {note}', (ox + 16, oy + 772), 0, .95, (0, 0, 0), 3, cv2.LINE_AA); cv2.rectangle(B, (ox, oy), (ox + 555, oy + 790), (120, 120, 120), 3)
new = lambda: np.full((1600, 2000, 3), 205, np.uint8)
M = cv2.imread('r73/messi_sheet.png', -1); h, w = M.shape[:2]; 
def cell(i, j):                                               # one figure only
    n, lab, st, _ = cv2.connectedComponentsWithStats((M[..., 3] > 40).astype(np.uint8)); big = 1 + np.argsort(-st[1:, 4])[:4]; c = min(big, key=lambda k: abs(st[k, 0] + st[k, 2] / 2 - w * (j + .5) / 2) + abs(st[k, 1] + st[k, 3] / 2 - h * (i + .5) / 2)); x, y, a, b = st[c][:4]; o = M[y:y + b, x:x + a].copy(); o[lab[y:y + b, x:x + a] != c, 3] = 0; return o
A = new(); paste(A, cell(0, 1), 20, 90, 380); paste(A, cell(1, 0), 420, 90, 430); paste(A, cv2.imread('r72/caric/sd_messi_joy.png', -1), 20, 1000, 400)
paste(A, cv2.imread('r72/caric/sd_messi_ball.png', -1), 440, 1000, 400)
man(A, 1, (300, 400), (250, 235), (225, 122), [(170, 450), (140, 610), (62, 590)], [(385, 505), (505, 560), (525, 640)], [(345, 300), (385, 385)], [(200, 330), (95, 290)], -1, note='side, from his left')
man(A, 2, (300, 420), (265, 250), (215, 135), [(200, 520), (185, 675), (105, 680)], [(385, 530), (440, 655), (390, 700)], [(170, 330), (95, 400)], [(260, 360), (165, 415)], -1, note='3/4 front')
man(A, 3, (300, 420), (210, 255), (215, 135), [(365, 525), (395, 665), (475, 695)], [(385, 495), (465, 565), (525, 575)], [(310, 330), (355, 420)], [(110, 305), (18, 335)], 0, 'R', 'BACK view')
man(A, 4, (278, 420), (270, 250), (265, 132), [(310, 545), (300, 690), (300, 730)], [(225, 550), (235, 655), (222, 590)], [(375, 335), (395, 240)], [(165, 335), (150, 430)], 0, 'R', 'BACK view')
cv2.imwrite('r73b/boardA.jpg', A, [1, 93])
B = new(); paste(B, cv2.imread('ronaldo/caric_full/deadpan.png', -1), 20, 10, 400); paste(B, cv2.imread('ronaldo/caric_full/shock.png', -1), 440, 10, 400); paste(B, cell(0, 1), 20, 800, 380); paste(B, cell(1, 0), 420, 800, 430)
man(B, 1, (400, 555), (215, 470), (150, 360), [(480, 660), (535, 560)], [(430, 690), (540, 700)], [(140, 590), (85, 690)], [(255, 600), (220, 705)], -1, note='fallen, side')
man(B, 2, (285, 420), (260, 250), (245, 132), [(235, 545), (245, 655), (230, 590)], [(320, 545), (310, 690), (310, 730)], [(375, 320), (400, 220)], [(150, 320), (95, 250)], 0, 'R', 'BACK view')
man(B, 3, (270, 420), (260, 250), (280, 135), [(180, 530), (110, 640), (75, 700)], [(360, 520), (410, 660), (485, 680)], [(170, 340), (190, 440)], [(345, 340), (380, 430)], 1, note='3/4 front')
man(B, 4, (310, 410), (330, 245), (300, 128), [(205, 455), (90, 520), (40, 470)], [(330, 540), (360, 685), (285, 700)], [(230, 300), (150, 260)], [(420, 310), (500, 260)], -1, note='side, from his left')
cv2.imwrite('r73b/boardB.jpg', B, [1, 93]); cv2.imwrite('/tmp/w2/bb.jpg', cv2.resize(np.hstack([A, B]), None, fx=.5, fy=.5, interpolation=3))
