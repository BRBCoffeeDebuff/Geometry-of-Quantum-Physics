"""Local payment cost, with correlated initial inventories and no exchange."""
from math import comb
from itertools import combinations,product
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.stats import binom
from common import save,figure,finish,blue,orange,green,gray

name="paythesample"
rng=np.random.default_rng(81023)


def programs(n,m):
    masks=np.zeros((comb(n,m),n),int)
    for j,sel in enumerate(combinations(range(n),m)):
        masks[j,list(sel)] = 1
    # All displacements in integer ticks of size 1/m.
    d=np.column_stack([np.zeros(len(masks),int),np.cumsum(n*masks-m,axis=1)])
    fill=d.max(axis=1)
    new=fill[:,None]-d
    assert new.min()>=0 and new.max()<=m*(n-m)
    return masks,d,fill


def block_laws(n,m,L):
    # Required distribution of final displacement for every number input path.
    # Computed directly by hypergeometric convolutions, with no assigned masks.
    out=[]
    for ks in product(range(n+1),repeat=L):
        pdr={0:1.}
        for k in ks:
            upd=Counter()
            for j in range(max(0,m-n+k),min(m,k)+1):
                prob=comb(k,j)*comb(n-k,m-j)/comb(n,m)
                for d,p in pdr.items():
                    upd[d+j*n-k*m]+=p*prob
            pdr=upd
        out.append(pdr)
    return out


def relax(laws,H):
    # Seek a common distribution of initial fill f and one coupling per input
    # history with the required signed total d. Check only the last stop.
    rhs=[1.]
    terms=[(0,j,1.) for j in range(H+1)]
    size=H+1
    for law in laws:
        idx=len(rhs)
        rhs.extend([0.]*(H+1))
        terms.extend((idx+j,j,-1.) for j in range(H+1))
        for d,p in law.items():
            row=len(rhs)
            rhs.append(p)
            for j in range(max(d,0),min(H,H+d)+1):
                terms.extend([(row,size,1.),(idx+j,size,1.)])
                size+=1
    i,j,x=zip(*terms)
    A=coo_matrix((x,(i,j)),shape=(len(rhs),size)).tocsr()
    sol=linprog(np.zeros(size), A_eq=A,b_eq=rhs,bounds=(0,None))
    assert sol.status in (0,2)
    return sol.success


def widths(n,m,L):
    laws=block_laws(n,m,L)
    fmax=max(max(s) for s in laws)
    fmin=min(min(s) for s in laws)
    high,low=2*L*n*m,-1
    while high-low>1:
        t=(high+low)//2
        if relax(laws,t):
            high=t
        else:
            low=t
    return high/m,(fmax-fmin)/m


data,masks_table=[],[]
for n in [2,3,4,5,7]:
    for m in range(1,n+1):
        M,d,F=programs(n,m)
        for i,v in enumerate(d):
            masks_table.append(dict(n=n,m=m,mask="".join(map(str,M[i])),
                      fill=F[i]/m,lowest=(F[i]-max(v))/m,highest=(F[i]-min(v))/m))
        for L in ([1,2] if n<=3 else [1]):
            a,b=widths(n,m,L)
            assert abs(a-L*(n-m))<1e-8 and abs(b-2*a)<1e-8
            data.append(dict(n=n,m=m,L=L,LP=a,known_fill=b,masks=len(M),
                             largest_path=L*np.ptp(d,axis=1).max()/m))
save(name+"-data",data)
save(name+"-masks",masks_table)


def capacity_test(n,m,p,L,W):
    cut=int(np.ceil(n*L-W))
    null=binom.sf(cut-1,n*L,p)
    requested=p**(m*L)
    return null,requested


def power(null,target,N):
    critical=int(binom.isf(.01,N,null))+1
    assert binom.sf(critical-1,N,null)<=.01+1e-10
    assert critical==0 or binom.sf(critical-2,N,null)>.01-1e-10
    return critical,binom.sf(critical-1,N,null),binom.sf(critical-1,N,target)


