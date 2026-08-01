import numpy as np
from lib import *

print("=== T1: C-115 mechanism (coordinate decoupling) ===")
# Claim: for axis-aligned king pairs, q in I(x,y) iff each coordinate independently in its 1D window
ok=True
for n,y in [(2,np.array([21,0])),(2,np.array([21,21])),(3,np.array([13,13,0]))]:
    D,N,Q,PH=interval_count('B',n,y,check_pad=False)
    # per-coordinate windows: aligned coords k (y_k = ±D): q_k in [min(0,y_k),max(0,y_k)] (D+1 values)
    # transverse coords: q_k in [-D+|shift|...]: predicted window [-(D-|y_k|)/?...]; empirical: compute actual per-coord ranges and product
    prod=1
    for k in range(n):
        vals=np.unique(Q[:,k]); prod*=len(vals)
        contig = len(vals)==vals.max()-vals.min()+1
        ok &= contig
    ok &= (prod==N)
    print(f"B n={n} y={y}: N={N} product-of-coordinate-ranges={prod} contiguous={contig} -> {'DECOUPLED (box)' if prod==N else 'NOT a box'}")
print("T1:", "C-115 mechanism CONFIRMED (interval is exact coordinate box)" if ok else "mechanism differs")

print("\n=== T2: Family C constants via Richardson extrapolation ===")
def cconst(u,jlist):
    out=[]
    for j in jlist:
        y=np.array(u)*j
        D,N,_,_=interval_count('C',2,y,check_pad=False)
        out.append((D,N/D**2))
    # Richardson assuming c(D)=c+b/D: c ≈ 2c(2D)-c(D)
    r=[2*out[i+1][1]-out[i][1] for i in range(len(out)-1) if abs(out[i+1][0]-2*out[i][0])<=2]
    return out,r
for name,u,js in [("fd2",(2,1),[50,100,200,400]),("irr",(5,3),[40,80,160,320])]:
    out,r=cconst(u,js)
    print(f"C-{name}: raw {[(d,round(c,6)) for d,c in out]}  Richardson->{[round(x,6) for x in r]}")
print("candidates: fd2 -> 5/4 = 1.25 ; irr -> 1.24 = 31/25")

print("\n=== T3: additivity at large D (lattices) ===")
for fam,u,Dj in [('B',(1,0),200),('B',(1,1),200),('C',(1,0),200),('C',(2,1),100),('B',(5,3),40)]:
    n=2; y=np.array(u)*Dj
    D,N,_,_=interval_count(fam,n,y,check_pad=False)
    z=(np.array(u)*Dj)//2
    Dxz,Nxz,_,_=interval_count(fam,n,z,check_pad=False)
    # z->y interval: translate
    Dzy,Nzy,_,_=interval_count(fam,n,y-z,check_pad=False)
    nh=2.0
    t=lambda x:x**(1/nh)
    disc=abs(t(Nxz)+t(Nzy)-t(N))/t(N)*100
    print(f"{fam} dir={u} D={D}: tau discrepancy {disc:.3f}%")

print("\n=== T4: M4 asymptotics (exact/subsampled, larger D) ===")
for fam,u,js in [('C',(1,0),[100,200]),('B',(1,0),[100,200])]:
    for j in js:
        y=np.array(u)*j
        D,N,Q,PH=interval_count(fam,2,y,check_pad=False)
        r,exact,K=ordering_fraction_exact(fam,Q,PH,cap=3500)
        print(f"{fam} D={D} N={N}: r={r:.4f} ({'exact' if exact else f'subsample K={K}'})")

print("\n=== T6: interval order-convexity (nested containment) ===")
rng=np.random.default_rng(1)
ok=True
for fam,y in [('B',np.array([34,0])),('C',np.array([34,0])),('B',np.array([21,21]))]:
    D,N,Q,PH=interval_count(fam,2,y,check_pad=False)
    # pick related inner pairs z<w, test I(z,w) subset I(x,y): membership via phi_{z,w}
    Qset=set(map(tuple,Q))
    for _ in range(40):
        i,j=rng.integers(0,len(Q),2)
        z,w=Q[i],Q[j]
        dzw=dist(fam,z[None],w[None])[0]
        if dzw==0 or abs(PH[j]-PH[i])<dzw: continue
        if PH[j]<PH[i]: z,w=w,z
        Dz,Nz,Qz,_=interval_count(fam,2,w-z,check_pad=False)
        sub=all(tuple(q+z) in Qset for q in Qz)
        ok &= sub
    print(f"{fam} y={y}: nested-interval containment {'holds on all sampled inner pairs' if ok else 'VIOLATED'}")
print("T6:", "order-convexity CONFIRMED" if ok else "VIOLATION FOUND")
