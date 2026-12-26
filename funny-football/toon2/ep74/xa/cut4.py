"""The men of the six other goals -> puppet layers in m/ (run cast/r74/renum.py, team.py and cut_sheet4.py first): kick (k11 k18 k6 k8), waving (w..), running shirt (r..), Fernandinho n5, Oscar o11, and the eight heads of sheet H.
The cutting lines are those of cut.py and cut2.py: same paintings, other numbers."""
import re
C1, C2 = open('cut.py').read(), open('cut2.py').read(); exec(C1.split('\nW_ = man(')[0]); man_ = man
def man(k, src, head, V, *a, **o): return big(drop(man_(k, src, head, V, *a, **o), V, .8))
kick = C1[C1.index('hem = [(404'):C1.index("FC = dict(s_grin")]; wave = re.search(r"W_ = man\('w'.*", C1).group(0); luiz = re.search(r"L_ = man\('l'.*", C1).group(0); run = re.search(r"save\('r_b', man\('r'.*", C2).group(0); shirt = C2[C2.index("b = cv2.imread('m/r_b.png'"):C2.index('# the writing arm')]
for n in ('11', '18', '6', '8', '13'):
    s = kick.replace("man('k', 'kick'", f"man('k{n}', '../new/kick{n}'").replace("F('kick')", f"F('../new/kick{n}')"); exec(re.sub(r"save\('k_", f"save('k{n}_", s))
    exec(wave.replace("man('w', 'wave'", f"man('w{n}', '../new/wave{n}'").replace("save('w_b'", f"save('w{n}_b'"))
    exec(run.replace("'r_b'", f"'r{n}_b'").replace("man('r', 'run'", f"man('r{n}', '../new/run{n}'")); exec(shirt.replace('m/r_b', f'm/r{n}_b').replace("'r_u'", f"'r{n}_u'"))
for k, f, sk in (('n5', 'ferna', (84, 114, 166)), ('o11', 'oscar', SKIN)): exec(luiz.replace("man('l', 'luiz'", f"man('{k}', '../new/{f}'").replace("save('l_b', L_)", f"save('{k}_b', L_)").replace("; save(", f"; save(") .replace('edges=', f'skin={sk}, edges='))
FC = dict(t_calm=[(0, 0), (560, 0), (560, 420), (455, 500), (430, 500), (402, 490), (388, 560), (350, 612), (250, 655), (196, 680), (60, 690), (0, 560)], t_shout=[(0, 0), (561, 0), (561, 430), (450, 500), (420, 495), (392, 490), (372, 560), (338, 612), (250, 680), (210, 715), (90, 730), (0, 560)], g_grin=[(0, 0), (592, 0), (592, 470), (470, 560), (440, 545), (400, 545), (385, 610), (340, 660), (280, 715), (230, 745), (170, 768), (100, 760), (0, 560)], d_roar=[(0, 0), (616, 0), (616, 440), (470, 480), (430, 490), (395, 505), (370, 500), (355, 560), (300, 650), (255, 720), (215, 780), (90, 795), (0, 560)],
  z_sly=[(0, 0), (570, 0), (570, 470), (480, 560), (450, 525), (425, 520), (410, 590), (360, 640), (290, 690), (240, 712), (170, 732), (110, 722), (0, 560)], o_sad=[(0, 0), (628, 0), (628, 500), (510, 640), (480, 590), (435, 580), (415, 630), (370, 675), (290, 730), (230, 760), (120, 758), (0, 600)], n_horror=[(0, 0), (545, 0), (545, 420), (470, 500), (440, 465), (405, 455), (395, 540), (370, 600), (300, 680), (215, 758), (110, 755), (0, 560)], n_lost=[(0, 0), (580, 0), (580, 420), (510, 500), (490, 455), (450, 445), (445, 530), (410, 600), (330, 690), (270, 738), (180, 732), (60, 560), (0, 400)])
SAFE = dict(g_grin=[(0, 240, 330, 360), (60, 540, 330, 680)], z_sly=[(20, 340, 330, 470)], d_roar=[(62, 460, 300, 700)], t_calm=[(0, 300, 300, 400)], t_shout=[(0, 290, 300, 380), (50, 460, 260, 660)])
for n, P in FC.items():
    a = big(F(n))
    if n in SAFE:                                                                                                     # grey paper between the hairs
        c = a[..., :3].astype(int); g = (c.max(2) - c.min(2) < 26) & (c.max(2) > 74); d = cv2.distanceTransform((a[..., 3] > 0).astype(np.uint8), cv2.DIST_L2, 5) < 46
        for x0, y0, x1, y1 in SAFE[n]: g[y0:y1, x0:x1] = 0
        g = cv2.dilate((g & d).astype(np.uint8), np.ones((3, 3))) > 0; a[g, 3] = 0; a = big(a)
    save(n, a); save(n + '_f', keep(a, P, 1.6))
