"""Fidelity lengths, endpoint-preserving pure ensembles and a broken loss protocol."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm

name='mixedturn'
rng=np.random.default_rng(75012)
pi=np.pi
P=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]],[ [1.,0.],[0.,-1.]]])
N=np.array([0.,0.,1.])
axes=np.array([[.5,-np.sqrt(3)/2,0.],[.5,np.sqrt(3)/2,0.]])


def rho(r):
    return (np.eye(2)+np.einsum('i,ijk->jk',r,P))/2


def sqrtm(h):
    d,u=np.linalg.eigh(h)
    assert min(d)>-1.e-11
    return (u*np.sqrt(np.maximum(d,0.)))@u.conj().T


def distance(a,b):
    fidelity=np.linalg.svd(sqrtm(a)@sqrtm(b),compute_uv=False).sum()
    return np.arccos(np.clip(fidelity,0.,1.))


def lift(r):
    return np.r_[r,np.sqrt(max(0.,1-r@r))]


def lengths(w):
    u=np.vstack((N,w,-N))
    return np.array([distance(rho(x),rho(y)) for x,y in zip(u,u[1:])])


def hemi(w):
    u=np.array([lift(q) for q in np.vstack((N,w,-N))])
    return np.arccos(np.clip((u[:-1]*u[1:]).sum(axis=1),-1,1))/2


def replace(w):
    # Preserve the two horizontal components in mean. Share one centered
    # direction across all mixed stops. Handle exact pure stops separately.
    s=np.array([lift(q)[3] for q in w])
    s[s<2.e-8]=0.
    idx=np.flatnonzero(s)
    if not len(idx):
        return [(1.,w)]
    a=idx[0]
    v=w[a,:2]/s[a]
    if len(idx)==2:
        b=idx[1]
        delta=w[b,:2]/s[b]-v
    else:
        delta=w[1-a,:2]
    vec=np.array([-delta[1],delta[0]])
    if np.linalg.norm(vec)<1.e-14:
        vec=np.array([1.,0.])
    vec/=np.linalg.norm(vec)
    h=v@vec
    x=np.hypot(1,h)-h if h<=0 else 1/(np.hypot(1,h)+h)
    y=-1/x
    return [(p,w+np.outer(s*t,np.r_[vec,0.])) for t,p in [(x,-y/(x-y)),(y,x/(x-y))]]


def segment_rotation(a,b):
    t=np.arccos(np.clip(a@b,-1,1))
    if t<1.e-7:
        return np.eye(2)
    d=np.cross(a,b)
    if np.linalg.norm(d)<1.e-12:
        d=np.cross(a,np.eye(3)[np.argmin(abs(a))])
    d/=np.linalg.norm(d)
    return expm(-.5j*t*np.einsum('i,ijk->jk',d,P))


def check(label,w):
    F=lengths(w)
    C=hemi(w)
    mix=replace(w)
    recovered=0*w
    worst=0.
    unit=0.
    circuit=0.
    for weight,v in mix:
        pure=np.vstack((N,v,-N))
        unit=max(unit,max(abs(np.linalg.norm(pure,axis=1)-1)))
        d=np.arccos(np.clip((pure[:-1]*pure[1:]).sum(axis=1),-1,1))/2
        worst=max(worst,max(abs(d-F)),max(abs(C-F)))
        recovered+=weight*v
        state=rho(N)
        for m,n in zip(pure,pure[1:]):
            U=segment_rotation(m,n)
            state=U@state@U.conj().T
            circuit=max(circuit,np.linalg.norm(state-rho(n)))
    err=np.linalg.norm(recovered-w)
    assert max(unit,err)<1.e-9 and max(worst,circuit)<1.e-7,(label,unit,err,worst,circuit,w,mix)
    return dict(law=label,length=F.sum(),score=(w*axes).sum(),first_weight=mix[0][0],
                length_err=worst,mean_err=err,unit_err=unit,gate_err=circuit)


controls=[('poles',np.array([N,-N])),('reverse',np.array([-N,N])),
          ('pure',axes),('center',np.zeros((2,3))),('rank one',np.tile([.21,.25,.17],(2,1))),
          ('one pure',np.array([axes[0],[0.,0.,0.]])),
          ('almost pure',axes*np.array([[1-1.e-8],[1-1.e-6]]))]
data=[check(k,w) for k,w in controls]
def random_state():
    v=rng.normal(size=(2,3))
    return v/np.linalg.norm(v,axis=1,keepdims=True)*rng.random((2,1))


for j in range(128):
    data.append(check('irregular '+str(j),random_state()))
save(name+'-data',data)
channel=[]
for j in range(72):
    # A pure global route projected onto a qubit by the same partial trace.
    U=rng.normal(size=(2,2,3))+1j*rng.normal(size=(2,2,3))
    U=U/np.linalg.norm(U,axis=(1,2),keepdims=True)
    e=np.array([1.,0.,0.])
    path=[np.outer([1.,0.],e),*U,np.outer([0.,1.],e)]
    dim=np.array([p@p.conj().T for p in path])
    pure=[np.outer(v.ravel(),v.ravel().conj()) for v in path]
    full=np.array([distance(x,y) for x,y in zip(pure,pure[1:])])
    reduced=np.array([distance(x,y) for x,y in zip(dim,dim[1:])])
    assert min(full-reduced)>-1.e-7
    r=np.einsum('ijk,lkj->il',dim[1:-1],P).real
    result=check('ancilla',r)
    channel.append(dict(run=j,global_length=full.sum(),reduced_length=reduced.sum(),
                        slack=min(full-reduced),score=result['score'],mean_err=result['mean_err']))
save(name+'-channel',channel)

# Necessary direction for equal adjacent distances in a chain of mixed states.
triples=[]
for a in [0.,.1,.4,.6,.9]:
    for angle in [0.,pi/12,pi/4,pi/2]:
        w=a*np.array([[1.,0.,0.],[0.,0.,0.],[np.cos(angle),np.sin(angle),0.]])
        u=np.array([v/lift(v)[3] for v in w])
        M=np.vstack((N,u[1:]-u[0]))
        sigma=np.linalg.svd(M,compute_uv=False)[-1]
        triples.append(dict(radius=a,angle=angle,minimum_singular=sigma,
                            length=lengths(w).sum(),decomposable=int(sigma<1.e-10)))
save(name+'-three',triples)
loss=[]
for transmission in np.linspace(0.,1.,41):
    p=.75
    yes=p
    no=(1-p)*transmission
    loss.append(dict(negative_kept=transmission,positive=yes,negative=no,miss=1-yes-no,
                     all_score=4*yes-2,selected_score=4*yes/(yes+no)-2))
save(name+'-loss',loss)
n=8192
cut=1+.012+np.sqrt(4*np.log(1000)/n)
trials=[]
for t in [1.,.75,.5]:
    rows=rng.multinomial(n,[.75,.25*t,.25*(1-t)],size=(20000,2))
    raw=(2*rows[:,:,0]/n-1).sum(axis=1)
    chosen=(2*rows[:,:,0]/rows[:,:,:2].sum(axis=2)-1).sum(axis=1)
    trials.append(dict(keep=t,n=n,cut=cut,all_mean=raw.mean(),selected_mean=chosen.mean(),
                       all_reject=(raw>cut).sum(),broken_reject=(chosen>cut).sum(),
                       miss=rows[:,:,2].mean()/n,repeats=len(raw)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Two mixed readings can be matched exactly. Discarded records can mislead.',(11.8,4.25))
w=np.array([[.50,-.36,.22],[.40,.33,-.16]])
phi=np.linspace(0,2*pi,401)
for p,v in replace(w):
    route=np.vstack(([0.,0.],v[:,:2],[0.,0.]))
    a.plot(*route.T,'o-',lw=1.8,label='Pure path, weight %.3f'%p)
for i in range(2):
    r=np.sqrt(1-w[i,2]**2)
    a.plot(r*np.cos(phi),r*np.sin(phi),color=gray,lw=.6,alpha=.4)
a.scatter(*w[:,:2].T,s=42,color=green,zorder=5,label='Mixed readings')
a.set_aspect('equal')
a.set(title='Projection onto the two interference axes',xlabel='Mean X',ylabel='Mean Y')
a.legend(fontsize=7,loc='lower left')
q=np.array([1-z['negative_kept'] for z in loss])
b.plot(q,[z['selected_score'] for z in loss],lw=2.1,color=orange,label='Keep successes and surviving negatives')
b.plot(q,np.ones(len(q)),color=blue,lw=2.3,label='Use every launch')
b.axhline(cut,ls='--',color=gray,label='All-launch rejection threshold')
b.scatter([.25],[1.2],color=orange,zorder=4)
b.set(xlabel='Fraction of negative signs discarded',ylabel='Sum of signed means',ylim=(.92,2.05),
      title='A shortest path at the boundary')
b.legend(fontsize=8,loc='upper left')
finish(fig,name)
