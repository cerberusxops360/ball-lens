import numpy as np

# Distances (analytic; tri validated by BFS below)
def dist(fam, P, Q):
    # P,Q broadcastable (...,n) int arrays
    Dl = np.abs(P-Q)
    if fam=='A': return Dl.sum(-1)                       # hypercube: Manhattan
    if fam=='B': return Dl.max(-1)                       # king: Chebyshev
    if fam=='C':                                         # triangular 6-nbr {(±1,0),(0,±1),(1,1),(-1,-1)}
        dx,dy = (P-Q)[...,0],(P-Q)[...,1]
        same = (dx*dy)>=0
        return np.where(same, np.maximum(np.abs(dx),np.abs(dy)), np.abs(dx)+np.abs(dy))

def bfs_validate_tri():
    # BFS on triangular lattice vs formula, radius 12
    R=12; S=2*R+1
    d=np.full((S,S),-1,int); d[R,R]=0
    offs=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)]
    frontier=[(R,R)]
    while frontier:
        nf=[]
        for (i,j) in frontier:
            for (a,b) in offs:
                ii,jj=i+a,j+b
                if 0<=ii<S and 0<=jj<S and d[ii,jj]<0:
                    d[ii,jj]=d[i,j]+1; nf.append((ii,jj))
        frontier=nf
    I,J=np.indices((S,S)); P=np.stack([I-R,J-R],-1)
    f=dist('C',P,np.zeros(2,int))
    inner=(np.abs(I-R)+np.abs(J-R))<=R  # fully explored region
    ok=np.all(d[inner]==f[inner])
    print("TRI BFS vs formula (r<=%d): %s"%(R,"EXACT MATCH" if ok else "MISMATCH"))

def interval_count(fam, n, y, pad_mult=1.2, check_pad=True):
    x=np.zeros(n,int); y=np.asarray(y,int)
    D=int(dist(fam,x[None],y[None])[0])
    def count(pm):
        lo=np.minimum(x,y)-int(pm*D)-2; hi=np.maximum(x,y)+int(pm*D)+2
        grids=np.indices(tuple(hi-lo+1)).reshape(n,-1).T + lo
        dx=dist(fam,grids,x); dy=dist(fam,grids,y)
        phi=dx-dy
        m=((phi+D)>=dx)&((D-phi)>=dy)
        return int(m.sum()), grids[m], phi[m]
    N,Q,PH=count(pad_mult)
    if check_pad:
        N2,_,_=count(pad_mult*2)
        assert N==N2, f"padding not converged {N} vs {N2}"
    return D,N,Q,PH

def ordering_fraction_exact(fam,Q,PH,cap=4000):
    K=len(Q)
    if K>cap:
        idx=np.random.default_rng(0).choice(K,cap,replace=False); Q=Q[idx]; PH=PH[idx]; K=cap; exact=False
    else: exact=True
    R=0; tot=K*(K-1)//2
    for i in range(0,K,500):
        A=Q[i:i+500]
        d=dist(fam,A[:,None,:],Q[None,:,:])
        rel=np.abs(PH[None,:]-PH[i:i+500,None])>=d
        iu = np.triu(np.ones((len(A),K),bool), 1+i) if False else None
        # count each unordered pair once: only j>global_i
        for r,gi in enumerate(range(i,min(i+500,K))):
            R+=int(rel[r,gi+1:].sum())
    return R/tot, exact, K

def run_config(fam,n,label,uvec,js):
    rows=[]
    for j in js:
        y=np.array(uvec)*j
        D,N,_,_=interval_count(fam,n,y)
        rows.append((D,N))
    return rows

def fit(rows):
    D=np.array([r[0] for r in rows],float); N=np.array([r[1] for r in rows],float)
    s,b=np.polyfit(np.log(D),np.log(N),1)
    ls=np.diff(np.log(N))/np.diff(np.log(D))
    return s,np.exp(b),ls,D,N

def slope_extrap(rows):
    # local slope vs 1/Dmid linear fit -> intercept = extrapolated dimension
    D=np.array([r[0] for r in rows],float); N=np.array([r[1] for r in rows],float)
    ls=np.diff(np.log(N))/np.diff(np.log(D))
    Dm=np.sqrt(D[1:]*D[:-1])
    a,b=np.polyfit(1/Dm,ls,1)
    return b  # intercept at 1/D -> 0

