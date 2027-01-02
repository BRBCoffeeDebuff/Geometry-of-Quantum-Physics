"""An input tag, the exact sharp limit and a finite two-source calibration."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(81009)
name='targettime'
I=np.eye(2)
X=np.fliplr(I)
Z=I*[1.,-1.]
c=2**-.5
l=(1-c)/2
S=np.array([c*(t*X-Z) for t in [1,-1]])
P=I*[1.,0.]
def adj(x):
    return x.conj().T
def fn(a,f):
    v,U=np.linalg.eigh(a)
    return (U*f(v))@adj(U)
def root(a):
    return fn(a,lambda v: np.sqrt(np.maximum(v,0)))
def state(n=2,k=2):
    x=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
    r=x@adj(x)
    return r/np.trace(r).real
def tr(a,b):
    return np.trace(a@b).real
def direct(a,b):
    f=np.kron(P,a)+np.kron(I-P,b)
    return f
def responses(omega,tau,ops):
    # Tag tensor qubit. E is the early effect, F is the signed late joint contrast.
    target=np.kron(tau,P)
    e=d=0.
    for E,F,g in ops:
        for j,b in enumerate(S):
            d+=tr(target,E-g[j]*F[j])/4
            for bit in (-1,1):
                probe=np.kron(omega,(I+b*bit)/2)
                e+=tr(probe,E-bit*F[j])/8
    return max(0,e),max(0,d)
def flags(tag):
    return np.array([direct(x,tag) for x in S])
def overlap(a,b):
    return sum(np.linalg.svd(root(a)@root(b),compute_uv=False))**2
def fine(delay,nu,n):
    # Direct temporal amplitude and antisymmetric output, no closed form.
    t=np.linspace(-12,delay+12,n)
    a=np.exp(-t*t/4)
    b=np.exp(-(t-delay)**2/4+1j*nu*t)
    a/=np.linalg.norm(a)
    b/=np.linalg.norm(b)
    pairs=(np.outer(a,b)-np.outer(b,a))/2
    return abs(np.vdot(a,b))**2,np.sum(abs(pairs)**2),np.sum(abs(abs(a)**2-abs(b)**2))/2
data=[]
grids=[]
trials=[]
N=360000
for delay,nu in [(0,0),(.5,0),(1,0),(2,0),(0,.5),(0,1),(2,1),(4,0)]:
    O=np.exp(-delay**2/4-nu**2)
    for n in [24,48,96,192,384,768]:
        u,b,tv=fine(delay,nu,n)
        grids.append(dict(delay=delay,offset=nu,n=n,quad=u,error=abs(O-u),exchange=b,
                          swap_error=abs(1-2*b-u)))
    assert max(abs(O-u),abs(O+2*b-1))<1e-9
    z=np.sqrt([u,max(0,1-u)])
    tau=np.outer(z,z)
    e,d=responses(P,tau,[(np.eye(4),flags(-I),[-1,-1])])
    assert e<1e-9 and abs(d-l*O)<1e-9
    data.append(dict(delay=delay,offset=nu,mode_overlap=O,time_TV=tv,
                     coincidence=b,minimum=d,calibration=e,lower_sum=l*O/4))
    # Independent draw of arrival-mode projection and a spinor measurement.
    j=rng.integers(2,size=N)
    proj=rng.random(N)<u
    amps=np.array([np.linalg.eigh(a)[1][0,-1] for a in S])
    disagree=proj&(rng.random(N)<abs(amps[j])**2)
    hit=rng.random(N)<b
    assert max(abs(hit.mean()-b),abs(disagree.mean()-d))<.004
    trials.append(dict(delay=delay,offset=nu,n=N,d=disagree.mean(),target=d,
        se=disagree.std(ddof=1)/np.sqrt(N),coincidence=hit.mean(),exact=b))
control=[]
for eps in [0.,1e-8,1e-6,1e-4,.01,.1,.5]:
    omega=(1-eps)*P+eps*(I-P)
    tau=I-P
    E=np.eye(4)
    e,d=responses(omega,tau,[(E,flags(-Z),[-1,-1])])
    assert d<1e-10 and abs(e-eps*l)<1e-10
    control.append(dict(eigenvalue=eps,exact_calibration_minimum=l if eps>0 else 0.,
        nearly_calibrated=e,wrong_prediction=d,overlap=tr(omega,tau)))
# Sample arbitrary early isometries. Then solve for final binary effects
# maximizing the sum of the two accuracies conditional on each early outcome.
checks=[]
for k,r in product([1,2],[1,4]):
    for w in [.2,1.,5.]:
        slack=[]
        for rep in range(64):
            omega,tau=state(k=k),state(k=k)
            if rep%4==0:
                tau=omega
            F=overlap(omega,tau)
            assert F>=tr(omega,tau)-1e-9 and F<=1+1e-9
            H=rng.normal(size=(4*r,4))+1j*rng.normal(size=(4*r,4))
            A=np.linalg.qr(H)[0].reshape(4,r,4)
            ops=[]
            for M,g in zip(A,product([-1,1],repeat=2)):
                ops.append((adj(M)@M,
                    [adj(M)@fn(M@(np.kron(omega,b)+2*w*t*np.kron(tau,P))@adj(M),np.sign)@M
                        for t,b in zip(g,S)],g))
            e,d=responses(omega,tau,ops)
            slack.append((np.sqrt(e)+np.sqrt(d))**2-l*F/2)
        assert min(slack)>-1e-9
        checks.append(dict(tag_rank=k,early_rank=r,weight=w,n=len(slack),min_slack=min(slack)))
risk=[]
for n in [50000,100000,200000,300000]:
    floor=l/12
    opposite=l/120
    cut=(floor+opposite)/2
    risk.append(dict(pairs=n,model_min=floor,perfect_label_at_90=opposite,threshold=cut,
        systematic=.002,tail=np.exp(-2*n*((floor-cut-.002)/(1+l/6))**2)))
for key,rows in [('data',data),('grid',grids),('trials',trials),('checks',checks),
                  ('mixed',control),('risk',risk)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'What a timing clue changes',(11.1,4.1))
t=np.linspace(0,4,301)
for nu,col in [(0,blue),(.5,green),(1,orange)]:
    a.plot(t,l*np.exp(-t*t/4-nu*nu),color=col,label=f'Frequency offset {nu:g}')
for row in trials:
    a.scatter(row['delay'],row['d'],s=21,color=gray,zorder=4)
a.set(title='Four probes calibrated exactly',xlabel='Delay in pulse widths',
      ylabel='Least target disagreement')
a.legend(fontsize=8)
eps=np.geomspace(1e-8,.5)
b.semilogx(eps,l+eps*0,color=blue,label='Minimum at perfect calibration')
b.semilogx(eps,l*eps,color=orange,label='Calibration cost for zero disagreement')
b.set(title='A weak second mode in the probes',xlabel='Probability of that mode in a probe',
      ylabel='Error probability',ylim=(-.006,.22))
b.legend(fontsize=8)
finish(fig,name)
print(risk[-1],data[2])
