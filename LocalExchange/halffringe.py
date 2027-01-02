"""Nonnegative Hermite calibration with an independent constrained sine search and phase synthesis."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,eval_legendre
from scipy.optimize import linprog
name='halffringe'
def polynomial(x,r):
    u,w=roots_legendre(r)
    L=eval_legendre(r,x)
    y=np.zeros_like(x)
    for t in u:
        s=1-t*t;der=r*eval_legendre(r-1,t)/s
        delta=x-t
        ell=np.where(abs(delta)<1.e-10,1+t*delta/s,L/(np.where(abs(delta)<1.e-10,1.,delta)*der))
        y+=ell**2*(1-x*t)/s**1.5
    return y
def response(t,r):
    return .5+.5*np.sin(t)*polynomial(np.cos(t),r)
def linear(n):
    k=np.arange(1,n+1);u=(1-(-1.)**k)/k
    A=np.sin(np.outer(np.linspace(0,np.pi,8193),k))
    o=linprog(-u,A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(A)),
              bounds=(None,None),method='highs',options={'primal_feasibility_tolerance':1.e-9})
    assert o.success
    return .5+o.fun/(2*np.pi)
def spectral(r,sign):
    # Exact contact angles supply the unit-circle factors. Use the outer off-circle roots.
    d=2*r-1;M=max(256,8*d);t=2*np.pi*np.arange(M)/M
    y=response(sign*t,r)
    F=np.fft.fft(y)/M;A=F[np.arange(-d,d+1)]
    z=np.roots(A[::-1]);u,_=roots_legendre(r)
    on=np.exp(-sign*1j*np.arccos(u))
    outer=z[np.argsort(-abs(z))[:r-1]]
    v=np.poly(np.r_[on,outer])[::-1]
    return v*np.sqrt(.5)/np.linalg.norm(v)
def settings(r):
    v=np.stack([spectral(r,1),spectral(r,-1)],axis=1)
    path=[]
    for _ in range(len(v)-1):
        u=np.array([-v[0,1].conjugate(),v[0,0].conjugate()]);u/=np.linalg.norm(u)
        path.append(u)
        v=v[:-1]+np.diff(v,axis=0)@np.outer(u.conj(),u)
    return np.vstack([v[0]/np.linalg.norm(v[0]),path[::-1]])
def forward(t,C):
    v=np.tile(C[0],(len(t),1));z=np.expm1(1j*t)
    for u in C[1:]:
        v+=(z*(v@u.conj()))[:,None]*u
    assert abs((abs(v)**2).sum(1)-1).max()<1.e-10
    return abs(v[:,0])**2
def study():
    A=[];B=[];S=[];t=(np.arange(8192)+.21)*2*np.pi/8192-np.pi
    for n in [1,2,3,4,5,6,7,8,9,15,31,63,127,255]:
        r=(n+1)//2;u,w=roots_legendre(r);d=2*r-1
        goal=.5-(w/np.sqrt(1-u*u)).sum()/(2*np.pi)
        y=response(t,r)
        cap=max(y.max()-1,-y.min(),0)
        assert cap<1.e-8
        lp=linear(n) if n<=9 else None
        if lp is not None:assert abs(lp-goal)<1.e-4
        c=np.sin(np.pi*np.arange(1,n+2)/(n+2))*np.sqrt(2/(n+2))
        corr=np.correlate(c,c,mode='full')[n+1:]
        # Apply the sign of the phase estimate to the sine-weighted register.
        k=np.arange(1,n+1)
        sine=.5-4/np.pi**2*np.sum(corr[k%2==1]/k[k%2==1]**2)
        assert sine>=goal-1.e-10
        alt=1.02*(y-.5)+.5
        assert alt.max()>1.009
        err=None
        if n<=31 and n%2:
            C=settings(r)
            for h,v in enumerate(C):
                S.append(dict(n=n,step=h,a_real=v[0].real,a_imag=v[0].imag,b_real=v[1].real,b_imag=v[1].imag))
            err=abs(forward(t,C)-y).max()
            assert err<1.e-6
        q,W=roots_legendre(max(96,3*r))
        bias=[]
        for p in [0.,.01,.25,.5,.7,.99,1.]:
            phase=np.pi*(p-(q+1)/2)
            rate=.5*(W@response(phase,r))
            bias.append(rate-p)
            B.append(dict(n=n,p=p,rate=rate,bias=rate-p))
        e=max(abs(max(abs(np.array(bias)))-goal),abs(bias[0]-goal),abs(bias[-1]+goal))
        assert e<1.e-8
        A.append(dict(n=n,r=r,used=d,optimum=goal,scaled=goal*n,LP=lp,filter_error=err,
                      cap_violation=cap,quadrature_check=e,sine=sine,broken_overshoot=alt.max()-1))
    save(name+'-data',A);save(name+'-trials',B);save(name+'-settings',S)
    return A
def draw(R):
    fig,(a,b)=figure(name,'At a half turn, extra visits help in pairs',(10.8,4.1))
    t=np.linspace(-np.pi,np.pi,2001)
    for n,c in [(1,gray),(3,orange),(7,blue)]:
        a.plot(t/np.pi,response(t,(n+1)//2),color=c,label=str(n)+' visit'+('' if n==1 else 's'))
    u,w=roots_legendre(4)
    a.scatter(np.arccos(u)/np.pi,np.ones(4),edgecolors=blue,facecolors='white',zorder=3)
    a.set(xlabel='Signed difference p − x',ylabel='Probability of label 1',title='Optimal responses touch the ceiling')
    n=np.array([r['n'] for r in R])
    b.loglog(n,[100*r['sine'] for r in R],'o--',color=orange,label='sine weights',ms=4)
    b.loglog(n,[100*r['optimum'] for r in R],'o-',color=blue,label='best possible',ms=4)
    b.set(xlabel='Allowed visits',ylabel='Worst absolute bias (percentage points)',title='Uniform hidden launch, any gain')
    for ax in (a,b):ax.legend(fontsize=8);ax.grid(alpha=.16)
    finish(fig,name)
if __name__=='__main__':draw(study())
