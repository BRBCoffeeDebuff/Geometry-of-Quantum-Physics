"""30H. A fixed receiver under unknown dispersion. Units as in 30G."""
from math import pi,sin,cos,sqrt,exp
import numpy as np
from scipy.integrate import quad
from common import save
from bands import readout
from roll import density,root,nodes

SEED=3000801
TOL=1.e-9
TRAIN=(0.,1.,16.,128.)
HOLD=(.003,-37.,249.)
W=.75


def gauss(edges,n):
    a=np.asarray(edges)
    h=np.diff(a)/2
    t,w=np.polynomial.legendre.leggauss(n)
    return ((a[:-1]+h)[:,None]+h[:,None]*t).ravel(),(h[:,None]*w).ravel()


def rate(W):
    return quad(lambda y:2*density(y)*(1-2*y/W)*(1-abs(cos(2*pi*y))),
                0,W/2,points=[.25] if W>=.5 else [],epsabs=1.e-13,epsrel=1.e-13)[0]


def propagate(X,U,phase,mixed=False):
    d=len(X)
    Y=U[:, :d]
    out=np.zeros(3)
    for j in (0,1):
        v=X[:,j]*phase
        if mixed:
            q=abs(Y)**2@abs(v)**2
        else:
            q=abs(Y@v)**2
        out+=np.array([q[d+j],q[d+1-j],q[:d].sum()])/2
    return out


def pair(n,W=W):
    # Integrate y>0 and the entire compatible range of clock-centered totals.
    ys,weights=gauss(sorted(set((0.,min(.25,W/2),W/2))),n)
    cases=[(v,"quadratic",2) for v in TRAIN+HOLD]+[
        (128.,"quartic",4),(16.,"odd",3),(128.,"dephased",2)]
    accum=np.zeros((len(cases),3))
    paired=0.
    for y,w in zip(ys,weights):
        e=np.array([y,-y])
        X=np.sqrt(density(e)/W)[:,None]*np.exp(-2j*pi*np.outer(e,[0,1]))
        U=readout(X,True)
        # At each x in [y,W-y] the two input clocks have energies x-y,x+y.
        for x in (y,W-y,W/2):
            assert np.all((x-e>=-TOL)&(x-e<=W+TOL))
            assert np.max(abs((6+e)+(x-e)-(5+(1+x))))<TOL
        for i,(v,name,power) in enumerate(cases):
            accum[i]+=w*(W-2*y)*propagate(X,U,np.exp(1j*v*e**power),name=="dephased")
        paired+=w*(W-2*y)*np.sum(abs(X[:,0])**2)
    accum[:,2]+=1-paired
    for (v,name,_),(c,l,b) in zip(cases,accum):
        assert abs(c+l+b-1)<TOL
        if name in ("quadratic","quartic"):
            assert abs(c-rate(W))<1.e-6 and l<TOL
        if name=="dephased":
            assert abs(c-l)<TOL
        yield dict(n=n,W=W,phase=name,beta=v,correct=c,wrong=l,blank=b,score=c-l)


def list_reader(X,y):
    # Only promise beta = -8 or +8. A report must be orthogonal to both wrong columns.
    V=np.zeros((2,len(y)),complex)
    for j in (0,1):
        wrong=X[:,1-j,None]*np.exp(1j*np.outer(y*y,[-8.,8.]))
        L,_,_=np.linalg.svd(wrong,full_matrices=True)
        if len(y)>2:
            V[j]=L[:,-1].conj()/sqrt(2)
        assert np.max(abs(V[j]@wrong))<TOL
    assert np.linalg.norm(V,2)<=1+TOL
    return V


