"""65O. Switch the analyzer on a fixed causal column. Integrate group coherences."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad_vec
rng=np.random.default_rng(65015)
pi=np.pi
I=np.eye(2,dtype=complex)
X=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
Y=np.array([[1,1j],[1,-1j]],complex)/np.sqrt(2)


def power(a,r):
    d,v=np.linalg.eigh(a)
    assert d.min()>-1.e-10
    return (v*np.maximum(0,d)**r)@v.conj().T


def transform(a,b):
    root=power(a,.5)
    u=power(a,-.5)
    r=u@power(root@b@root,.5)@u
    assert abs(r@a@r-b).max()<1.e-9
    return r,(a@r+r@a)/2


def match(a,b):
    r,m=transform(a,b)
    d,v=np.linalg.eigh(r)
    if np.linalg.eigvalsh(m)[0]<-1.e-10:
        return None
    amplitudes=v.conj().T@power(m,.5)
    def F(z):
        exponent=.5+1j*np.log(complex(z))/pi
        return v@(d[:,None]**exponent*amplitudes)
    return F


def spectral(a,b):
    # Give the two halves constant matrices. This need not optimize a bin average.
    s=power(a,.5)
    v=power(a,-.5)
    d,u=np.linalg.eigh(v@b@v)
    def F(z):
        return (s@u)*d**(.5+1j*np.log(complex(z))/(2*pi))
    return F


def test(F):
    # t = log of the absolute detuning. Each half has density sech(t)/pi.
    halves=[]
    for sign in [-1,1]:
        def f(t):
            h=F(sign*np.exp(t))
            y=h@h.conj().T
            assert abs(y.trace()-1)<1.e-9
            return y/(pi*np.cosh(t))
        s,err=quad_vec(f,-35.,35.,epsabs=1.e-11,epsrel=1.e-11)
        halves.append(s)
    return *halves,np.linalg.norm(F(1j))**2


def readings(a,b,u):
    l,h=[(u@x@u.conj().T)[0,0].real for x in [a,b]]
    return l,h,np.sqrt(l*h)+np.sqrt((1-l)*(1-h))


def low(l,h,e=.013):
    a,b=sorted([l,h])
    u=max(0.,a-e)
    v=min(1.,b+e)
    return np.sqrt(u*v)+np.sqrt((1-u)*(1-v))


def pair(r):
    return np.array([[.2,r],[r,.8]],complex),np.array([[.8,r],[r,.2]],complex)


rows=[]
trials=[]
for c in [0.,.24,.32,.38,None]:
    a,b=(I/2,I/2) if c is None else pair(c)
    r,m=transform(a,b)
    d=np.linalg.eigvalsh(m)[0]
    root=m.trace().real
    for case,func in [('saturate',match),('constant profiles',spectral)]:
        f=func(a,b)
        if f is None:
            assert c==.38
            continue
        x,y,C=test(f)
        err=max(abs(x-a).max(),abs(y-b).max())
        assert err<1.e-7 and C<=root+1.e-9
        if case=='saturate':
            assert abs(C-root)<1.e-9
        for label,u in [('direct',I),('balanced',X),('quarter',Y)]:
            l,h,upper=readings(x,y,u)
            assert upper>=C-1.e-8
            rows.append(dict(coherence='flat' if c is None else c,device=case,basis=label,
                             negative=l,positive=h,ceiling=upper,min_eigen=d,
                             early=C,integration_error=err))
        if (case=='saturate' and c in [.24,None]) or c==.38:
            probs=[*readings(x,y,I)[:2],*readings(x,y,X)[:2],C]
            l,h,k,j,early=rng.binomial(100000,np.clip(probs,0,1))/100000
            t0,t1=low(l,h),low(k,j)
            trials.append(dict(coherence='flat' if c is None else c,direct_low=l,direct_high=h,
                               mixed_low=k,mixed_high=j,early=early,direct_floor=t0,mixed_floor=t1,
                               reject=int(early+.013<max(t0,t1))))
            assert (early+.013<max(t0,t1))==(c is not None)
save('whichbasis-data',rows)
save('whichbasis-trials',trials)
# Additional tests with no preferred symmetry, including complex cross terms.
random=[]
for i in range(40):
    inputs=[]
    for j in range(2):
        v=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        h=v@v.conj().T+.025*I
        inputs.append(h/h.trace())
    a,b=inputs
    r,m=transform(a,b)
    f=match(a,b)
    ok=f is not None
    if not ok:
        f=spectral(a,b)
    x,y,C=test(f)
    err=max(abs(x-a).max(),abs(y-b).max())
    _,u=np.linalg.eigh(r)
    bound=readings(a,b,u.conj().T)[2]
    assert err<1.e-7 and C<=bound+1.e-8
    assert abs(bound-m.trace())<1.e-8
    random.append(dict(index=i,minimum=np.linalg.eigvalsh(m)[0],match=int(ok),error=err,
                       ceiling=bound,early=C))
save('whichbasis-random',random)
fig,(a,b)=figure('whichbasis','Changing the analyzer changes the inferred limit, not the arrival')
ang=np.linspace(0,pi/2,201)
l,h=pair(.24)
weights=[]
for theta in ang:
    u=np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
    weights.append(readings(l,h,u)[2])
a.plot(ang*180/pi,weights,c=blue,lw=2,label='Inferred ceiling')
a.axhline(.8,c=green,ls='--',label='Fixed early fraction')
a.set(xlabel='Analyzer rotation (degrees)',ylabel='Fraction out by cutoff',ylim=(.74,1.04))
a.legend(fontsize=8,loc='upper left')
v=np.linspace(0,.399,200)
b.plot(v,.4-1.25*v,c=blue,lw=2)
b.axhline(0,c=gray,lw=1)
b.axvspan(.32,.4,color=orange,alpha=.15)
b.text(.356,.13,'Cannot\nattain',ha='center',color=orange,fontsize=9)
b.set(xlabel='Measured cross term on each half',ylabel='Smallest required eigenvalue',xlim=(0,.4))
finish(fig,'whichbasis')
