"""Reachable pre-loss states with two amplified quiet tests and a weak pair."""
from math import comb, exp, factorial, sqrt, log, ceil
import numpy as np
from scipy.stats import poisson
from common import save
from latent import herald, thermal_response

P=.36


def parameters(a,G):
    miss=1-a
    tau=((G-1/G)/(G+1/G))**2
    den=1-tau*miss**2
    return (1-tau)/den,miss*(1-tau)/den,(tau-miss**2)/den


def elem(b,c,u,n):
    return (1-u)/(1-b*u)*((b+c*u)/(1-b*u))**n


def effects(a,G,lam,N,dark=0):
    scale,b,c=parameters(a,G)
    k=np.arange(N+1)
    rate=1-(1-dark)*(1-herald(lam,a))
    single=(elem(b,c,lam,k)-(1-rate)*elem(b,c,(1-a)*lam,k))/rate
    return single,b**k,rate*scale**2


def check():
    tab=[]
    for a in (.1,.5,.9,1.):
        for G in (1.,2.,4.,8.,16.,32.,64.,128.):
            scale,b,c=parameters(a,G)
            n=48
            K=np.zeros((n,n))
            K[0,0]=1
            for i in range(n):
                for j in range(n):
                    if i: K[i,j]+=b*K[i-1,j]
                    if j: K[i,j]+=b*K[i,j-1]
                    if i*j: K[i,j]+=c*K[i-1,j-1]
            assert max(abs(K[:,0]-b**np.arange(n)))<1e-12
            assert K.min()>-1e-12 and K.max()<1+1e-12
            er=np.max(abs(K[:,1]-np.eye(n)[1]))
            bound=max(b,abs(1-c-2*b*b),2*b+b**3) if b<=.5 and c>=0 else 1.
            assert er<=bound+1e-12
            for lam in (.1,.01,.001):
                k=np.arange(n)
                aux=(1-lam)*lam**k*(1-(1-a)**k)/herald(lam,a)
                single,vac,w=effects(a,G,lam,n-1)
                assert np.max(abs(single-K@aux))<1e-11
                assert np.max(abs(scale*elem(b,c,lam,k[:3])-thermal_response(lam,a,G)))<1e-12
                tab.append(dict(a=a,gain=G,lam=lam,scale=scale,b=b,c=c,ideal_single_error_48=er,
                                actual_error_48=np.max(abs(single-np.eye(n)[1])),
                                bound=min(1.,bound+1-aux[1]),zero_error=b,raw_factor=w))
    save("prepare-kernel",tab)


def paths(N,sign):
    # First send the reference into port two. Then add each idler excitation,
    # retaining the remote number and all outgoing occupations with total <=N.
    beta=-sign*1j*sqrt(P)
    k,j=np.triu_indices(N+1)
    j=j-k
    A=np.zeros((N+1,len(k)),complex)
    f=np.array([sqrt(factorial(n)) for n in range(N+1)])
    v=exp(-P/4)*(beta/sqrt(2))**np.arange(N+1)/f
    wave=np.outer(v,v*(-1.)**np.arange(N+1))
    for n in range(N+1):
        A[n]=sqrt((1-P)*P**n)*wave[k,j]
        tmp=np.zeros_like(wave)
        m=np.sqrt(np.arange(1,N+1)/(2*(n+1)))
        tmp[1:,:]+=wave[:-1,:]*m[:,None]
        tmp[:,1:]+=wave[:,:-1]*m[None,:]
        wave=tmp
    # Check low sectors by a direct sum of binomial assignments.
    for index,(x,y) in enumerate(zip(k,j)):
        if x+y>10: continue
        for n in range(x+y+1):
            r=int(x+y-n)
            coeff=sum(comb(n,l)*comb(r,x-l)*(-1)**(r-x+l)
                      for l in range(max(0,x-r),min(x,n)+1))
            q=(sqrt((1-P)*P**n)*exp(-P/2)*beta**r/f[r]
               *f[x]*f[y]/(f[n]*f[r])*coeff/2**((x+y)/2))
            assert abs(A[n,index]-q)<1e-12,(n,x,y,A[n,index],q)
    omitted=P**(N+1)+sum((1-P)*P**n*poisson.sf(N-n,P) for n in range(N+1))
    assert abs(np.vdot(A,A).real+omitted-1)<1e-11
    return A,k,j,omitted


