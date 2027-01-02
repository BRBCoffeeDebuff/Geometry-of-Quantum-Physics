"""Four distinct calibration modes. Test the angle bound and the failure on rates."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(81010)
name='separateprobes'
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.fliplr(I)
P=(I+Z)/2
c=1/np.sqrt(2)
l=(1-c)/2
h=1-l
signs=[1,-1]
G=np.array(list(product(signs,repeat=2)))
S=[c*(t*X-Z) for t in signs]
A=[c*(t*X+Z) for t in signs]
R=[np.kron(a,b) for a,b in zip(A,S)]
J=np.eye(4)
O=[(J+t*R[0])@(J+v*R[1])/4 for t,v in G]
assert np.linalg.norm(R[0]@R[1]-R[1]@R[0])<1e-10
assert np.linalg.norm(sum(O)-J)<1e-10
def adj(x):
    return x.conj().T
def eigen(a):
    return np.linalg.eigh(a)[1][:,-1]
def tr(a,b):
    return np.trace(a@b).real
def state(k):
    m=rng.normal(size=(2,k))+1j*rng.normal(size=(2,k))
    m=m@adj(m)
    return m/np.trace(m)
def angle(p):
    return np.arcsin(np.sqrt(np.clip(p,0,1)))
def probes(tags):
    return np.array([np.kron(t,(I+x*s)/2) for t,(s,x) in zip(tags,product(S,signs))]).reshape(2,2,4,4)
def evaluate(tau,tags,ops):
    T=np.kron(tau,P)
    actual=probes(tags)
    ideal=probes([tau]*4)
    label=np.mean([tr(tau,t) for t in tags])
    e0=e=d=rate=0
    for E,F,g in ops:
        for j in range(2):
            d+=tr(T,E-g[j]*F[j])/4
            rate+=tr(T,E+F[j])/4
            for r,x in enumerate(signs):
                e+=tr(actual[j,r],E-x*F[j])/8
                e0+=tr(ideal[j,r],E-x*F[j])/8
    diff=angle(e)+angle(1-label)+angle(d)-np.pi/8
    assert diff>-1e-7 and e0>=-1e-10
    return label,e0,e,d,rate,diff
def effects(Q):
    return [(E,[x*E for x in g],g) for E,g in zip(Q,G)]
def vector(t,phase):
    return np.array([np.cos(t),np.exp(1j*phase)*np.sin(t)])
def pure(x):
    return np.outer(x,x.conj())
def measure(x):
    # Direct spinor projection on the four common eigenvectors.
    return abs(np.array([np.vdot(eigen(B),x) for B in O]))**2
data=[]
trials=[]
for t in np.linspace(0,np.pi/8,17):
    pair=[vector(x*t,0) for x in signs]
    tags=[pure(x) for x in pair for _ in signs]
    m,e0,e,d,q,z=evaluate(P,tags,effects(O))
    assert max(abs(e-np.sin(np.pi/8-t)**2),abs(q-.25),abs(d),abs(e0-l))<1e-9
    data.append(dict(tilt=t,overlap=m,calibration=e,prediction=d,target_plus=q,
               required_plus=l,virtual=e0,slack=z))
    if len(data)%4!=1:
        continue
    N=360000
    row=rng.integers(6,size=N)
    j=rng.integers(2,size=N)
    wave=[np.kron([1.,0.],[1.,0.])]*2
    wave.extend(np.kron(y,eigen(b*s)) for (y,s),b in product(zip(pair,S),signs))
    p=np.array([measure(x) for x in wave])
    assert np.max(abs(p.sum(axis=1)-1))<1e-9
    y=(p.cumsum(axis=1)[row]<rng.random((N,1))).sum(axis=1)
    out=G[y,j]
    mask=(row-2)//2==j
    matched=np.mean(out[mask]!=np.where(row[mask]%2==0,1,-1))
    r=np.mean(out[row<2]==1)
    assert max(abs(r-q),abs(matched-e))<.004
    trials.append(dict(tilt=t,n=N,matched=matched,theory=e,target_plus=r,
       target_se=np.sqrt(q*(1-q)/sum(row<2)),prediction=0))
phase=[]
for phi in np.linspace(0,np.pi,41):
    t=np.pi/8
    one=vector(t,0)
    two=vector(t,phi)
    tags=[pure(one)]*2+[pure(two)]*2
    m,e0,e,d,r,z=evaluate(P,tags,effects(O))
    phase.append(dict(phi=phi,mean_overlap=m,probe_pair=abs(np.vdot(one,two))**2,
                      tested_e=e,tested_d=d))
assert abs(phase[-1]['tested_e'])<1e-10
# Mixed tags and early instruments. Optimize conditional binary contrasts.
checks=[]
for k,rank,w in product([1,2],[1,4],[.2,1,5]):
    vals=[]
    for rep in range(80):
        tau=state(k)
        tags=[state(k) for i in range(4)]
        target=np.kron(tau,P)
        a=probes(tags)
        H=rng.normal(size=(4*rank,4))+1j*rng.normal(size=(4*rank,4))
        V=np.linalg.qr(H)[0].reshape(4,rank,4)
        ops=[]
        for B,g in zip(V,G):
            ff=[]
            for j,u in enumerate(g):
                v,U=np.linalg.eigh(B@(a[j,0]-a[j,1]+2*w*u*target)@adj(B))
                ff.append(adj(B)@(U*np.sign(v))@adj(U)@B)
            ops.append((adj(B)@B,ff,g))
        vals.append(evaluate(tau,tags,ops)[-1])
    checks.append(dict(rank_tag=k,rank_branch=rank,weight=w,n=len(vals),min_slack=min(vals)))
# Optimal compatible parents applied directly on the ideal input qubit.
corners=[]
for p in sorted(np.r_[np.linspace(0,1,81),c]):
    target=(1-p)/2
    contrast=-p*Z+(1-p)*X
    B=(I+contrast)/2
    v=eigen(S[0])
    u=eigen(-S[0])
    cap=tr(pure(v),B)-abs(u@B@v)**2/(u@B@u)
    corners.append(dict(weight=p,target=target,ideal_calibration=tr(pure(v),I-B),
                   shift=abs(u@B@v),overlap_ceiling=cap))
    assert cap<=h+1e-10
    if p==c:
        assert abs(cap-c)<1e-10
risk=[]
for N in [100000,200000,300000,400000]:
    low=np.sin(np.pi/24)**2
    alt=.01/3
    cut=(low+alt)/2
    risk.append(dict(n=N,quantum=low,label=alt,threshold=cut,systematic=.002,
        risk=np.exp(-2*N*((low-cut-.002)/(5/3))**2)))
for key,rows in [('data',data),('trials',trials),('phase',phase),('checks',checks),
                 ('rates',corners),('risk',risk)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'Perfect prediction can miss the correct rate',(11.4,4.35))
x=np.linspace(h,1,250)
a.plot(x,np.sin(np.pi/8-np.arccos(np.sqrt(x)))**2,color=blue)
a.scatter([t['overlap'] for t in data],[t['calibration'] for t in data],color=orange,s=19)
a.set(xlabel='Mean overlap with the target mode',ylabel='Least matched error',
      title='No wrong early predictions')
b.plot([t['target'] for t in corners],[t['overlap_ceiling'] for t in corners],color=blue)
b.axvline(l,color=orange,ls='--',label='Required rate')
b.scatter([.25,l],[h,c],color=orange,s=33)
b.set(title='Cheapest calibration on the virtual checks',xlabel='Frequency of the plus sign',
      ylabel='Upper bound on mean overlap')
b.legend()
finish(fig,name)
print(trials[-1],risk[-1])
