"""91X. One carried optical mode and a binary meter with many deadlines."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.optimize import minimize, LinearConstraint
name='onememory'
rng=np.random.default_rng(91024)


def best(p,w,L):
    P=np.cumsum(p)
    def score(x):
        return .5-w@np.minimum(P,x)/4+L*x/(4*(1-x))
    points=[0.,.5,*P]
    for lo,hi in zip(np.r_[0,P[:-1]],P):
        rate=w[P>(lo+hi)/2].sum()
        if rate:
            points.append(np.clip(1-np.sqrt(L/rate),lo,hi))
    x=min(points,key=score)
    return np.minimum(x,P),score(x)


def separate(p,w,L):
    # Optimize every removed mass. Use a direct two-port terminal risk.
    P=np.cumsum(p)
    def obj(e):
        x=e.sum()
        a=(np.sqrt(max(0,.5-x))+np.sqrt(.5))**2/2
        b=(np.sqrt(max(0,.5-x))-np.sqrt(.5))**2/2
        return w@(.5-.25*np.cumsum(e))+L*(x/4+a*b/(a+b))
    cons=LinearConstraint(np.tril(np.ones((len(w),len(w)))),0,P)
    result=minimize(obj,p*.3,method='SLSQP',bounds=[(0,.5)]*len(p),
                    constraints=[cons],options=dict(ftol=2e-13,maxiter=500))
    assert result.success and max(np.cumsum(result.x)-P)<1.e-8
    return result.fun


def loss(prob,w,L):
    # Each row is an output port after signal propagation.
    n=len(w)
    a=prob[:,0]/np.maximum(prob.sum(axis=1),1e-25)
    times=np.minimum(np.arange(n+2),n)
    bank=(np.arange(n+1)[None,:]>=times[:,None])*a[:,None]
    J=(bank[:,:,None]-np.array([1.,0.]))**2
    c=np.r_[w,L]@J
    assert np.max(abs(prob.sum(axis=0)-1))<1.e-8
    return np.sum(prob*c)/2,a,c.ravel(),prob.ravel()/2


def optical(p,w,L,cumulative,phase):
    # One retained amplitude, a newly arriving bin, and one tap.
    mem=0j
    hits=[]
    for weight,arg,e in zip(p,phase,np.diff(np.r_[0.,cumulative])):
        inp=np.array([mem,np.sqrt(weight)*np.exp(1j*arg)])
        r=np.linalg.norm(inp)
        collect=np.array([inp.conj(),[-inp[1],inp[0]]])/r
        t=np.sqrt(np.clip(e/r**2,0,1))
        v=np.sqrt(1-t*t)
        U=np.array([[t,v],[v,-t]])@collect
        assert np.linalg.norm(U.conj().T@U-np.eye(2))<1.e-8
        tap,mem=U@inp
        hits.append([abs(tap)**2]*2)
    inputs=np.array([[mem,mem],[1/np.sqrt(2),-1/np.sqrt(2)]])
    end=np.array([[1,1],[1,-1]])/np.sqrt(2)
    ports=abs(end@inputs)**2
    erased=abs(end)**2@abs(inputs)**2
    score,amount,cost,law=loss(np.vstack([hits,ports]),w,L)
    dark=loss(np.vstack([hits,erased]),w,L)[0]
    return score,amount[-2:],dark,cost,law


def case(n,L,irregular,do_search=True):
    p=.5*(rng.dirichlet(np.ones(n)) if irregular else np.ones(n)/n)
    w=rng.dirichlet(np.ones(n)) if irregular else np.ones(n)/n
    phase=rng.uniform(-np.pi,np.pi,n)
    cumulative,J=best(p,w,L)
    x=cumulative[-1]
    s,a,d,_,_=optical(p,w,L,cumulative,phase)
    flat=optical(p,w,L,2*x*p.cumsum(),phase)[0]
    opt=separate(p,w,L) if do_search else J
    assert abs(J-s)<1.e-8 and abs(opt-J)<1.e-7 and J<=flat+1e-8
    return dict(slots=n,irregular=int(irregular),last=L,x=x,predicted=J,measured=s,
                variable_search=opt if do_search else '',equal_fraction=flat,
                wait=.5,tap_all=optical(p,w,L,p.cumsum(),phase)[0],erased=d,
                higher=a[0],lower=a[1])


rows=[case(n,L,b) for n in [8,1,2,5,13,21] for b in [False,True]
      for L in [9/32,.001,.1,.4,.9,1,1.3,0]]
save(name+'-data',rows)
grid=[case(2**k,9/32,False,False) for k in range(1,11)]
save(name+'-grid',grid)


def gram(B):
    return B.conj().T@B


def price(E):
    q=E.trace().real
    return abs(E[0,1])**2/q if q else 0.


def fullpairs(n):
    # A complex pair with two modes per date. Store both directions
    # after the first date, then transfer a part of the following tap back.
    B=rng.normal(size=(2*n,2))+1j*rng.normal(size=(2*n,2))
    B/=np.linalg.norm(B,axis=0)
    w=rng.dirichlet(np.ones(n))
    last=np.sum(w[1:])
    G=gram(B[:2])
    E=gram(B[2:4])
    e=min(.5,.5*np.linalg.eigvalsh(G).min()/np.linalg.eigvalsh(E).max())
    R=G-e*E
    assert np.linalg.eigvalsh(R).min()>-1.e-8
    old=last*(E[0,0].real-price(E))
    new=(e+(1-e)*last)*(E[0,0].real-price(E))
    assert new>old
    # Direct optical projection on an independent optical sequence.
    mem=np.empty((0,2),complex)
    grams=np.zeros((2,2),complex)
    measured=predicted=0.
    for j in range(n):
        raw=np.vstack([mem,B[2*j:2*j+2]])
        d=len(raw)
        U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        pair=U@raw
        hit,mem=(pair[:-1],pair[-1:]) if j<n-1 else (pair,pair[:0])
        F=gram(hit)
        grams+=F
        assert np.linalg.norm(gram(B[:2*j+2])-grams-gram(mem))<1.e-8
        _,V=np.linalg.eigh(hit@np.diag([1,-1])@hit.conj().T)
        prob=abs(V.conj().T@hit)**2
        a=prob[:,0]/np.maximum(prob.sum(axis=1),1e-25)
        measured+=np.sum(prob*(a[:,None]-np.array([1.,0.]))**2)*w[j:].sum()/2
        measured+=prob[:,0].sum()*w[:j].sum()/2
        predicted+=(F[0,0].real*w[:j].sum()+price(F)*w[j:].sum())/2
    assert abs(measured-predicted)<1.e-8
    return dict(slots=n,move=e,twice_improvement=new-old,measured=measured,
                predicted=predicted,overlap=abs(gram(B)[0,1]))


save(name+'-pairs',[fullpairs(n) for n in [3,4,9,15] for _ in range(40)])
p=np.ones(8)/16
w=2*p
L=9/32
cum,J=best(p,w,L)
N=200000
rad=.001+(1+L)*np.sqrt(np.log(400)/(2*N))


def trial(loss_rate):
    risks=[]
    for tap,missing in [(cum,1+L),(.5*p.cumsum(),0.)]:
        score,a,d,cost,law=optical(p,w,L,tap,np.zeros(8))
        counts=rng.multinomial(N,np.r_[law*(1-loss_rate),loss_rate],size=12000)
        risks.append(counts@np.r_[cost,missing]/N)
    gap=risks[1]-risks[0]
    detect=gap>2*rad
    return dict(missing=loss_rate,N=N,mean_gap=gap.mean(),cutoff=2*rad,
                power=detect.mean(),mc_se=detect.std()/np.sqrt(len(gap)))


save(name+'-power',[trial(x) for x in [0,.0005,.001,.002,.003,.005,.01,.02]])
fig,(ax,bx)=figure(name,'Two signals with a shared beginning and opposite endings',(10.6,4.1))
x=np.arange(9)
for y,label,color in [(np.r_[0,p.cumsum()],'Arrived',gray),
                     (np.r_[0,cum],'Use earliest slots',blue),
                     (np.r_[0,p.cumsum()/2],'Take half of each',orange)]:
    ax.plot(x,y,marker='o',color=color,label=label)
ax.set(xlabel='Completed early slots',ylabel='Cumulative probability',
       title='Same total read out before the last sign')
ax.legend(fontsize=8)
xx=np.linspace(0,.5,501)
for v,color in [(.1,green),(9/32,blue),(.5,orange),(1,gray)]:
    vals=[.5-w@np.minimum(p.cumsum(),z)/4+v*z/(4*(1-z)) for z in xx]
    bx.plot(xx,vals,label='Final weight '+str(v),color=color)
    k=int(np.argmin(vals))
    bx.plot(xx[k],vals[k],'o',color=color)
bx.set(xlabel='Probability read out before the last sign',ylabel='Mean weighted squared error',
       title='A more important final reading rewards waiting')
bx.legend(fontsize=8)
finish(fig,name)
