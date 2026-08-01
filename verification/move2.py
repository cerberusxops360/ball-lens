import numpy as np
from lib import *
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

print("=== M2-T1: lattice conservation law dN/dtau = A/kappa (exact) ===")
def lattice_flux(fam,n,u,Dlist):
    u=np.array(u)
    # neighbor offsets
    if fam=='B' and n==2: offs=[(a,b) for a in(-1,0,1) for b in(-1,0,1) if (a,b)!=(0,0)]
    elif fam=='B' and n==3: offs=[(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1) if (a,b,c)!=(0,0,0)]
    elif fam=='C': offs=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)]
    out=[]
    for j in Dlist:
        y1=u*j; 
        D1,N1,Q1,_=interval_count(fam,n,y1,check_pad=False)
        # advance y by one unit along u's primitive step (scale so distance +len per j-step); use next j
        pass
    # do consecutive pairs on integer D directly for axis dirs
    res=[]
    for D in Dlist:
        y=np.zeros(n,int); y[:len(u)]=u*D//max(abs(u).max(),1) if False else 0
        yv=(u*D)//abs(u).max() if False else None
        # simpler: only axis/facediag with unit primitive: y=u*D valid when dist scales as D
        y=u*D
        Dv,N,Q,_=interval_count(fam,n,y,check_pad=False)
        Qs=set(map(tuple,Q))
        # crossing edges A and shell in-degree kappa needs I at D and D+1
        y2=u*(D+1)
        D2,N2,Q2,_=interval_count(fam,n,y2,check_pad=False)
        Q2s=set(map(tuple,Q2))
        shell=[q for q in map(tuple,Q2) if q not in Qs]
        dN=N2-N
        # crossing edges of I(D): edges from members to non-members
        A=0; indeg=[]
        for q in map(np.array,Qs):
            for o in offs:
                if tuple(q+np.array(o)) not in Qs: A+=1
        # kappa = A/dN empirical conversion; also mean in-edges of shell into I(D)
        kin=[]
        for sv in shell:
            svv=np.array(sv); c=0
            for o in offs:
                if tuple(svv+np.array(o)) in Qs: c+=1
            kin.append(c)
        res.append((Dv,N,dN,A,A/dN,np.mean(kin)))
    return res
for fam,n,u in [('B',2,(1,0)),('B',2,(1,1)),('C',2,(1,0))]:
    r=lattice_flux(fam,n,np.array(u),[13,21,34,55])
    print(f"{fam}-n{n}-{u}:")
    for D,N,dN,A,k1,k2 in r:
        print(f"  D={D}: dN={dN} A(dI)={A}  A/dN={k1:.3f}  mean-shell-indeg={k2:.3f}")

print("\n=== M2-T2: Poisson 2D, kappa isotropy (F-CP-1 test, flat sector) ===")
def rgg_flux(seed,sep,theta,grad=0.0):
    rng=np.random.default_rng(seed)
    L=3.0*sep; r=2.0
    Np=rng.poisson(int(L*L))
    P=rng.uniform(0,L,size=(Np,2))
    if grad>0:  # thin points by linear density gradient along x: keep prob 1-grad/2..1+grad/2 scaled
        keep=rng.uniform(0,1,Np) < (0.7*(1+grad*((P[:,0]/L)-0.5)))
        P=P[keep]; 
    tree=cKDTree(P)
    pr=tree.query_pairs(r,output_type='ndarray')
    A=csr_matrix((np.ones(len(pr)*2),(np.concatenate([pr[:,0],pr[:,1]]),np.concatenate([pr[:,1],pr[:,0]]))),shape=(len(P),len(P)))
    c=np.full(2,L/2); u=np.array([np.cos(theta),np.sin(theta)])
    xi=tree.query(c-u*sep/2)[1]; yi=tree.query(c+u*sep/2)[1]
    yi2=tree.query(c+u*(sep/2+2.0))[1]   # advanced endpoint ~ one graph step further scale
    dx=shortest_path(A,method='D',unweighted=True,indices=xi)
    dy=shortest_path(A,method='D',unweighted=True,indices=yi)
    dy2=shortest_path(A,method='D',unweighted=True,indices=yi2)
    D=dx[yi]; D2=dx[yi2]
    if not(np.isfinite(D)and np.isfinite(D2)and D2>D): return None
    fin=np.isfinite(dx)&np.isfinite(dy)&np.isfinite(dy2)
    I1=fin&(dx<=D)&(dy<=D)
    I2=fin&(dx<=D2)&(dy2<=D2)
    dN=int(I2.sum()-I1.sum())
    if dN<=0: return None
    idx1=np.where(I1)[0]; s1=set(idx1)
    # crossing edges of I1
    rows=A[idx1].tocoo()
    cross=0
    member=np.zeros(len(P),bool); member[idx1]=True
    for i,jc in zip(rows.row,rows.col):
        if not member[jc]: cross+=1
    dtau=D2-D
    return D, dN/dtau, cross, cross/(dN/dtau)
print("homogeneous:")
for name,th in [('0deg',0.0),('45deg',np.pi/4),('31deg',np.arctan2(3,5))]:
    ks=[]
    for seed in (31,32,33):
        for sep in (26,40):
            o=rgg_flux(seed,sep,th)
            if o: ks.append(o[3])
    print(f"  {name}: kappa = {np.mean(ks):.3f} ± {np.std(ks):.3f} (n={len(ks)})")
print("with density gradient (curvature analog), gradient along 0deg:")
for gname,g in [('flat g=0',0.0),('mild g=0.4',0.4),('strong g=0.8',0.8)]:
    ks=[]
    for seed in (41,42,43):
        for sep in (26,40):
            o=rgg_flux(seed,sep,0.0,grad=g)
            if o: ks.append(o[3])
    print(f"  {gname}: kappa = {np.mean(ks):.3f} ± {np.std(ks):.3f} (n={len(ks)})")
