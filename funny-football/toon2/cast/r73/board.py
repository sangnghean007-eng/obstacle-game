# One reference board (keeps the sheet at the one-reference price): who he is on the left, the four poses to copy on the right.
import cv2, numpy as np
B = np.full((1600, 2000, 3), 205, np.uint8)
k = cv2.imread('r70/keys/k/messipen.jpg')[370:1390, 10:840]; B[20:1040, 20:20 + 830][:] = k
for i, f in enumerate(['sd_messi_ball', 'sd_messi_joy']):
    a = cv2.imread(f'r72/caric/{f}.png', -1); a = cv2.resize(a, (400, 510), interpolation=3); al = a[..., 3:] / 255.; s = B[1070:1580, 30 + i * 410:430 + i * 410]; s[:] = s * (1 - al) + a[..., :3] * al
R, L = (40, 40, 220), (220, 90, 30)                          # right limbs red (near), left limbs blue (far)
def limb(p, c, w=20):
    for a, b in zip(p, p[1:]): cv2.line(B, a, b, c, w, cv2.LINE_AA)
def man(ox, oy, name, hip, neck, head, rl, ll, ra, la, sock=True):
    q = lambda P: [(ox + x, oy + y) for x, y in P]
    limb(q([neck] + la), L); limb(q([hip] + ll), L); limb(q([hip, neck]), (40, 40, 40), 30); limb(q([hip] + rl), R); limb(q([neck] + ra), R); cv2.circle(B, (ox + head[0], oy + head[1]), 82, (60, 60, 60), 8, cv2.LINE_AA); cv2.line(B, (ox + head[0] + 80, oy + head[1]), (ox + head[0] + 112, oy + head[1] + 12), (60, 60, 60), 12)
    cv2.putText(B, name, (ox + 20, oy + 770), 0, 1.0, (0, 0, 0), 3, cv2.LINE_AA); cv2.rectangle(B, (ox, oy), (ox + 555, oy + 790), (120, 120, 120), 3)
man(870, 5, '1', (250, 400), (285, 235), (330, 120), [(365, 475), (425, 620), (490, 600)], [(165, 510), (55, 575), (45, 650)], [(180, 250), (120, 345)], [(370, 330), (465, 270)])
man(1435, 5, '2', (250, 400), (275, 235), (315, 120), [(290, 520), (275, 665), (345, 675)], [(225, 540), (95, 560), (60, 630)], [(320, 345), (430, 315)], [(190, 280), (130, 370)])
man(870, 800, '3', (230, 400), (215, 235), (255, 120), [(215, 530), (190, 665), (260, 675)], [(360, 465), (465, 545), (530, 510)], [(300, 320), (390, 280)], [(120, 260), (30, 220)])
man(1435, 800, '4', (260, 400), (262, 235), (300, 120), [(320, 525), (350, 660), (415, 640)], [(215, 530), (140, 640), (185, 685)], [(215, 335), (190, 430)], [(320, 330), (355, 420)])
cv2.imwrite('r73/board.jpg', B, [1, 93])
