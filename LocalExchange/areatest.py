"""Signed displacement rectangle, mean-constrained worst case and wrapped phases."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import brentq,linprog
from scipy.stats import binom
from scipy.special import rel_entr
rng=np.random.default_rng(72017)
name='areatest'
pi=np.pi
def f(x,a):
    return np.sin(.5*a*x)**2
def join(a):
    if a<=pi/2:
        return 1.
    if a>=2*pi:
        return 0.
    def h(x):
        return f(x,a)+(1-x)*a*np.sin(a*x)/2-f(1.,a)
    return brentq(h,0.,pi/(2*a))
def envelope(d,a):
    r=join(a)
    if d<=r:
        return f(d,a)
    return f(r,a)+(d-r)*(f(1.,a)-f(r,a))/(1-r)
def atom(d,a,k):
    jump=2*pi*k/a
    eps=d/jump
    r=join(a)
    x=d/(1-eps)
    assert x<=1.
    if x<=r:
        D=[x]
        p=[1.-eps]
    else:
        D=[r,1.]
        p=[(1.-eps)*(1.-x)/(1.-r),(1.-eps)*(x-r)/(1.-r)]
    v=np.array([1.-u for u in D]+[1+jump])
    p=np.array(p+[eps])
    assert min(v)>=0 and abs(v@p-1.)<1.e-11 and abs(abs(v-1)@p-2*d)<1.e-11
    return f(v-1,a)@p
rows=[]
checks=[]
for a in [pi/2,pi,1.5*pi,2*pi]:
    for d in [.095,.10,.35,.8]:
        val=envelope(d,a)
        for k in [8,100,1000000]:
            cost=atom(d,a,k)
            assert cost>=val-1.e-10
            if k==1000000:
                assert cost-val<1.e-5
            rows.append(dict(area_pi=a/pi,deficit=d,join=join(a),lower=val,turns=k,attained=cost))
        for limit,per in [(8,10),(8,100),(80,100),(80,200)]:
            v=np.arange(per*limit+1)/per
            objective=.5*(1.-np.cos(a*(v-1.)))
            cons=np.vstack([np.ones_like(v),v,abs(v-1.)])
            result=linprog(objective,A_eq=cons,b_eq=[1,1,2*d],bounds=(0,None),method='highs')
            assert result.success and min(result.x)>-1.e-8
            assert np.max(abs(cons@result.x-[1.,1.,2*d]))<1.e-8
            assert result.fun>=val-1.e-8
            checks.append(dict(area_pi=a/pi,d=d,limit=limit,per=per,lp=result.fun,
                               bound=val,diff=result.fun-val))
save(name+'-data',rows)
save(name+'-grid',checks)
scan=[]
for a in [pi/2,pi,1.5*pi,2*pi]:
    for d in np.linspace(0.,1.,121):
        scan.append(dict(area_pi=a/pi,mad=2*d,bound=envelope(d,a),raw=f(d,a)))
save(name+'-scan',scan)
# Finite oscillator with [Q,P]=i on the vacuum. Apply four independent
# matrix exponentials and interfere with the bypass. Also omit one kick.
osc=[]
for dim in (8,16,32,64):
    up=np.diag(np.sqrt(np.arange(1,dim)),1)
    Q=(up+up.T)/np.sqrt(2)
    P=-1j*(up-up.T)/np.sqrt(2)
    init=np.eye(dim)[:,0]
    for a in [pi/2,pi,1.5*pi,2*pi]:
        for v in [0.,.8,1.,1.2,2.]:
            s=np.sqrt(v*a)
            A,B,C,D=[expm(1j*H*s) for H in [Q,P,-Q,-P]]
            out=A@(B@(C@(D@init)))
            back=B@(A@(D@(C@init)))
            reverse=C@(B@(A@(D@init)))
            lost=A@(B@(C@init))
            err=np.linalg.norm(out-np.exp(-1j*a*v)*init)
            other=max(np.linalg.norm(u-np.exp(1j*a*v)*init) for u in [back,reverse])
            dark=np.linalg.norm(out-np.exp(-1j*a)*init)**2/4
            omitted=np.linalg.norm(lost-np.exp(-1j*a)*init)**2/4
            if dim==64:
                assert max(err,other,abs(dark-f(v-1,a)))<1.e-8
            osc.append(dict(dim=dim,area_pi=a/pi,v=v,error=err,reverse=other,dark=dark,
                        ideal=f(v-1,a),omit=omitted))
save(name+'-oscillator',osc)
outliers=[]
for k in (1,4,100,10000,1000000):
    delta=1/np.sqrt(k)
    jump=2*k
    p=delta/(delta+jump)
    outliers.append(dict(k=k,low=1-delta,high=1+jump,p=p,variance=delta*jump,
                   mad=2*delta*(1-p),dark=(1-p)*f(delta,pi)))
save(name+'-outliers',outliers)
pmin=envelope(.095,pi)
assert pmin>.022
def KL(x,p):
    return rel_entr(x,p)+rel_entr(1-x,1-p)
trials=[]
for N in (500,5000):
    for key,values,pr in [('one',[1.],[1.]),('two',[.8,1.2],[.5,.5]),('wrapped',[0.,2.],[.5,.5])]:
        v=rng.choice(values,N,p=pr)
        p=f(np.array(values)-1,pi)@np.array(pr)
        # Independent complex path addition, without using the envelope.
        y=np.abs((np.exp(-1j*pi*v)+1)/2)**2
        obs=(rng.random(N)<y).mean()
        se=np.sqrt(p*(1-p)/N)
        assert abs(obs-p)<5*se+2/N
        decision=int(round(.01*N))
        false=binom.sf(decision-1,N,.002)
        miss=binom.cdf(decision-1,N,pmin-.002)
        if N==5000:
            assert max(false,miss)<.001
            assert max(-N*KL(.01,.002),-N*KL(.01,pmin-.002))<np.log(.001)
        trials.append(dict(case=key,n=N,dark=p,observed=obs,se=se,
                           class_floor=pmin,largest_false=false,largest_miss=miss))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'What a single phase loop can reveal',(11.1,4.3))
for a,col,label in [(pi/2,blue,'Quarter turn'),(pi,green,'Half turn'),(1.5*pi,orange,'Three quarters'),(2*pi,gray,'Full turn')]:
    x=np.linspace(0,1,241)
    ax.plot(2*x,[envelope(d,a) for d in x],label=label,color=col)
ax.scatter([.19],[pmin],color=green,s=27)
ax.set(title='Worst case with a calibrated mean',xlabel='Mean absolute departure from one',ylabel='Minimum dark probability (infimum)')
ax.legend(fontsize=8)
for dim,col in [(8,orange),(16,green),(32,blue)]:
    subset=[r for r in osc if r['dim']==dim and r['v']==2.]
    bx.semilogy([r['area_pi'] for r in subset],[r['error'] for r in subset],marker='o',
             color=col,label=f'{dim} levels')
bx.set(title='Truncation can imitate a bad loop',xlabel='Loop area divided by π, gain two',ylabel='Return vector error')
bx.legend(fontsize=8)
finish(fig,name)
