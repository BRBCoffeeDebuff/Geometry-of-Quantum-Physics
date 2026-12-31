"""41E. Exact signed occupation moves and an independent boundary-symbol calculation."""
from itertools import combinations
from math import sqrt,ceil,log,exp
import numpy as np
from common import save


def frame(m,kind):
    weight={"equal":np.ones(m),"phase":np.ones(m),"tilt":np.arange(1,m+1.),
            "off":np.eye(m)[0],"missing":np.r_[np.ones(m-1),0.]}[kind]
    amp=np.sqrt(weight/weight.sum())
    v=np.eye(m)[0]+amp
    R=2*np.outer(v,v)/(v@v)-np.eye(m)
    if kind in ("tilt","phase"):
        R=R*np.exp(1j*np.arange(m)**2*.417)[:,None]
    R[:,-1]*=np.conj(np.linalg.det(R))
    assert np.linalg.norm(R.conj().T@R-np.eye(m))<1.e-12
    return R


def contrasts(m):
    out=np.zeros((m-1,m))
    for j in range(1,m):
        out[j-1,:j]=1
        out[j-1,j]=-j
        out[j-1]/=sqrt(j*(j+1))
    return out


def slater(R,rev,depth):
    m=len(R)
    V=R[:,:1] if rev else R[:,1:]
    wedges=[(sum(1<<a for a in inds),np.linalg.det(V[list(inds),:]))
            for inds in combinations(range(m),V.shape[1])]
    base=(1<<(m*(depth-1)))-1
    return {base|(l<<(m*(depth-1)))|(h<<(m*depth)):a*b
            for l,a in wedges for h,b in wedges}


def lower(state,m,depth,offset,row):
    ans={}
    for word,amp in state.items():
        for j in range(offset+m,offset+2*depth*m):
            if not ((word>>j)&1) or ((word>>(j-m))&1):
                continue
            new=word^(1<<j)^(1<<(j-m))
            between=(word>>(j-m+1))&((1<<(m-1))-1)
            x=amp*row[(j-offset)%m]*(-1)**between.bit_count()
            ans[new]=ans.get(new,0.)+x
    return ans


def inner(a,b):
    return sum(np.conj(x)*b.get(w,0.) for w,x in a.items())


def exact(R,rev,depth,copies=1):
    m=len(R)
    width=2*m*depth
    S=slater(R,rev,depth)
    state={0:1.}
    for copy in range(copies):
        state={w|(v<<(width*copy)):x*y for w,x in state.items() for v,y in S.items()}
    assert abs(inner(state,state)-1)<1.e-11
    modes=[(j*width,row) for j in range(copies) for row in contrasts(m)]
    def images(s):
        return [lower(s,m,depth,*args) for args in modes]
    one=images(state)
    cov=np.array([[inner(a,b) for b in one] for a in one],complex)
    second=0.
    for a in one:
        for b in images(a):
            second+=inner(b,b).real
            if copies>1 and b:
                assert all(inner(c,c).real<1.e-20 for c in images(b))
    return cov,second


def fourier(R,rev,depth,n):
    m=len(R)
    z=np.exp(-2j*np.pi*np.arange(n)/n)
    powers=np.r_[-1,np.ones(m-1)]*(-1 if rev else 1)
    U=R[None,:,:]*(z[:,None,None]**powers[None,None,:])
    blocks=[]
    j=1+np.add.outer(np.arange(depth),np.arange(depth))
    for row in contrasts(m):
        F=U.conj().transpose(0,2,1)@((row[None,:,None]/z[:,None,None])*U)
        data=np.fft.ifft(F,axis=0)
        blocks.append(data[j%n].ravel())
    A=np.array(blocks)
    return A.conj()@A.T


def compare():
    rows,grid,tests=[],[],[]
    for m in [2,3,4,5,6,8]:
        for kind in ["equal","phase","tilt","missing","off"]:
            R=frame(m,kind)
            p=abs(R[:,0])**2
            Q=contrasts(m)
            target=Q@(np.diag(p)-np.outer(p,p))@Q.T
            for rev in [False,True]:
                cov,second=exact(R,rev,2)
                other=fourier(R,rev,3,32)
                mean=np.trace(cov).real
                eig=np.linalg.eigvalsh(cov)
                e=max(abs(cov-target).max(),abs(other-cov).max(),
                      abs(mean-(1.-p@p)),abs(second))
                assert e<1.e-10
                rows.append(dict(m=m,mixing=kind,reverse=int(rev),blank=1-mean,
                    one=mean,multiple_moment=second,largest=eig[-1],smallest=eig[0],
                    rank=int(sum(eig>1.e-10)),error=e))
                if kind=="equal" and not rev and m<=4:
                    double,pairs=exact(R,rev,1,2)
                    two=pairs/2
                    singles=np.trace(double).real-pairs
                    zero=1-two-singles
                    assert max(abs(two-mean**2),abs(zero-(1-mean)**2))<1.e-10
                    tests.append(dict(m=m,blank=zero,one=singles,two=two,pairs=pairs))
            if kind=="equal":
                for d in [1,2,4,6]:
                    ref,_=exact(R,False,d)
                    for n in [4,8,16,32,64]:
                        S=fourier(R,False,d,n)
                        grid.append(dict(m=m,depth=d,n=n,one_exact=np.trace(ref).real,
                            apparent_mean=np.trace(S).real,err=abs(ref-S).max()))
                        if n>=16:
                            assert abs(ref-S).max()<1.e-10
    save("several-data",rows)
    save("several-grid",grid)
    save("several-double",tests)
    p=next(r["one"] for r in rows if r["m"]==3 and r["mixing"]=="equal")
    mid=(1+p)/2
    g=mid-p-.02
    num=ceil(log(100)/(2*g*g))
    save("several-test",[dict(p=p,midpoint=mid,n=num,cut=int(mid*num+1.e-9)+1,
          bias=.02,risk=exp(-2*num*g*g),previous=exp(-2*(num-1)*g*g))])
    save("several-cost",[dict(m=m,one=1-1/m,one_mode=1/m,blank=1/m,
           modes=m-1,channels=2*m-2,cost=m-1,compact_channels=m+int(m>2),
           compact_energy=(m+(m-2)**2)/2)
         for m in [*range(2,101),200,500,1000]])


if __name__=="__main__":
    compare()
