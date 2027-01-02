"""65X. From three binary readings to a minimal reversible generator."""
from common import np, save, figure, finish, blue, orange,green,gray
from scipy.linalg import expm
rng=np.random.default_rng(65024)
tol=1.e-10


def record(pi,P,y):
    # Sum all hidden paths into the eight visible bins.
    law=np.zeros((2,2,2))
    for i,j,k in np.ndindex((len(pi),)*3):
        law[y[i],y[j],y[k]]+=pi[i]*P[i,j]*P[j,k]
    assert abs(law.sum()-1)<tol and abs(law-law.transpose(2,1,0)).max()<tol
    return law


def stats(law):
    return law[:,0].sum(),law[0,1].sum(),law[1,0,1],law[0,1,0]


def expected(q,e,z,w):
    return np.array([q-2*e+z,e-z,w,e-w,e-z,z,e-w,1-q-2*e+w]).reshape(2,2,2)


def make(q,e,z,w,reset=0.,discrete=False):
    if e==0:
        return np.array([q,1-q]),np.eye(2),np.array([0,1])
    masses=np.array([q,1-q])
    other=masses[::-1]
    f=(e-reset*q*(1-q))/(1-reset)
    change=(np.array([z,w])-2*reset*other*e+reset**2*masses*other**2)/(1-reset)**2
    h=change/f
    active=f/h
    assert (active<=masses+tol).all() and f>0 and (h>0).all()
    frozen=masses-active
    use=np.nonzero(frozen>1.e-12)[0]
    pi=np.r_[active,frozen[use]]
    pi/=pi.sum()
    y=np.r_[0,1,use].astype(int)
    block=np.array([[-h[0],h[0]],[h[1],-h[1]]])
    if discrete:
        assert reset==0 and h.max()<=1+tol
        P=np.eye(len(pi))
        P[:2,:2]+=block
    else:
        assert h.sum()<1
        L=np.zeros((len(pi),len(pi)))
        L[:2,:2]=-np.log1p(-h.sum())/h.sum()*block
        L+=-np.log1p(-reset)*(pi[None,:]-np.eye(len(pi)))
        P=expm(L)
        if reset>0:
            assert (L[~np.eye(len(pi),dtype=bool)]>0).all()
    assert abs((pi[:,None]*P)-(pi[:,None]*P).T).max()<tol
    assert abs(record(pi,P,y)-expected(q,e,z,w)).max()<tol
    return pi,P,y


def connected(q,e,z,w):
    eta=.20
    while True:
        f=(e-eta*q*(1-q))/(1-eta)
        S=(z+w-2*eta*e+eta**2*q*(1-q))/(1-eta)**2
        if f>0 and S<f:
            return eta,make(q,e,z,w,eta)
        eta/=2
        assert eta>1.e-14


checks=[]
for i in range(180):
    n=int(rng.integers(3,11))
    y=np.arange(n)%2
    p=rng.uniform(.3,1,n)
    p/=p.sum()
    f=rng.uniform(size=(n,n))
    L=(f+f.T)/p[:,None]
    L-=np.diag(L.sum(axis=1))
    time=rng.uniform(.05,1.)/n**2
    P=expm(time*L)
    t=record(p,P,y)
    q,e,z,w=stats(t)
    assert z+w<e and q*z>=e*e-tol and (1-q)*w>=e*e-tol
    reset,(pp,T,Y)=connected(q,e,z,w)
    err=abs(record(pp,T,Y)-t).max()
    assert err<tol
    checks.append(dict(source_states=n,model_states=len(pp),reset=reset,q=q,e=e,z=z,w=w,error=err))
save('threebits-check',checks)

models={}
examples=[('discrete only',.5,.2,.14,.11,True),
          ('same one step',.5,.2,.09,.09,False),
          ('65V',.5,.125,5/64,1/32,False),
          ('both fixed rates',.5,.2,.08,.08,False),
          ('frozen',.5,0.,0.,0.,False)]
