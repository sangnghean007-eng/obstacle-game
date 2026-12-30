# tieng_thumon.py ra.wav: tiếng cảnh Lammens, khớp mốc canh_thumon.py
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../audio')); from lib import *
END=3.35; M=np.zeros((int(R*END),2)); S=[]
def slap(d=.05,a=500,b=4500): return norm(bp(nz(d),a,b)*np.exp(-t_(d)*90))
V=f'{H}/../ep80/vo/a1.mp3'; S.append((voice(V,30.6,31.95,1.12),.04,1.1)); S.append((voice(V,32.2,33.1,1.05),1.36,1.25))
add(M,fade(crowd(.80,.7),.05,.2),0,.30); add(M,whoosh(.40,300,1800),.22,.16)                     # nín thở, anh bật lên
add(M,whoosh(.34,700,5200),.42,.42); add(M,bp(nz(.30),1500,7000)*np.exp(-t_(.30)*12),.76,.30)    # bóng xé gió, chạm lưới trong
c=take('cheer_crowd'); add(M,fade(c[:int(1.5*R)],.03,.6),.80,.62)
add(M,slap(.10,120,800),1.17,.7)                                                                # người đập xuống cỏ
add(M,bp(nz(.45),1200,7000)*np.exp(-t_(.45)*9),1.33,.55); add(M,slap(.09,200,1600),1.33,1.1)     # bóng thứ hai căng lưới
add(M,fade(c[int(.5*R):int(1.6*R)],.02,.6),1.36,.75)
add(M,fade(crowd(1.5,.5),.3,.2),1.82,.10)                                                       # tiếng dội xa, chỉ còn anh
for a in (2.05,2.8): add(M,fade(norm(bp(nz(.42),300,1500)),.18,.22),a,.13)                       # thở nặng
add(M,slap(.06,150,1100),2.72,.28)
finish(sys.argv[1],M,S,[(0,-5),(.40,-7),(.72,-3),(.80,0),(1.28,-3),(1.33,0),(1.74,0),(1.98,-13),(END,-13)])
