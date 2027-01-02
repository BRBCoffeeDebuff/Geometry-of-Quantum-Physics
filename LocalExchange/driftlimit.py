"""First loss of optimality at fixed maximum total exposure. Deterministic checks."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import brentq,linprog
from scipy.integrate import quad
from scipy.special import roots_legendre
from numpy.polynomial.chebyshev import chebroots
name='driftlimit'
pi=np.pi

def weights(L,k=1):
    b=(k+.5)*pi
    # sin(t-b) has the same removable zero as the denominator.
    return quad(lambda t:2*t*(-1.)**k*np.sinc((t-b)/pi)/(b+t),0,L,epsabs=2e-14)[0]
def freq(n):
    return np.arange(1,n+1)/n
def area(L,n):
    x=freq(n)
    return 2*np.sin(L*x/2)**2/x
def cardinal(n,k=1):
    a=(-1.)**k*2/n*np.sin((k+.5)*pi*freq(n))
    a[-1]*=.5
    return a
def mass(L,n):
    return cardinal(n)@area(L,n)
def drift(L):return .5-np.sin(L/2)**2/L if L else .5
def lp(L,n):
    # Independent relaxed sampled constraints, followed by the stationary points.
    angle=np.linspace(0,pi,8193)
    m=np.arange(1,n+1)
    U=np.sin(np.outer(angle,m))
    x,w=roots_legendre(80)
    obj=w@np.sin(np.outer(L*(1+x)/2,m/n))/4
    r=linprog(-obj,A_ub=np.r_[U,-U],b_ub=np.ones(2*len(U)),bounds=(None,None),
              options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-10})
    assert r.success,r.message
    return .5+r.fun,peak(r.x),r.x
def peak(v):
    m=np.arange(1,len(v)+1)
    q=chebroots(np.r_[0,m*v])
    w=np.arccos(np.clip(q.real[abs(q.imag)<1.e-8],-1,1))
    return np.max(abs(np.sin(np.outer(w,m))@v),initial=0)
def construct(L,n):
    v=cardinal(n);j=area(L,n);b=mass(L,n)
    assert b<0
    c=pi*pi/16
    h=min(.25,-b/(2*c*j[-1]))
    z=-h*v;z[-1]+=1
    p=peak(z)
    d=z/(1+c*h*h)
    x,w=roots_legendre(128)
    e=.5-w@np.sin(np.outer(L*(1+x)/2,freq(n)))@d/4
    assert abs(e-(.5-j@d/(2*L)))<1.e-12 and e<drift(L)
    assert p>1.+1.e-12 and peak(d)<=1.+1.e-12
    return dict(exposure=L,visits=n,weight=b,increment=h,raw_peak=p,scaled_peak=peak(d),
                bias=e,drift=drift(L),gain=drift(L)-e)
def study():
    q=brentq(lambda z:np.tan(z/2)-z,2,2.6)
    root=brentq(weights,pi/2,q,xtol=1e-14)
    assert abs(quad(lambda s:np.sin(1.5*pi*s)*(1-np.cos(s*root))/s,0,1)[0])<1.e-13
    R=[];A=[];B=[]
    for n in [2,3,4,5,8,16,32,64,128,256,512,1024,2048]:
        t=brentq(lambda z:mass(z,n),pi/2,q,xtol=1.e-14)
        R.append(dict(visits=n,zero=t,limit=root,excess=t-root,at_threshold=mass(root,n),at_one_best=mass(q,n)))
    assert abs(R[0]['zero']-4*np.arccos(2**(-.25)))<1e-12
    for L in [0.,1.,pi/2,2.,2.25,root,2.275,2.28,R[0]['zero'],q,2.6,pi]:
        for n in [2,4,8,12]:
            val,cap,v=lp(L,n)
            safe=.5-(.5-val)/max(1,cap)
            if L<=root:assert abs(drift(L)-val)<1e-5
            A.append(dict(exposure=L,visits=n,bias_drift=drift(L),LP=val,LP_peak=cap,
                        normalized_LP=safe,advantage=drift(L)-safe,weight=weights(L),
                        first_discrete=mass(L,n),second_continuous=weights(L,2)))
    for L,n in [(2.275,8),(2.28,4),(2.28,8),(q,2),(q,8),(2.6,8),(pi,8)]:
        B.append(construct(L,n))
    save(name+'-data',R);save(name+'-trials',A);save(name+'-control',B)
    return root,q,R
def chart(root,q,R):
    fig,(a,b)=figure(name,'When does it first pay to interrupt a phase drift?',(11.3,4.0))
    t=np.linspace(2.205,2.36,300)
    a.axhline(0,color=gray,lw=.7)
    for k,c in [(2,orange),(4,green)]:
        a.plot(t,[mass(z,k) for z in t],color=c,label=f'{k} visits')
    a.plot(t,[weights(z) for z in t],color=blue,label='arbitrary subdivisions')
    a.axvline(root,color=gray,ls=':',lw=1)
    a.set(title='Negative weight gives a better control',xlabel='Total phase exposure',ylabel='Signed weight at the second extremum')
    a.legend(fontsize=8)
    y=np.linspace(1.2,2.9,550)
    b.plot(y,[100*drift(z) for z in y],color=orange,label='uninterrupted, full time')
    b.plot(y[y<=root],[100*drift(z) for z in y[y<=root]],color=blue,lw=3,label='optimal against all subdivisions')
    b.axvline(root,ls=':',color=blue,ymax=.82)
    b.axvline(q,ls='--',color=gray,ymax=.82)
    b.annotate('End of optimality\n2.27145',xy=(root,100*drift(root)),xytext=(1.82,17.25),
               arrowprops={'arrowstyle':'->','color':blue},color=blue,fontsize=9)
    b.annotate('Best single drift\n2.33112',xy=(q,100*drift(q)),xytext=(2.43,18.5),
               arrowprops={'arrowstyle':'->','color':gray},fontsize=9)
    b.set(xlabel='Total phase exposure',ylabel='Worst bias (percentage points)',title='The single drift is still improving at the cutoff')
    b.legend(fontsize=8,loc='upper right')
    for ax in [a,b]:ax.grid(alpha=.16)
    finish(fig,name)
if __name__=='__main__':chart(*study())
