"""Two-dimensional energy bound and the cost of unbounded detector gain."""
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(612136)
rows,tests=[],[]
nominal=(.16,.49)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def axes(c):
    gram=(1-c)*np.eye(3)+c*np.ones((3,3))
    basis=np.linalg.cholesky(gram)
    S=np.einsum('is,sjk->ijk',basis,P)
    return (np.eye(2)+np.stack([S,-S],axis=1))/2

def ports(F,A):
    return np.einsum('ti,ksij,tj->tks',F.conj(),A,F).real

def diff(z,c,which):
    return (1-z-(1+z)*np.sqrt((1+c)/2))/2 if which=="A" else .5-z

def check(F,A,z,c,which):
    M=F.conj().T@F
    lam,U=np.linalg.eigh(M.T)
    # Rows of F are Jones vectors, so M.T is the coherency matrix.
    r=U[:,-1]
    bad=np.eye(2)-np.outer(r,r.conj())
    k=diff(z,c,which)
    B=z/k
    I=ports(r[None,:],A)[0]
    if which=="A":
        good=A[np.argsort(I.min(axis=1))[1:]].reshape(-1,2,2)
    else:
        good=A[np.arange(3),np.argmax(I,axis=1)]
    mats=z*A.reshape(6,1,2,2)-good[None,:,:,:]
    violation=np.linalg.eigvalsh(mats-B*bad).max()
    assert violation<1.e-9
    # Compare actual scalar powers in all slots and direct integration, independently.
    power=ports(F,A)
    dim=z*power.reshape(len(F),6)
    full=ports(F,good[:,None,:,:])[:,:,0]
    deficit=np.maximum(0.,dim[:,:,None]-full[:,None,:]).sum(axis=0).max()
    tail=np.sum(abs(F[1:])**2)
    assert deficit<=B*lam[0]+1.e-9 and lam[0]<=tail+1.e-9
    response=minimum(power,1.) if which=="A" else threshold(power)
    floor=(minimum(full[:, :, None],1.) if which=="A" else threshold(full[:, :, None]))(1.).min()
    original=response(z)
    trimmed=np.minimum(original,floor)
    assert (original-trimmed).max()<=(1 if which=="A" else 8)*B*lam[0]+1.e-9
    return violation,deficit/(B*max(1.e-12,tail)),lambda s:response(1.) if s==1 else trimmed

def summary(L,R,t,u):
    A,Af=L(t),L(1.)
    B,Bf=R(u),R(1.)
    return float((A*B-Af*B[:,::-1]-.5*Af*Bf[:,::-1]).mean())

def minimum(power,gain):
    return lambda t:np.minimum(1.,gain*t*power[1:].min(axis=0))

def threshold(power):
    return lambda t:np.clip(8*(t*power[0]-.23),0.,1.)

def wave(r):
    x,y,z=r
    return np.array([np.sqrt((1+z)/2),(x+1j*y)/np.sqrt(2*(1+z))])

for c,factor in [(0.,1.),(.02,1.005/.995)]:
    t,u=np.array(nominal)*factor
    A=axes(c)
    g,h=t/diff(t,c,"A"),u/diff(u,c,"B")
    print("constants",g,h,"signed budget",.4*(g+h)*1.e-7)
    worst,frac,score=-100.,0.,-1.
    for _ in range(600):
        def pulse():
            V=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))
            V[1:]*=10.**rng.uniform(-6,.3)
            return V
        F,G=pulse(),pulse()
        clipped=[]
        for z,Q,tag in [(t,F,"A"),(u,G,"B")]:
            x,y,new=check(Q,A,z,c,tag)
            clipped.append(new)
            worst=max(worst,x)
            frac=max(frac,y)
        v=summary(minimum(ports(F,A),1.),threshold(ports(G,A)),t,u)
        cap=g*np.sum(abs(F[1:])**2)+8*h*np.sum(abs(G[1:])**2)
        v2=summary(*clipped,t,u)
        assert v2<=1.e-9 and v-v2<=cap+1.e-9
        score=max(score,v-cap)
    assert score<=1.e-9
    for name,value,limit in [("matrix",worst,0.),("energy ratio",frac,1.),("three terms",score,0.)]:
        tests.append(dict(c=c,test=name,value=value,limit=limit))

# The main mode occupies the first slot only. A sees three weaker pulses in orthogonal time slots.
A=axes(0.)
R=threshold(ports(wave(np.ones(3)/np.sqrt(3))[None,:],A))
t,u=nominal
for e in np.logspace(-10,0,51):
    F=np.vstack((wave([0.,0.,1.]),np.sqrt(2*e)*np.array([wave(v) for v in np.eye(3)])))
    power=ports(F,A)
    steady=summary(minimum(power,1.),R,t,u)
    adjusted=summary(minimum(power,1/(t*e)),R,t,u)
    assert abs(steady-.5*t*e)<1.e-10 and abs(adjusted-.5)<1.e-10
    # A local ordering at zero margin. The excess is proportional to amplitude.
    H=np.array([1.,-np.sqrt(e)])
    gap=(H@(.5*A[2,0]-A[0,0])@H).real
    assert abs(gap-(np.sqrt(e)-.5*e))<1.e-10
    rows.append(dict(slot_energy=2*e,tail=6*e,constant_gain=steady,changing_gain=adjusted,
                     gain_required=1/(t*e),zero_margin_gap=gap))
save("leakage-data",rows)
save("leakage-tests",tests)
fig,(a,b)=figure("leakage","Little energy can matter if detector gain is unrestricted")
for key,col,tag in [("constant_gain",blue,"Fixed response"),("changing_gain",orange,"Gain raised as energy falls")]:
    a.loglog([s["tail"] for s in rows],[s[key] for s in rows],color=col,lw=2,label=tag)
a.set_xlabel("Energy outside the reference temporal mode")
a.set_ylabel("Excess of the three-rate score")
a.legend(fontsize=8)
a.set_title("Same polarization pattern",fontsize=10)
d=np.linspace(.05,.171,241)
b.semilogy(d,[v/diff(v,0.,"A") for v in d],color=blue,lw=2)
b.axvline(.16,color=green,ls="--",lw=1.5,label="Nominal setting")
b.set_xlabel("A transmission, orthogonal axes")
b.set_ylabel("Energy multiplier at A")
b.legend(fontsize=8)
b.set_title("A small margin makes the bound expensive",fontsize=10)
finish(fig,"leakage")
