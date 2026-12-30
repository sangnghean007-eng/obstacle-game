# tieng_hull.py ra.wav: tiếng cảnh Hull, khớp mốc canh_hull.py
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../audio')); from lib import *
END=4.6; M=np.zeros((int(R*END),2)); S=[]
def slap(d=.05,a=500,b=4500): return norm(bp(nz(d),a,b)*np.exp(-t_(d)*90))
V=f'{H}/../ep80/vo/a1.mp3'; S.append((voice(V,20.75,21.52,1.12),.03,1.1)); S.append((voice(V,21.56,22.5,1.08),1.64,1.2))
add(M,fade(crowd(.95,.6),.1,.25),0,.22)                                                          # khán đài nín thở
add(M,whoosh(.45,300,1500),.36,.12)                                                             # hai người bật lên
add(M,slap(.06,250,2200),.90,1.25); add(M,slap(.03,1200,6000),.90,.5); add(M,whoosh(.40,2600,600),.97,.35)   # trán chạm bóng
add(M,whoosh(.45,500,3200),1.16,.35)                                                            # bóng bay vào máy
add(M,bp(nz(.40),1500,7000)*np.exp(-t_(.40)*10),1.60,.42); add(M,slap(.08,250,1600),1.60,.8)     # lưới phồng
c=take('cheer_crowd'); add(M,fade(c[:int(2.9*R)],.03,.5),1.66,.80); add(M,fade(crowd(2.9,1.),.1,.2),1.68,.70)
add(M,fade(norm(bp(nz(.55),700,4000)),.04,.4),3.92,.16); add(M,slap(.09,150,900),3.92,.35)       # đầu gối miết trên cỏ
finish(sys.argv[1],M,S,[(0,-4),(.80,-9),(.88,-9),(.90,0),(1.55,-3),(1.60,0),(2.15,0),(2.60,-8),(3.40,-8),(3.52,0),(END,0)])
