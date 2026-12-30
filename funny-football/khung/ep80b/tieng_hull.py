# tieng_hull.py ra.wav: tiếng cảnh Hull, khớp mốc canh_hull.py
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../audio')); from lib import *
END=5.45; M=np.zeros((int(R*END),2)); S=[]
def slap(d=.05,a=500,b=4500): return norm(bp(nz(d),a,b)*np.exp(-t_(d)*90))
V=f'{H}/../ep80/vo/a1.mp3'; S.append((voice(V,20.75,21.52,1.05),.08,1.1)); S.append((voice(V,21.56,22.5,1.05),2.08,1.2))
add(M,fade(crowd(2.1,.8),.15,.1),0,.55); add(M,fade(crowd(2.1,.8),.15,.1),0,.3,-.6)          # khán đài chờ
add(M,whoosh(.45,300,1800),.30,.20); add(M,whoosh(.30,500,2600),.62,.22)                       # bóng rơi, hai người bật lên
add(M,slap(.05,300,2400),1.05,1.); add(M,slap(.03,1200,6000),1.05,.4); add(M,whoosh(.35,2600,700),1.14,.28)   # trán chạm bóng
add(M,whoosh(.5,500,3200),1.56,.30)                                                            # bóng bay vào máy
add(M,bp(nz(.35),1500,7000)*np.exp(-t_(.35)*11),2.05,.30); add(M,slap(.08,250,1600),2.05,.6)    # lưới phồng
c=take('cheer_crowd'); add(M,fade(c[:int(2.6*R)],.05,.9),2.12,.60); add(M,fade(crowd(3.5,1.),.3,.3),2.2,.55)
add(M,fade(norm(bp(nz(.6),700,4000)),.05,.4),3.0,.10)                                           # đầu gối miết trên cỏ
finish(sys.argv[1],M,S,[(0,-1),(2.0,-1),(2.05,0),(3.6,0),(3.75,-6),(END,-7)])
