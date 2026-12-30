import sys; sys.path.insert(0,'/mnt/project-files/bo-khung/kiem'); from tieng_ig import *
f=sys.argv[1]; r=the(load(f)); print(' '.join(f'{i}:{a:.2f}/{b:.2f}' for i,(a,b) in enumerate(r) if a>.15)); print(r[:,0].mean(),(r[:,0]>.3).mean(),r[:,1].mean())