def output(R,a):
    # Exact loss Kraus amplitudes in the retained mode, within the joint cutoff.
    out=np.zeros_like(R)
    N=len(R)-1
    for j in range(N+1):
        f=np.array([sqrt(comb(n,j)*(1-a)**j*a**(n-j)) for n in range(j,N+1)])
        out[:N+1-j,:N+1-j]+=R[j:,j:]*np.outer(f,f)
    assert abs(np.trace(out)-np.trace(R))<1e-12
    return out


def result(path,a,G,lam,sign,dark=0.,ideal=False):
    A,k,j,omitted=path
    N=len(A)-1
    e,v,factor=effects(a,G,lam,N,dark)
    if ideal:
        e,v,factor=np.eye(N+1)[1],np.eye(N+1)[0],1.
    R=(A*(e[k]*v[j]))@A.conj().T
    prob=np.trace(R).real
    target=np.zeros(N+1,complex)
    target[:2]=[1/sqrt(2),sign*1j/sqrt(2)]
    s=R/prob
    rho=output(s,a)
    z=.5j
    coeff=np.array([exp(-.125)*z**n/sqrt(factorial(n)) for n in range(N+1)])
    def ex(mat,w):
        return np.vdot(w,mat@w).real
    return dict(a=a,gain=G,lam=lam,sign=sign,dark=dark,ideal=int(ideal),
                pre_loss_overlap=ex(s,target),measured_overlap=ex(rho,target),
                normalized_acceptance=prob,success=prob*factor,quiet_given=ex(rho,coeff),
                event=prob*factor*ex(rho,coeff),phase_scrambled=prob*factor*ex(np.diag(np.diag(rho)),coeff),
                p_bound=omitted*factor,fidelity_tolerance=omitted/prob)


def runs():
    data,cut,ideal=[],[],[]
    for sign in (1,-1):
        for n in (8,16,24,36,48):
            path=paths(n,sign)
            cut.append(dict(cut=n,**result(path,.5,4.,.1,sign)))
        assert cut[-1]["fidelity_tolerance"]<1e-12
        for a in (.5,.85,1.):
            ref=result(path,a,4.,.1,sign,ideal=True)
            assert abs(ref["success"]-P*(1-P)*exp(-P))<1e-12
            assert abs(ref["pre_loss_overlap"]-1)<1e-12
            assert abs(ref["quiet_given"]-exp(-.25)*((2-a)/2+a/8+sign*sqrt(a)/2))<1e-12
            ideal.append(ref)
            for G in (2.,4.,8.,16.,32.,64.,128.):
                for lam in (.1,.01,.001):
                    row=result(path,a,G,lam,sign)
                    data.append(row)
                    if a==.5 and sign==1:
                        data.append(result(path,a,G,lam,sign,dark=.001))
    save("prepare-data",data)
    save("prepare-cut",cut)
    save("prepare-ideal",ideal)
    hi,lo=[r["event"] for r in data if r["gain"]==4 and r["lam"]==.1 and r["a"]==.5 and not r["dark"]]
    cut=(hi+lo)/2
    bias=(hi-lo)*.01
    def kl(p,q):
        return p*log(p/q)+(1-p)*log((1-p)/(1-q))
    cost=ceil(log(100)/min(kl(cut,hi-bias),kl(cut,lo+bias)))
    save("prepare-test",[dict(plus=hi,minus=lo,gap=hi-lo,midpoint=cut,bias=bias,
                              directional_risk=.01,launches=cost)])


if __name__=="__main__":
    check()
    runs()
