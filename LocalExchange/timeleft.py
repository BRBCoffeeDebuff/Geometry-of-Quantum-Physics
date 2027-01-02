"""65L. Fourier propagation of a joint energy and time measurement, no fitted scale."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import airy,ai_zeros
from scipy.linalg import eigh_tridiagonal
from fractions import Fraction as Fr
rng=np.random.default_rng(65012)
root=-ai_zeros(1)[0][0]
target=2*(root/3)**1.5


def label_test(m,end,delay,control):
    step=1/m
    w=np.arange(m*end)*step
    # Two different shifts of one shape, folded into a single incoming amplitude.
    E=np.array([1.,2.5])
    u=w[None,:]-E[:,None]
    f=airy(np.maximum(0,u)-root)[0]*(u>0)
    weight=np.array([.35,.65])
    density=weight@(f*f)
    shape=np.sqrt(density/(step*density.sum()))
    transmission=np.sqrt(weight[:,None])*f/np.sqrt(np.where(density>0,density,1))
    if control=='extra':
        E=np.array([w@shape**2*step])
        transmission=np.ones((1,len(w)))
    amps=shape*np.exp(1j*delay*w)*transmission
    n=len(w)*16
    t=2*np.pi*np.fft.fftfreq(n,step)
    law=abs(np.fft.fft(amps,n=n,axis=1))**2*(step/n)
    assert abs(law.sum()-1)<1.e-10
    if control=='frozen':
        # Preparation-independent time pointer, no covariance.
        t=np.zeros_like(t)
    mean=law.sum(axis=0)@t
    sd=np.sqrt(law.sum(axis=0)@(t-mean)**2)
    spent=E@law.sum(axis=1)
    rest=w@shape**2*step-spent
    return (dict(bins_per_unit=m,end=end,delay=delay,device=control,stored=spent,
                 remaining=rest,center=mean,rms=sd,product=rest*sd),w,amps,t,law)


reports=[]
checks=[]
for m in [32,64,128,256,512,1024]:
    for end in [11,15,21]:
        row,w,amps,t,p=label_test(m,end,0.,'passive')
        reports.append(row)
        d=2.*m*m+np.arange(1,m*(end-3))/m
        ev,v=eigh_tridiagonal(d,np.full(len(d)-1,-float(m*m)),select='i',select_range=(0,0))
        vec=v[:,0]
        center=vec**2@(np.arange(1,len(vec)+1)/m)
        kinetic=m*m*np.sum(np.diff(np.r_[0.,vec,0.])**2)
        checks.append(dict(bins_per_unit=m,end=end-3,eigenvalue=ev[0],potential=center,
                           derivative=kinetic,product=center*np.sqrt(kinetic)))
assert abs(row['product']/target-1)<.01 and abs(checks[-1]['product']/target-1)<.01
for name in ['passive','extra','frozen']:
    row,_,_,_,_=label_test(512,15,1.7,name)
    reports.append(row)
    if name=='passive':
        assert abs(row['center']-1.7)<.001 and abs(row['product']/target-1)<.01
    else:
        assert abs(row['product'])<1.e-9
save('timeleft-data',reports)
save('timeleft-mesh',checks)


def positive(c,n,tip):
    # LDL pivots of c I minus the finite tridiagonal comparison.
    pivot=0
    for i in range(n):
        pivot=c+Fr(i,2)-(Fr(1,4)/pivot if i else 0)-(tip if i+1==n else 0)
        if pivot<=0:
            return False
    return True


assert positive(Fr(373098,10**6),8,Fr(1,2))
assert not positive(Fr(373097,10**6),8,0)
bounds=[]
for n in [4,6,8,12,32]:
    d=-np.arange(n)*.5
    o=np.full(n-1,.5)
    lower=eigh_tridiagonal(d,o,eigvals_only=True)[-1]
    d[-1]+=.5
    upper=eigh_tridiagonal(d,o,eigvals_only=True)[-1]
    bounds.append(dict(cut=n,lower=lower,upper=upper,tail=-n*.5+1.5))
save('timeleft-price',bounds)


def bands(n,bins,powered):
    # Compute the folded time distribution using sampled spectral amplitudes.
    w=(np.arange(22*n)+.5)/(10*n)
    which=(w>1)&(w<1.1)|(w>2)&(w<2.1)
    idx=np.flatnonzero(which)
    assert len(idx)==2*n and n%bins==0
    plate=np.zeros((bins,len(w)))
    for j in range(2*n):
        plate[(j%n)*bins//n,idx[j]]=1/np.sqrt(2*n)
    labels=1+.1*np.arange(bins)/bins
    if powered:
        labels=np.full(bins,1.55)
    # Frequencies differ by one at separation 10*n. Fold later times only
    # after propagation. Eighty samples per beat suffice for this moment.
    nt=80*10*n
    p=(abs(np.fft.fft(plate,n=nt,axis=1))**2/nt).reshape(bins,10*n,80).sum(axis=1)
    assert abs(p.sum()-1)<1.e-9
    phase=2*np.pi*np.arange(80)/80
    val=np.cos(phase)[None,:]+.5*(labels[:,None]-1.55)
    return p,val,labels,phase


experiments=[]
for n in [40,160,320]:
    for k,powered in [(1,False),(4,False),(20,False),(1,True)]:
        p,z,E,phase=bands(n,k,powered)
        obs=(p*z).sum()
        assert abs(obs-(.5 if powered else .25-.025/k))<1.e-10
        # Independent continuous sampling. For a matched filter the folded
        # density is (1+cos t)/(2 pi) in every class.
        phi=rng.uniform(0,2*np.pi,120000)
        keep=rng.uniform(size=len(phi))*2<1+np.cos(phi)
        y=phi[keep][:50000]
        assert len(y)==50000
        x=np.cos(y)+.5*(rng.choice(E,size=len(y))-1.55)
        experiments.append(dict(cells=n,bins=k,external=int(powered),cosine=p.sum(axis=0)@np.cos(phase),
                                score=obs,sample=x.mean(),se=x.std(ddof=1)/np.sqrt(len(x)),
                                reject=int(x.mean()>.305),broad_reject=int(x.mean()>.428098)))
save('timeleft-trials',experiments)
fig,(a,b)=figure('timeleft','Only the energy above each measured amount can sharpen the time')
for e,g,c in zip([1,2.5],amps,[blue,orange]):
    a.plot(w,abs(g)**2,color=c,lw=2,label=f'Store {e:g}')
    a.axvline(e,c=c,ls=':',lw=1)
a.set(xlabel='Incident angular frequency',ylabel='Spectral weight',xlim=(0,8))
a.legend(fontsize=8)
timing=label_test(256,15,0.,'passive')[4]
for e,law,c,style in zip([1,2.5],timing,[blue,orange],['-','--']):
    tt=2*np.pi*np.fft.fftfreq(len(law),1/256)
    order=np.argsort(tt)
    b.plot(tt[order],law[order]/(law.sum()*tt[1]),color=c,lw=2,ls=style,label=f'Store {e:g}')
b.set(xlabel='Time in reciprocal units',ylabel='Conditional density',xlim=(-4,4))
b.legend(fontsize=8)
finish(fig,'timeleft')
