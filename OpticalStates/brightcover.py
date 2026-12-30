"""45I. An all-open lossless cover for joint detection in a fixed interferometer."""
from math import sqrt,ceil,comb,log
from itertools import combinations,product
import numpy as np
from scipy.optimize import linprog,minimize_scalar
from scipy.linalg import null_space
from scipy.stats import binom
from common import save


def device(m,p=.5,t=.25):
    y=np.array([sqrt(p),sqrt(1-p)])
    F=np.array([[1/m,0.]]*2+[[-1/m,t]]*2+[[1/m,(1-2*t)/m]]*m).T*y[:,None]
    w=y@F
    assert abs(sum(w)-1)<1e-8
    if min(w)<=1e-14:
        return None
    U=F/np.sqrt(w)
    G=U@U.T
    assert max(abs(G@y-y))<1e-8
    return y,F,w,U,np.trace(G)-1


def search():
    rows=[]
    for p in (.1,.2,.25,.3,.35,.4,.45,.5):
        for m in range(2,17):
            lo=p/(m*(1-p))
            if lo>=.5-1e-8:
                continue
            fun=lambda t:device(m,p,t)[-1]
            fit=minimize_scalar(fun,method="bounded",bounds=(lo+1e-9,.5-1e-9),
                                options=dict(xatol=1e-12))
            valid=m>=2+8*p/(1-p)-1.e-10
            assert (fit.fun<=1+1.e-8)==valid
            rows.append(dict(lam=p,m=m,ports=m+4,threshold=2+8*p/(1-p),
                             best=fit.fun,t=fit.x,feasible=int(valid)))
    save("brightcover-search",rows)


def masks(m):
    n=m+4
    return ((np.arange(2**n)[:,None]>>np.arange(n))&1)


def statistics(M,left,right,m):
    X=M[:,:2].sum(axis=1)
    Y=M[:,2:4].sum(axis=1)
    Z=M[:,4:].sum(axis=1)
    l=X+Z
    pp=(l==2)&(Y==2)
    uu=(X==2)&(Y==0)&(Z==0)
    uw=(X==1)&(Y==1)&(Z==0)
    ux=(X==2)&(Y==2)&(Z==0)
    w=(l==0)&(Y==2)
    def estimate(q):
        mean=lambda cond:q[cond].mean()
        wc=mean(ux)+3*mean(uu)+4*mean(uw)+q[0]-4*mean((X==1)&(Y+Z==0))-4*mean((X==2)&(Y==1)&(Z==0))
        r=m+2
        F=comb(r,2)
        B=comb(r-1,2)
        total=F*mean(pp)+B*wc-r*(r-2)*mean((l==1)&(Y==2))
        limit=F*mean(pp)+B*(mean(ux)+3*mean(uu)+4*mean(uw)+q[0])
        sharp=(B*q[0]+comb(m,2)*mean((X==0)&pp)+2*m*(m-1)*mean(uw)
               +2*m*mean((X==1)&pp)+m*(3*m-1)/2*mean(uu)+comb(m-1,2)*mean(ux))
        exact=(sharp-m*m*mean((Z==1)&(Y==2)&(X==0))-2*m*m*mean((X==1)&(Y+Z==0))
               -2*m*(m-1)*mean((X==2)&(Y==1)&(Z==0)))
        return dict(target=q[-1],limit=limit,prediction=total,w=mean(w),wp=wc,
                    sharpened=sharp,reconstructed=exact)
    return estimate,pp|uu|uw|(M.sum(axis=1)==0)


def clicks(left,right,eta,d,mix):
    def blank(t):
        z=1-eta*t
        return (1-mix)*z+mix*z*z
    l=(1-d)*blank(left)
    r=(1-d)*blank(right)
    none=(1-d)**2*blank(left+right)
    return none,r-none,l-none,1-l-r+none


