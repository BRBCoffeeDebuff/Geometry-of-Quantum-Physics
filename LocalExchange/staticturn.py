"""Interrupt one constant unitary, even if there are further unresolved modes."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm,null_space

name='staticturn'
rng=np.random.default_rng(75015)
pi=np.pi
a=.30
g=np.arcsin(a)
h=g/2
L=pi/4+h
T=2*L
k=np.cos(g)
s=np.sqrt(2.)
c=np.array([1.,-s*k,1.])
times=np.array([0,L-h,L,L+h,T])
proj=np.array([[1.,0.],[1/s,1/s],[0.,1.]])
ratio=h/L
odd=8*h*(L*L-h*h)/6
even=16*h*h*(L*L-h*h)/24
cap=s*(odd+even+abs(1-ratio**2-k))
n=16384
cut=cap+.001*s*(ratio+ratio**2)+.008*sum(abs(c))+np.sqrt(2*c@c*np.log(1000)/n)


def visible(z):
    x,y=z.reshape(2,-1)
    m=2*np.vdot(x,y)
    return np.array([m.real,m.imag,np.linalg.norm(x)**2-np.linalg.norm(y)**2])


def output(R):
    return (proj*R[1:4,:2]).sum(axis=1)


def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/abs(np.diag(r)))


def poles(m,mix,phi):
    u=np.eye(2*m,dtype=complex)[:,0]
    v=np.zeros_like(u)
    v[m]=np.cos(mix)*np.exp(1j*phi)
    if m>1:
        v[m+1]=np.sin(mix)
    return np.column_stack((u,v))


def dynamic(m,spread,phase,angle):
    # Paired energies about zero, with a marked positive and negative cosine.
    # The one linear constraint on weights enforces an orthogonal final state.
    if m==1:
        D=np.array([pi/(2*T)*spread])
        w=np.ones(1)
    else:
        D=np.r_[rng.uniform(0,.79,size=m-1),spread]
        b=rng.dirichlet(np.ones(m-1))
        q=b@np.cos(D[:-1]*T)
        r=np.cos(D[-1]*T)
        w=np.r_[-r*b,q]/(q-r)
    E=np.r_[D,-D]
    u=np.sqrt(np.r_[w,w]/2)
    A=np.column_stack((u,u*np.exp(-1j*E*T)))
    assert np.linalg.norm(A.conj().T@A-np.eye(2))<1.e-12
    B=poles(m,angle,phase)
    R=B@A.conj().T
    if m>1:
        R+=null_space(B.conj().T)@haar(2*m-2)@null_space(A.conj().T).conj().T
    H=(R*E)@R.conj().T
    def exact(t):
        return R@(u*np.exp(-1j*E*t))
    start=B[:,0]
    err=0.
    rays=[]
    for t in times:
        v=expm(-1j*t*H)@start
        err=max(err,np.linalg.norm(v-exact(t)),abs(np.linalg.norm(v)-1))
        rays.append(visible(v))
    err=max(err,np.linalg.norm(v-B[:,1]))
    assert err<1.e-8
    return np.array(rays),max(E)-min(E),np.linalg.norm(u*E),err,exact


def switched():
    # Build the four rotations independently from the target amplitude matrices.
    # Compare their entries with the 75M table if it is beside the script.
    def block(z):
        u=(np.sqrt((1+a)/2)+np.sqrt((1-a)/2))/2
        v=(np.sqrt((1+a)/2)-np.sqrt((1-a)/2))/2
        return np.array([[u,v*z.conjugate()],[v*z,u]],complex)
    A,C=block(1.),block(1j)
    points=[np.r_[s*A[0],0.,0.],A.ravel(),(np.eye(2)/s).ravel(),
            C.ravel(),np.r_[0.,0.,s*C[1]]]
    H=[]
    paths=[points[0]]
    for t,p,q in zip(np.diff(times),points,points[1:]):
        G=1j*(np.outer(q,p.conj())-np.outer(p,q.conj()))/np.sin(t)
        H.append(G)
        paths.append(expm(-1j*t*G)@paths[-1])
        assert max(abs(np.linalg.eigvalsh(G)-[-1.,0.,0.,1.]))<1.e-9
    from pathlib import Path
    tab=Path(__file__).with_name('thirdclock-generators.csv')
    if tab.exists():
        v=np.loadtxt(tab,skiprows=1,delimiter=',')
        assert np.max(np.abs((v[:,5]+1j*v[:,6]).reshape(4,4,4)-H))<1.e-9
    def ray(t):
        j=min(np.searchsorted(times[1:],t),3)
        return expm(-1j*(t-times[j])*H[j])@paths[j]
    err=max(np.linalg.norm(x-y) for x,y in zip(paths,points))
    assert err<1.e-8
    return np.array([visible(v) for v in paths]),2.,1.,err,ray


data=[]
traces=[]
models={}
def record(label,m,out,allowed=True):
    R,width,speed,err,fn=out
    X=output(R)
    score=X@c
    P=(R[:,0]+R[:,1])/s
    D=(R[:,0]-R[:,1])/s
    o=(D[1]-D[3])/2
    e=(P[1]+P[3])/2-(1-ratio**2)*P[2]
    if allowed:
        assert width<=2+1.e-10 and abs(o)<=odd+1.e-10 and abs(e)<=even+1.e-10
        assert abs(score)<=cap+1.e-10
    data.append(dict(label=label,modes=2*m,width=width,speed=speed,early=X[0],
                middle=X[1],late=X[2],odd=o,even=e,score=score,error=err,within=int(allowed)))
    if label!='random':
        models[label]=X
        for t in np.unique(np.r_[np.linspace(0,T,151),times]):
            x,y,z=visible(fn(t))
            traces.append(dict(label=label,t=t,x=x,y=y,z=z,diagonal=(x+y)/s,
                               difference=(x-y)/s))
    return score


record('two',1,dynamic(1,1,pi/4,0))
record('four',2,dynamic(2,1,pi/4,pi/2))
for m in (2,3,4,6,9):
    for i in range(120):
        record('random',m,dynamic(m,rng.uniform(.84,1.),rng.uniform(-pi,pi),rng.uniform(0,pi/2)))
assert record('wide',1,dynamic(1,5,-3*pi/4,0),False)>s*a
assert abs(record('switched',2,switched(),False)-2*a)<1.e-9
save(name+'-data',data)
save(name+'-trace',traces)
limits=[]
for width in np.r_[np.linspace(1.7,2.6,91),pi/T]:
    B=s*(abs(1-ratio**2-k)+width**3*h*(L*L-h*h)/6+
         width**4*h*h*(L*L-h*h)/24)
    limits.append(dict(width=width,upper=B,two=s*a,switched=2*a))
save(name+'-width',limits)
trials=[]
for label,adverse in [('two',1),('four',1),('switched',0),('switched',-1),('wide',0)]:
    prob=(1+models[label])/2+.003*adverse*np.sign(c)
    scores=(2*rng.binomial(n,prob,size=(20000,3))/n-1)@c
    trials.append(dict(law=label,adverse=adverse,n=n,mean=scores.mean(),cut=cut,
                       reject=(scores>cut).sum(),repeats=len(scores)))
save(name+'-trials',trials)

fig,(l,r)=figure(name,'Can one fixed drive reproduce the three readings?',(11.5,4.2))
for label,title,col in [('two','One drive, two modes',blue),
                        ('four','One drive, four modes',green),
                        ('switched','Switched, four modes',orange)]:
    rows=[u for u in traces if u['label']==label]
    l.plot([u['t']-L for u in rows],[u['difference'] for u in rows],label=title,color=col,lw=2.)
for t in [-h,0,h]:
    l.axvline(t,ls=':',color=gray,lw=1)
l.set(xlabel='Scaled time from middle',ylabel='Mean along the difference axis',
      title='The switched drive reverses the difference',ylim=(-.405,.51))
l.legend(loc='upper left',fontsize=8)
r.plot([u['width'] for u in limits[:-1]],[u['upper'] for u in limits[:-1]],color=blue,
       label='Proved ceiling, one drive',lw=2)
r.axhline(2*a,ls='--',color=orange,label='Four programmed drives')
r.axhline(s*a,ls='-.',color=green,label='Pure two-mode limit at unit speed')
r.axvline(2,color=gray,ls=':')
r.scatter([2],[cap],color=blue,s=28)
r.set(title='Dependence on spectral width',xlabel='Scaled width of the fixed generator',
      ylabel='Three-reading score',ylim=(0,.77))
r.legend(fontsize=8,loc='lower right')
finish(fig,name)
