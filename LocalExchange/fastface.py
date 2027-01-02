"""Shortest arcs between specified starts and exits. The planner uses the exit."""
from common import np,figure,finish,save,blue,green,orange,gray
from scipy.integrate import solve_ivp
name='fastface'
rng=np.random.default_rng(8426)
data=[]
checks=[]
bins=[]
costs=[]
fig,(a,b)=figure(name,'A finite speed limits how early a wave can go dark',(11.2,4.25))
s=np.linspace(0,np.pi/2,201)
for p,col in [(np.array([.7,.3]),blue),(np.array([.6,.3,.1]),orange),
              (np.array([.4,.3,.2,.1]),green),(np.array([.999,.001]),gray)]:
    m=len(p)
    n=m-1
    N=2**17
    z=rng.normal(size=(N,m))+1j*rng.normal(size=(N,m))
    z/=np.linalg.norm(z,axis=1,keepdims=True)
    X=abs(z)**2
    score=X/p
    first=np.argmin(score,axis=1)
    R=score.min(axis=1)
    Y=(X-R[:,None]*p)/(1-R[:,None])
    Y[np.arange(N),first]=0.
    Y/=Y.sum(axis=1,keepdims=True)
    target=np.sqrt(Y)*(z/abs(z))
    theta=2*np.arcsin(np.linalg.norm(z-target,axis=1)/2)
    T=np.arcsin(np.sqrt(R))
    old=-np.log1p(-R)
    V=theta/T
    sharp=np.arcsin(np.sqrt(R*(1-min(p))))
    assert np.all(theta<sharp+1e-10) and V.max()<=1+1e-10
    speed0=theta/old
    H=Y[np.arange(N),(first+1)%m]
    u=1-(1-H)**(m-2) if m>2 else np.zeros(N)
    costs.append(dict(m=m,p1=p[0],N=N,max_speed=max(V),mean_T=T.mean(),mean_SE=T.std()/np.sqrt(N),
              K=(V*theta).mean(),unbounded_old=max(speed0),fraction_old_over=np.mean(speed0>1),
              old_K=(theta*speed0).mean(),max_fixed_ratio=max(theta/sharp)))
    for t in [.01,.05,.20,np.pi/4,1.2,1.55]:
        F=1-np.cos(t)**(2*n)
        late=T>t
        rate=np.mean(~late)
        data.append(dict(m=m,p1=p[0],s=t,limit=F,observed=rate,old=1-np.exp(-n*t),
                 first_ready=np.mean(~late&(first==0)),first_prediction=p[0]*F,N=N))
        if N*min(F,1-F)>20: assert abs(rate-F)<6*np.sqrt(F*(1-F)/N)
    nt=4
    nu=3 if m>2 else 1
    for i in range(m):
        for j in range(nt):
            for k in range(nu):
                v=(1-R)**n
                count=np.sum((first==i)&(u*nu>=k)&(u*nu<k+1)&(v*nt>=j)&(v*nt<j+1))
                q=p[i]/(nt*nu)
                zscore=(count-q*N)/np.sqrt(q*(1-q)*N)
                if N*q>=20: assert abs(zscore)<6
                bins.append(dict(m=m,p1=p[0],face=i+1,tbin=j,coord=k,N=N,actual=count,target=N*q,z=zscore))
    for j in list(range(15))+[T.argmin(),T.argmax(),V.argmax()]:
        w=z[j]
        d=(target[j]-np.cos(theta[j])*w)/np.sin(theta[j])
        d=d-w*np.vdot(w,d)
        d/=np.linalg.norm(d)
        A=1j*V[j]*(np.outer(d,w.conj())-np.outer(w,d.conj()))
        assert max(abs(np.linalg.eigvalsh(A)))<=1+1e-10
        errs=[]
        for tol in (1e-8,1e-12):
            sol=solve_ivp(lambda t,x:-1j*A@x,(0,T[j]),w,rtol=tol,atol=tol*.01,method='DOP853',dense_output=True)
            assert sol.success
            frac=np.arange(33)/32
            q=sol.sol(frac*T[j]).T
            ref=np.cos(frac*theta[j])[:,None]*w+np.sin(frac*theta[j])[:,None]*d
            errs.append(max(np.max(abs(q-ref)),max(abs(q[-1]-target[j]))))
        assert errs[1]<1e-8
        checks.append(dict(m=m,p1=p[0],T=T[j],theta=theta[j],v=V[j],err=errs[1],coarse=errs[0],
                           end=abs(q[-1,first[j]])**2,pre=np.min(abs(q[:-1])**2)))
    if p[0]<.99:
        a.plot(s,1-np.cos(s)**(2*n),color=col,label=f'{m} channels')
        a.plot(s,1-np.exp(-n*s),color=col,ls='--')
    if m==3:
        ids=np.argsort(T)[::65]
        b.scatter(T[ids],V[ids],s=4,color=orange,label='Quarter-turn clock')
        b.scatter(T[ids],speed0[ids],s=3,color=gray,label='Exponential clock')
a.set(xlabel='Deadline × speed bound',ylabel='Fraction resolved',title='Dashed clocks are too fast near zero')
a.legend(fontsize=9,loc='lower right')
b.set(xlabel='Quarter-turn time for the same launch',ylabel='Required speed / bound',title='Three channels, 60 / 30 / 10',ylim=(0,3))
b.axhline(1,color=blue,ls=':')
b.legend(fontsize=9)
finish(fig,name)
save(name+'-data',data)
save(name+'-trials',bins)
save(name+'-checks',checks)
save(name+'-cost',costs)
print(max(q['err'] for q in checks))
