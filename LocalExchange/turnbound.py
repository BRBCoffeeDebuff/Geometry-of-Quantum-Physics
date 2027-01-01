"""Bound jump traffic with arbitrary complex amplitudes. Test by independent current propagation."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.integrate import solve_ivp

name='turnbound'
rng=np.random.default_rng(75003)
pi=np.pi
K=np.array([[0,-.5],[.5,0]])
G=np.kron(K,np.eye(2))+np.kron(np.eye(2),K)


def bound(m):
    x=np.minimum(m,.5)
    return 2*np.sqrt(x*(1-x))


def exact(a,b):
    W=abs(a)**2+abs(b)**2
    r=abs(abs(a)**2-abs(b)**2)/W
    lam=abs(a-b)**2/W
    if lam<=r:
        return lam/2,r,r,r
    l=(1-r/lam)/2
    h=1-l
    return lam/2,r+2*lam*l*l,r+lam*l*l*(l/h)**(1+r/lam),r


def wave(t,x):
    half=t[...,None,None]/2
    c,s=np.cos(half),np.sin(half)
    R=np.concatenate([np.concatenate([c,-s],axis=-1),np.concatenate([s,c],axis=-1)],axis=-2)
    return (R@x@np.swapaxes(R,-1,-2)).reshape((-1,4))


def integrate(x,n):
    # Midpoint rule on the four-dimensional rotation, one active A edge on each B arm.
    w=wave((np.arange(n)+.5)*pi/n,x)
    flux=np.abs((w[:,2:]*w[:,:2].conj()).real).sum(axis=1)
    return flux.mean()*pi


def propagate(x):
    # Independent forward equation. Track mass tagged by each initial sign,
    # total Alice transitions and added reversible traffic. No sector formulas.
    initial=x.ravel()
    marked=np.zeros((4,2))
    marked[[0,3],[0,1]]=abs(initial[[0,3]])**2

    def ode(t,z):
        psi=z[:4]
        m=z[4:12].real.reshape(4,2)
        P=abs(psi)**2
        current=2*G*(psi[:,None].conj()*psi[None,:]).real
        Q=np.maximum(current,0)/np.maximum(P[None,:],1.e-25)
        Q-=np.diag(Q.sum(axis=0))
        count=np.abs(current[2:,:2]).sum()
        add=2*np.dot(P[:2],P[2:])
        return np.r_[G@psi,(Q@m).ravel(),count,add]

    ans=solve_ivp(ode,(0.,pi-1.e-5),np.r_[initial,marked.ravel(),0.,0.].astype(complex),
                  rtol=3.e-11,atol=1.e-13,method='DOP853')
    assert ans.success
    z=ans.y[:,-1]
    m=z[4:12].real.reshape(4,2)
    assert max(abs(m.sum(axis=1)-abs(z[:4])**2))<2.e-8
    return m[0,1]+m[3,0],z[-2].real,z[-1].real


def profile(c):
    c=c/np.linalg.norm(c)
    u=np.pad(c,((0,1),(0,1))).ravel()
    v=np.pad(c,((1,0),(1,0))).ravel()
    answer=np.zeros(4)
    for a,b in zip(u,v):
        prob=(abs(a)**2+abs(b)**2)/2
        if prob>0:
            answer+=prob*np.asarray(exact(a,b))
    return answer


mesh=[]
samples=[]
for amp,phase in [(1.,0.),(.99,.02),(.8,.2),(.3,2.6),(.8,2.6),(.95,1.9),
                  (1.,pi/2),(1.,pi),(0.,0.),(.43,pi)]+list(zip(rng.random(20),pi*rng.random(20))):
    a=1/np.hypot(1,amp)
    b=a*amp*np.exp(1j*phase)
    x=np.diag([a,b])
    m,f,p,d=exact(a,b)
    if phase!=pi and amp>0 and phase>0:
        parity,total,extra=propagate(x)
        assert max(abs(p-parity),abs(f-total))<1.e-6
    else:
        parity=total=extra=''
    for n in [32,128,512,2048,8192]:
        got=integrate(x,n)
        mesh.append(dict(ratio=amp,phase=phase,n=n,error=abs(got-f)))
    assert abs(got-f)<1.e-6
    assert d-1.e-10<=p<=f+1.e-10 and m-1.e-10<=f<=bound(m)+1.e-10
    samples.append(dict(ratio=amp,phase=phase,mid=m,TV=d,flux=f,odd=p,upper=bound(m),
                        ode_odd=parity,ode_count=total,extra_per_unit=extra))
save(name+'-mesh',mesh)
save(name+'-sectors',samples)

data=[]
for L in (2,4,8,16,32,64,128,256):
    r=np.arange(L)
    w=np.sin(pi*(r+1)/(L+1))
    for label,c in [('sine pair',np.outer(w,w)),
                    ('flat pair',np.ones((L,L))),
                    ('alternating',np.diag((-1.)**r)),
                    ('geometric',np.diag(.8**abs(r-L//2))),
                    ('phase ramp',np.diag(np.exp(.8j*r))),
                    ('complex holdout',rng.normal(size=(L,L))+1j*rng.normal(size=(L,L)))]:
        m,f,p,d=profile(c)
        assert d-1.e-9<=p<=f+1.e-9 and m-1.e-9<=f<=bound(m)+1.e-9
        data.append(dict(levels=L,law=label,mid=m,count=f,parity=p,TV=d,
                         bound=bound(m),slack=bound(m)-f,contrast=1-p))
save(name+'-data',data)

# Independent synthetic experiments, with only one designated comparison.
trials=[]
chosen=next(r for r in data if r['levels']==32 and r['law']=='sine pair')
m,p=chosen['mid'],chosen['parity']
for label,mid,wait,follow in [('ideal passive',m,1,p),('adverse passive',m+.01,.94,p+.06),
                              ('gates',m,.95,.95),('adverse gates',m+.01,.96,.94),
                              ('no information',.50,.95,.95)]:
    n=8192
    obs=rng.binomial(n,[mid,wait,follow],size=(20000,3))/n
    mhi=obs[:,0]+.01+np.sqrt(np.log(2000)/(2*n))
    cut=1-bound(mhi)-.12-np.sqrt(np.log(2000)/n)
    diff=obs[:,1]-obs[:,2]
    trials.append(dict(law=label,n=n,mean_upper_mid=mhi.mean(),mean_cut=cut.mean(),
                       mean_difference=diff.mean(),reject=(diff<cut).sum(),repeats=len(cut)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'One joint reading limits movement over the whole turn',(11.3,4.2))
m=np.linspace(0,1,601)
a.fill_between(m,m,bound(m),color='#dcebf5')
a.plot(m,bound(m),color=blue,lw=2,label='Upper limit')
a.plot(m,m,color=gray,lw=1.7,label='Lower limit')
for label,c in [('geometric',orange),('phase ramp',green),('complex holdout',blue)]:
    rows=[v for v in data if v['law']==label]
    a.scatter([v['mid'] for v in rows],[v['count'] for v in rows],s=28,facecolors='white',
              edgecolors=c,label=label.capitalize(),zorder=3)
a.set(xlim=(0,1),ylim=(0,1.04),xlabel='Unequal arms halfway through',ylabel='Mean local changes',
      title='Bounds for minimal jumps')
a.legend(fontsize=8,loc='lower right')
args=np.linspace(0,pi,501)
curves=np.array([exact(1,.8*np.exp(1j*t)) for t in args])
for j,title,color in [(1,'All changes',blue),(2,'Odd parity',orange),(3,'Required by endpoints',gray)]:
    b.plot(args/pi,curves[:,j],lw=2.2,label=title,color=color)
b.set(xlim=(0,1),ylim=(0,1.04),xlabel='Relative phase in half-turns',
      title='One sector, amplitude ratio 0.8',ylabel='Per launch')
b.legend(fontsize=8.5,loc='upper left')
finish(fig,name)
