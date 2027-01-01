"""Two independently read destinations for whole labelled pulses."""
from itertools import product
from common import np,save,figure,finish,blue,orange,green,gray
name='latefork'
B=1.05
rng=np.random.default_rng(76008)


def contrast(F,X,L):
    f=(F*L).sum(1)/F.sum(1)
    return (X*L).sum(1)-f*X.sum(1)


def defect(F,X):
    return X-F*(X.sum(1)/F.sum(1))[:,None]


# Exact independent enumeration, including zero arm and zero defect.
exact=[]
for k in range(2,13,2):
    bits=np.array(list(product((False,True),repeat=k)))
    F=np.full(bits.shape,3.)
    for tag,delta in [('equal signs',np.tile([-2.,2.],k//2)),
                      ('one shift',np.arange(k,dtype=float)%3),
                      ('constant',np.ones(k))]:
        X=F+delta[None,:]
        d=contrast(F,X,bits)
        u=defect(F,X)[0]
        r=np.linalg.norm(u)
        moment=4*np.mean(d**2)
        assert abs(moment-r**2)<1.e-10
        assert np.max(abs(2*d-(2*bits-1)@u))<1.e-10
        hit=np.mean(abs(2*d)>=r-1.e-10)
        if r>0:assert hit>=7/32
        if k==6 and tag=='equal signs':assert hit==7/32
        exact.append(dict(case=tag,n=k,routes=len(bits),squared_length=r*r,
                          moment=moment,at_std=hit,guaranteed=(abs(d)>2*B).mean()))
save(name+'-exact',exact)

# Coherent 6-pulse inputs, each label 3, energies 1 or 5.
# In each arm an auxiliary has levels 0 and 1. Apply independent random
# unitaries in every sector of fixed energy before reading the two meters.
k=6
bits=np.array(list(product((0,1),repeat=k)))
freq=np.full(bits.shape,3.)
energy=1+4*bits
rd=np.random.default_rng(76108)
v=rd.normal(size=(len(bits),2,2))+1j*rd.normal(size=(len(bits),2,2))
v/=np.linalg.norm(v)
weights=(abs(v)**2).sum((1,2))
large=weights@(np.linalg.norm(defect(freq,energy),axis=1)>4*B)
rows=[]
for idx,mask in enumerate(bits):
    f=mask.mean()
    totL=energy@mask
    totR=energy@(1-mask)
    # Isometry to orthogonal word register plus meter and local auxiliary.
    # For each arm the initial word maps to a meter carrying its sum.
    # At fixed total mix the final auxiliary levels when both are allowed.
    prob=np.zeros((5*k+2,5*k+2,2,2),float)
    for h in [mask,1-mask]:
        assert np.max(energy@h)+1<prob.shape[0]
    ops=[]
    for size in [int(mask.sum()),int(k-mask.sum())]:
        V=[np.eye(2)]
        for t in range(1,5*size+2):
            z=rd.normal(size=(2,2))+1j*rd.normal(size=(2,2))
            V.append(np.linalg.qr(z)[0])
        ops.append(np.array(V))
    for j in range(len(bits)):
        for a,b in product(range(2),repeat=2):
            s,t=totL[j]+a,totR[j]+b
            amp=v[j,a,b]*np.outer(ops[0][s,:,a],ops[1][t,:,b])
            prob[s,t]+=abs(amp)**2
    s,t,a,b=np.indices(prob.shape)
    read=(1-f)*(s-a)-f*(t-b)
    assert np.all(prob[(s<a)|(t<b)]==0)
    assert abs(prob.sum()-1)<1.e-10
    d=(1-f)*totL-f*totR
    need=weights@(abs(d)>2*B)
    found=prob[abs(read)>B].sum()
    assert found>=need-1.e-10
    rows.append(dict(mask=idx,large=large,forced=need,rejected=found))
assert np.mean([z['forced'] for z in rows])>=7/32*large
save(name+'-quantum',rows)


def delay(T,start):
    return np.column_stack((start,T[:,:-1]))


def local_delay(F,L,u,v):
    Y=np.zeros_like(F)
    for i in range(F.shape[1]):
        left=L[:,i]
        Y[:,i]=np.where(left,u,v)
        u=np.where(left,F[:,i],u)
        v=np.where(left,v,F[:,i])
    return Y


def run(n,N):
    F=rng.integers(1,3,(N,n)).astype(float)
    L=rng.random((N,n))<.5
    u,v=rng.integers(1,3,(2,N))
    before=delay(F,u)
    after=local_delay(F,L,u,v)
    read=rng.uniform(-.05,.05,(2,N))
    f=(F*L).sum(1)/F.sum(1)
    every=[]
    for case,X,paid,route in [
        ('true',F,F,L),('input delay',before,before,L),
        ('detector delay',F,after,L),('informed input',after,after,L),
        ('neighbor swap',F.reshape(N,-1,2)[:,:,::-1].reshape(N,n),None,L),
        ('jitter',F+rng.choice([-.1,.1],F.shape),None,L),
        ('scale drift',F*rng.choice([.75,1.25],(N,1)),None,L),
        ('loss left',F,np.where(L,.9*F,F),L),
        ('misroute',F,F,L^(rng.random(F.shape)<.02))]:
        if paid is None:paid=X
        l=(route*paid).sum(1)+read[0]
        r=((~route)*paid).sum(1)+read[1]
        obs=l-f*(l+r)
        truth=contrast(F,X,L)
        norm2=(defect(F,X)**2).sum(1)
        reject=abs(obs)>B+1.e-11
        if case not in ['loss left','misroute']:
            assert np.max(abs(obs-truth))<=B+1.e-10
            assert np.all(reject[abs(truth)>2*B+1.e-11])
        if case in ['true','detector delay','informed input','scale drift']:
            assert not reject.any()
        every.append(dict(case=case,pulses=n,trains=N,reject=reject.sum(),
                          rate=reject.mean(),large=(norm2>(4*B)**2).mean(),
                          mean_r2=norm2.mean(),signed_moment=4*(truth**2).mean(),
                          forced=(abs(truth)>2*B).mean()))
    return every


data=run(128,20000)
save(name+'-data',data)
trials=[]
for n in [2,4,8,16,32,64,128,256,512]:
    trials.extend(run(n,4000))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'Did the delay happen before the switch?',(11.2,4.3))
for case,col,style in [('input delay',orange,'o-'),('neighbor swap',blue,'s--'),
                       ('detector delay',green,'^-'),('jitter',gray,'d:')]:
    z=[x for x in trials if x['case']==case]
    l.plot([a['pulses'] for a in z],[a['rate'] for a in z],style,color=col,
           lw=1.85,ms=5,label=case)
l.set(xscale='log',xticks=[2,8,32,128,512],xticklabels=['2','8','32','128','512'],
      ylim=(-.05,1.02),xlabel='Pulses per train',ylabel='Fraction rejected',
      title='A separate delay in each detector always fits')
l.legend(fontsize=8,loc='upper left')
ns=np.arange(1,23)
r.plot(ns,1-(25/32)**ns,color=blue,lw=2)
r.axhline(.95,color=gray,ls=':')
r.plot([13],[1-(25/32)**13],'o',color=orange)
r.text(12,.83,'13 trains',color=orange)
r.set(ylim=(0,1.04),xlim=(1,22),xlabel='Fresh schedules with large errors',
      ylabel='Guaranteed detection probability',title='Worst case for fixed, large input errors')
finish(fig,name)
