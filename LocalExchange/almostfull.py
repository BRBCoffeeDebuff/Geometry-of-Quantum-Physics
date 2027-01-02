"""Interference under an imperfect final transfer. Small errors are measured directly."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
name='almostfull'
T=np.pi/2
k=np.sqrt(2)-1
top=3*np.sqrt(6)/8
def bound(L):
    a=np.minimum(1/np.sqrt(2),k*L**.25+np.sqrt(L))
    return np.minimum(top,2*a*np.sqrt(1-a*a))
def fraction(V,L):
    if V<=bound(L):return 0.
    def fun(p):
        return p+(1-p)*bound(L/(1-p))-V if p<1 else 1-V
    return brentq(fun,0,1)
def pair(w):
    s,m,d=np.eye(3)
    end=w*s+np.sqrt(1-w*w)*d
    e=(s+end)/np.sqrt(2*(1+w))
    z=np.sqrt(2*w/(1+w))*e-np.sqrt((1-w)/(1+w))*m
    a=(s-np.sqrt(w)*z)/np.sqrt(1-w)
    b=(end-np.sqrt(w)*z)/np.sqrt(1-w)
    assert np.linalg.norm(np.stack([a,b,z])@np.stack([a,b,z]).T-np.eye(3))<1.e-10
    return 1j*(np.outer(b,a)-np.outer(a,b))
def observables(n):
    p=np.arange(n+1)
    a=np.diag(np.sqrt(p[1:]*(n+1-p[1:]))/n,1)
    return a+a.T,np.diag(1-p/n)
def read(H,C,M):
    u=np.eye(len(H),dtype=complex)[0]
    x=expm(-1j*T/2*H)@u
    y=expm(-1j*T*H)@u
    V=(x.conj()@C@x).real
    L=(y.conj()@M@y).real
    return V,L,x,y
def run():
    C,M=observables(2)
    rows=[];checks=[];trials=[]
    for w in np.geomspace(1.e-6,.75,46):
        H=pair(w)
        V,L,x,y=read(H,C,M)
        z=solve_ivp(lambda t,a:-1j*H@a,(0,T),np.array([1.,0.,0.],complex),
                    method='DOP853',t_eval=[T/2,T],atol=1.e-14,rtol=1.e-12)
        err=max(np.max(abs(z.y[:,0]-x)),np.max(abs(z.y[:,1]-y)))
        assert z.success and max(err,abs(L-w*w),V-bound(L),abs(y[1]))<1.e-8
        rows.append(dict(w=w,L=L,fringe=V,upper=bound(L),ratio=V/L**.25,
                   square_root_ratio=V/np.sqrt(L),ode_error=err))
    save(name+'-data',rows)
    rng=np.random.default_rng(8610)
    for n in [2,3,8,15]:
        C,M=observables(n)
        for dim in [1,2]:
            c=np.kron(C,np.eye(dim));m=np.kron(M,np.eye(dim))
            nall=len(c)
            for e in [0.,.001,.02,.1,.6]:
                for j in range(4):
                    Z=rng.normal(size=(nall,nall))+1j*rng.normal(size=(nall,nall))
                    Z=Z+Z.conj().T
                    A=np.zeros_like(Z)
                    A[-1,0]=1j;A[0,-1]=-1j
                    H=A+e*Z/np.linalg.norm(Z,2)
                    H/=np.linalg.norm(H,2)
                    V,L,_,_=read(H,c,m)
                    assert abs(V)<=bound(L)+1.e-8
                    checks.append(dict(n=n,tag_dim=dim,strength=e,V=V,L=L,upper=bound(L)))
    C,M=observables(2)
    E=np.diag([np.sqrt(2)]*2,-1)
    V,L,_,_=read(1j*(E-E.T),C,M)
    assert V>.99 and L<1.e-12 and V>bound(L)
    save(name+'-trials',checks)
    for L in [0.,1.e-8,1.e-4,.001,.01,.05]:
        for V in [.5,.8,.95]:
            trials.append(dict(L=L,V=V,min_single=fraction(V,L),upper_multi=bound(L)))
    save(name+'-mix',trials)
    fig,(a,b)=figure(name,'A small final error can hide a much larger halfway fringe',(10.8,4))
    l=np.geomspace(1.e-12,.15,241)
    a.loglog(l,bound(l),color=blue,label='All multiple occupations')
    a.loglog([v['L'] for v in rows],[v['fringe'] for v in rows],color=orange,ls='--',label='Two-particle example')
    a.loglog(l,np.sqrt(l),color=gray,ls=':',label='Square root fails')
    a.legend(fontsize=8)
    a.set(xlabel='Missing final mean fraction',ylabel='Halfway contrast',title='A fourth root is unavoidable')
    for v,c in [(.5,gray),(.8,green),(.95,blue)]:
        b.semilogx(l,[fraction(v,h) for h in l],color=c,label=f'{v:g}')
    b.set(xlabel='Upper limit on missing fraction',ylabel='Required single share of incident mean',
          title='Lower bounds by measured contrast',ylim=(-.04,1.2))
    b.legend(loc='upper center',ncol=3,fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
