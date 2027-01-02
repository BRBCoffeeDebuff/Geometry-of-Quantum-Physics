"""One observed closure, a forward-only calibration and a nonreciprocal control."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm,schur
from scipy.stats import beta

name='forwardecho'
rng=np.random.default_rng(75022)
temp=np.array([.4,4.4])
x=np.eye(4,dtype=complex)
a=x[0]
f=x[2]
g=(x[1]+1j*x[3])/np.sqrt(2)
w=(x[1]-1j*x[3])/np.sqrt(2)
charge=np.arange(1,4)/4


def H(U):
    assert np.linalg.norm(U.conj().T@U-np.eye(len(U)))<1.e-9
    T,B=schur(U,output='complex')
    K=(B*(-np.angle(T.diagonal())))@B.conj().T
    assert np.linalg.norm(expm(-1j*K)-U)<1.e-9
    return K


def ratio(p):
    return p[0,1]*p[1,0]/(p[0,0]*p[1,1])


def backing(b,r):
    return np.exp(-b*r)/(1+sum(np.exp(-b*r)))


def rates(y,q=charge):
    return np.array([[np.sum(abs(y[1:])**2*backing(b,q)*backing(d,1-q))
                     for d in temp] for b in temp])


def cap(p,F):
    z=np.clip((1.-F)/np.maximum(p,1.e-16),0.,.5)
    z=np.where(p<=1.e-16,.5,z)
    return 1+2*z*(1-z)*(np.cosh(4.)-1)


def dyad(a,b):
    return np.outer(a,b.conj())


def cycle(first,second):
    return dyad(first,a)+dyad(second,first)+dyad(a,second)+dyad(w,w)


def partial(err,first,other):
    y=np.sqrt(1-err)*first+np.sqrt(err)*other
    z=-np.sqrt(err)*first+np.sqrt(1-err)*other
    return dyad(first,a)+dyad(a,y)+dyad(other,z)+dyad(w,w)


data=[]
cases={}
def run(label,U,s=1.,q=charge,marked=True,phase=.23):
    K=H(U)+phase*np.eye(len(U))
    v=expm(-1j*K)@a
    back=expm(1j*s*K)@a
    F=abs(np.vdot(a,expm(-1j*(s+1)*K)@a))**2
    p=1-abs(v[0])**2
    assert abs(F-abs(np.vdot(v,back))**2)<1.e-9
    table=rates(back,q)
    if F>1-1.e-10:
        assert np.linalg.norm(table-rates(v,q))<1.e-9
    if marked:
        assert np.max(abs(v[1:])**2)>p-1.e-8
        assert ratio(table)<=cap(p,F)+1.e-8
    data.append(dict(law=label,delay=s,success=p,return_full=F,forward_ratio=ratio(rates(v,q)),
                     seen=ratio(table),ceiling=cap(p,F)))
    cases[label]=(table,p,F)


run('false positive',cycle(f,g))
run('false negative',cycle(g,f),marked=False)
run('fixed after cycle',cycle(f,g),s=2)
run('split after cycle',cycle(g,f),s=2,marked=False)
tight=[]
for e in [0.,.0001,.001,.005,.01,.025,.05,.1,.2,.35,.5,.8,1.]:
    U=partial(e,x[1],x[3])
    # A fourth mode orthogonal to the two extreme charges.
    U=U-dyad(w,w)+dyad(x[2],x[2])
    run('endpoint '+str(e),U,q=np.array([0.,.5,1.]))
    tight.append(data[-1])
    if e<=.5:
        assert abs(data[-1]['seen']-cap(1.,1.-e))<1.e-8
    run('realistic '+str(e),partial(e,f,g))
# Random tests of the conditional overlap bound with imperfect marking.
random=[]
for j in range(100):
    p=rng.uniform(.01,1.)
    q=rng.uniform(.01,1.)
    u=rng.uniform()
    theta=rng.uniform(0,2*np.pi)
    v=np.sqrt(p)*f+np.sqrt(1-p)*a
    y=np.sqrt(q)*(np.sqrt(u)*f+np.sqrt(1-u)*g)+np.exp(1j*theta)*np.sqrt(1-q)*a
    F=abs(np.vdot(v,y))**2
    assert p*(1-u)<=1-F+1.e-10
    assert ratio(rates(y))<=cap(p,F)+1.e-8
    random.append(dict(run=j,success=p,mass=u,closure=F,allowed=(1-F)/p))
save(name+'-data',data)
save(name+'-overlap',random)
# A missed environmental tag can make the detected "input" much larger.
# A four-cycle |I> -> f -> |I with changed flag> -> g -> |I>.
aux=np.eye(5,dtype=complex)[4]
A,F,G,W=[np.r_[v,0.] for v in (a,f,g,w)]
U=dyad(F,A)+dyad(aux,F)+dyad(G,aux)+dyad(A,G)+dyad(W,W)
K=H(U)
late=expm(-2j*K)@A
broken=expm(1j*K)@A
assert abs(late[-1])**2>1-1.e-9 and abs(late[0])**2<1.e-10
assert abs(ratio(rates(broken[:4]))-np.cosh(1.)**2)<1.e-8
fake=rates(broken[:4])+rates((expm(1j*K)@aux)[:4])
assert abs(ratio(fake)-((1+np.cosh(1))/2)**2)<1.e-9
cases['visible only']=(fake,1.,1.)
# Perfect transfer to an arm label but a continuum of nonreciprocal return probabilities.
scan=[]
K=H(cycle(f,g))
for s in np.linspace(.35,3.0,213):
    y=expm(1j*K*s)@a
    if np.linalg.norm(y[1:])<1.e-7:
        continue
    p=abs(np.vdot(a,expm(-1j*K*(1+s))@a))**2
    read=ratio(rates(y))
    assert read<=cap(1.,p)+1.e-9
    scan.append(dict(s=s,full=p,ratio=read,ceiling=cap(1.,p)))
save(name+'-times',scan)

alpha=.001/6
N=131072
n=16384
def lower(x,n):
    return np.where(x==0,0,beta.ppf(alpha,np.maximum(x,1),n-x+1))


def upper(x,n):
    return np.where(x==n,1,beta.isf(alpha,x+1,np.maximum(n-x,1)))


trials=[]
direction=np.array([[-1.,1.],[1.,-1.]])
for label,sign in [('false positive',1),('fixed after cycle',1),('split after cycle',0),
                   ('split after cycle',-1),('endpoint 0.025',1),('visible only',0)]:
    R,p,F=cases[label]
    y=rng.binomial(N,R*np.exp(.01*sign*direction),size=(20000,2,2))
    counts=rng.binomial(n,np.clip(np.array([p,F])+.0002*sign,0,1),size=(20000,2))
    lo=np.maximum(0,lower(counts,n)-.0002)
    L=lower(y[:,0,1],N)*lower(y[:,1,0],N)/(upper(y[:,0,0],N)*upper(y[:,1,1],N))
    B=cap(lo[:,0],lo[:,1])
    trials.append(dict(law=label,adverse=sign,n=N,extra=n,median_lower=np.median(L),
                       median_cap=np.median(B),without=sum(L>np.exp(.04)),
                       reject=sum(L>B*np.exp(.04)),repeats=len(L)))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'One return of the complete input can replace a physical inverse',(12.3,4.25))
u=np.array([z['s'] for z in scan])
l.plot(u,[z['ratio'] for z in scan],color=orange,label='Apparent thermal ratio',lw=2)
l.plot(u,[z['full'] for z in scan],color=blue,label='Full return after both legs',lw=2)
l.axvline(1,color=gray,ls=':',ymax=.78)
l.axvline(2,color=gray,ls=':',ymax=.78)
l.set(title='Fixed forward deposit, variable appearance',xlabel='Duration of the thermal run',ylabel='Ratio or probability',ylim=(-.12,3.22))
l.legend(loc='upper center',fontsize=8)
e=np.linspace(0,.5,150)
r.plot(e,cap(1.,1.-e),lw=2,color=blue,label='Fixed-deposit ceiling')
r.scatter([1-z['return_full'] for z in tight if z['return_full']>.499],
          [z['seen'] for z in tight if z['return_full']>.499],color=green,label='Explicit steady drive',zorder=5)
r.axhline(np.cosh(1)**2,color=orange,ls='--',label='Quarter or three quarters')
r.set(title='A false signal due to imperfect return',xlabel='Probability of missing the complete input',
      ylabel='Thermal ratio',ylim=(0.,16.3))
r.legend(loc='center right',fontsize=8)
finish(fig,name)
