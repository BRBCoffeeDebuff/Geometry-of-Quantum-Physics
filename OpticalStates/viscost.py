"""48W. Noise transfer from varying path overlap."""
from math import comb
import numpy as np
from numpy.polynomial.chebyshev import chebval
from common import save


def cheb(m,x):
    return chebval(x,[0.]*m+[1.])


def nodes(L,d):
    if L==1:return np.ones(1)
    return 1-d*(1-np.cos(np.linspace(0,np.pi,L)))/2


def scalar(D,d):
    n=D//2
    w=nodes(n+1,d)
    weights=[np.prod([y/(y-x) for y in w if y!=x]) for x in w]
    exact=cheb(n,(2-d)/d)
    assert abs(sum(map(abs,weights))/exact-1)<1.e-8
    # Recover an entire histogram with a nonzero signed difference of degree D.
    signs=cheb(n,2*(w-1)/d+1)
    g=np.array([comb(D,k)*(-1)**(D-k)/2**D for k in range(D+1)])
    assert abs(np.sum(abs(g))-1.)<1.e-9
    assert abs(abs(np.dot(weights,signs))/exact-1)<1.e-8
    return exact


def build(D):
    # Variables h=(z+t-2)/4, X=(z-1)/4, Y=(t-1)/4.
    N=(D+1)*(D+2)//2
    def vector(p):
        return np.array([p[i,j] for i in range(D+1) for j in range(D+1-i)])
    def times(r,k):
        return np.roll(r,1,axis=k)
    mat=[]
    power=[]
    target=[]
    for a in range(D+1):
        for b in range((D-a)//2+1):
            for c in range((D-a-2*b)//2+1):
                if a+b+c==0:continue
                r=np.zeros((D+1,D+1))
                r[0,0]=1
                for _ in range(a):r=(times(r,0)+times(r,1)-2*r)/4
                for _ in range(2*b):r=(times(r,0)-r)/4
                for _ in range(2*c):r=(times(r,1)-r)/4
                mat.append(vector(r))
                power.append(b+c)
                target.append(a*(-1)**(a-1) if b+c==0 else 0)
    assert len(mat[0])==N
    return np.array(mat).T,np.array(power),np.array(target)


def estimate(basis,D,d,L):
    M,p,t=basis
    B=np.vstack([M*w**p for w in nodes(L,d)])
    scale=np.linalg.norm(B,axis=0)
    U,S,Vh=np.linalg.svd(B/scale,full_matrices=False)
    rank=np.sum(S>S[0]*1.e-12)
    q=((t/scale@Vh[:rank].T)/S[:rank])@U[:,:rank].T
    err=abs(q@B-t).max()
    if L>D//4:
        assert rank==len(p) and err<1.e-8
    else:assert rank<len(p)
    gain=sum(np.ptp(x) for x in q.reshape((L,-1))) if rank==len(p) else ''
    return dict(D=D,width=d,settings=L,rank=int(rank),columns=len(p),residual=err,
                time_upper=gain,condition=S[0]/S[-1] if rank==len(p) else '')


def main():
    rows=[];extra=[]
    for D in [2,4,8]:
        basis=build(D)
        for d in [1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            T=scalar(D,d)
            h=D//4
            fit=estimate(basis,D,d,h+1)
            rows.append(dict(D=D,width=d,chebyshev=T,total_min=2*D*T,
                             total_max=(4*D-2)*T,time_min=2*D/d**h,
                             time_max=fit['time_upper'],total_safe=.05/((4*D-2)*T),
                             time_safe=.05/fit['time_upper']))
            extra.extend([fit,estimate(basis,D,d,2*h+3)])
            if h:extra.append(estimate(basis,D,d,1))
    save('viscost-data',rows)
    save('viscost-condition',extra)
    from visibility import one
    from fullclock import conv
    # Direct complete-clock signed distributions for independent 48R copies.
    from fullclock import witness
    checks=[]
    for d in [.75,.50,.25,.125,.0625]:
        R={}
        for (u,v),mass in witness().items():
            law=conv(one(u,.5,1-d),one(v,.5,1-d))
            for t,a in law.items():R[t]=R.get(t,0.)+mass*float(a)
        for k in [1,2]:
            H=R if k==1 else conv(R,R)
            v=sum(abs(i) for i in H.values())/2
            assert abs(v-d**k/2)<1.e-8
            # Total mass for the signed recipe prior to merging input patterns.
            positive=60**k/2
            checks.append(dict(copies=k,width=d,input_gap=4*k/positive,
                               measured_TV=v/positive,ratio=4*k/v,formula=8*k/d**k))
    save('viscost-direct',checks)


if __name__=="__main__":main()
