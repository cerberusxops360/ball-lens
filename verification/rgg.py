import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

def rgg_interval(seed, sep, theta):
    rng=np.random.default_rng(seed)
    L=3.2*sep; rho=1.0; r=2.0
    Np=rng.poisson(rho*L*L)
    P=rng.uniform(0,L,size=(Np,2))
    tree=cKDTree(P)
    pairs=tree.query_pairs(r, output_type='ndarray')
    data=np.ones(len(pairs)*2)
    rows=np.concatenate([pairs[:,0],pairs[:,1]]); cols=np.concatenate([pairs[:,1],pairs[:,0]])
    A=csr_matrix((data,(rows,cols)),shape=(Np,Np))
    c=np.array([L/2,L/2]); u=np.array([np.cos(theta),np.sin(theta)])
    xi=tree.query(c-u*sep/2)[1]; yi=tree.query(c+u*sep/2)[1]
    dx=shortest_path(A,method='D',unweighted=True,indices=xi)
    dy=shortest_path(A,method='D',unweighted=True,indices=yi)
    D=dx[yi]
    if not np.isfinite(D): return None
    phi=dx-dy
    m=np.isfinite(dx)&np.isfinite(dy)&((phi-phi[xi])>=dx)&((phi[yi]-phi)>=dy)
    return int(D), int(m.sum())

print("=== BRANCH-5 DISCRIMINATOR: Poisson RGG (density 1, radius 2), isotropy of interval prefactor ===")
thetas={'0deg':0.0,'45deg':np.pi/4,'31deg':np.arctan2(3,5)}
seps=[20,32,50]
res={k:{s:[] for s in seps} for k in thetas}
for s in seps:
    for name,th in thetas.items():
        for seed in range(3):
            out=rgg_interval(100+seed, s, th)
            if out:
                D,N=out; res[name][s].append((D,N,N/D**2))
for s in seps:
    line=f"sep~{s}: "
    consts=[]
    for name in thetas:
        arr=np.array([c for _,_,c in res[name][s]])
        Ds=[d for d,_,_ in res[name][s]]
        consts.append(arr.mean())
        line+=f"{name}: D~{int(np.mean(Ds))} N/D^2={arr.mean():.3f}+-{arr.std():.3f}  "
    spread=(max(consts)-min(consts))/np.mean(consts)*100
    print(line+f"| direction spread {spread:.1f}%")
# slope check pooled over directions
for name in thetas:
    Ds=[];Ns=[]
    for s in seps:
        for D,N,_ in res[name][s]: Ds.append(D);Ns.append(N)
    sfit=np.polyfit(np.log(Ds),np.log(Ns),1)[0]
    print(f"{name}: global slope over all seeds/scales = {sfit:.3f}")
