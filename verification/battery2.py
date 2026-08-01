import numpy as np
from lib import *
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

print("=== T6b: quantify pair-relativity (fraction of I(z,w) outside I(x,y)) ===")
rng=np.random.default_rng(2)
for fam,y in [('B',np.array([34,0])),('C',np.array([34,0]))]:
    D,N,Q,PH=interval_count(fam,2,y,check_pad=False)
    Qset=set(map(tuple,Q))
    fr=[]
    for _ in range(60):
        i,j=rng.integers(0,len(Q),2)
        z,w=Q[i],Q[j]
        dzw=dist(fam,z[None],w[None])[0]
        if dzw<5 or abs(PH[j]-PH[i])<dzw: continue
        if PH[j]<PH[i]: z,w=w,z; 
        Dz,Nz,Qz,_=interval_count(fam,2,w-z,check_pad=False)
        out=sum(1 for q in Qz if tuple(q+z) not in Qset)
        fr.append(out/Nz)
    fr=np.array(fr)
    print(f"{fam}: inner pairs tested {len(fr)}, mean escape fraction {fr.mean()*100:.1f}%  max {fr.max()*100:.1f}%  (pair-indexed orders are genuinely different)")

print("\n=== T5: 3D Poisson RGG — dimension recovery + isotropy ===")
def rgg3(seed, sep, u):
    rng=np.random.default_rng(seed)
    rho=0.45; r=2.15; L=2.6*sep
    Np=rng.poisson(rho*L**3)
    P=rng.uniform(0,L,size=(Np,3))
    tree=cKDTree(P)
    pairs=tree.query_pairs(r,output_type='ndarray')
    A=csr_matrix((np.ones(len(pairs)*2),(np.concatenate([pairs[:,0],pairs[:,1]]),np.concatenate([pairs[:,1],pairs[:,0]]))),shape=(Np,Np))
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
seps=[14,22]
res={k:{s:[] for s in seps} for k in dirs}
for s in seps:
    for name,u in dirs.items():
        for seed in (7,8):
            o=rgg3(seed,s,u)
            if o: res[name][s].append((o[0],o[1],o[1]/o[0]**3))
for s in seps:
    line=f"sep~{s}: "; cs=[]
    for name in dirs:
        arr=np.array([c for _,_,c in res[name][s]]); Ds=[d for d,_,_ in res[name][s]]
        cs.append(arr.mean())
        line+=f"{name}: D~{int(np.mean(Ds))} N/D^3={arr.mean():.3f}±{arr.std():.3f}  "
    print(line+f"| spread {(max(cs)-min(cs))/np.mean(cs)*100:.1f}%")
for name in dirs:
    Ds=[];Ns=[]
    for s in seps:
        for D,N,_ in res[name][s]: Ds.append(D);Ns.append(N)
    if len(set(Ds))>1:
        print(f"{name}: slope {np.polyfit(np.log(Ds),np.log(Ns),1)[0]:.3f}")

print("\n=== T4b: RGG 2D ordering fraction vs Myrheim-Meyer r(2)=0.5 ===")
def rgg2_of(seed,sep):
    rng=np.random.default_rng(seed)
    L=3.0*sep; r=2.0
    Np=rng.poisson(L*L)
    P=rng.uniform(0,L,size=(Np,2))
    tree=cKDTree(P)
    pairs=tree.query_pairs(r,output_type='ndarray')
    A=csr_matrix((np.ones(len(pairs)*2),(np.concatenate([pairs[:,0],pairs[:,1]]),np.concatenate([pairs[:,1],pairs[:,0]]))),shape=(Np,Np))
    c=np.full(2,L/2); xi=tree.query(c-[sep/2,0])[1]; yi=tree.query(c+[sep/2,0])[1]
    dx=shortest_path(A,method='D',unweighted=True,indices=xi)
    dy=shortest_path(A,method='D',unweighted=True,indices=yi)
    if not np.isfinite(dx[yi]): return None
    phi=dx-dy
    m=np.isfinite(dx)&np.isfinite(dy)&((phi-phi[xi])>=dx)&((phi[yi]-phi)>=dy)
    idx=np.where(m)[0]
    if len(idx)>1800: idx=rng.choice(idx,1800,replace=False)
    # pairwise graph distances among members: BFS from each of a subset is heavy; use Dijkstra multi-source in chunks
    K=len(idx); R=0; tot=K*(K-1)//2
    d_all=shortest_path(A,method='D',unweighted=True,indices=idx)
    dm=d_all[:,idx]
    ph=phi[idx]
    rel=np.abs(ph[None,:]-ph[:,None])>=dm
    iu=np.triu_indices(K,1)
    R=int(rel[iu].sum())
    return dx[yi],K,R/tot
for sep in (20,32):
    vals=[]
    for seed in (11,12,13):
        o=rgg2_of(seed,sep)
        if o: vals.append(o[2])
    print(f"RGG2D sep~{sep}: r = {np.mean(vals):.4f} ± {np.std(vals):.4f}  (Myrheim-Meyer r(2)=0.5)")
