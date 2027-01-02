"""Calibrated individual guesses, independent continuum integrals and constrained searches."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre,betainc
from scipy.stats import binom
from scipy.optimize import linprog
name='honestcounts'
def exact(n,p):
    k=np.arange(n+1);w=binom.pmf(k,n,p);v=binom.pmf(k[:-1],n-1,p)
    known=w@abs(k/n-p)
    unknown=2*p*(1-p)*(v@v+v[:-1]@v[1:])
    return known,unknown

def integrate(n,p,known):
    # Only use outcome probabilities at the quadrature nodes to define the cost.
    u,v=roots_legendre(max(n//2+3,10))
    k=np.arange(n+1)
    def block(l,r):
        if known:return np.array([r-l])
        t=(l+r)/2+u*(r-l)/2
        return v@binom.pmf(k[None,:],n,t[:,None])*(r-l)/2
    if known:
        before=np.array([p,0.]);after=np.array([0.,1-p])
        C=np.stack((np.minimum(k/n,p)/max(p,1e-30),
                    np.maximum(k/n-p,0)/max(1-p,1e-30)),axis=1)
    else:
        before=block(0,p);after=block(p,1)
        C=(k[:,None]>k).astype(float)+np.diag(k/n)
    mass=before+after
    # n+1 interior calibration points; all remaining gains are held out.
    t=(1+roots_legendre(n+1)[0])/2
    rows=np.stack([np.outer(binom.pmf(k,n,h),mass).ravel() for h in t])
    source=binom.pmf(k,n,p)
    cost=np.outer(source,after-before)
    lp=linprog(cost.ravel(),A_eq=4096*rows,b_eq=4096*t,bounds=(0,1),
               options={'primal_feasibility_tolerance':1.e-8,'dual_feasibility_tolerance':1.e-10})
    assert lp.success,(n,p,known,lp.message)
    rule=lp.x.reshape(C.shape)
    rate=source@rule@mass
    risk=p+(cost*C).sum()
    target=exact(n,p)[int(not known)]
    assert abs(risk-target)<1.e-10 and abs(lp.fun+p-target)<1.e-8 and abs(rate-p)<1.e-8
    return dict(copies=n,p=p,share='register' if known else 'copies',formula=target,
                integrated=risk,lp=p+lp.fun,held_rate=rate,rate_error=rate-p,
                rule_calibration_error=abs(C@mass-k/n).max() if 0<p<1 else None)
def check():
    A=[];B=[];C=[]
    for n in [1,2,3,4,6,8]:
        for p in [.0,.01,.23,.5,.7,.98,1.]:
            for known in (True,False):B.append(integrate(n,p,known))
    for n in [1,2,3,4,8,16,32,64,256,1024,4096]:
        for p in [.01,.25,.5,.7,.99]:
            r,s=exact(n,p)
            # Integrate the independent beta distribution of the random threshold.
            k=np.arange(1,n)
            t=2*(p*(1-p)**n+binom.pmf(k,n,p)@(
                p*betainc(k,n-k,p)-k/n*betainc(k+1,n-k,p)))
            assert abs(s-t)<1.e-10
            A.append(dict(copies=n,p=p,independent=2*p*(1-p),known_share=r,
                         share_copies=s,beta_check=t,known_limit_ratio=r/np.sqrt(2*p*(1-p)/(np.pi*n)),
                         copies_limit_ratio=s/(2*np.sqrt(p*(1-p)/(np.pi*n)))))
    for p in [.01,.25,.5,.7,.99]:
        for n in [1,2,3,4,8]:
            w=binom.pmf(np.arange(n+1),n,p)
            # Ties are mishandled, then the receiver uses an unrelated majority.
            rates=[w@(np.arange(n+1)+t)/(n+1) for t in [0.,.5,1.]]
            maj=w@((np.arange(n+1)>n/2)+.5*(np.arange(n+1)==n/2))
            C.append(dict(copies=n,p=p,tie_second=rates[0],tie_fair=rates[1],tie_first=rates[2],
                          majority=maj,correct=w@np.arange(n+1)/n))
    assert abs(next(v['majority'] for v in C if v['p']==.7 and v['copies']==3)-.784)<1.e-10
    save(name+'-data',A);save(name+'-trials',B);save(name+'-broken',C)
    return A
def chart(rows):
    fig,(a,b)=figure(name,'Correct rates can hide different answers on the same trial',(11.1,4.1))
    x=np.linspace(0,1,601)
    for n,c in [(1,gray),(2,orange),(8,blue)]:
        k=np.arange(n+1);w=binom.pmf(k,n,.7);R=(k[:,None]>k)+np.diag(k/n)
        y=binom.pmf(k[None,:],n,x[:,None])@(w@R)
        a.plot(x,y,color=c,label=f'{n} per input')
    a.step([0,.7,1],[1,0,0],where='post',color=green,ls='--',label='comparison using p and x')
    a.set(xlabel='Actual share x',ylabel='Probability of answer 1',title='All curves average to 70%')
    a.legend(fontsize=8,loc='lower left')
    Z=[r for r in rows if r['p']==.7]
    for key,title,c in [('independent','ignoring share',gray),('share_copies','copies of both inputs',blue),
                         ('known_share','share given exactly',orange)]:
        b.loglog([r['copies'] for r in Z],[100*r[key] for r in Z],'-o',ms=3,color=c,label=title)
    b.set(xlabel='Number of source copies',ylabel='Disagreement (%)',title='Best tracking at an exact count rate')
    b.legend(fontsize=8)
    for ax in (a,b):ax.grid(alpha=.18)
    finish(fig,name)
if __name__=='__main__':chart(check())
