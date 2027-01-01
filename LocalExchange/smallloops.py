"""Square returns and finite rectangles on an interval with and without a cut."""
from common import np,save,figure,finish,blue,orange,green,gray
from functools import lru_cache
import mpmath as mp
name='smallloops'
rng=np.random.default_rng(72018)
mp.mp.dps=62
def bump(u):
    return mp.exp(-1/(u*(1-u))) if 0<u<1 else mp.mpf(0)
norm=mp.quad(bump,[0,.5,1])
@lru_cache(None)
def edge(s,kind):
    z=mp.mpf(abs(s))
    if kind=='flat':
        return z
    if kind=='packet':
        return max(0,min(1,4*(z-mp.mpf(3)/8)))
    if z>.5:
        return 1-edge(float(1-z),kind)
    return mp.quad(bump,[0,z])/norm
def simulate(n,s,t,kind,space,drive=None):
    # One column for the direct calculation. Every Fourier carrier gives
    # the same answer because the coordinate motion cancels in the loop.
    circle=(space=='circle')
    x=(np.arange(n) + .5)/n if circle else (np.arange(3*n)+.5)/n-1
    g=(x>0)&(x<1)
    w=np.zeros(len(x))
    if kind=='bump':
        w[g]=np.exp(-1/(x[g]*(1-x[g])))
    if kind=='flat':
        w[g]=1
    if kind=='packet':
        w[(x>3/8)&(x<5/8)]=1
    v=np.sqrt(w/w.sum())*np.exp(6j*np.pi*x)
    def translate(vec,d):
        steps=round(n*d)
        assert abs(n*d-steps)<1.e-9
        return np.roll(vec,-steps)
    def ramp(vec,b):
        return vec*np.exp(-1j*b*x)
    def B(vec,b):
        if drive=='commuting':
            return translate(vec,b)
        if drive=='cubic':
            b=b+b**3
        return ramp(vec,b)
    out=translate(B(translate(B(v,-t),-s),t),s)
    assert abs(np.linalg.norm(out)-1)<1.e-12
    overlap=np.vdot(v,out)
    p=np.linalg.norm(out-np.exp(-1j*s*t)*v)**2/4
    return p,overlap
squares=[(2.**-j,2.**-j) for j in range(1,7)]
rectangles=[(.25,2*np.pi),(.5,np.pi),(.75,2*np.pi/3)]
rows=[]
checks=[]
for n in [256,1024,4096]:
    for s,t in squares+rectangles:
        for u,v in [(s,t),(-s,t),(s,-t),(-s,-t)]:
            for kind in ['bump','flat','packet']:
                for space in ['circle','line']:
                    z=float(edge(u,kind)) if space=='circle' else 0.
                    ref=np.exp(-1j*u*v)*(1-z+z*np.exp(1j*np.sign(u)*v))
                    prob=0. if abs(v)==2*np.pi else z*np.sin(v/2)**2
                    p,amp=simulate(n,u,v,kind,space)
                    err=abs(p-prob)
                    if n==4096:
                        assert max(err,abs(amp-ref))<1.e-6
                    rows.append(dict(n=n,s=u,t=v,density=kind,space=space,
                      integrated=prob,dark=p,diff=err,vector_mean_error=abs(amp-ref)))
    # A finer grid in x is independent of the number of launches.
    for drive in ['cubic','commuting']:
        for s,t in [(.5,.5),(.25,.5)]:
            p,amp=simulate(n,s,t,'bump','line',drive)
            expected=np.sin(s*t**3/2)**2 if drive=='cubic' else np.sin(s*t/2)**2
            assert abs(p-expected)<1.e-13
            checks.append(dict(n=n,case=drive,s=s,t=t,dark=p,expected=expected))
    # Circle with period 1/64 and phase coordinate x measured in turns.
    # Every sampled translation is an identity, including the largest one.
    for s,t in squares+[(1/128,np.pi)]:
        p,amp=simulate(n,64*s,t,'flat','circle')
        p0=.5*(1-amp.real)
        target=0 if s>=1/64 else .5
        assert abs(p0-target)<1.e-12
        checks.append(dict(n=n,case='short_circle_zero_reference',s=s,t=t,
                     dark=p0,expected=target))
save(name+'-grid',rows)
save(name+'-controls',checks)
data=[]
for s,t in squares:
    z=edge(s,'bump')
    p=z*mp.sin(t/2)**2
    assert z<=s*mp.exp(-1/mp.mpf(s))/norm
    data.append(dict(side=s,mass=float(z),dark=float(p),norm_error=float(2*mp.sqrt(p)),
            flat=float(s*mp.sin(t/2)**2),packet=float(edge(s,'packet')*mp.sin(t/2)**2)))
save(name+'-data',data)
trials=[]
for n in (128,1024):
    for space in ['line','circle']:
        for s,t in rectangles:
            p,_=simulate(4096,s,t,'bump',space)
            expected=float(edge(s,'bump'))*np.sin(t/2)**2 if space=='circle' and t!=2*np.pi else 0.
            sample=(rng.random(n)<p).mean()
            err=np.sqrt(expected*(1-expected)/n)
            assert abs(expected-sample)<5*err+2/n
            bound=np.exp(-2*n*.23**2)
            if n==1024:
                assert bound<.001
            trials.append(dict(n=n,space=space,s=s,t_pi=t/np.pi,p=expected,
              measured=sample,se=err,primary_risk_bound=bound))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Small squares can miss a boundary',(10.4,4.2))
for field,label,c in [('flat','Uniform on circle',orange),('dark','Quiet at cut',blue)]:
    a.semilogy(range(1,7),[r[field] for r in data],'o-',label=label,color=c)
a.set(xticks=range(1,7),xticklabels=['1/'+str(2**k) for k in range(1,7)],
      xlabel='Side of square',ylabel='Dark probability',title='The error falls faster than any power')
a.legend()
slist=np.arange(256,1025)/1024
for space,c,label in [('circle',blue,'Circle'),('line',green,'Line')]:
    p=np.array([simulate(1024,u,np.pi/(2*u),'bump',space)[0] for u in slist])
    b.plot(slist,p,color=c,label=label)
b.scatter([.25,.5],[r['p'] for r in trials if r['n']==1024 and r['space']=='circle'][:2],
          color=orange,zorder=5,label='Held-out shapes')
b.set(xlim=(.225,1.015),xlabel='Translation at fixed area π/2',ylabel='Dark probability',
      title='Different shapes, same area')
b.legend()
finish(fig,name)
