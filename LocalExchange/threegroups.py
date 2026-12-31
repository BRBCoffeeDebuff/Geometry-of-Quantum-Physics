"""64Q. Direct nonlinear mixer controls and a reproducible optical schedule."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations

rng = np.random.default_rng(64017)
h = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
delta = np.arccos(1/3)


def ports(z,delay,power=1):
    v=h@np.stack([z,np.zeros_like(z)])
    v[1]*=np.exp(2j*power*delta*np.array(delay))
    return v,h@v


def result(v):
    a,b,c,d=v
    x,y=abs(a*d)**2,abs(b*c)**2
    q=.5*np.vdot(v,v).real
    val=q+(np.real(a.conjugate()*d)*y/(x+y) if x+y>0 else 0.)
    assert -1.e-11<=val<=2*q+1.e-11
    return val


def gap(z,mask,t=1):
    o,c=ports(z,mask,t)
    return sum(map(result,c))-sum(map(result,o))


masks=[(0,0,1,1),(0,1,0,1),(0,1,1,1)]
rows=[]
for k,bits in enumerate(masks):
    for align in [0,1]:
        for p in [1,2]:
            err=[]
            for _ in range(100):
                z=rng.normal(size=4)+1j*rng.normal(size=4)
                z/=np.linalg.norm(z)
                delay=np.array(bits)^align
                o,c=ports(z,delay,p)
                q=rng.normal(size=(3,4))+1j*rng.normal(size=(3,4))
                ordinary=abs(np.linalg.norm(q@o.T)**2-np.linalg.norm(q@c.T)**2)
                suberrors=[]
                for n in [2,3]:
                    suberrors.append(max(abs(gap(z*np.isin(np.arange(4),s),delay,p))
                                         for s in combinations(range(4),n)))
                err.append([ordinary,*suberrors,abs(gap(z,delay,p))])
            x=np.max(err,axis=0)
            assert max(x[:3])<1.e-10 and (x[3]<1.e-10)==(k<2)
            rows.append(dict(mask=k,flip=align,power=p,quadratic=x[0],pairs=x[1],
                             triples=x[2],all_four=x[3]))
save("threegroups-check",rows)
trials=[]
z=.5*np.array([1,1,1,np.exp(-1j*delta)])
for name,v in zip(['open','closed'],ports(z,masks[2])):
    w=np.linalg.norm(v,axis=1)**2
    branch=rng.choice(2,60000,p=w)
    prob=np.array(list(map(result,v)))/w
    yes = rng.random(60000)<prob[branch]
    trials.append(dict(stage=name,mean=prob@w,n=len(yes),positives=yes.sum(),observed=yes.mean()))
assert abs(trials[0]['mean']-trials[1]['mean']-1/30)<1.e-10
save("threegroups-trials",trials)
phases=[]
for phi in np.linspace(0,2*np.pi,101):
    v=z.copy()
    v[-1]*=np.exp(1j*phi)
    phases.append(dict(phi=phi,first=gap(v,masks[0]),second=gap(v,masks[1]),
                       extra=gap(v,masks[2])))
save("threegroups-data",phases)


def schedule(size):
    # Choose the best of six random colorings for the still uncovered triples.
    triples=np.array(list(combinations(range(size),3)),dtype=np.int16)
    active=triples
    masks=[]
    while len(active):
        best=None
        for j in range(6):
            v=rng.integers(3,size=size,dtype=np.int8)
            a,b,c=v[active].T
            picked=(a!=b)&(b!=c)&(a!=c)
            if best is None or picked.sum()>best[0]:
                best=(picked.sum(),v,picked)
        if best[0]:
            masks.append(best[1])
            active=active[~best[2]]
    # Independent check by summing incidence of triples from group products.
    cover=np.zeros((size,size,size),np.uint8)
    cuts=set()
    for v in masks:
        parts=[np.flatnonzero(v==i) for i in range(3)]
        cover[np.ix_(*parts)]+=1
        for bit in (0,1):
            mask=(v==bit)
            cuts.add(tuple(mask^mask[0]))
    x,y,z0=triples.T
    counts=(cover[x,y,z0]+cover[x,z0,y]+cover[y,x,z0]+cover[y,z0,x]
            +cover[z0,x,y]+cover[z0,y,x])
    assert counts.min()>0
    return masks,dict(size=size,triples=len(triples),settings=len(masks),cuts=len(cuts),
                      min_coverage=counts.min(),max_coverage=counts.max())


summ=[]
for size in [4,8,16,32,64,128]:
    m,entry=schedule(size)
    summ.append(entry)
save("threegroups-sizes",summ)
save("threegroups-masks",[dict(partition=j,groups=''.join(map(str,v))) for j,v in enumerate(m)])
fig,(a,b)=figure("threegroups","A four-mode response that passes all pair checks")
a.plot([r['phi'] for r in phases],[r['first'] for r in phases],color=blue,lw=3,
       label="Either bit cut")
a.plot([r['phi'] for r in phases],[r['extra'] for r in phases],color=orange,lw=2.5,
       label="Isolate first mode")
a.set(xlabel="Added phase on last mode (radians)",ylabel="Closed minus open",ylim=(-.046,.055))
a.legend(fontsize=9,loc='upper right')
from matplotlib.colors import ListedColormap
b.imshow(np.array(m)[:12,:18],aspect="auto",interpolation='none',
         cmap=ListedColormap([orange,green,blue]))
b.set(xlabel="First 18 of 128 modes",ylabel="First 12 groupings")
b.set_xticks([0,5,11,17],labels=[1,6,12,18])
b.set_yticks([0,3,7,11],labels=[1,4,8,12])
finish(fig,"threegroups")
