"""Adverse and reference optical networks for the randomized bright target."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import hadamard,null_space,polar
from scipy.optimize import brentq
from scipy.stats import binom
from itertools import combinations
name='randomsum'
rng=np.random.default_rng(77024)
signs=hadamard(8)
H=signs/np.sqrt(8)
r,B,D=1.04,1.30,.08
threshold=brentq(lambda a:r*(np.sqrt(a*B)+np.sqrt((1-a)*D))**2-.5,0,.4,xtol=1e-14)
assert 6<1/threshold<7
def score(f,U,codes):
    d=len(f)//8
    x=codes.repeat(d,axis=1)*f
    z=(U@x.T).T.reshape(8,8,d)
    e=np.sum(abs(z)**2,axis=2)
    a=np.diag(e)
    b=e.sum(axis=1)-a
    return a,b,(a<=B)&(b<=D+1e-13)
def unitary(k):
    u,R=np.linalg.qr(rng.standard_normal((k,k))+1j*rng.standard_normal((k,k)))
    return u*(np.diag(R)/abs(np.diag(R)))
E=1.3797
p=.48077
f=np.sqrt([p]+[(E-p)/7]*7)
assert p*r>.5
corr=(8*p/E-1)/7
data=[]
winner=None
for k in range(1,9):
    ix=list(range(k))
    avg=E*((np.sqrt(1+(k-1)*corr)+(k-1)*np.sqrt(1-corr))/k)**2
    err=0
    counts=[]
    for comb in combinations(range(8),k):
        sel=list(comb)
        # Send the orthonormal polar factors to the selected distinct output ports.
        words=(signs[sel]*f).T
        Y,_=polar(words)
        U=np.empty((8,8))
        U[sel]=Y.T
        if k<8:
            U[[i for i in range(8) if i not in sel]]=null_space(Y.T).T
        assert np.linalg.norm(U@U.T-np.eye(8))<1e-9
        a,b,passive=score(f,U,signs)
        err=max(err,max(abs(a[sel]-avg)))
        counts.append(sum(passive))
        if k==6:
            assert passive.sum()==6
            winner=U.copy()
    assert err<1e-9 and max(counts)<=6
    data.append(dict(labels=k,subsets=len(counts),target=avg,elsewhere=E-avg,
        min_passing=min(counts),max_passing=max(counts),error=err))
save(name+'-data',data)
a,b,success=score(f,winner,signs)
save(name+'-example',[dict(label=i,bright=a[i],other=b[i],overlap=winner[i,0]**2,
    pass_with_allowed_underread=int(success[i]),pass_with_exact_readout=int(a[i]<=1.18 and b[i]<=.04),
    path_delivery=r*p) for i in range(8)])
tests=[]
for d in [1,2,4,8]:
    worst=0
    worst_sum=0
    veto=0
    for i in range(120):
        U=unitary(8*d)
        x=rng.standard_normal((8,d))+1j*rng.standard_normal((8,d))
        x*=f[:,None]/np.linalg.norm(x,axis=1)[:,None]
        codes=np.exp(2j*np.pi*rng.random((8,8)))
        a,b,passed=score(x.ravel(),U,codes)
        q=np.linalg.norm((U[:,:d]@(x[0]/np.sqrt(p))).reshape(8,d),axis=1)**2
        assert np.min(q[passed],initial=1)>=threshold-1e-9
        assert max(abs(a+b-E))<1e-9
        worst_sum=max(worst_sum,abs(q.sum()-1))
        worst=max(worst,sum(passed))
        veto+=sum(q<threshold)
    assert worst<=6 and worst_sum<1e-9
    tests.append(dict(internal=d,mixers=120,labels_below_threshold=veto,max_passed=worst,
                      sum_error=worst_sum,critical_fraction=threshold,
                      sufficient_mode_error=np.sqrt(threshold)-np.sqrt(1/7)))
save(name+'-checks',tests)
# 77W hidden combination, faithfully encoded with signs, then deliberately tagged with a mode label.
T=64
v=np.ones(T)/np.sqrt(T)
P=np.outer(v,v)
U=np.kron(np.eye(8),P)+np.kron(H,np.eye(T)-P)
x=np.r_[v,np.zeros(7*T)]
a,b,valid=score(x,U,signs)
assert valid.sum()==1
# A unitary permutation swaps the path and internal registers after label encoding.
enc=np.kron(np.eye(8)[[0]],np.eye(8))
y=enc.reshape(8,8,8).transpose(0,2,1)
wrong=(np.sum(abs(y)**2,axis=2))
assert np.allclose(wrong,np.eye(8))
# Also allow scalar phase errors of arbitrary size on the reference.
psi=np.ones(8)/np.sqrt(8)
ideal=score(psi,H,signs)[2].sum()
broken=score(psi,H,np.roll(signs,1,axis=0))[2].sum()
save(name+'-controls',[
    dict(case='hidden combination from 77W',checks=int(valid.sum()),direct=1),
    dict(case='mode carries output label',checks=int(np.trace(wrong)),direct=1),
    dict(case='matched reference envelope as continuous input',checks=int(ideal),direct=0),
    dict(case='shifted code table on same envelope',checks=int(broken),direct=0)])
# Diagnostic trade of direct frequency against worst-case score, only p=.20 is registered.
curve=[]
for i in range(101):
    prob=i/100
    base=max(1-prob,prob+(1-prob)*6/8)
    curve.append(dict(direct=prob,continuous=min(1.,base+.03),reference=1-prob+prob*.60*.79-.03))
save(name+'-weights',curve)
# Quantum reference, including a controlled residual output and random losses.
n=524288
U=H@np.diag(np.sqrt(.99)+.1j*(-1)**np.arange(8))
opt=abs(U@(signs.T/np.sqrt(8)))**2
assert max(abs(np.diag(opt)-.99))<1e-9
label=rng.integers(0,8,n)
direct=rng.random(n)<.2
transmit=rng.random(n)<.6
eff=rng.random(n)<.79
exit_port=np.empty(n,int)
for h in range(8):
    idx=np.flatnonzero(label==h)
    exit_port[idx]=rng.choice(8,len(idx),p=opt[:,h])
check=(exit_port==label)|(~transmit)
won=np.where(direct,transmit&eff,check)
wave=direct|success[label]
samples=[]
for m in [4096,32768,n]:
    samples.append(dict(n=m,wave=wave[:m].mean(),wave_target=.8,reference=won[:m].mean(),
                    ref_target=.2*.60*.79+.8*.994,check_pass=check[:m].mean()))
save(name+'-samples',samples)
N=5000
p0=.83
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for case,t in [('payment ceiling',p0),('reference floor',.2*.60*.79+.8-.03),
               ('one percent leakage alone',.2*.60*.79+.8*.994),('six checks',.8)]:
    sim=rng.binomial(N,t,100000)
    trials.append(dict(case=case,p=t,n=N,cut=cut,upper=binom.sf(cut-1,N,t),miss=binom.cdf(cut-1,N,t),
        sim_reject=(sim>=cut).mean()))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Choose the output after the light is committed',(11.55,4.2))
order=np.argsort(-winner[:,0]**2)
a.bar(np.arange(1,9),winner[order,0]**2,color=np.where(success[order],blue,gray),width=.7)
a.axhline(threshold,color=orange,ls='--',label='Needed for a check pass')
a.set(ylim=(0,.205),xticks=range(1,9),xlabel='Output label, sorted for display',
      ylabel='Fraction from the selected input path',title='One fixed mixer can pass six labels')
a.legend(fontsize=8,loc='upper right')
p=np.array([v['direct'] for v in curve])
b.plot(100*p,[100*v['continuous'] for v in curve],color=orange,label='Payment ceiling')
b.plot(100*p,[100*v['reference'] for v in curve],color=blue,label='Protected photon prediction')
b.vlines(20,83,86.48,color=green,lw=2.6)
b.annotate('3.48 points',(20,84.7),xytext=(10.5,78),fontsize=9,color=green,
           arrowprops=dict(arrowstyle='-',color=green))
b.set(xlim=(0,50),ylim=(66,101),xlabel='Direct choice probability (%)',ylabel='Successes per 100 launches',
      title='A fair coin would lose this comparison')
b.legend(fontsize=8,loc='lower left')
finish(fig,name)
