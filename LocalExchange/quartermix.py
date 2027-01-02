"""Note 67R. Random physical phases, fourth moments, optical tolerance and controls."""
from math import sqrt,exp,ceil,log
from itertools import product, combinations
from common import np,save,figure,finish,blue,green,orange,gray

rng=np.random.default_rng(67018)
M=65536
def fourier(d):
    return np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)

def power(U):
    d=len(U)
    assert np.linalg.norm(U.conj().T@U-np.eye(d))<1e-9
    return float(np.linalg.svd(abs(U)**2-1/d,compute_uv=False)[0])

def cap(d,g):
    return 1/d+(1-1/d)*np.sqrt((1+g*g)/d)

def angles(g):
    return np.array([1,-1,g+1j*sqrt(1-g*g),-g-1j*sqrt(1-g*g)])

def fourth(U,a,mu):
    # Sum over rows, with the noncircular term retained.
    v=U*a
    diag=np.sum(abs(v)**4)
    return (2*np.sum(np.sum(abs(v)**2,axis=1)**2)-diag+
            np.sum(abs((v*v)@mu)**2)-np.sum(abs(v*v*mu)**2))

def exact():
    rows=[]
    for d in [2,3,4,5]:
        U=fourier(d)
        for kind in (0,.2,.25,1,'thirds'):
            z=angles(kind) if kind!='thirds' else np.exp(2j*np.pi*np.arange(3)/3)
            offsets=np.exp(1j*rng.uniform(-np.pi,np.pi,d))
            w=np.array(list(product(z,repeat=d)))*offsets
            a=rng.normal(size=d)+1j*rng.normal(size=d)
            a/=np.linalg.norm(a)
            q=abs((w*a)@U.T)**2
            v=(q*q).sum(axis=1).mean()
            mu=(z*z).mean()*offsets**2
            predicted=fourth(U,a,mu)
            assert abs(v-predicted)<1e-9 and q.max(axis=1).mean()<=cap(d,max(abs(mu)))+1e-9
            rows.append(dict(d=d,kind=kind,masks=len(q),fourth=v,formula=predicted,
                             brightest=q.max(axis=1).mean(),bound=cap(d,max(abs(mu)))))
    save('quartermix-exact',rows)

