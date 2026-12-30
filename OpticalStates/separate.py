"""45S. Independent phase averaging, discrete choices and a common-phase control."""
from math import exp,sqrt,log2,ceil,pi
from itertools import product
import numpy as np
from scipy.stats import poisson
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import save


def vertices(mu,J):
    f,h=(poisson.sf(np.arange(-1,J),x) for x in (mu,mu/2))
    return [(float((f[i]+f[j])/2),float(h[i]*h[j]),i,j)
            for i in range(J+1) for j in range(i,J+1)]


def solution(mu,r=.8):
    # Find a candidate hull edge, then certify it by the exact tail best-response cutoff.
    for J in (16,32,64,128):
        hull=[]
        for v in sorted(vertices(mu,J)):
            if hull and hull[-1][0]==v[0]:
                continue
            while len(hull)>1:
                (x,y,*_),(z,t,*_)=hull[-2:]
                if (v[1]-t)*(z-x)>(t-y)*(v[0]-z):
                    break
                hull.pop()
            hull.append(v)
        j=next(j for j,v in enumerate(hull) if v[0]>=r)
        if j==0:
            continue
        L,R=hull[j-1:j+1]
        k=(R[0]-L[0])/(R[1]-L[1])
        last=max(0,ceil(log2(2*k)+mu*log2(exp(1))/2))
        if last>J:
            continue
        b=L[0]-k*L[1]
        assert max(x-k*y for x,y,*_ in vertices(mu,last))<=b+1.e-10
        w=(r-L[0])/(R[0]-L[0])
        return L,R,w,k,b,last,(1-w)*L[1]+w*R[1]
    raise ValueError("Need more thresholds")


def responses(mu,n):
    # Exact observation with all photon numbers >= n grouped into one outcome.
    return [np.r_[poisson.pmf(np.arange(n),m),poisson.sf(n-1,m)] for m in (mu,mu/2)]


