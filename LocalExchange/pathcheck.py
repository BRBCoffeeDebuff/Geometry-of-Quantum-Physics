"""Eight paths, one photon. Energy is in units of the proposed payment."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import hadamard,dft
from scipy.optimize import minimize_scalar,brentq
from scipy.stats import binom
rng=np.random.default_rng(77023)
name='pathcheck'
B,D,ratio=1.30,.08,1.04
def maxpay(q):
    x=np.minimum(q,B/(B+D))
    return ratio*(np.sqrt(x*B)+np.sqrt((1-x)*D))**2
qcrit=brentq(lambda q:maxpay(q)-.50,0,.6,xtol=1e-14)
rows=[]
for d in range(2,17):
    q=1/d
    # Vary angle between a one-path input and the bright direction.
    # Instead of applying the projection formula, perform a direct mixer inverse.
    U=dft(d,scale='sqrtn')
    rest=U[1:,0]/np.linalg.norm(U[1:,0])
    def at(angle):
        y=np.r_[np.cos(angle),np.sin(angle)*rest]
        x=U.conj().T@y
        power=min(B/max(abs(y[0])**2,1e-30),D/max(np.vdot(y[1:],y[1:]).real,1e-30))
        return power*ratio*abs(x[0])**2
    opt=minimize_scalar(lambda a:-at(a),bounds=(0,np.pi/2),method='bounded',
                        options={'xatol':1e-14})
    # Refine the competing constraints' crossing by independent bisection.
    root=brentq(lambda a:B*np.sin(a)**2-D*np.cos(a)**2,0,np.pi/2,xtol=1e-14)
    best=max(-opt.fun,at(root))
    assert abs(best-maxpay(q))<1e-9
    rows.append(dict(paths=d,q=q,largest_payment=maxpay(q),independent=best,
        max_permitted_store=1-maxpay(q),separates=int(maxpay(q)<.5),
        meets_spec=int(q<=.14),critical_overlap=qcrit))
save(name+'-data',rows)
# Fully complex unitaries. Rotate the first two input labels through real angles for controlled bias.
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/np.abs(np.diag(r)))
def pathnorms(U,k):
    return np.array([np.linalg.svd(U[:k,j*k:(j+1)*k],compute_uv=False)[0]**2 for j in range(8)])
tests=[]
F=hadamard(8)/np.sqrt(8)
for k in [1,2,4,8]:
    slack=[]
    err=[]
    for i in range(60):
        a=rng.uniform(0,.060)
        R=np.eye(8)
        R[:2,:2]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]
        modes=np.zeros((8*k,8*k),complex)
        for j in range(8): modes[j*k:(j+1)*k,j*k:(j+1)*k]=haar(k)
        mix=np.kron(F@R,np.eye(k))@modes
        out=haar(7*k)
        mix[k:]=out@mix[k:]
        assert np.linalg.norm(mix@mix.conj().T-np.eye(8*k))<1e-9
        q=pathnorms(mix,k)
        assert q.max()<=.14+1e-12
        y=rng.standard_normal(8*k)+1j*rng.standard_normal(8*k)
        y[:k]*=np.sqrt(B)/np.linalg.norm(y[:k])
        y[k:]*=np.sqrt(D)/np.linalg.norm(y[k:])
        x=mix.conj().T@y
        each=ratio*np.sum(abs(x.reshape(8,k))**2,axis=1)
        slack.append(min(maxpay(q)-each))
        # A singular vector and its complementary projection saturate the cap.
        j=int(np.argmax(q))
        start=j*k
        v=np.linalg.svd(mix[:k,start:start+k])[2][0].conj()
        z=mix[:,start:start+k]@v
        z[:k]*=np.sqrt(B)/np.linalg.norm(z[:k])
        z[k:]*=np.sqrt(D)/np.linalg.norm(z[k:])
        x=mix.conj().T@z
        paid=ratio*np.linalg.norm(x[start:start+k])**2
        err.append(abs(paid-maxpay(q[j])))
    assert min(slack)>-1e-9 and max(err)<1e-9
    tests.append(dict(modes=k,mixers=len(err),least_slack=min(slack),worst_absolute_error=max(err)))
save(name+'-checks',tests)
# Hidden internal superposition is routed by identity, everything orthogonal is mixed equally.
k=64
v=np.ones(k)/8
P=np.outer(v,v)
U=np.kron(F,np.eye(k)-P)+np.kron(np.eye(8),P)
assert np.linalg.norm(U.T@U-np.eye(8*k))<1e-9
probe=np.sum(abs(U[:k])**2,axis=0)
q=pathnorms(U,k)
x=np.r_[v,np.zeros(7*k)]
y=U@x
hidden=np.linalg.norm(y[:k])**2
assert max(probe)<.14 and abs(hidden-1)<1e-9
# A fully coherent balanced field with a real pooled reserve.
bright=np.ones(8)/np.sqrt(8)
out=F@bright
assert abs(out[0]-1)<1e-9
save(name+'-controls',[
    dict(case='hidden combination',basis_tests=8*k,basis_max=probe.max(),operator_max=q.max(),
        bright=hidden,residual=np.linalg.norm(y[k:])**2,direct=1,reserve=0),
    dict(case='pooled reserves',basis_tests=8,basis_max=.125,operator_max=.125,bright=out[0]**2,
        residual=np.linalg.norm(out[1:])**2,direct=max(bright**2),reserve=1.)])
# Closed-form reference and independent propagation including residual amplitude.
psi=bright
actual=F@np.diag(np.sqrt(.99)+.1j*(-1.)**np.arange(8))
out=actual@psi
assert abs(abs(out[0])**2-.99)<1e-9 and max(abs(actual[0])**2)<.14
n=524288
branch=rng.random(n)<.5
hit=rng.random(n)<.60
path=rng.choice(8,n,p=psi**2)
eff=rng.random(n)<.79
exit_port=rng.choice(8,n,p=abs(out)**2)
marked=hit&eff
# Per-port distribution retained even though any single payment earns one.
check=~(hit&(exit_port!=0))
won=np.where(branch,marked,check)
samples=[]
for m in [4096,32768,n]:
    direct=branch[:m]
    j=marked[:m]&direct
    samples.append(dict(n=m,marks=j.sum()/sum(direct),passed=check[:m][~direct].mean(),
          score=won[:m].mean(),expected=.5*(.6*.79+1-.60*.01),
          max_port_error=np.max(abs(np.bincount(path[:m][j],minlength=8)/sum(direct)-.6*.79*psi**2))))
save(name+'-samples',samples)
N=260
p0=.53
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for case,p in [('payment ceiling',p0),('protected reference',.5*(1+.60*.79)-.03),
               ('one percent leakage alone',.5*(.6*.79+1-.006)),('untested funding source',1.)]:
    sim=rng.binomial(N,p,100000)
    trials.append(dict(case=case,p=p,n=N,cut=cut,upper=binom.sf(cut-1,N,p),
            miss=binom.cdf(cut-1,N,p),sim_reject=np.mean(sim>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can one path pay for a mark and still pass the interference check?',(11.65,4.2))
d=np.array([r['paths'] for r in rows])
a.plot(d,maxpay(1/d),'-o',color=blue,ms=4,label='Equal mixing')
a.axhline(.5,color=orange,ls='--',label='Needed with half a unit saved')
a.scatter([8],[maxpay(.14)],color=green,zorder=3)
a.annotate('Eight paths with imbalance',(8,maxpay(.14)),xytext=(6,.81),fontsize=9,
           arrowprops=dict(arrowstyle='-',color=green))
a.set(xlim=(1.5,16.5),ylim=(.20,1.12),xticks=np.arange(2,17,2),xlabel='Number of equal paths',
      ylabel='Most the wave can supply at one receiver',title='What the other measurement rules out')
a.legend(fontsize=8,loc='lower left')
j=np.arange(90,231)
for p,c,label in [(.53,orange,'Continuous payment ceiling'),(.707,blue,'Protected photon prediction')]:
    b.plot(j,100*binom.pmf(j,N,p),color=c,label=label)
b.axvline(cut,color=gray,ls=':',lw=1.4)
b.text(cut+2,1.45,f'Reject at {cut}',color=gray,fontsize=9)
b.set(xlim=(100,225),ylim=(0,7.3),xlabel='Successes in 260 launches',ylabel='Probability (%)',title='One random decision per launch')
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