def limited():
    # Characters of Z4^3, or affine phases on the vertices of a real 5-cube.
    rows=[]
    for Walsh in [False,True]:
        k=5 if Walsh else 3
        x=np.array(list(product(range(2 if Walsh else 4),repeat=k)))
        d=len(x)
        F=(1j)**(((2 if Walsh else 1)*x@x.T)%4)/sqrt(d)
        B=np.array(list(product(range(4),repeat=k+1)))
        Z=(B[:,1:]@x.T+B[:,0:1])%4
        if Walsh:
            # Check every triple by testing rank over F_2. Also count all 64
            # possible values for the first, last and another coordinate.
            for i,j,l in combinations(range(d),3):
                u=(x[i]+x[j])%2
                v=(x[i]+x[l])%2
                assert u.any() and v.any() and (u!=v).any()
            ix=Z[:,0]+4*Z[:,1]+16*Z[:,-1]
            assert np.all(np.bincount(ix,minlength=64)==len(Z)//64)
        else:
            bad=0
            for i,j in combinations(range(d),2):
                bad+=int(not np.all(np.bincount(Z[:,i]+4*Z[:,j],minlength=16)==len(Z)//16))
            assert bad==224
        q=abs((1j**Z)@F.T/sqrt(d))**2
        observed=q.max(axis=1).mean()
        theory=(3/4)**5 if Walsh else 1.
        assert abs(theory-observed)<1e-9 and observed>cap(d,0)
        rows.append(dict(d=d,construction='binary cube' if Walsh else 'rejected Z4',
            independent=3 if Walsh else 1,mean_max=observed,
            theory=theory,independent_bound=cap(d,0),matrix_error=power(F),
            excess_two_units=np.clip(2*q.max(axis=1)-.5,0,.5).mean()-.420))
    # Two independent sign patterns. Each has uniform independent values on any
    # three distinct positions. Check all triples of signs, then both full patterns.
    for k in [5,6]:
        x=np.array(list(product(range(2),repeat=k)))
        d=len(x)
        signs=(-1)**((x@x.T)%2)
        F=signs/sqrt(d)
        S=np.vstack([signs,-signs])
        for i,j,l in combinations(range(d),3):
            triple=(S[:,i]+2*S[:,j]+4*S[:,l]+7)//2
            assert np.all(np.bincount(triple,minlength=8)==len(S)//8)
        Z=((S[:,None,:]+1j*S[None,:,:])*(1-1j)/2).reshape(-1,d)
        assert np.max(abs(Z**4-1))==0
        q=abs(Z@F.T/sqrt(d))**2
        assert abs(q.max(axis=1).mean()-(.5+.5/d))<1e-9
        assert np.min(q.max(axis=1))>.5-1e-9
        rows.append(dict(d=d,construction='two sign patterns',independent=3,
               mean_max=q.max(axis=1).mean(),theory=.5+.5/d,
               independent_bound=cap(d,0),matrix_error=power(F),
               excess_two_units=np.clip(2*q.max(axis=1)-.5,0,.5).mean()-.420))
    save("quartermix-limits",rows)

def distorted(d,alpha):
    U=fourier(d)
    # Mix two rows, preserving the total energy.
    a,b=U[:2].copy()
    U[0]=np.cos(alpha)*a+np.sin(alpha)*b
    U[1]=-np.sin(alpha)*a+np.cos(alpha)*b
    return U

def wave(U,g,rank,common=False):
    d=len(U)
    A=np.ones((d,rank),complex)
    if rank>1:
        A=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
    A/=np.linalg.norm(A)
    off=np.exp(1j*rng.uniform(-np.pi,np.pi,d)) if not common else np.ones(d)
    Z=angles(g)[rng.integers(4,size=(M,d if not common else 1))]*off
    intensity=sum(abs((Z*A[:,i])@U.T)**2 for i in range(rank))
    assert np.max(abs(intensity.sum(axis=1)-1))<1e-9
    moment=(intensity**2).sum(axis=1)
    test=moment.mean()
    se=moment.std(ddof=1)/sqrt(M)
    predicted=''
    if not common and rank==1:
        predicted=fourth(U,A[:,0],off**2*np.mean(angles(g)**2))
        assert abs(test-predicted)<5*se+1e-10
    highest=intensity.max(axis=1)
    if not common and power(U)<=.1:
        assert highest.mean()<cap(d,g)
    controls.append(dict(s=power(U),g=g,rank=rank,shared=int(common),fourth=test,
        se=se,formula=predicted,maximum_mean=highest.mean(),
        raw_heat_excess=np.clip(highest-.5,0,.5).mean()-.210))

def photon(U,g,a):
    d=len(U)
    sent=rng.choice(3,M,p=[.001,.998,.001])
    angles_sample=angles(g)[rng.integers(4,size=(M,d))]
    probs=abs((a*angles_sample)@U.T)**2
    C=np.cumsum(probs,axis=1)
    heat=np.zeros_like(probs)
    escape=np.zeros(M)
    for j in range(2):
        ix=(sent>j)&(rng.random(M)<.5)
        port=(rng.random((M,1))>C).sum(axis=1)
        heat[np.arange(M)[ix],port[ix]]+=1
        escape+=(sent>j)&~ix
    y=heat+rng.uniform(-.02,.02,size=heat.shape)
    w=np.clip(y.max(axis=1)-.52,0,.5)
    z=w-.210*(heat.sum(axis=1)+escape)
    collision=fourth(U,a,np.full(d,np.mean(angles(g)**2)))
    target=.4995*.48+.00025*(collision*.5+(1-collision)*(.50-.04/3))-.210
    se=z.std(ddof=1)/sqrt(M)
    assert abs(z.mean()-target)<5*se
    trials.append(dict(s=power(U),gamma=g,expected=target,mean=z.mean(),se=se,
        quiet=(heat.max(axis=1)==0).sum(),split=(np.count_nonzero(heat,axis=1)==2).sum(),
        same_port_probability=collision))

exact()
limited()
d=31
controls,trials=[],[]
for U in (fourier(d),distorted(d,.27),distorted(d,.74)):
    for g in (0,.2,.25,1):
        wave(U,g,1)
    wave(U,.20,3)
wave(fourier(d),0,1,True)
photon(fourier(d),0,np.ones(d)/sqrt(d))
photon(distorted(d,.27),.20,np.ones(d)/sqrt(d))
save('quartermix-controls',controls)
save('quartermix-trials',trials)
rows=[]
for g in np.linspace(0,1,101):
    rows.append(dict(gamma=g,bound=cap(d,g),eta_needed=(cap(d,g)+.013)/(.998*.46),
                     max_singular=sqrt((1+g*g)/(d*(2+g*g)))))
save("quartermix-data",rows)
false=exp(-2*M*(.007/.5)**2)
miss=exp(-2*M*((.998*.50*.46-.210-.013)/.92)**2)
assert cap(d,.2)<.210<cap(d,.25) and false<.001 and miss<.05
save('quartermix-check',[dict(gamma0=cap(d,0),gamma2=cap(d,.2),gamma25=cap(d,.25),
    max_s=sqrt(1/(2*d)),failed_common_bound=1,signs=cap(d,1),
    false_upper=false,miss_upper=miss,
    cell_error_for_s02=.02/d, shots_per_input=ceil(log(2*d*d/.001)/(2*(.02/d)**2)))])
fig,(x,y)=figure('quartermix','Random turns and the energy in one receiver')
t=np.linspace(0,1,101)
x.plot(t,cap(d,t),color=blue,label='Wave bound, 31 modes')
x.axhline(.210,color=orange,ls='--',label='Registered allowance')
x.scatter([0,.20,.25,1],cap(d,np.array([0,.2,.25,1])),color=blue)
x.set(xlabel='Magnitude of mean doubled-phase factor',ylabel='Largest fraction, averaged',
      title='Imperfect quarter-turns')
x.legend(fontsize=8.5)
ix=np.arange(3)
y.bar(ix-.18,[cap(32,0),cap(32,0),cap(64,0)],.36,color=green,label='Bound if independent')
y.bar(ix+.18,[(3/4)**5,.5+.5/32,.5+.5/64],.36,color=orange,label='Correlated controls')
y.set(xticks=ix,xticklabels=['One pattern\n32 arms','Two signs\n32 arms','Two signs\n64 arms'],
      title='Every triple passes its check')
y.set_ylim(0,.72)
y.legend(fontsize=8.5)
finish(fig,'quartermix')
