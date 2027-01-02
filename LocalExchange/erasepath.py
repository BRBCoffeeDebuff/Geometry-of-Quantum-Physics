"""67C. Fixed local field filtering under a relative path delay."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import null_space
from numpy.polynomial.legendre import leggauss
from itertools import product

rng=np.random.default_rng(67003)
angles=[(0.,0.,np.pi/2),(.5,np.pi/3,np.pi/3),(.5,-np.pi/3,2*np.pi/3)]
pairs=[(0,1),(0,2),(1,2)]
mix=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)


def kept(D):
    m=int(D)
    r=D-m
    return (1-r)/(m+1)+r/(m+2)


def solve(D,n):
    last=round(n*D)
    wave=np.zeros((last+1,n+last))
    for j in range(last+1):
        wave[j,j:j+n]=1/np.sqrt(n)
    basis=null_space(np.diff(wave,axis=0))
    mode=basis@(basis.T@wave[0])
    mode/=np.linalg.norm(mode)
    # Integrating a shifted rectangle over fixed bins for continuous delay.
    t=np.arange(n+last)/n
    def overlap(d):
        edges=np.minimum(t+1/n,1+d)-np.maximum(t,d)
        return np.sqrt(n)*mode@np.maximum(edges,0)
    root=overlap(0)
    err=max(abs(overlap(d)-root) for d in rng.uniform(0,D,99))
    assert err<1e-9 and abs(root*root-kept(D))<1e-9
    return root*root,err,wave,mode


def optics(p,q):
    rows=[]
    for z,u,v in angles:
        fields=mix@np.stack([.5*np.exp(1j*u)*p,np.sqrt(.75-z)*np.exp(1j*v)*q,
                            np.sqrt(z)*p])
        assert abs(np.linalg.norm(fields)**2-1)<1e-11
        rows.append(fields)
    return rows


def apply(rows,m):
    out=np.array([[m@v[0],m@v[1],np.linalg.norm(v[2])] for v in rows])
    f=abs(out)**2
    mismatch=max(abs(out[0,0]-out[1,0]),abs(out[0,1]-out[2,1]),abs(out[1,2]-out[2,2]))
    score=np.mean([row[i]+row[j] for row,(i,j) in zip(f,pairs)])
    return f,mismatch,score


def rates(f):
    def silent(row,ids):
        b=1-.85*sum(row[i] for i in ids)
        return .9999**len(ids)*(.03+.96*b+.01*b*b)
    return np.mean([silent(row,[i])+silent(row,[j])-2*silent(row,[i,j])
                    for row,(i,j) in zip(f,pairs)])


def enumerate_counts(row,i,j):
    ans=0.
    outcomes=[(0,.85*row[0]),(1,.85*row[1]),(2,.85*row[2]),
              (3,1-sum(row)),(4,.15*sum(row))]
    for n,weight in enumerate([.03,.96,.01]):
        for picks in product(outcomes,repeat=n):
            flags=[a for a,b in picks]
            dark_i=.0001 if i not in flags else 1.
            dark_j=.0001 if j not in flags else 1.
            ans+=weight*np.prod([b for a,b in picks])*(dark_i+dark_j-2*dark_i*dark_j)
    return ans


def simulate(f):
    rows=[]
    settings=rng.integers(0,3,size=30000)
    counts=rng.choice(3,p=[.03,.96,.01],size=len(settings))
    for k,(i,j) in enumerate(pairs):
        n=counts[settings==k]
        records=rng.random((len(n),4))<[.0001,.0001,.0001,0.]
        for idx in [0,1]:
            present=np.flatnonzero(n>idx)
            dest=rng.choice(4,len(present),p=np.r_[f[k],1-sum(f[k])])
            seen=(dest==3)|(rng.random(len(present))<.85)
            records[present[seen],dest[seen]]=True
        hist=np.bincount(records@[8,4,2,1],minlength=16)
        rows.append(dict(setting=k,N=len(n),points=sum(records[:,i]^records[:,j]),
                         rejected_seen=sum(records[:,3]),**{f'p{a:04b}':b for a,b in enumerate(hist)}))
    return rows


data,spectra,finite=[],[],[]
for D in [0.,.25,.5,1.,2.,.375,1.375,2.25]:
    coarse=solve(D,16)[0]
    fine,err,wave,mode=solve(D,64)
    rows=optics(wave[0],wave[-1])
    f,mismatch,ideal=apply(rows,mode)
    assert abs(ideal-(1+2*kept(D))/3)<1e-9 and mismatch<1e-9
    flat=np.ones(len(mode))/np.sqrt(len(mode))
    _,dev,flat_score=apply(rows,flat)
    assert dev<1e-9 and abs(flat_score-(1+2/(1+D))/3)<1e-9
    _,clue,raw_score=apply(rows,wave[0])
    noisy=rates(f)
    direct=np.mean([enumerate_counts(row,i,j) for row,(i,j) in zip(f,pairs)])
    assert abs(noisy-direct)<1e-10
    data.append(dict(D=D,retained=kept(D),grid16=coarse,grid64=fine,error=err,
                     ideal=ideal,noisy=noisy,flat=flat_score,prompt=raw_score,prompt_clue=clue))
    if D==.25:
        trials=simulate(f)
        _,phase_err,_=apply(optics(wave[0],np.exp(1e-7j)*wave[0]),mode)
        assert phase_err>1e-10
        example=np.sqrt(64)*mode


def spectral(d,carrier,n):
    t,w=leggauss(n)
    v=np.sqrt(w/2)
    phase=2j*np.pi*d*(carrier+t/2)
    # Difference before rounding the individual fields.
    delta=v*np.expm1(phase)
    if not d:
        return 1.
    u=delta/np.linalg.norm(delta)
    return np.linalg.norm(v-u*np.vdot(u,v))**2


for c in [0.,1.,10.,25.]:
    for d in [0.,.01,.001,.0001,.00001]:
        rho=np.sinc(d)*np.exp(2j*np.pi*c*d)
        naive=(1-abs(rho)**2)/(2*(1-rho.real)) if d else 1.
        # Long double with a sinc series for 1-sinc.
        x=np.longdouble(str(d))*np.arccos(np.longdouble(-1))
        b=x*x*(1/6-x*x*(1/120-x*x*(1/5040-x*x/362880)))
        oracle=float(b*(2-b)/(2*(b+(1-b)*2*np.sin(c*x)**2))) if d else 1.
        a=spectral(d,c,12)
        z=spectral(d,c,40)
        assert max(abs(oracle-z),abs(a-z))<1e-8
        spectra.append(dict(carrier=c,d=d,quadrature12=a,quadrature40=z,
                            analytic=oracle,direct=naive,cancellation=abs(naive-z),
                            limit=1/(1+12*c*c),score=(1+2*z)/3))

# Project independently on a grid of calibrated delays for a compensated band.
# Use its analytic Gram matrix for an independent common-amplitude test.
for m in range(1,7):
    ds=np.linspace(0,1,m+1)
    t,w=leggauss(56)
    waves=np.sqrt(w[:,None]/2)*np.exp(1j*np.pi*t[:,None]*ds[None,:])
    base=waves[:,0]
    basis=null_space((waves[:,1:]-waves[:,0,None]).conj().T)
    mode=basis@(basis.conj().T@base)
    mode/=np.linalg.norm(mode)
    amp=mode.conj()@waves
    t2,w2=leggauss(32)
    alt=np.sqrt(w2[:,None]/2)*np.exp(1j*np.pi*t2[:,None]*ds[None,:])
    proj=null_space((alt[:,1:]-alt[:,0,None]).conj().T)
    check=np.linalg.norm(proj.conj().T@alt[:,0])**2
    assert abs(check-abs(amp[0])**2)<1e-8
    gram=np.sinc(ds[:,None]-ds[None,:])
    pred=1/np.linalg.solve(gram,np.ones(m+1)).sum()
    probe=np.vdot(mode,base*np.exp(1j*np.pi*t*(.37/m)))
    spread=max(abs(amp-amp[0]))
    assert spread<1e-10
    finite.append(dict(intervals=m,retained=abs(amp[0])**2,nodes32=check,gram=pred,
                       kappa=np.linalg.cond(gram),calibration=spread,
                       extra_delay=.37/m,extra_error=abs(probe-amp[0]),
                       parallel_phase_clue=phase_err))

save('erasepath-data',data)
save('erasepath-band',spectra)
save('erasepath-grid',finite)
save('erasepath-trials',trials)
fig,(a,b)=figure('erasepath','Hiding a delay costs light even before detector losses')
x=np.arange(len(example)+1)/64
a.stairs(example,x,color=blue,linewidth=2,label='Best accepted mode')
a.stairs([1,0],[0,1,1.25],color=orange,ls='--',label='Prompt')
a.stairs([0,1],[0,.25,1.25],color=green,ls=':',linewidth=2,label='Latest')
a.set(xlabel='Time in pulse widths',ylabel='Mode amplitude',ylim=(-.08,1.48))
a.legend(loc='upper center',ncol=3,fontsize=8)
ds=np.linspace(0,2.25,181)
b.plot(ds,[(1+2*kept(u))/3 for u in ds],c=blue,label='Optimized, rectangular pulse')
b.plot(ds,(1+2/(1+ds))/3,c=orange,ls='--',label='Flat integrating mode')
b.axhline(2/3,color=gray,ls=':',label='Local ceiling')
b.scatter([r['D'] for r in data],[r['noisy'] for r in data],c=green,s=22,label='Optimized with count noise')
b.set(xlabel='Maximum delay in pulse widths',ylabel='Mean disagreement',ylim=(.38,1.03))
b.legend(fontsize=8)
finish(fig,'erasepath')
