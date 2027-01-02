"""Observing a rotating binary residual at consecutive and separated cuts."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
name='allthepairs'
def haar(n,rng):
    z=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    return z/np.linalg.norm(z,axis=1)[:,None]
def step(z,mode,rng):
    n=len(z)
    if mode=='fresh':return haar(n,rng)
    t=np.arccos(rng.uniform(-1,1,n))
    if mode=='flat_angle':t=rng.uniform(0,np.pi,n)
    if mode in ['signed','azimuth']:t*=rng.choice([-1,1],size=n)
    if mode=='azimuth':
        a=np.exp(1j*np.pi*rng.random(n))
        z=z*np.array([a,a.conj()]).T
    c=np.cos(t/2);s=np.sin(t/2)
    return np.stack([c*z[:,0]-s*z[:,1],s*z[:,0]+c*z[:,1]],axis=1)
def prob(t,u):
    return np.abs(t+u-np.pi)/np.pi
def two():
    def cond(t):
        return .25*np.sin(t)*quad(lambda u:np.sin(u)*prob(t,u),0,np.pi,
                       points=[np.pi-t],epsabs=1.e-12)[0]
    return quad(cond,0,np.pi,epsabs=1.e-12)[0]
def triple(n,rng,mode):
    x=haar(n,rng);y=step(x,mode,rng);z=step(y,mode,rng)
    return [abs(u[:,0])**2 for u in [x,y,z]]
def run():
    rng=np.random.default_rng(8625)
    n=2000
    assert abs(two()-.25)<1.e-9
    trials=[];rows=[];edges=[]
    for mode in ['meridian','fresh','signed','azimuth','flat_angle']:
        a,b,c=[s<=.5 for s in triple(n,rng,mode)]
        trials.append(dict(mode=mode,N=n,adjacent=np.mean(a==b),separated=np.mean(a==c),
               bit_counts_000_to_111=' '.join(map(str,np.bincount(4*a+2*b+c,minlength=8)))))
    save(name+'-trials',trials)
    N=160000
    pset=[.04,.13,.3,.5,.7,.85,.97]
    modes=['meridian','signed','azimuth','fresh','flat_angle']
    for mode in modes:
        x,y,z=triple(N,rng,mode)
        for p in pset:
            for q in pset:
                one=np.mean((x<=p)&(y<=q))
                twoahead=np.mean((x<=p)&(z<=q))
                rows.append(dict(mode=mode,N=N,p=p,q=q,reference=p*q,adjacent=one,two_apart=twoahead,
                                 difference=one-p*q,separated_difference=twoahead-p*q))
                if mode!='flat_angle':assert abs(one-p*q)<np.sqrt(np.log(2*4*len(pset)**2/.01)/(2*N))
        for p in np.arange(1,50)/50:
            edges.append(dict(mode=mode,p=p,match=np.mean((x<=p)==(z<=p)),fresh=p*p+(1-p)**2))
    save(name+'-data',rows);save(name+'-curves',edges)
    save(name+'-power',[dict(n=n,cutoff=.5-.01-np.sqrt(np.log(100)/(2*n)),
                   assured_margin=.25-.02-2*np.sqrt(np.log(100)/(2*n))) for n in [100,200,500,2000]])
    fig,(l,r)=figure(name,'Every neighboring comparison can look independent',(10.6,4.05))
    for mode,c,lab in [('meridian',blue,'One direction'),('signed',orange,'Both directions'),('azimuth',green,'Random axis')]:
        s=[z for z in rows if z['mode']==mode and z['p']==.7]
        l.plot([z['q'] for z in s],[z['adjacent'] for z in s],marker='o',ms=3,color=c,label=lab)
        s=[z for z in edges if z['mode']==mode]
        r.plot([z['p'] for z in s],[z['match'] for z in s],color=c,label=lab)
    l.plot([0,1],[0,.7],ls=':',color=gray,label='Independent')
    l.set(title='First cut at 70%, next cut varied',xlabel='Second gain fraction',ylabel='Both labels first')
    l.legend(fontsize=8)
    r.plot([z['p'] for z in s],[z['fresh'] for z in s],ls=':',color=gray,label='Independent')
    r.set(title='Now leave one reading in between',xlabel='Common gain fraction',ylabel='Probability first and third agree')
    r.legend(fontsize=8,loc='lower left')
    finish(fig,name)
if __name__=='__main__':run()
