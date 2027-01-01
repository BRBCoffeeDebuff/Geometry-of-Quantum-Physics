"""Reconstruct the detector independently of the two-mode rotation."""
from math import comb
from scipy.linalg import expm
from common import np, save, figure, finish, blue, orange, green, gray

name = "recount"
rng = np.random.default_rng(81022)


def wave(n,theta,phase=0.):
    k = np.arange(n)
    up = np.diag(np.sqrt((n-k)*(k+1.)),-1)
    return expm(theta*(up-up.T))[:,0]*np.exp(1j*phase*np.arange(n+1))


def subset(n,m):
    return np.array([[comb(k,j)*comb(n-k,m-j)/comb(n,m)
                      for j in range(m+1)] for k in range(n+1)])


def bern(n,p):
    return np.array([comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)])


rows, effects, fit = [],[],[]
for n in [1,2,3,5,7,9]:
    nodes = np.pi*(np.arange(n+1)+.5)/(2*(n+1))
    design = np.array([abs(wave(n,z))**2 for z in nodes])
    for m in range(1,n+2):
        result = np.linalg.solve(design,np.array([bern(m,np.sin(z)**2) for z in nodes]))
        err=max(np.max(abs(abs(wave(n,np.arcsin(np.sqrt(p))))**2@result-bern(m,p)))
                for p in [0.,.3,.5,.91,1.])
        fit.append(dict(n=n,m=m,minimum=result.min(),held_error=err))
        if m>n:
            assert err>1e-8
            continue
        A=subset(n,m)
        assert np.max(abs(A-result))<1e-8 and err<1e-8
        for k,line in enumerate(A):
            for j,t in enumerate(line):
                effects.append(dict(n=n,m=m,k=k,j=j,amount=n*j/m,
                                    exact=t,recovered=result[k,j]))
save(name+"-fit",fit)
save(name+"-effects",effects)

n,m = 5,2
base = np.array([np.diag(f) for f in subset(n,m).T],complex)
coherent=base.copy()
coherent[:,2,3]=1j*.08*np.array([1,-2,1])
coherent[:,3,2]=np.conj(coherent[:,2,3])
assert np.min(np.linalg.eigvalsh(coherent))>=-1e-12
assert np.max(abs(coherent.sum(0)-np.eye(6)))<1e-12
assert np.max(abs(np.einsum("k,kij->ij",[0,2.5,5],coherent)-np.diag(np.arange(6))))<1e-12
scans=[]
for p in [.3,.5,.91]:
    for ph in np.linspace(0,2*np.pi,129):
        v=wave(n,np.arcsin(np.sqrt(p)),ph)
        law=np.einsum("i,kij,j->k",v.conj(),coherent,v).real
        assert abs(law@np.arange(3)*2.5-5*p)<1e-10
        if abs(np.sin(ph))<1e-10:
            assert max(abs(law-bern(m,p)))<1e-10
        scans.append(dict(p=p,phase=ph,P0=law[0],P1=law[1],P2=law[2],ordinary=bern(2,p)[1]))
save(name+"-scan",scans)


def costs(n,counts,points,h):
    # Combine identical reported amounts before calculating statistical speed.
    values = np.unique(np.array([n*j/m for m in counts for j in range(m+1)]))
    channel=np.zeros((n+1,len(values)))
    for m in counts:
        channel[:,np.searchsorted(values,n*np.arange(m+1)/m)] += subset(n,m)/len(counts)
    def read(u):
        return (abs(wave(n,u))**2)@channel
    nodes,wt=np.polynomial.legendre.leggauss(points)
    C,D,loss,noise=np.zeros(4)
    for p,w in zip(.5*(1+nodes),.5*wt):
        u=np.arcsin(np.sqrt(p))
        prob=read(u)
        d=(np.sqrt(read(u+h))-np.sqrt(read(u-h)))/(2*h)
        C+=w*(d@d)
        D+=w*prob@(values-n*p)**2/(p*(1-p))
        k=np.arange(n+1)
        both=(abs(wave(n,u))**2)[:,None]*channel
        cond=k@both/prob
        loss+=w*np.sum(both*(k[:,None]-cond)**2)/(p*(1-p))
        noise+=w*np.sum(both*(k[:,None]-values)**2)/(p*(1-p))
    if h<1e-5:
        assert max(abs(C+loss-n),abs(D-noise-n))<1e-8
        if len(counts)==1:
            assert max(abs(C-counts[0]),abs(D-n**2/counts[0]))<1e-8
    return dict(n=n,sample_sizes=" and ".join(map(str,counts)),nodes=points,step=h,
                speed=C,imbalance=D,lost=loss,added=noise,product_excess=C*D-n**2)


for counts in [[5],[2],[1],[2,5]]:
    for points in [12,32,72]:
        for h in [1e-3,1e-4,1e-6]:
            rows.append(costs(n,counts,points,h))
    print(rows[-1])
save(name+"-data",rows)

trials=[]
for n,m in [(5,2),(7,4),(9,1)]:
    for p in [.3,.5,.91]:
        for size in [4000,200000]:
            actual = (rng.random((size,n))<p)
            sel = np.argsort(rng.random((size,n)),axis=1)[:,:m]
            sampled = np.take_along_axis(actual,sel,axis=1).sum(1)
            reported=n*sampled/m
            amount=actual.sum(1)
            freq=np.bincount(sampled,minlength=m+1)/size
            if size>10000:
                assert max(abs(freq-bern(m,p)))<.006
            trials.append(dict(n=n,m=m,p=p,trials=size,first_interior=freq[1],
                               discrepancy=max(abs(freq-bern(m,p))),
                               fraction_shifted=np.mean(abs(amount-reported)>1e-9),
                               mean_shift=np.mean(abs(amount-reported))))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"One passive splitter, different apparent action steps",(11,4.15))
a.bar(np.arange(6),bern(5,.5),.36,color=blue,label="Count all five")
a.bar(np.arange(3)*2.5,bern(2,.5),.23,color=orange,alpha=.85,label="Sample two and rescale")
a.set(title="Balanced pulse with total five",xlabel="First reading in optical units",ylabel="Probability",
      xticks=[0,1,2,2.5,3,4,5],ylim=(0,.64))
a.legend(fontsize=8,loc="upper center",ncol=2)
for p,c in [(.3,green),(.5,orange),(.91,blue)]:
    sub=[v for v in scans if v["p"]==p]
    line,=b.plot([v["phase"]/np.pi for v in sub],[v["P1"] for v in sub],
                 color=c,label=f"Fraction {p:g}")
    b.axhline(sub[0]["ordinary"],color=c,ls=":",lw=1)
b.set(title="The same mean can hide phase dependence",xlabel="Relative phase in units of π",
      ylabel="Probability of a half payment",ylim=(.07,.75))
b.legend(ncol=3,fontsize=8,loc="upper center")
finish(fig,name)
