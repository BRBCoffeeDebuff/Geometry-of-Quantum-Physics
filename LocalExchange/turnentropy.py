"""How much motion entropy? Open sector control and a fresh command with identical rank laws."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.stats import binom
from math import pi,acos,ceil,log2,sqrt
name='turnentropy'
cuts=[.09,.25,.5,.77,.91]
def bands(s,K=1):
    n=ceil(pi/(2*K*sqrt(s)))
    angle=np.linspace(0,pi/2,n+1)
    p=np.sin(angle/2)**2
    return angle,p,np.r_[p,1-p[-2::-1]]
def check(s,K=1):
    angle,p,c=bands(s,K);w=np.diff(c)
    mx=0;error=0
    for lo,hi in zip(angle,angle[1:]):
        a=acos(1-2*s);r=np.linspace(a/4096,a,4096)
        d=(np.cos(lo)-np.cos(hi))/(2*s)
        theta=2*np.arcsin(np.sqrt(np.sin(lo/2)**2+d*np.sin(r/2)**2))
        deriv=d*np.sin(r)/np.sin(theta)
        mx=max(mx,max(deriv))
        assert max(deriv)<=(hi-lo)/sqrt(s)+1.e-8
        assert min(np.diff(theta))>=0
    for q in cuts:
        total=0
        for l,h in zip(c,c[1:]):
            z=min(1,max(0,(q-l)/(h-l)))
            end=acos(1-2*s*z)
            total+=(h-l)*quad(lambda t:np.sin(t)/(2*s),0,end,epsabs=1.e-12)[0]
        error=max(error,abs(total-q))
    assert mx<=K+1.e-8 and error<1.e-8
    a=acos(1-2*s)
    lo=max(0,log2(np.e/(2*K*a)))
    entropy=-w@np.log2(w)
    assert entropy>=lo-1.e-8
    return dict(s=s,K=K,count=len(w),support_bound=ceil(pi/(2*K*a)),entropy=entropy,lower=lo,
                gap=entropy-lo,slope_grid=mx,integral_error=error)
def draw(p,mode,N,rng):
    psi=rng.normal(size=(N,2))+1j*rng.normal(size=(N,2))
    psi=psi/np.linalg.norm(psi,axis=1)[:,None]
    x=abs(psi[:,0])**2
    phase=(np.angle(psi[:,0].conj()*psi[:,1])/(2*pi))%1
    u=phase if mode!='external' else rng.random(N)
    y=np.empty(N)
    for s,a,t in [(p,x<=p,x/p),(1-p,x>p,(1-x)/(1-p))]:
        angle,b,c=bands(s)
        weights=c if mode!='equal' else np.linspace(0,1,len(c))
        j=np.searchsorted(weights,u[a],side='right')-1
        # Generate the outgoing direction then calculate its rank by projection.
        ascending=j<len(b)-1
        start=np.where(ascending,c[j],1-c[j+1])
        th=2*np.arcsin(np.sqrt(start+(c[j+1]-c[j])*t[a]))
        z=np.cos(th)*np.where(ascending,1,-1)
        y[a]=(1-z)/2
    return x<=p,y,phase
def main():
    rng=np.random.default_rng(8709)
    analytic=[check(s,K) for s in [2.**-k for k in range(1,17)]+[.37,.63,.75,15/16,63/64] for K in (1,1.6)]
    save(name+'-data',analytic)
    rows=[];trials=[];N=250000
    for p in [1/16,1/4,1/64,.37]:
        for mode in ['phase','external','equal']:
            label,y,u=draw(p,mode,N,rng)
            trials.append(dict(p=p,model=mode,starts=N,phase_match=np.mean((y<.5)==(u<.5))))
            for yes,s in [(True,p),(False,1-p)]:
                for q in cuts:
                    hits=np.count_nonzero((label==yes)&(y<=q))
                    rows.append(dict(p=p,model=mode,first=int(yes),q=q,starts=N,hits=hits,product=s*q,
                                     error=abs(hits/N-s*q)))
    radius=np.sqrt(np.log(2*len(rows)/.01)/(2*N))
    for r in rows:
        r['radius']=radius
        if r['model']!='equal':assert r['error']<radius
    assert max(r['error'] for r in rows if r['model']=='equal')>radius
    save(name+'-cuts',rows);save(name+'-trials',trials)
    controls=[]
    for mode in ('phase','external'):
        l,y,u=draw(1/16,mode,200,rng)
        count=np.count_nonzero((y<.5)==(u<.5))
        controls.append(dict(mode=mode,N=200,count=count,critical=122,size_upper=binom.sf(121,200,.52),
                             power_lower=binom.sf(121,200,.98)))
    save(name+'-phase',controls)
    fig,(a,b)=figure(name,'Many possible movements can use the phase already present',(11.1,4.15))
    cases=[t for t in analytic if t['K']==1 and t['s']<=.5 and t['s']!=.37]
    x=-np.log2([t['s'] for t in cases])
    for key,label,col in [('entropy','Constructed controller',blue),('lower','Necessary entropy',orange)]:
        a.plot(x,[t[key] for t in cases],marker='o',ms=3,label=label,color=col)
    a.set(title='After a rare first answer',xlabel='Rarity in bits, −log₂ p',ylabel='Command entropy (bits)')
    a.legend()
    y=np.array([t['count'] for t in controls])
    b.bar(['Stored phase','External choice'],y/2,color=[green,blue],width=.58)
    b.axhline(50,ls='--',color=gray)
    for i,z in enumerate(y):b.text(i,z/2+3,f'{z} of 200',ha='center')
    b.set(title='Can the initial phase predict the next half?',ylabel='Correct predictions (%)',ylim=(0,114))
    finish(fig,name)
if __name__=='__main__':main()
