"""Lag two in a stationary residual wave. Independent triples, every label retained."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.spatial.transform import Rotation
name='keeptheresidual'
axis=np.vstack((np.eye(3),-np.eye(3)))
R=Rotation.from_rotvec(axis*np.arccos(-.6)).as_matrix()
Z=np.array([0.,0.,1.])
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
U=(np.eye(2)-2j*np.concatenate([P,-P]))/np.sqrt(5)
def overlap(p,c):
    # Uniform sphere, both components along two axes at most h.
    h=2*p-1
    if c>1-1.e-11:return p
    if c< -1+1.e-11:return max(0.,2*p-1)
    def arc(z):
        rad=np.sqrt((1-c*c)*(1-z*z))
        return .5*np.arccos(np.clip((c*z-h)/rad,-1,1))/np.pi
    edges=np.clip(c*h+np.array([-1,1])*np.sqrt((1-c*c)*(1-h*h)),-1,h)
    q=quad(arc,-1,h,points=edges,epsrel=1.e-11,epsabs=1.e-11)[0]
    if p==.5:assert abs(q-(.5-np.arccos(c)/(2*np.pi)))<1.e-9
    return q
def law(p,dots):
    return np.array([1-2*p+2*overlap(p,c) for c in dots])
def first(z,p):
    return abs(z[:,0])**2<=p
def state(n,rng):
    z=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    return z/np.linalg.norm(z,axis=1)[:,None]
def run():
    rng=np.random.default_rng(8624)
    u=R@Z
    nearest=u@Z;allpairs=(u@u.T).ravel()
    w=np.ones(6)/6
    uneven=np.array([.1,.05,.35]*2)
    rows=[];trials=[];cases=[]
    for p in np.unique(np.r_[np.arange(1,100)/100,5/12]):
        m=law(p,allpairs)
        adj=law(p,nearest)@w
        t=m.mean()
        v=p*6-np.floor(p*6)
        f=p**2+(1-p)**2
        assert t>=f+2*v*(1-v)/36-1.e-9
        rows.append(dict(p=p,independent=f,adjacent=adj,two_steps=t,excess=t-f,lower_excess=2*v*(1-v)/36,
                        unequal=m@np.outer(uneven,uneven).ravel()))
    save(name+'-data',rows)
    d,c=np.unique(np.round(allpairs,12),return_counts=True)
    save(name+'-angles',[dict(dot=x,number=int(i),match=1-np.arccos(x)/np.pi) for x,i in zip(d,c)])
    for p in [.5,.70,5/12]:
        for mode in ['six','unequal','fresh','flip','quarter']:
            n=40000
            z=state(n,rng)
            labels=[first(z,p)]
            for _ in range(2):
                if mode=='fresh':z=state(n,rng)
                elif mode=='flip':
                    idx=rng.random(n)<.5
                    z[idx]=z[idx,::-1]
                elif mode=='quarter':z=z@((np.eye(2)-1j*P[0])/np.sqrt(2)).T
                else:
                    r=rng.choice(6,size=n,p=w if mode=='six' else uneven)
                    z=np.einsum('bij,bj->bi',U[r],z)
                labels.append(first(z,p))
            x,y,z=labels
            actual=np.mean(x==z)
            if mode=='fresh':target=p*p+(1-p)**2
            elif mode=='quarter':target=abs(2*p-1)
            elif mode=='flip':target=.5+.5*abs(2*p-1)
            else:
                weights=w if mode=='six' else uneven
                target=law(p,allpairs)@np.outer(weights,weights).ravel()
            assert abs(actual-target)<np.sqrt(np.log(30/.01)/(2*n))
            cells=np.bincount(4*x+2*y+z,minlength=8)
            trials.append(dict(p=p,mode=mode,N=n,first=x.mean(),adjacent=np.mean(x==y),observed=actual,
                     predicted=target,bit_counts_000_to_111=' '.join(map(str,cells))))
    save(name+'-trials',trials)
    primary=law(.5,allpairs).mean()
    for n in [1000,5000,10000,40000]:
        rad=np.sqrt(np.log(100)/(2*n))
        cases.append(dict(n=n,radius=rad,kept=primary,reject_below=primary-.005-rad,
                         power_margin=primary-.5-2*(rad+.005)))
    save(name+'-power',cases)
    fig,(a,b)=figure(name,'Memory can hide in perfect single-trial frequencies',(10.6,4.1))
    x=[v['p'] for v in rows]
    for case,label,col in [('independent','Fresh every time',gray),('adjacent','Next label',orange),
                          ('two_steps','Two labels later',blue)]:
        a.plot(x,[v[case] for v in rows],color=col,label=label)
    a.legend(fontsize=8)
    a.set(title='Same stationary marginal at each step',xlabel='First-port gain fraction',ylabel='Probability the two labels agree')
    for case,label,col in [('excess','Six physical rotations',blue),('lower_excess','Integer bound',orange)]:
        b.plot(x,[v[case] for v in rows],color=col,label=label)
    b.set(title='Compare first and third in a triple',xlabel='First-port gain fraction',ylabel='Excess agreement above fresh draws')
    b.legend(fontsize=8,loc='upper center',ncol=2)
    b.set_ylim(-.004,1.21*max(v['excess'] for v in rows))
    finish(fig,name)
if __name__=='__main__':run()