for label,q,e,z,w,disc in examples:
    models[label]=make(q,e,z,w,discrete=disc)
    if e>0 and not disc:
        reset,model=connected(q,e,z,w)
        models[label+' connected']=model
assert [len(models[k][0]) for k in ('same one step connected','65V connected','both fixed rates connected')]==[4,3,2]

# Rebuild a connected 65W example at an independently chosen excess.
from scipy.optimize import brentq
v=(7+np.sqrt(33))/16
h=v-.05
lo=.25-(5/32-.25**2)/(h-.25)
p=np.array([h-.25,.25-lo])/(h-lo)
eta=.005
a=(np.array([lo,h])-.5*eta)/(1-eta)
speed=brentq(lambda x:.5*p@(1/(1-a/x))-1,a.max()+1.e-8,1.)
p4=np.ravel(np.column_stack((.5*p,.5*p*a/(speed-a))))
T=-np.log1p(-eta)*(p4[None,:]-np.eye(4))
for i,t in enumerate(a/speed):
    T[2*i:2*i+2,2*i:2*i+2]+=-np.log(1-speed)*np.array([[-t,t],[1-t,t-1]])
models['65W']=(p4,expm(T),np.array([0,1,0,1]))
models['65W remade']=connected(*stats(record(*models['65W'])))[1]

rows=[]
trials=[]
N=20000
for name,(p,P,y) in models.items():
    law=record(p,P,y)
    q,e,z,w=stats(law)
    assert abs(expected(q,e,z,w)-law).max()<tol
    rows.append(dict(case=name,states=len(p),q=q,e=e,z=z,w=w,bound=e-z-w,
                     var0=z/q-(e/q)**2,var1=w/(1-q)-(e/(1-q))**2,
                     **{'p'+''.join(map(str,k)):law[k] for k in np.ndindex(2,2,2)}))
    n=rng.multinomial(N,law.ravel())
    pay=np.array([0.,-.25,.5,-.25,-.25,.5,-.25,0.])
    stat=n@pay/N
    assert abs(law.ravel()@pay-(z+w-e))<tol
    trials.append(dict(case=name,expected=z+w-e,observed=stat,reject=int(stat>.025)))
assert sum(r['reject'] for r in trials)==1 and trials[0]['reject']==1
save('threebits-data',rows)
save('threebits-trials',trials)
lag=[]
for name in ['same one step','same one step connected','65V','65V connected','65W','65W remade']:
    p,P,y=models[name]
    for k in range(13):
        lag.append(dict(case=name,steps=k,change=(p*(1-y))@np.linalg.matrix_power(P,k)@y*2))
save('threebits-lag',lag)
fig,(a,b)=figure('threebits','Three readings constrain the dynamics but do not fix later changes')
a.fill([.08,.12,.08],[.08,.08,.12],color=green,alpha=.19)
a.plot([.08,.12],[.12,.08],c=green,ls='--',lw=1.5)
a.axhline(.08,c=gray,ls=':')
a.axvline(.08,c=gray,ls=':')
a.scatter([.09,.14],[.09,.11],color=[blue,orange],zorder=4)
a.text(.091,.091,'Thermal',color=blue,fontsize=9)
a.text(.139,.112,'Discrete only',ha='right',color=orange,fontsize=9)
a.set(xlim=(.07,.15),ylim=(.068,.13),xlabel='Probability of 101',ylabel='Probability of 010')
a.set_title('40% change probability per interval',fontsize=10)
for name,col,label in [('65V',blue,'One isolated state'),('65V connected',orange,'All states connected')]:
    pts=[r for r in lag if r['case']==name]
    b.plot([r['steps'] for r in pts],[r['change'] for r in pts],color=col,marker='o',ms=3,label=label)
b.axvline(2,c=gray,ls=':')
b.set(xlabel='Delay in sampling intervals',ylabel='Probability of different endpoint bits')
b.legend(fontsize=8)
finish(fig,'threebits')