def fixed(n):
    z=root()
    a=np.array([0.,.375,.75])
    p=np.array([z,1-2*z,z])
    t,w=nodes(a,1.,n)
    cases=TRAIN+HOLD+(-8.,8.)
    results=np.zeros((2,len(cases),3))
    for x,m in zip(t,w):
        y=x-a
        X=np.sqrt(p*density(y))[:,None]*np.exp(-2j*pi*np.outer(y,[0,1]))
        U=readout(X,True)
        V=list_reader(X,y)
        for i,beta in enumerate(cases):
            phase=np.exp(1j*beta*y*y)
            results[0,i]+=m*propagate(X,U,phase)
            accepted=abs(V@(X*phase[:,None]))**2/2
            correct=np.trace(accepted)
            results[1,i]+=m*np.array([correct,accepted.sum()-correct,
                                      np.sum(abs(X[:,0])**2)-accepted.sum()])
    for reader,g in zip(("known_zero","two_values"),results):
        for v,(c,l,b) in zip(cases,g):
            assert abs(c+l+b-1)<TOL and min(c,l,b)>-TOL
            if (reader=="two_values" and abs(v)==8) or (reader=="known_zero" and v==0):
                assert l<TOL
            yield dict(n=n,reader=reader,beta=v,correct=c,wrong=l,blank=b,score=c-l)


def ensemble(n,levels=3):
    # Direct trace-norm calculation for the 30G preparation. Mix over the two uniform draws.
    L=128.
    u=root()
    a=np.linspace(0,.75,levels)
    p=np.array([u,1-2*u,u]) if levels==3 else np.ones(levels)/levels
    x,w=gauss(np.linspace(-1,1+W,12),n)
    y=x[:,None]-a
    amp=np.sqrt(p*density(y))
    rho=amp[:,:,None]*amp[:,None,:]*np.sinc(L*(y[:,:,None]**2-y[:,None,:]**2)/pi)**2
    diff=rho*(1-np.exp(-2j*pi*(y[:,:,None]-y[:,None,:])))
    value=.5*abs(np.linalg.eigvalsh(diff)).sum(axis=1)
    assert abs(w@np.trace(rho,axis1=1,axis2=2)-1)<TOL
    return dict(order=n,max_score=w@value)


def ceiling(L=128.):
    u,v=[pi*abs(sin(pi*d))/(L*d) for d in (.375,.75)]
    cap=(v/2+sqrt((v/2)**2+2*u*u))/2
    M=np.array([[0,u,v],[u,0,u],[v,u,0]])/2
    assert abs(np.linalg.eigvalsh(M)[-1]-cap)<TOL
    return cap


def trial():
    n,k=16000,1280
    p,q=ceiling()+.005,rate(W)-.005
    assert p<k/n<q
    size=exp(-(k-n*p)**2/(2*n))
    miss=exp(-(n*q-k+1)**2/(2*n))
    assert size<.01 and miss<.05
    rng=np.random.default_rng(SEED)
    # A saturated score envelope and a comparison with some wrong labels.
    for name,c,l in (("null_envelope",(1+p)/2,(1-p)/2),("design",rate(W)-.0025,.0025)):
        counts=rng.multinomial(n,[c,l,1-c-l],size=50000)
        yield dict(case=name,n=n,cutoff=k,cap=ceiling(),paired=rate(W),bias=.005,
                   size_upper=size,power_lower=1-miss,example_correct=c,example_wrong=l,
                   replications=len(counts),example_reject=np.mean(counts[:,0]-counts[:,1]>=k))


if __name__=="__main__":
    save("chirp-data",[r for n in (16,32,64,128) for r in pair(n)])
    save("chirp-control",[r for n in (32,64,128,256) for r in fixed(n)])
    values=[ensemble(n) for n in (16,32,64,128,256,512,1024)]
    assert max(t["max_score"] for t in values)<ceiling()+TOL
    assert abs(values[-1]["max_score"]-values[-2]["max_score"])<1.e-6
    save("chirp-bound",values)
    save("chirp-cost",list(trial()))
    save("chirp-sites",[dict(levels=k,**ensemble(n,k)) for k in (2,4,5,8,12)
                        for n in (256,512,1024)])
