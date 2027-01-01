"""Physical apertures after a single four-input passive measurement."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from scipy.linalg import null_space
from scipy.special import logsumexp
from scipy.stats import binom
name='fixedbank'
rng=np.random.default_rng(78009)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

taps=sorted(ray)
glist=[e for i in V for e in guard if i in e]
allrows=ray|guard
W=np.array([unit(ray[e]) for e in taps])
G=np.array([unit(guard[e]) for e in glist])
# Rational check of sum of the outer products, with the supports counted twice.
cert=[]
for i in range(4):
    for j in range(4):
        def entry(labels):
            return sum(F(allrows[e][i]*allrows[e][j],sum(v*v for v in allrows[e])) for e in labels)
        a,b=entry(taps),entry(glist)
        assert (2*a+b)==7*(i==j)
        cert.append(dict(i=i+1,j=j+1,support=str(a),guards=str(b),combined=str(2*a+b)))
save(name+'-cert',cert)
assert np.max(abs(G@psi))<1e-8
# Build a complete orthogonal network with auxiliary empty inputs.
M=np.vstack([np.sqrt(2/7)*W,G/np.sqrt(7)])
U=np.hstack((M,null_space(M.T)))
assert np.max(abs(U@U.T-np.eye(len(U))))<1e-8
keep=np.array([[i in e for e in taps] for i in V])
p=abs(U@np.pad(psi,(0,len(U)-4)))**2
rows=[]
for i,v in enumerate(V):
    for j,e in enumerate(taps):
        if keep[i,j]:
            direct=abs(unit(ray[e])@psi)**2
            rows.append(dict(setting=v,row=e,ideal=direct,bank=p[j],ideal_given_pass=p[j]/(keep[i]@p[:10]),
                           guard_and_loss=1-keep[i]@p[:10]))
save(name+'-data',rows)
# Random complex signals and basis inputs. Compare seven complete mixers
# separately with optical propagation and late physical masks.
tests=[]
for m in [0,256,8192]:
    x=rng.standard_normal((m,4))+1j*rng.standard_normal((m,4))
    x=x/np.linalg.norm(x,axis=1,keepdims=True)
    x=np.vstack([x,np.eye(4),psi])
    y=abs(np.pad(x,((0,0),(0,len(U)-4)))@U.T)**2
    hits=y[:,:10]@keep.T
    opt=[]
    for v in V:
        basis=np.array([unit(allrows[e]) for e in allrows if v in e])
        assert np.max(abs(basis@basis.T-np.eye(4)))<1e-8
        opt.append((abs(x@basis.T)**2)[:,:sum(v in e for e in taps)].sum(axis=1))
    err=np.max(abs(np.array(opt).T*(2/7)-hits))
    norm=np.max(abs(y.sum(axis=1)-1))
    assert max(err,norm)<1e-8
    tests.append(dict(extra_inputs=m,matrix_error=err,conservation_error=norm,
                  largest_average=hits.mean(axis=1).max(),least_average=hits.mean(axis=1).min()))
save(name+'-checks',tests)
samples=[]
for n in [4096,32768,262144]:
    out=rng.choice(len(p),size=n,p=p)
    setting=rng.integers(7,size=n)
    for i,v in enumerate(V):
        choices=out[setting==i]
        total=len(choices)
        observed=np.bincount(choices,minlength=len(p))[:10]*keep[i]
        for j in [*np.flatnonzero(keep[i]),-1]:
            e=taps[j] if j>=0 else 'blank'
            hit=observed[j] if j>=0 else total-observed.sum()
            expected=p[j] if j>=0 else 1-keep[i]@p[:10]
            se=np.sqrt(expected*(1-expected)/total)
            assert abs(hit/total-expected)<6*se+1e-8
            samples.append(dict(n=n,setting=v,label=e,total=total,count=hit,observed=hit/total,expected=expected,se=se))
save(name+'-samples',samples)
controls=[]
for case,rate,total in [('fixed taps',keep@p[:10],1.),('unequal taps',keep@(p[:10]*np.linspace(.1,1,10)),1.),
    ('postselect transmission',np.ones(7),1.),('active before optics',keep@abs(W@psi)**2,1.),
    ('unscaled copies',keep@abs(W@psi)**2,(abs(W@psi)**2).sum()),
    ('draw from desired labels in software',np.ones(7),1.)]:
    controls.append(dict(case=case,mean_apparent=rate.mean(),min_setting=min(rate),max_setting=max(rate),
                         total_output_action=total))
save(name+'-controls',controls)
trials=[]
for label,q in [('ideal bank',2/7),('95 percent receivers',.95*2/7),('active 95 percent',.95)]:
    n=2048
    # Only tabulate the smaller tail. Its complement is indistinguishable
    # from one at machine precision.
    small='pass' if n*q<1814 else 'fail'
    k=np.arange(1814,n+1) if small=='pass' else np.arange(1814)
    trials.append(dict(case=label,success=q,n=n,cut=1814,small_tail=small,
        log10_probability=logsumexp(binom.logpmf(k,n,q))/np.log(10)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can a fixed bank of ten paths do the job?',(11.4,4.15))
a.imshow(keep.astype(float),aspect='auto',cmap='Blues',vmin=-.08,vmax=1.3)
a.set(xticks=range(10),xticklabels=taps,yticks=range(7),yticklabels=list(V),
      ylabel='Selected setting',xlabel='Path in the fixed bank',title='Each tap is used just twice')
b.barh([2,1,0],[2/7,6/7,.95],color=[blue,orange,green],height=.6)
for y,v in enumerate([.95,6/7,2/7]):
    b.text(v-.02,y,f'{v:.1%}',color='white',ha='right',va='center',weight='bold')
b.set(yticks=[0,1,2],yticklabels=['Active photon test','Parity ceiling','Fixed bank'],
      xlim=(0,1.02),xlabel='Successes per launch',title='Unused light counts as a failure')
finish(fig,name)
