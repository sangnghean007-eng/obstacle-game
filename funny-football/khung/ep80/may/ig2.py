import sys; sys.path.insert(0,'/mnt/project-files/bo-khung/kiem'); import tieng_ig as T
x=T.load(sys.argv[1]); r=T.the(x); print(f'tb {r[:,0].mean():.2f}', ' '.join(f'{i}:{int(a*100)}' for i,a in enumerate(r[:,0])))
