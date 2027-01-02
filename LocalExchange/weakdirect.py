"""Sharp early transfer. Compare a spectral linear program and a three-mode experiment."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.integrate import solve_ivp
from scipy.linalg import expm
name='weakdirect'
pi=np.pi
def choose(t,d):
    return min(d,1/np.tan(t/2)) if t>0 else d
def arc(t,r):
    return np.sin(t)*r+np.sin(t/2)**2*(1-r*r)
def device(r):
    a=np.sqrt((1-r*r)/2)
    return np.array([[0,-a,-r],[a,0,-a],[r,a,0.]])
def highest(t,d,n,m,uneven=False):
    # Search complex cross-spectral weights on an inner polygon. No bound or example in LP.
    x=np.linspace(-1.,1.,n)
    if uneven:x=np.r_[-.98,x[1:-1]+.4/(n-1),1]
    f=np.exp(2j*pi*np.arange(m)/m)
    z=np.tile(f,n)
    w=np.repeat(x,m)
    one=w*z
    obj=(z*np.exp(-1j*t*w)).real
    ub=np.stack((np.ones(len(z)),one.imag,-one.imag))
    eq=np.stack((z.real,z.imag,one.real))
    q=linprog(-obj,A_ub=ub,b_ub=[1,d,d],A_eq=eq,b_eq=np.zeros(3),method='highs',
              options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
    assert q.success
    assert abs(q.x@z)<1.e-8 and abs(q.x@one)<d+1.e-8
    return -q.fun
def run():
    ts=[pi/5,pi/2,1.937,2.6,pi]
    ds=[0.,.1,.35,.75,1.]
    rows=[];checks=[]
    for t in ts:
        for d in ds:
            r=choose(t,d)
            a=device(r)
            q=arc(t,r)
            y=solve_ivp(lambda s,x:a@x,(0,t),[1.,0.,0.],method='DOP853',atol=1.e-14,rtol=1.e-12)
            amp=y.y[-1,-1]
            assert y.success and max(abs(amp-q),abs(expm(t*a)[2,0]-q))<1.e-8
            rows.append(dict(time=t,cap=d,used=r,amplitude=amp,fraction=amp**2,
                        old_fraction=min(1,np.sin(t/2)**2+d*np.sin(t))**2,
                        direct_only=np.sin(d*t)**2,ode_error=abs(amp-q)))
            for n,m,asym in [(9,16,False),(33,16,False),(33,64,False),(33,256,False),(31,64,True)]:
                lo=highest(t,d,n,m,asym)
                gap=q-lo
                assert gap>-1.e-8
                checks.append(dict(time=t,cap=d,nodes=n,phases=m,asym=int(asym),optimum=lo,
                             amplitude_gap=gap))
    save(name+'-data',rows);save(name+'-trials',checks)
    errors=[]
    rng=np.random.default_rng(8614)
    for n in [4,9,17]:
        for k in range(24):
            v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            v=np.linalg.qr(v)[0]
            x=rng.uniform(-1,1,n)
            H=(v*x)@v.conj().T
            rank=1+k%(n-1)
            d=np.linalg.norm(H[-rank:,0])
            t=rng.uniform(.02,pi)
            exact=np.linalg.norm(expm(-1j*H*t)[-rank:,0])
            gap=arc(t,choose(t,d))-exact
            assert gap>-1.e-9
            errors.append(dict(modes=n,rank=rank,time=t,d=d,measured=exact,gap=gap))
    save(name+'-random',errors)
    # Omitted high frequencies break the inference even for a genuinely absent direct edge.
    assert abs(expm(pi*device(0))[2,0]-1)<1.e-12
    fig,(a,b)=figure(name,'What does an early arrival tell us about a direct connection?',(10.7,4))
    t=np.linspace(0,pi,251)
    for d,color in [(0,gray),(.35,orange),(.75,blue),(1,green)]:
        a.plot(t/pi,[arc(s,choose(s,d))**2 for s in t],color=color,label=f'{d:g}')
    a.set(xlabel='Time × half bandwidth / π',ylabel='Largest possible arrival fraction',title='Upper limit for each direct strength cap')
    a.legend(ncol=4,fontsize=8,loc='lower right')
    d=np.linspace(0,1,301)
    b.plot(d,np.minimum(1,.5+d)**2,label='Earlier relaxation',color=gray,ls='--')
    b.plot(d,arc(pi/2,d)**2,color=blue,label='Sharp bound')
    b.plot(d,np.sin(pi/2*d)**2,color=orange,label='Direct only')
    dots=[v for v in checks if v['time']==pi/2 and v['phases']==256]
    b.scatter([v['cap'] for v in dots],[v['optimum']**2 for v in dots],s=28,color=green,label='Spectral search',zorder=4)
    b.set(xlabel='Direct strength / half bandwidth',ylabel='Arrival fraction',title='At the earliest full two-mode transfer')
    b.legend(fontsize=8,loc='lower right')
    finish(fig,name)
if __name__=='__main__':run()
