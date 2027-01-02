"""Direct intensity tests and all-pump probability calculations for three filters."""
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(318756)
t,u=.16,.49
budget,bet,level=2.e-5,.065,200.
tests,rows=[],[]
def score(A,B,za,zb,x=t,y=u,transfer=None):
    a=(1+np.stack([A,-A],axis=-1))/2
    b=(1+np.stack([B,-B],axis=-1))/2
    k=1. if transfer is None else transfer
    Af=(a*(k if transfer is None else k[0])>=za)
    Ad=(x*a*(k if transfer is None else k[1])>=za)
    Bf=(b*(k if transfer is None else k[2])>=zb)
    Bd=(y*b*(k if transfer is None else k[3])>=zb)
    count=lambda z:z.sum(axis=(-2,-1))
    p=count(Ad&Bd)
    q=count(Af&Bd[...,::-1])
    r=count(Af&Bf[...,::-1])
    return p,q,r,p-q-.5*r

def test(key,A,B,za,zb,x,y,desired):
    p,q,r,L=score(np.asarray(A),np.asarray(B),za,zb,x,y)
    assert abs(L-desired)<1.e-10
    tests.append(dict(test=key,size=1,p=p,q=q,r=r,score=L))

test("last cost tight",[1.,0,0],[np.sqrt(.82),.3,.3],.12,.4,t,u,0)
test("first cost tight",[np.sqrt(.82),.3,.3],np.ones(3)/np.sqrt(3),.07,.3,t,u,0)
test("dark always",[0.,0.,0.],[0.,0.,0.],0.,0.,t,u,-3.)
test("vacuum",[0.,0.,0.],[0.,0.,0.],1.,1.,t,u,0.)
for eps in (1.e-3,1.e-6,1.e-9):
    test("B above limit",[1.,0,0],[1.,0,0],.1,.5+eps/2,t,.5+eps,1)
    for c in (0.,.02,.25):
        h=np.sqrt((1+c)/2)
        limit=(1-h)/(1+h)
        test(f"A above limit c={c}",[h,h,0.],[1/np.sqrt(2),1/np.sqrt(2),0.],
             (1-h)/2+eps/4,.3,limit+eps,u,1)
        test(f"A at limit c={c}",[h,h,0.],[1/np.sqrt(2),1/np.sqrt(2),0.],
             (1-h)/2+eps/4,.3,limit,u,-1)
# Deliberately assigning the same direction three times.
test("copied directions",[1.,1.,1.],[1.,1.,1.],.11,.3,t,u,3)
L=(1-np.sqrt(.51))/(1+np.sqrt(.51))
assert t*1.005/.995<L and u*1.005/.995<.5
for n in (512,8192,65536):
    def unit(shape):
        X=rng.normal(size=shape)
        return X/np.linalg.norm(X,axis=-1,keepdims=True)
    # Gram matrices with all three inner products near their maximum tolerance.
    Gram=np.tile(np.eye(3),(n,1,1))
    for i,j in ((0,1),(0,2),(1,2)):
        Gram[:,i,j]=Gram[:,j,i]=rng.choice([-1.,1.],n)*.02
    A=np.einsum('nij,nj->ni',np.linalg.cholesky(Gram),unit((n,3)))
    B=np.einsum('nij,nj->ni',unit((n,3,3)),unit((n,3)))
    # Favor dim settings, penalize the comparison at full settings.
    f=rng.uniform(.995,1.005,(4,n,3,2))
    f[0,:n//2]=f[2,:n//2]=.995
    f[1,:n//2]=f[3,:n//2]=1.005
    p,q,r,S=score(A,B,rng.uniform(0,.18,(n,1,1)),rng.uniform(0,.5,(n,1,1)),transfer=f)
    assert S.max()<=0
    tests.append(dict(test="angular stress",size=n,p=p.mean(),q=q.mean(),r=r.mean(),score=S.max()))

def quantum(mu):
    def coinc(v,w,match):
        a=.80*v
        b=.75*w
        return (1-.9999/(1+mu*a)-.9999/(1+mu*b)+
                .9999**2/((1+mu*a)*(1+mu*b)-match*mu*(1+mu)*a*b))
    return coinc(t,u,1),coinc(1.,u,0),coinc(1.,1.,0)

def logL(pos,neg,n):
    return pos*np.log1p(bet)+neg*np.log1p(-bet)-n*np.log1p(bet*budget)

def power(pp,pm,n):
    # Binomial mixture for a fixed total n. No trials are removed.
    mass=pp+pm
    lo,hi=binom.ppf([1.e-13,1-1.e-13],n,mass).astype(int)
    h=np.arange(lo,hi+1)
    req=(np.log(level)+n*np.log1p(bet*budget)-h*np.log1p(-bet))/(np.log1p(bet)-np.log1p(-bet))
    return binom.pmf(h,n,mass)@binom.sf(np.ceil(req)-1,h,pp/mass)

for name,mu in (("weak",.08),("dim",.02),("bright",.37),("null",None)):
    if mu is None:
        p,q,r=.004,.002,.004
    else:
        p,q,r=quantum(mu)
    pp,pm=.4*p,.4*q+.2*r
    for n in (100000,250000,500000,750000,1000000,1500000,2000000):
        exact=power(pp,pm,n)
        N=40000
        P,M,_=rng.multinomial(n,[pp,pm,1-pp-pm],size=N).T
        observed=np.mean(logL(P,M,n)>=np.log(level))
        tol=5*np.sqrt(exact*(1-exact)/N)+.0002
        assert abs(exact-observed)<tol
        rows.append(dict(case=name,pumps=n,p=p,q=q,r=r,excess=p-q-r/2,mean=pp-pm,
                         mean_log=logL(n*pp,n*pm,n),power=exact,MC=observed,tolerance=tol))
    print(name,p,q,r,p-q-r/2,exact,observed)
save("angles-filter-data",rows)
save("angles-filter-tests",tests)
fig,(a,b)=figure("angles-filter","A transmission margin and a finite trial test")
c=np.linspace(0,.11,128)
h=np.sqrt((1+c)/2)
a.plot(c,100*(1-h)/(1+h),color=blue,lw=2,label="Largest allowed ratio")
a.axhline(100*t*1.005/.995,ls="--",color=orange,label="Worst calibrated ratio")
a.axvline(.02,color=green,ls=":",label="Axis tolerance")
a.set_xlabel("Largest absolute dot product between A axes")
a.set_ylabel("Dim / full power (%)")
a.set_title("Validity of the classical bound",fontsize=10)
a.legend(fontsize=8)
for name,col in (("weak",blue),("dim",green),("bright",orange)):
    data=[s for s in rows if s["case"]==name]
    b.plot([s["pumps"]/1e6 for s in data],[100*s["power"] for s in data],"o-",ms=4,
           color=col,label={"weak":"Mean 0.08","dim":"Mean 0.02","bright":"Mean 0.37"}[name])
b.set_xlabel("Scheduled pumps (millions)")
b.set_ylabel("Chance of rejecting the classical model (%)")
b.set_title("Nominal predictions for each fixed run length",fontsize=10)
b.legend(fontsize=8,loc="center right")
finish(fig,"angles-filter")
