"""Joint accepted returns with coherent, unread and hidden labels."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
rng=np.random.default_rng(618233)
rows,checks=[],[]
def trials(p,z,single=False):
    # First two components are the input mode with two orthogonal ready labels.
    # Other components are low (2) or high (2), indexed by the same labels.
    a=np.sqrt((1+z)/2)
    b=np.sqrt((1-z)/2)
    V=np.vstack([np.diag([a,b]),np.diag([b,a])])
    K=np.zeros((6,6))
    K[2:,:2]=V
    K[:2,2:]=V.T
    U=expm(-1j*np.arcsin(np.sqrt(p))*K)
    meter=np.array([0.,0.,1.,1.,3.,3.])
    if single: meter[2:]=2.
    remainder=4.-meter
    assert np.allclose(U@np.diag(meter+remainder),np.diag(meter+remainder)@U)
    # Pure matrix of amplitudes, rows physical and columns spectator.
    psi=np.eye(6,2)/np.sqrt(2)
    Y=U@psi
    branches=[U.conj().T@((meter[:,None]==a)*Y) for a in np.unique(meter[2:])]
    all_yes=sum(branches)
    def overlap(v): return abs(np.vdot(psi,v))**2
    def optical(v): return np.linalg.norm(v[:2])**2
    def both(v): return np.array([overlap(v),optical(v)])
    ans=sum(both(v) for v in branches)
    assert np.max(abs(both(all_yes)-p*p))<1.e-9
    assert abs(np.linalg.norm(all_yes)**2-p)<1.e-9
    assert np.max(abs(ans-p*p*(np.ones(2) if single else np.array([.5,(1+z*z)/2]))))<1.e-9
    # Physical mixture no reference. Independently introduce random +/- phases.
    rho=Y@Y.conj().T
    acc=(meter>0)
    deph=np.zeros_like(rho)
    for s in [-1,1]:
        signs=np.diag(np.where(meter==3,s,1)*acc)
        deph+=signs@rho@signs/2
    assert abs(np.trace((U.conj().T@deph@U)[:2,:2]).real-ans[1])<1.e-9
    # Switched control: with no inverse the accepted branches remain on the far side.
    wrong=sum(optical(U@v) for v in branches)
    assert wrong<1.e-9
    return dict(p=p,label=z,model='fixed' if single else 'split',coarse=optical(all_yes),
                full=ans[0],light=ans[1],wrong_inverse=wrong,common_loss=.65*ans[1])
for p in [1.,.125,.35,.8]:
    for z in np.linspace(0,1,81):
        rows.append(trials(p,z))
    checks.extend([trials(p,0,True),trials(p,0),trials(p,1)])
for n in [2,3,5,13]:
    # Random downstream return operation, orthogonal energy blocks of rank two.
    worst=0.
    for _ in range(180):
        Z=rng.normal(size=(2*n,3))+1j*rng.normal(size=(2*n,3))
        Z/=np.linalg.norm(Z)
        B=rng.normal(size=(n,2*n))+1j*rng.normal(size=(n,2*n))
        B/=np.linalg.norm(B,2)
        C=np.linalg.norm(B@Z)**2
        R=sum(np.linalg.norm(B[:,j:j+2]@Z[j:j+2])**2 for j in range(0,2*n,2))
        worst=max(worst,C/R)
        assert C<=n*R+1.e-10
    print("ratio",n,worst)
# Simulated outcomes are all joint frequencies, with differential bias in the adverse direction.
sim=[]
for label,probs in [('equal coherent',[.98,.52]),('hidden',[1.,.98]),('fixed',[.98,1.]),
                    ('changed reverse',[1.,0.]),('common loss',[.63,.345])]:
    rates=rng.binomial(5000,probs,size=(20000,2))/5000
    sim.append(dict(case=label,coarse=probs[0],fine=probs[1],
        reject=np.mean(abs(rates[:,0]-rates[:,1])>.12)))
save("unread-data",rows)
save("unread-tests",checks)
save("unread-probes",sim)
print(sim)
fig,(a,b)=figure("unread","What came back after the energy was read?",size=(10.2,3.9))
part=[d for d in rows if d['p']==1.]
x=[d['label'] for d in part]
for tag,col,key in [('Coarse mark',green,'coarse'),('Light alone',orange,'light'),
                    ('Light and reference',blue,'full')]:
    a.plot(x,[d[key] for d in part],color=col,label=tag,lw=2)
a.set(xlabel="Dependence of payment on ready label",ylabel="Joint return probability",
      title="One energy histogram, many optical returns",ylim=(.42,1.08))
a.legend(fontsize=8)
p=np.linspace(0,1,101)
b.plot(p,p,color=gray,ls='--',label='Accepted')
b.plot(p,p**2,color=green,label="Coarse mark and return")
b.plot(p,p**2/2,color=blue,label="Energy and full return")
b.set(xlabel="Acceptance probability",ylabel="Probability per launch",title="The cost of a rare mark")
b.legend(fontsize=8)
finish(fig,"unread")