def run(m,p):
    y,F,w,U,e=device(m,p)
    assert e<1+1e-8
    residual=np.eye(2)-U@U.T
    val,V=np.linalg.eigh(residual)
    keep=val>1.e-12
    D=np.column_stack((U,V[:,keep]*np.sqrt(val[keep])))
    Q=np.vstack((D,null_space(D).T))
    assert np.max(abs(Q@Q.T-np.eye(len(Q))))<1e-8
    M=masks(m)
    initial=np.column_stack((M*np.sqrt(w),np.zeros((len(M),len(Q)-len(w)))))
    field=initial@Q.T
    assert np.max(abs(field[:,:2]-M@F.T))<1e-8 and np.max(abs(field[-1,2:]))<1e-8
    left,right=(field[:,:2]**2).T
    estimate,dark=statistics(M,left,right,m)
    assert max(np.minimum(left[dark],right[dark]))<1.e-8
    rng=np.random.default_rng(4509)
    J=rng.normal(size=(len(w),len(w)))
    q=(M@J)**2
    control=estimate(q.sum(axis=1)/len(w)+.02)
    assert abs(control["target"]-control["prediction"])<1.e-8
    assert abs(control["target"]-control["reconstructed"])<1.e-8
    rows=[]
    for a in (0.,.001,.01,.03,.1):
        phase=np.ones(len(w),complex)
        phase[2]=np.exp(1j*a)
        l,r=(abs(M@(F*phase).T)**2).T
        for tag,z in (("one",0*l),("independent",l*r),("two",2*l*r),
                      ("one_detector",clicks(l,r,.8,.002,0)[-1]),
                      ("mixed_detector",clicks(l,r,.8,.002,.1)[-1])):
            info=estimate(z)
            if tag=="one_detector":
                assert abs(info["target"]-info["prediction"])<1.e-8
            rows.append(dict(lam=p,m=m,angle=a,case=tag,bright=l[-1]+r[-1],
                             dark=max(z[dark]),**info))
    selected=[]
    # Save all masks compressed by physical path types. No exchangeability is used in the proof.
    types=np.column_stack((M[:,:2].sum(axis=1),M[:,2:4].sum(axis=1),M[:,4:].sum(axis=1)))
    kinds,idx,num=np.unique(types,axis=0,return_index=True,return_counts=True)
    for group,i,n in zip(kinds,idx,num):
        selected.append(dict(lam=p,m=m,u=group[0],w=group[1],t=group[2],number=n,
                             left=left[i],right=right[i],two=2*left[i]*right[i],dark=int(dark[i])))
    return rows,selected


def table(m):
    # Invariant LP: average any feasible table over permutations of identical field columns.
    A=np.array(list(product(range(3),range(3),range(m+1))))
    u,w,t=A.T
    P=np.column_stack((np.ones(len(u)),A,A*(A-1)/2,u*w,u*t,w*t))
    scarce=((u+t==2)&(w==2))|((u==2)&(w+t==0))|((u==1)&(w==1)&(t==0))|(u+w+t==0)
    witness=P@np.array([1,-1,3,1,2,2,10,-2,6,-5])
    assert min(witness)==0 and max(witness[scarce])==1
    assert witness[-1]==5*m*m-2*m+1
    rows=[]
    for only in ("certificate","all_dark","skip_UU","skip_UW","skip_four"):
        cond=scarce.copy()
        if only=="all_dark":
            cond=(u+t==w)|(t+w==0)
        if only=="skip_UU":
            cond&=~((u==2)&(w+t==0))
        if only=="skip_UW":
            cond&=~((u==1)&(w==1)&(t==0))
        if only=="skip_four":
            cond&=w<2
        for eps in (0.,1.e-5,.0001,.001):
            q=linprog(-P[-1],A_ub=np.vstack((P,-P)),
                b_ub=np.r_[np.where(cond,eps,1.),np.zeros(len(u))],
                bounds=(None,None),method="highs")
            assert q.success
            upper=(comb(m+2,2)+9*comb(m+1,2))*eps
            if only in ("certificate","all_dark"):
                assert -q.fun<=upper+1e-8 and eps*max(witness)<=1
                assert abs(-q.fun-eps*witness[-1])<1e-8
            valid=only in ("certificate","all_dark")
            rows.append(dict(m=m,mode=only,eps=eps,maximum=-q.fun,
                             initial=upper if valid else "",sharp=eps*witness[-1] if valid else ""))
    return rows


def main():
    search()
    info=[]
    net=[]
    lp=[]
    for m,p in [(3,.1),(6,.3),(10,.5)]:
        a,b=run(m,p)
        info+=a
        net+=b
        lp+=table(m)
    save("brightcover-check",info)
    save("brightcover-data",net)
    save("brightcover-lp",lp)
    y,F,w,U,e=device(10)
    save("brightcover-matrix",[dict(j=i,input=w[i],left=U[0,i],right=U[1,i],
                                   x=F[0,i],y=F[1,i]) for i in range(14)])
    p,q=[clicks(.5,.5,.8,.002,f) for f in (0.,.1)]
    save("brightcover-record",[dict(case=i,blank=h[0],left=h[1],right=h[2],both=h[3])
                                  for i,h in enumerate([p,q])])
    mid=(p[3]+q[3])/2
    save("brightcover-test",[dict(n=n,cut=mid,count=int(n*mid)+1,
                             false=binom.sf(int(n*mid),n,p[3]+.001),
                             miss=binom.cdf(int(n*mid),n,q[3]-.001))
                             for n in (200,300,500,1000)])
    save("brightcover-cost",[dict(eps=e,initial=561*e,sharp=481*e,
                                    zero_per_mask=ceil(log(.01/72)/log(1-e)))
                               for e in (1.e-3,1.e-4,1.e-5,1.e-6)])


if __name__=="__main__":
    main()
