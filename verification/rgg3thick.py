import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
def rgg3(seed, sep, u):
    rng=np.random.default_rng(seed)
    rho=0.45; r=2.15; L=2.6*sep
    Np=rng.poisson(rho*L**3)
    P=rng.uniform(0,L,size=(Np,3))
    tree=cKDTree(P)
    pr=tree.query_pairs(r,output_type='ndarray')
    A=csr_matrix((np.ones(len(pr)*2),(np.concatenate([pr[:,0],pr[:,1]]),np.concatenate([pr[:,1],pr[:,0]]))),shape=(Np,Np))
    c=np.full(3,L/2); u=np.asarray(u,float); u/=np.linalg.norm(u)
    xi=tree.query(c-u*sep/2)[1]; yi=tree.query(c+u*sep/2)[1]
    dx=shortest_path(A,method='D',unweighted=True,indices=xi)
    dy=shortest_path(A,method='D',unweighted=True,indices=yi)
    D=dx[yi]
    if not np.isfinite(D): return None
    phi=dx-dy
    m=np.isfinite(dx)&np.isfinite(dy)&((phi-phi[xi])>=dx)&((phi[yi]-phi)>=dy)
    return int(D),int(m.sum())
dirs={'axis':(1,0,0),'diag':(1,1,0),'obl':(5,3,2)}
seps=[14,20,27]
res={k:{s:[] for s in seps} for k in dirs}
for s in seps:
    for name,u in dirs.items():
        for seed in range(20,26):
            o=rgg3(seed,s,u)
            if o: res[name][s].append((o[0],o[1],o[1]/o[0]**3))
print("=== C-121 3D thickening: 6 seeds x 3 scales x 3 directions ===")
for s in seps:
    line=f"sep~{s}: "; cs=[]
    for name in dirs:
        arr=np.array([c for _,_,c in res[name][s]])
        cs.append(arr.mean())
        line+=f"{name}: {arr.mean():.3f}±{arr.std():.3f}(n={len(arr)})  "
    print(line+f"| spread {(max(cs)-min(cs))/np.mean(cs)*100:.1f}%")
for name in dirs:
    Ds=[];Ns=[]
    for s in seps:
        for D,N,_ in res[name][s]: Ds.append(D);Ns.append(N)
    print(f"{name}: pooled slope {np.polyfit(np.log(Ds),np.log(Ns),1)[0]:.3f} over D range {min(Ds)}-{max(Ds)}")
