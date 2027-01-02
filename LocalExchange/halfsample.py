"""Products constrained by nearly empty output and two equal hypothetical samples."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta,binom,poisson
from scipy.linalg import expm
from math import factorial
name="halfsample"
rng=np.random.default_rng(8319)
settings=(.25,.1,.5,2/3)
y=.9
N=50000000
b=(.9,.25)
f=1e-8


def design(n=N,k=3):
    e=beta.isf(.005,k+1,n-k)/.90
    width=max(.5*(v+1/(v*(1-f))) for v in b)-min(b)/2
    radius=np.sqrt((1+width**2)*np.log(200)/(2*n))
    return dict(n=n,k=k,e=e,width=width,radius=radius,
                correction=3*np.sqrt(e)+.1*e,minimum=radius+3*np.sqrt(e)+.1*e)


primary=design()
cut=.00201
assert cut>primary['minimum']


def forecast(z,t,noise,yr=.90):
    a=1-noise
    u=a*.75/(1-.25*(1-z))
    p=a*.75/(1-.25*(1-yr))
    v=a*a*.75/(1-.25*(1-z)*(1-yr))
    term=(b[0]*u+b[1]*(1-u)+(v/b[0]+(p-v)/b[1])/(1-f))/2
    clear=a*a/(1+t*5/3)
    failure=np.exp(-2*N*max(0,clear-term-cut)**2/(1+primary['width']**2))
    reject=binom.sf(3,N,noise)
    return dict(z=z,tap=t,ref=yr,noise=noise,score=term,clear=clear,
                effect=clear-term,cut=cut,dark_loss=reject,score_loss=failure,
                power=max(0,1-failure-reject))


def test(v,w,x,kind):
    # Product state v on R, w on B. Interpret modes anew every launch.
    alpha=x/(1+x)
    t=alpha*y/2
    v=v/np.linalg.norm(v)
    w=w/np.linalg.norm(w)
    u=np.outer(v,w)
    d=len(v)
    r=np.arange(d)
    p=abs(v)**2@((1-y)**r)
    p1=abs(v)**2@((1-y/2)**r)
    p2=abs(w)**2@((1-y*x/2)**r)
    C=np.sum(abs(u)**2*(1-y/2)**r[:,None]*(1-y*x/2)**r[None,:])
    assert abs(C-p1*p2)<1e-10
    lit=Q=weight=G=verify=0.
    for n in range(2*d-1):
        j=np.arange(n+1)
        l=j[1:]
        sub=np.diag(np.sqrt(l*l[::-1]),-1)
        U=expm(np.arctan(np.sqrt(x))*(sub-sub.T))
        valid=(j<d)&(n-j<d)
        vec=np.zeros(n+1,complex)
        vec[valid]=u[j[valid],n-j[valid]]
        prob=abs(U.T@vec)**2
        direct=abs(np.sqrt(binom.pmf(j,n,alpha))@vec)**2
        lit+=sum(prob[1:])
        Q+=(1-t)**n*prob[0]
        weight+=(1-y*alpha)**n*prob[0]
        verify+=(1-t)**n*direct
        G+=prob[0]*np.sum(U[:,0]**2*(1-y/2)**j*(1-y*x/2)**(n-j))
    assert abs(G-weight)<1e-9 and abs(Q-verify)<1e-9
    assert Q<=min(p1,p2)+np.sqrt(lit)+1e-9
    assert abs(np.sqrt(C)-np.sqrt(weight))<=np.sqrt(lit)+1e-8
    assert abs(np.sqrt(p)-np.sqrt(weight))<=np.sqrt(lit)+1e-8
    assert Q<=np.sqrt(p)+3*np.sqrt(lit)+1e-9
    return dict(x=x,d=d,kind=kind,P=p,left=p1,right=p2,joint=C,compressed=weight,
                lit=lit,Q=Q,error=Q-verify,margin=Q-np.sqrt(p),budget=3*np.sqrt(lit))


def wave(z,n):
    return np.array([z**j/np.sqrt(float(factorial(j))) for j in range(n)])


def mismatch(x,h):
    a=x/(1+x)
    t=a*y/2
    mu=1/(2*t)
    eps=-np.expm1(-h*h)
    Q=np.exp(-h*h-t*(np.sqrt(mu)-h/np.sqrt(x))**2)
    gap=Q-np.exp(-.5)
    return dict(x=x,dark_amplitude=h,lit=eps,Q=Q,margin=gap,
                ratio=gap/np.sqrt(eps),limit=np.sqrt(y/((1+x)*np.e)),
                linear=gap/eps)


def extended(x):
    # A fixed bright number, exact cancellation, a constant signal label.
    a=y*x/(1+x)
    q=1-a/2
    return dict(x=x,ref_silent=1-a,return_silent=q,product_bound=np.sqrt(1-a),
                violation=q-np.sqrt(1-a))


def example():
    # Independently construct a joint-device simulation of the 14% design.
    x=.25
    z=.14
    t=.09
    a=.18
    u=.75/(1-x*(1-z))
    p=.75/(1-x*(1-z)*(1-y))
    probs=np.array([u,1-u])
    r=np.array([p,.75/(1-x*(1-y))-p])/probs
    n=np.arange(81)
    silent=(1-a)**n
    bases=np.zeros((2,2,len(n)))
    for i,s in enumerate(r):
        for j,(l,k) in enumerate([(0,80),(np.where(silent>s)[0][-1],np.where(silent<=s)[0][0])]):
            v=(s-silent[k])/(silent[l]-silent[k])
            bases[j,i,[l,k]]=probs[i]*np.array([v,1-v])
    qlow,qhigh=bases.sum(axis=1)@(1-t)**n
    goal=1/(1+t*5/3)
    theta=(goal-qlow)/(qhigh-qlow)
    assert 0<theta<1
    actual=bases[0]*(1-theta)+bases[1]*theta
    assert max(abs(actual@silent-probs*r))<1.e-10
    assert abs(actual.sum(axis=0)@(1-t)**n-goal)<1.e-10
    return [dict(label=i,n=j,weight=actual[i,j],fraction_upper=theta,
                 actual=goal,coherent=probs@np.sqrt(r),joint=qhigh)
            for i,j in zip(*np.where(actual>0))]


controls,modes,limit,counts=[],[],[],[]
for x in settings:
    for d in (3,7,15):
        for _ in range(6):
            v,w=rng.normal(size=(2,d))+1j*rng.normal(size=(2,d))
            controls.append(test(v,w,x,'random'))
        controls.append(test(np.eye(d)[1],np.eye(d)[d-1],x,'number'))
    for h in (1e-2,1e-3,1e-4,1e-5,1e-6,.2):
        limit.append(mismatch(x,h))
    for d in (8,20,48):
        h=.01
        a=x/(1+x)
        mean=1/(a*y)
        sample=test(wave(np.sqrt(a*mean),d),wave(np.sqrt((1-a)*mean)-h/np.sqrt(a),d),x,'wave')
        controls.append(sample)
        theo=mismatch(x,h)
        modes.append(dict(x=x,cutoff=d,lit_error=sample['lit']-theo['lit'],
                          Q_error=sample['Q']-theo['Q'],omitted=poisson.sf(d-1,(1-a)*mean)))
        assert d!=48 or max(abs(modes[-1][k]) for k in ['Q_error','lit_error'])<1.e-8
    for n in (1,100,10000,1000000):
        # Put every photon on B. Compute darkness as a positive power,
        # retaining its log even beyond the floating-point range.
        counts.append(dict(x=x,n=n,log_dark=-n*np.log1p(x),
                      log_Q=n*(np.log1p(-x*y/(2*(1+x)))-np.log1p(x))))
trials=[forecast(z,t,h,yr) for z,t,h,yr in
        [(.14,.09,1e-8,.90),(.14,.09,0.,.90),(.14,.09025,1e-8,.90),
         (.14,.0905,1e-8,.90),(.14,.09,1e-7,.90),(.14,.09,1e-8,.895),
         (.10,.09,1e-8,.90),(.18,.09,1e-8,.90),(.9,.09,1e-8,.90)]]
assert trials[0]['power']>.998 and limit[0]['linear']>30
save(name+'-data',[design(n,k) for n in (1000000,10000000,20000000,50000000) for k in (0,1,3,5)])
save(name+'-trials',trials)
save(name+'-fit',example())
save(name+'-product',controls)
save(name+'-cutoff',modes)
save(name+'-joint',[extended(x) for x in settings])
save(name+'-tails',counts)
save(name+'-slope',limit)
fig,(a,bx)=figure(name,"The price of an almost empty exit",(10.6,4.2))
h=np.geomspace(1.e-6,.25,450)
v=mismatch(.25,h)
a.loglog(v['lit'],v['margin'],color=blue,label='Small coherent mismatch')
a.loglog(v['lit'],np.sqrt(v['lit'])*v['limit'],color=green,ls='--',label='Square-root limit')
a.loglog(v['lit'],v['lit'],color=orange,label='Linear shortcut')
a.set(xlabel='True probability of a nonempty exit',ylabel='Apparent excess over the ideal ceiling',
      title='Perfectly separable waves')
a.legend(fontsize=8)
tap=np.linspace(.09,.091,150)
effects=[forecast(.14,t,1.e-8)['effect'] for t in tap]
bx.plot(tap*100,100*np.array(effects),color=blue,label='Predicted excess over score')
bx.axhline(100*cut,c=orange,ls='--',label='Required excess')
bx.axhline(100*primary['minimum'],c=gray,ls=':',label='Calculated error allowance')
bx.set(title='The small gap demands careful calibration',xlabel='Actual tap sensitivity (%)',
       ylabel='Excess (percentage points)')
bx.legend(fontsize=8)
for ax in a,bx:
    ax.grid(alpha=.16)
finish(fig,name)
