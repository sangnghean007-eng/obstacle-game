import numpy as np
from kg import J
def than(n):
    p=[np.array(tuple(map(float,v.split(',')))) for v in J[n].split()]; return np.linalg.norm(p[1]-(p[10]+p[14])/2)
ref={'l':np.median([than(n) for n in ('gl02','gl05','gl06','gl08','gl09','gl10','gl11')]),'n':np.median([than(n) for n in ('gn01','gn03','gn04','gn05','gn06','gn07')])}
for g,L,r in (('q',['q01','q02','q03','q04'],'l'),('r',['r01','r02','r03','r04'],'n'),('s',['s06'],'n'),('v',['v01','v02','v03'],'l'),('tl',['tl01','tl02','tl03','tl04'],'l'),('g',['g01','g02','g03','g05','g08'],'l'),('n',['n01','n02','n03'],'n'),('tn',['tn02','tn04'],'n')):
    print(g,round(np.median([than(n) for n in L])/ref[r],2))