def program(mu,n,r):
    f,h=responses(mu,n)
    d=len(f)
    # Nonsignalling binary responses a_i,b_j and joint events c_ij.
    # Only c_ij >= a_i+b_j-1 and c_ij >= 0 needed for minimization.
    u=np.arange(d*d)
    M=coo_matrix((np.r_[np.ones(2*len(u)),-np.ones(len(u))],
                  (np.tile(u,3),np.r_[u//d,d+u%d,2*d+u])),shape=(len(u),d*d+2*d))
    ans=linprog(np.r_[np.zeros(2*d),np.outer(h,h).ravel()],A_ub=M,b_ub=np.ones(d*d),
                A_eq=np.r_[f,f,np.zeros(d*d)][None,:],b_eq=[2*r],bounds=(0,1),
                method="highs",options={"dual_feasibility_tolerance":1.e-10,
                                        "primal_feasibility_tolerance":1.e-10})
    assert ans.success
    a,b,c=ans.x[:d],ans.x[d:2*d],ans.x[2*d:].reshape((d,d))
    assert abs(np.maximum(0,a[:,None]+b-1).dot(h)@h-ans.fun)<1.e-8
    return ans.fun


def run():
    out=[]
    compare=[]
    for mu in (1.,1.7,3.,3.79,3.8,3.81,4.4,6.,10.):
        L,R,w,k,b,last,c=solution(mu)
        out.append(dict(mu=mu,low1=L[2],low2=L[3],high1=R[2],high2=R[3],weight=w,
                        slope=k,intercept=b,last=last,minimum=c))
        for n in (2,4,8,16,32):
            lp=program(mu,n,.8)
            enum=""
            if n<=4:
                f,h=responses(mu,n)
                bits=np.array(list(product([0.,1.],repeat=len(f))))
                full,half=bits@f,bits@h
                enum=np.max((full[:,None]+full)/2-k*np.outer(half,half))
                assert enum<=b+1.e-9
            assert lp>=c-1.e-8
            if n>=last:
                assert abs(lp-c)<1.e-8
            compare.append(dict(mu=mu,n=n,lp=lp,gap=lp-c,slope=k,all_policies=enum))
    save("separate-data",out)
    save("separate-lp",compare)
    L,R,w,k,b,last,c=solution(3.8)
    assert L[2:]==(1,4) and R[2:]==(2,3)
    fp,hp=(poisson.sf(np.arange(-1,4),z) for z in (3.81,3.79/2))
    cells=[]
    for r,y,i,j in vertices(3.8,4):
        cells.append(dict(i=i,j=j,r=r,c=y,score=r-k*y,slack=b-r+k*y,
                          robust_bound=(fp[i]+fp[j])/2-hp[i]*hp[j]))
    assert max(t["robust_bound"] for t in cells)<.647468
    save("separate-vertices",cells)


def record():
    mu=3.8
    L,R,w,*_=solution(mu)
    out=[]
    for x in (1.,.5,0.):
        for kind in ("best","one","pairs","laser"):
            if kind=="best":
                probs=np.zeros(4)
                for coeff,pt in ((1-w,L),(w,R)):
                    i,j=pt[2:]
                    for a,b in ((i,j),(j,i)):
                        l,r=poisson.sf(a-1,mu*x),poisson.sf(b-1,mu*(1-x))
                        probs+=.5*coeff*np.array([(1-l)*(1-r),l*(1-r),(1-l)*r,l*r])
            else:
                def off(u):
                    if kind=="laser":
                        return exp(-.8*u*mu)
                    return (1-.8*u)*(1-(.008 if kind=="pairs" else 0)*u)
                a,b=(1-.0002)*off(x),(1-.0002)*off(1-x)
                c=(1-.0002)**2*off(1)
                probs=[c,b-c,a-c,1+c-a-b]
            assert abs(sum(probs)-1)<1.e-12 and min(probs)>-1.e-12
            out.append(dict(case=kind,x=x,blank=probs[0],left=probs[1],right=probs[2],both=probs[3]))
    save("separate-record",out)


def common_phase():
    mu=3.8
    L,R,w,k,b,_,c=solution(mu)
    out=[]
    for u,v in [(0.,0.),(.01,.0055),(.015,.008)]:
        r,y=R[:2]
        joint=[]
        avg=[]
        for j,t,sign in ((2,u,1),(3,v,-1)):
            hi,lo=poisson.pmf([j,j-1],mu)
            r+=.5*t*(lo-hi)
            hi,lo=poisson.pmf([j,j-1],mu/2)
            avg.append(poisson.sf(j-1,mu/2)+t*(lo-hi))
            joint.append(avg[-1]+sign*2*sqrt(t*(1-t)*lo*hi)*np.cos(2*pi*np.arange(32)/32))
        for kind,coin in [("common",np.mean(joint[0]*joint[1])),("private",np.prod(avg))]:
            t=(.8-L[0])/(r-L[0])
            value=(1-t)*L[1]+t*coin
            out.append(dict(case=kind,u=u,v=v,weight=t,r=.8,minimum_private=c,both=value,
                            improvement=c-value))
    assert out[-2]["improvement"]>1.e-5 and out[-1]["improvement"]<0
    save("separate-common",out)


def phase():
    out=[]
    for M in (4,8,12,16,18,20,24):
        delta=[]
        for m in (3.81,1.905):
            pm=poisson.pmf(np.arange(64),m)
            bound=sqrt(2*poisson.sf(M-1,m))
            rho=np.zeros((64,64),complex)
            for angle in np.arange(M)*2*pi/M:
                v=np.sqrt(pm)*np.exp(1j*np.arange(64)*angle)
                rho+=np.outer(v,v.conj())/M
            distance=.5*sum(abs(np.linalg.eigvalsh(rho-np.diag(pm))))
            assert distance<bound+1.e-11
            delta.append(bound)
            out.append(dict(phases=M,mean=m,trace64=distance,bound=bound,tail64=poisson.sf(63,m)))
        if M==18:
            assert delta[0]+2*delta[1]<.000502
    save("separate-phase",out)
    save("separate-test",[dict(n=n,total=3*n,cut=.7235,
           size=exp(-2*n*(.7235-.649-.004)**2/1.5),
           miss=exp(-2*n*(.79827-.004-.7235)**2/1.5)) for n in (600,650,700,750)])


if __name__=="__main__":
    from separate_exact import check
    check()
    run()
    record()
    common_phase()
    phase()
