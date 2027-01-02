"""Calibration with an independent hidden comparison. Two-state dual and independent search."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,linprog
from scipy.sparse import csr_matrix
name='hiddenbudget'
Z=np.diag([1.,-1.])
I=np.eye(2)
def state(p):return np.array([[1-p,np.sqrt(p*(1-p))],[np.sqrt(p*(1-p)),p]])
def effect(p,sgn,t,zero):
    vals,w=np.linalg.eigh(sgn*state(p)-t*Z)
    # Exact zero-eigenvalue transitions are handled separately.
    u=(vals>0).astype(float)
    if t==0 or (t==abs(1-2*p) and sgn*(1-2*p)>0):
        u[abs(vals)<1e-11]=(float(p<.5) if t==0 else (zero if sgn>0 else 1-zero))
    return (w*u)@w.T
def pair(p,t,zero=0.):
    return np.array([effect(p,s,t,zero) for s in (1,-1)])
def cost(p,C):
    d=p*C[0]+(1-p)*C[1]
    return .5*(1+d[0,0]-d[1,1])
def risk(p,C,secret=False):
    rho=state(p)
    if secret:rho=np.diag(np.diag(rho))
    return p+np.trace(rho@((1-p)*C[1]-p*C[0]))
def sharp(p,e):
    if e==0:return np.array([np.diag([0.,1.])]*2),None
    b=abs(1-2*p)
    if e>=cost(p,pair(p,0))-1e-14:return pair(p,0),0.
    # Parameterize the smooth segments by the angle of each positive eigenvector.
    def err(t):
        d=1-2*p
        def part(s):
            if t<s*d:return .5
            return (1+(s*d-2*t)/np.hypot(s*d-2*t,2*np.sqrt(p*(1-p))))/2
        return p*part(1)+(1-p)*part(-1)-e
    lo=b;hi=max(1.,1/np.sqrt(e))
    if b:
        A=pair(p,b);B=pair(p,b,1.)
        a=cost(p,A);c=cost(p,B)
        if a<=e<=c:return A+(B-A)*((e-a)/(c-a)),b
        if e>c:lo=0.;hi=np.nextafter(b,0.)
    t=brentq(err,lo,hi,xtol=1e-14)
    return pair(p,t),t
def randomrisk(p,e):
    m=min(p,1-p);M=1-m
    return 2*m*M-M*min(2*e,m)-m*min(max(2*e-m,0),M)
def sampled(p,e,secret=False):
    # Generic real effects are mixtures of the zero, identity and rank-one effects.
    t=np.arange(4096)*np.pi/4096
    a=np.r_[0.,1.,np.sin(t)**2];b=np.r_[0.,1.,np.cos(t)**2];z=np.r_[0.,0.,np.sin(t)*np.cos(t)]
    h=(1-p)*a+p*b+(0 if secret else 2*np.sqrt(p*(1-p)))*z
    d=(1+a-b)/2
    w=np.ones_like(a);v=w*0
    r=linprog(np.r_[-p*h,(1-p)*h],A_eq=csr_matrix(np.r_[[np.r_[w,v]],[np.r_[v,w]]]),
         b_eq=[1.,1.],A_ub=csr_matrix(np.r_[p*d,(1-p)*d][None,:]),b_ub=[e],
         options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert r.success,r.message
    return p+r.fun
def study():
    A=[];B=[];C=[]
    for p in [.5,.7,.97,.25]:
        for e in (0.,.0001,.001,.01,.05,.15,.2,.3,.5):
            E,t=sharp(p,e)
            R=risk(p,E)
            L=sampled(p,e)
            S=sampled(p,e,True)
            s=randomrisk(p,e)
            assert abs(L-R)<2.e-6 and abs(S-s)<2.e-6,(p,e,R,L,S,s)
            assert abs(R-risk(1-p,I-E[::-1,::-1,::-1]))<1.e-10
            assert abs(R-risk(1-p,sharp(1-p,e)[0]))<1.e-10
            assert cost(p,E)<=e+1.e-10 and np.linalg.eigvalsh(E).min()>=-1.e-10 and np.linalg.eigvalsh(E).max()<=1+1.e-10
            if p==.5:assert abs(R-.5+np.sqrt(e*(1-e)))<1.e-10
            f=p*E[0]+(1-p)*E[1]
            A.append(dict(p=p,cap=e,dual=t,coherent=R,lp=L,private=s,lp_private=S,used=cost(p,E),
                         first_at_zero=f[0,0],second_at_one=1-f[1,1],first_in_test=np.trace(state(p)@f)))
            for label,U in zip(['x_below','x_above'],E):
                B.append(dict(p=p,cap=e,case=label,E00=U[0,0],E01=U[0,1],E11=U[1,1],
                              prob=np.trace(state(p)@U)))
            C.append(dict(p=p,cap=e,coherent=R,secret_with_fixed_mixer=risk(p,E,True),
                        secret_but_phase_leaks=R,independent=2*p*(1-p),test_label_leaks=0.))
    save(name+'-data',A);save(name+'-settings',B);save(name+'-trials',C)
def chart():
    fig,(a,b)=figure(name,'How much can a small calibration error conceal?',(10.8,4.1))
    e=np.linspace(0,.5,501)
    for ax,p in ((a,.5),(b,.7)):
        r=[risk(p,sharp(p,t)[0]) for t in e]
        u=[randomrisk(p,t) for t in e]
        ax.plot(100*e,100*np.array(u),color=blue,label='private random phase')
        ax.plot(100*e,100*np.array(r),color=orange,label='known phase')
        ax.set(xlabel='Mean endpoint error allowed (%)',ylabel='Least disagreement (%)',
               title=('Balanced source' if p==.5 else '70/30 source'),xlim=(0,50),ylim=(-1,52))
        ax.legend(fontsize=8)
        ax.grid(alpha=.16)
    finish(fig,name)
if __name__=='__main__':study();chart()
