"""66H. Passive chains and nested tails. No normalization by arrivals."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(66008)


def model(n,k):
    A=-k*(np.eye(n)+2*np.tril(np.ones((n,n)),-1))
    b=np.full(n,np.sqrt(2*k))
    assert np.max(abs(A+A.T+np.outer(b,b)))<1.e-10
    return A,b


def simulate(n,k):
    # Directly pass the output to the next cavity, integrating flux at the end.
    x=np.zeros(n+1)
    tails=[]
    for l,r in ((0,1),(1,2),(2,18)):
        def rhs(t,x):
            y=float(l==0)
            v=[]
            for q in x[:-1]:
                v.append(-k*q+np.sqrt(2*k)*y)
                y-=np.sqrt(2*k)*q
            return v+[y*y]
        run=solve_ivp(rhs,(l,r),x,rtol=3.e-12,atol=1.e-14,method='DOP853')
        assert run.success
        x=run.y[:,-1]
        assert abs(x[-1]+x[:-1]@x[:-1]-1)<1.e-8
        tails.append(1-x[-1])
    return np.array(tails)


def matrix(n,k,j=0):
    A,b=model(n,k)
    U=expm(A)
    # Drive during [0,1] with a normalized harmonic.
    x=np.linalg.solve(2j*np.pi*j*np.eye(n)-A,(np.eye(n)-U)@b)
    return U,x


rows=[]
for n in [1,2,3,4]:
    for k in [.35,.8,1.6,2.,3.,6.]:
        observed=simulate(n,k)
        U,x=matrix(n,k)
        exact=np.array([np.linalg.norm(np.linalg.matrix_power(U,j)@x)**2 for j in [0,1,17]])
        err=max(abs(exact-observed))
        assert err<1.e-8
        u,v,w=exact
        rows.append(dict(modes=n,rate=k,end=u,after_wait=v,after_read=w,error=err,score=u+v-2*w))
save('tailcount-data',rows)
checks=[]
for n in [1,2,4]:
    U,x=matrix(n,1.6)
    C=np.zeros((n,n))
    for j in range(129):
        _,x=matrix(n,1.6,j)
        C+=np.outer(x,x.conj()).real*(1 if j==0 else 2)
        if j not in [0,1,2,4,8,16,32,64,128]:
            continue
        for K in (0,1,3,7,15):
            value=0.
            step=C.copy()
            for _ in range(K+1):
                value+=np.trace(step)
                step=U@step@U.T
            upper=n-np.linalg.norm(np.linalg.matrix_power(U,K+1))**2
            assert value<=upper+1.e-9
            checks.append(dict(modes=n,carriers=2*j+1,last_lag=K,sum=value,all_carriers=upper))
save('tailcount-check',checks)
trials=[]
for n,loss,label in [(1,1.,'one'),(2,1.,'two'),(2,.8,'two attenuated'),(0,1.,'external delay')]:
    if n:
        row=next(q for q in rows if q['modes']==n and q['rate']==1.6)
        u,v,w=(row[key]*loss for key in ['end','after_wait','after_read'])
    else:
        u,v,w=1,1,0
    counts=rng.multinomial(10000,[1-u+w,u-v,v-w])
    trials.append(dict(case=label,expected=u+v-2*w,zero=counts[0],one=counts[1],two=counts[2],
                       mean=counts@[0,1,2]/10000))
save('tailcount-trials',trials)
fig,(a,b)=figure('tailcount','A late histogram can rule out a single storage mode')
for n,col in [(1,orange),(2,blue),(4,green)]:
    A,_=model(n,1.6)
    _,x=matrix(n,1.6)
    d=np.linspace(0,5,401)
    a.plot(d,[np.linalg.norm(expm(t*A)@x)**2 for t in d],c=col,label=str(n)+' mode'+('s' if n>1 else ''))
    a.scatter([0.,1.],[np.vdot(x,x).real,(np.linalg.norm(expm(A)@x))**2],c=col,s=14)
    subset=[v for v in checks if v['modes']==n and v['last_lag']==15]
    b.semilogx([v['carriers'] for v in subset],[v['sum'] for v in subset],'.-',c=col)
    b.axhline(n,c=col,lw=.7,ls='--')
a.axvline(1,color=gray,ls=':',lw=1.)
a.set(xlabel='Wait after pulse in pulse lengths',ylabel='Fraction still to emerge',ylim=(0,1.08))
a.legend(fontsize=8)
b.set(xlabel='Number of orthogonal input shapes',ylabel='Sum of late fractions over 16 cutoffs',ylim=(0,4.26))
finish(fig,'tailcount')