tests=[]
for p in [.05,.08,.081,.15,.50]:
    for W in [0.,1.,2.999,3.]:
        null,request=capacity_test(5,2,p,1,W)
        for N in [10000,200000]:
            cut,size,powr=power(null,request,N)
            tests.append(dict(p=p,width=W,N=N,allowed=null,required=request,
                              cutoff=cut,size=size,power=powr))
save(name+"-power",tests)

# Explicit update at both pads. The right uses only the count in the suffix.
trials=[]
for n,m,L in [(5,2,1),(5,2,7),(2,1,7),(7,4,3),(3,3,7)]:
    M,d,F=programs(n,m)
    left=np.column_stack([np.zeros(len(M),int),np.cumsum(M,axis=1)])
    right=np.column_stack([np.zeros(len(M),int),np.cumsum(M[:,::-1],axis=1)])
    for N in [4000,200000]:
        ids=rng.integers(0,len(M),size=(N,L))
        a=F[ids].sum(1)
        b=L*m*(n-m)-a
        s=a.copy()
        width=L*m*(n-m)
        worst=0.
        high=0.
        for t in range(L):
            p=[.08,.5,.30,.75,.91,.14,.60][t]
            k=(rng.random((N,n))<p).sum(1)
            j=left[ids[:,t],k]
            other=right[ids[:,t],n-k]
            assert np.all(j+other==m)
            a+=m*k-n*j
            b+=m*(n-k)-n*other
            assert min(a.min(),b.min())>=0 and max(a.max(),b.max())<=width
            assert np.max(abs(a+b-width))==0
            high=max(high,np.max(abs(a-s))/m)
            f=np.bincount(j,minlength=m+1)/N
            worst=max(worst,np.max(abs(f-binom.pmf(np.arange(m+1),m,p))))
            if t==0:
                first=f[-1]
        if N==200000:
            assert worst<.005
        trials.append(dict(n=n,m=m,L=L,N=N,first_all=first,max_error=worst,
                           largest_draw_or_gain=high,width=width/m))
save(name+"-trials",trials)
print(trials[1])
print([r for r in tests if r["p"]==.08 and r["width"]==2.999 and r["N"]==200000])

# Locked common mask across slots gives correlated replies conditional on counts.
M,_,_=programs(5,2)
pair=(M[:,:2].sum(axis=1)==2)
assert pair.mean()==.1
save(name+"-controls",[dict(protocol=p,both_given_two=value) for p,value in
              [("shared_mask",pair.mean()),("fresh_mask",pair.mean()**2)]])

fig,(x,y)=figure(name,"How much must the meter keep in reserve?",(10.9,4.05))
ps=np.linspace(0,.148,301)
bound=binom.sf(2,5,ps)
x.plot(ps,ps**2,color=blue,label="Sample of two")
x.plot(ps,bound,color=orange,label="Local limit below three")
x.fill_between(ps,bound,ps**2,where=ps**2>bound,color=blue,alpha=.15)
x.scatter([.08,.08],[.08**2,binom.sf(2,5,.08)],color=[blue,orange])
x.set(title="Chance of paying all five on the left",xlabel="Splitter fraction toward the left",
      ylabel="Probability",xlim=(0,.148),ylim=(0,.026))
x.legend(fontsize=8)
n,m=5,2
M,d,F=programs(n,m)
for i,v in enumerate(d):
    color = blue if i==0 else orange if i==len(d)-1 else gray
    y.plot(np.arange(n+1),(F[i]-v)/m,color=color,marker="o" if color!=gray else None,
           alpha=.35 if color==gray else .92,lw=2 if color!=gray else 1)
y.set(title="Ten possible programs, one launch",xlabel="Number arriving on the left",
      ylabel="Left reserve after payment",xticks=range(6),yticks=np.arange(0,3.1,.5))
finish(fig,name)
