"""65J. Compare complete branch histories under different energy divisions."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.special import ndtr
rng=np.random.default_rng(65010)
pi=np.pi


def branch(theta,price,count,phase=0.):
    # Free energies in units of the gap. Output ordering is other energy index,
    # signed pointer, residual level, input band, initial level.
    a=np.zeros((count,2,2,2,2,2),complex)
    x=.1*(np.arange(count)+.5)/count
    delta=0.
    for j,k in product([0,1],repeat=2):
        for b in range(2):
            if k==j and b!=j:
                continue
            h=j+k-b
            r=1+x+b-price
            assert r.min()>=0
            delta=max(delta,abs(1+x+j+k-h-r-price).max())
            # Vary the propagation phase of the outgoing continuum too.
            amp=1 if k==j else (np.cos(theta) if b==j else np.sin(theta))
            angle=price*(r+r**2)+j*phase
            a[:,b,:,h,j,k]=amp*np.exp(1j*angle)[:,None]*np.array([1,(-1)**k])/np.sqrt(2)
    u=a.reshape(count,8,4)
    assert abs(u.conj().swapaxes(1,2)@u-np.eye(4)).max()<1.e-10
    assert delta<1.e-10
    return np.stack([(a[:,:,:,:,0,:]+s*a[:,:,:,:,1,:])/np.sqrt(2)
                     for s in [1,-1]]).reshape(2,count,4,2,2),delta


def triple(q,n,shift):
    # Propagate subnormalized 2x2 matrices, one for every visible history.
    angles=[pi/2,np.arccos(4/(np.sqrt(33)+1)),pi/4]
    hist=np.array([np.diag([1.,0.])])
    energy=0.
    for t,x in enumerate(angles):
        a,err=branch(x,q,n,shift if t==1 else 0.)
        energy=max(energy,err)
        operation=np.einsum('snkij,snklm->skiljm',a,a.conj(),optimize=True)/(2*n)
        hist=np.einsum('skiljm,hjm->hskil',operation,hist,optimize=True).reshape(-1,2,2)
        assert abs(np.trace(hist.sum(axis=0))-1)<1.e-9
    scores=np.zeros(2)
    for ix,rho in zip(np.ndindex((2,4)*3),hist):
        s=1-2*np.array(ix[::2])
        report=1-2*(np.array(ix[1::2])%2)
        scores+=s[1:]*s[:-1]*report[1:]*np.trace(rho).real
    return hist,energy,scores


def random_channel():
    # Spent energy is 1+x+b with b=-1,0,1,2. Blank levels are allowed.
    z=np.zeros((4,2,2,2,2),complex)
    for s in [0,1,2]:
        j=[q for q in [0,1] if 0<=s-q<=1]
        u=np.linalg.qr(rng.normal(size=(4,len(j)))+1j*rng.normal(size=(4,len(j))))[0]
        for h in range(2):
            for i,b in enumerate(j):
                z[1+s-h,:,h,b,s-b]=u[2*h:2*h+2,i]
    a=z.reshape(-1,4)
    assert abs(a.conj().T@a-np.eye(4)).max()<1.e-10
    return np.stack([(z[:,:,:,0,:]+s*z[:,:,:,1,:])/np.sqrt(2) for s in [1,-1]]),z


def statistics(m,rho):
    # Keep the signs grouped in the state for scoring, not for the receiver.
    nxt=[]
    v=relative=0.
    for s in range(2):
        z=np.zeros((2,2),complex)
        for old in range(2):
            a=m[s]
            p=a@rho[old]@a.conj().swapaxes(-1,-2)/2
            val=(-1)**s*(p[:,0]-p[:,1]).sum(axis=0).trace().real
            v+=val
            relative+=(-1)**old*val
            z+=p.sum(axis=(0,1))
        nxt.append(z)
    assert abs(np.trace(sum(nxt))-1)<1.e-10
    return nxt,v,relative


data=[]
for cells in [4,16,64,256]:
    base,_,_=triple(1,cells,0.)
    for q,shift in [(1.,0.),(.25,0.),(0.,0.),(.25,pi/2)]:
        hist,e,v=triple(q,cells,shift)
        diff=hist-base
        dist=abs(diff.trace(axis1=-2,axis2=-1)).sum()/2
        mem=abs(np.linalg.eigvalsh(diff)).sum()/2
        assert (mem<1.e-9 if shift==0. else dist>.1)
        data.append(dict(cells=cells,stored=q,shift=shift,energy_error=e,
                         history_tv=dist,with_memory=mem,pair1=v[0],pair2=v[1]))
save('missingheat-data',data)
checks=[]
for j in range(200):
    # Three uses, fully independent random energy-sector isometries.
    rel=[np.diag([.5,0.])]*2
    absolute=[np.ones((2,2))/4]*2
    vs=[]
    va=[]
    outside=[]
    for trial in range(3):
        m,z=random_channel()
        rel,_,v=statistics(m,rel)
        absolute,w,_=statistics(m,absolute)
        va.append(w)
        vs.append(v)
        outside.append((abs(z[[0,3]])**2).sum()/4)
    now=abs(vs[1])+abs(vs[2])
    assert now<=.880086297 and sum(abs(np.array(va)))<=1.195906955
    checks.append(dict(case=j,relative_pair_sum=now,absolute_sum=sum(abs(np.array(va))),
                       mean_outer_weight=np.mean(outside)))
save('missingheat-check',checks)
trials=[]
for q in (1.,.25,0.):
    n=1000
    y=q+rng.normal(0,.10,n)
    hit=int((y>.75).sum())
    trials.append(dict(energy=q,expected=ndtr((q-.75)/.10),hits=hit,observed=hit/n,reject=int(hit<700)))
assert [r['reject'] for r in trials]==[0,1,1]
save('missingheat-trials',trials)
fig,(a,b)=figure('missingheat','The same answers can leave different amounts in the meter')
q=np.linspace(0,1,50)
a.plot(q,np.full_like(q,data[0]['pair1']),lw=2,label='First pair',color=blue)
a.plot(q,np.full_like(q,data[0]['pair2']),lw=2,label='Second pair',color=orange)
a.set(xlabel='Energy kept in gap units',ylabel='Contrast',ylim=(0,.62))
a.legend(fontsize=8,loc='lower center')
e=np.linspace(-.25,1.4,300)
for value,c in [(.25,orange),(1.,blue)]:
    b.plot(e,10*np.exp(-50*(e-value)**2)/np.sqrt(2*pi),color=c,lw=2,label=f'Gain {value:g}')
b.axvline(.75,ls='--',lw=1,color=gray)
b.set(xlabel='Calorimeter reading in gap units',ylabel='Probability density',ylim=(0,5.1))
b.legend(fontsize=8,loc='upper left',ncol=2)
finish(fig,'missingheat')
