"""Compare direct physical Hamiltonian evolution against affine classical flow."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from functools import lru_cache
rng=np.random.default_rng(71020)
name='workdrive'
pulses={'main':[(.40,1.25,.7),(.54,-.6,-.27),(.72,.3,1.14)],
        'held':[(.23,-.45,-.63),(.65,.8,.33),(.22,-.2,-.39),(.41,.56,.57)]}

def affine(pulse):
    y=np.eye(3)
    for dt,k,f in pulse:
        def deriv(t,w):
            h=np.array([[0.,1.,0.],[-(1+k),0.,-f],[0.,0.,0.]])
            return (h@w.reshape(3,3)).flatten()
        y=solve_ivp(deriv,(0,dt),y.ravel(),method='DOP853',atol=1e-14,rtol=1e-12).y[:,-1].reshape(3,3)
    S=y[:2,:2]
    assert abs(np.linalg.det(S)-1)<1e-10
    return ((S*S).sum()-2)/4,(y[:2,2]@y[:2,2])/2

@lru_cache(None)
def fock(pulse,n,v,level):
    a=np.diag(np.sqrt(np.arange(1,n)),1)
    x=np.sqrt(v/2)*(a+a.T)
    p=-1j*np.sqrt(v/2)*(a-a.T)
    psi=np.eye(n)[:,0]
    for dt,k,f in pulse:
        energy=(p@p+(1+k)*(x@x))/2+level*f*x
        val,vec=eigh(energy.real)
        psi=vec@(np.exp(-1j*dt*val/v)*(vec.T@psi))
    assert abs(np.linalg.norm(psi)-1)<1e-10
    return np.arange(n)@abs(psi)**2

laws={'fixed':[(1.,1.)],'shared':[(.5,.5),(1.5,.5)],'held':[(.4,.25),(1.2,.75)]}
data=[]
comparisons=[]
for label,law in [('fixed',laws['fixed']),('shared',laws['shared']),('held',laws['held']),
                  ('weaker',laws['shared']),('correlated',laws['shared']),
                  ('no_current',laws['shared']),('no_quadratic',laws['shared'])]:
    pulse=tuple(pulses['held' if label=='held' else 'main'])
    if label=='no_quadratic':
        pulse=tuple((dt,0.,f) for dt,k,f in pulse)
    B,D=affine(pulse)
    means=np.zeros(4)
    for v,w in law:
        mult={'correlated':np.sqrt(v),'weaker':.43,'no_current':0.}.get(label,1.)
        for n in [8,30,100]:
            base=fock(pulse,n,v,0.)
            full=fock(pulse,n,v,mult)
            inc=full-base
            pred=D*mult**2/v
            err=max(abs(base-B),abs(inc-pred))
            if n==100:
                assert err<1e-8
                means+=w*np.array([base,v*base,inc,v*inc])
            data.append(dict(case=label,v=v,n=n,level=mult,modulation=base,
                             affine_modulation=B,increment=inc,affine_increment=pred,error=err))
    gq,eq,gd,ed=means
    rq=eq/gq if gq>1e-8 else None
    rd=ed/gd if gd>1e-8 else None
    if label not in ['no_current','no_quadratic','correlated']:
        assert abs(rq-sum(v*w for v,w in law))<1e-8
        assert abs(rd-1/sum(w/v for v,w in law))<1e-8
    if label=='correlated':
        assert abs(rd-rq)<1e-8
    comparisons.append(dict(case=label,gq=gq,eq=eq,gd=gd,ed=ed,mod_ratio=rq,current_ratio=rd))
save(name+'-data',data)
save(name+'-means',comparisons)
trials=[]
for r in comparisons[:2]:
    target=r['mod_ratio']-r['current_ratio']
    for n in [100,600]:
        noise=rng.normal(0,.25,size=n)
        diff=(r['mod_ratio']+noise)-(r['current_ratio']-noise)
        se=.5/np.sqrt(n)
        assert abs(diff.mean()-target)<5*se
        risk=np.exp(-.5*((abs(target-.125)-.04)/se)**2)
        if n==600:
            assert risk<.001
        trials.append(dict(case=r['case'],n=n,predicted=target,sample=diff.mean(),se=se,risk=risk))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Two controls calibrated in energy units',(11,4.2))
x=np.linspace(.35,1.7,251)
B,D=affine(pulses['main'])
a.plot(x,B*x,color=blue,label='modulation, energy')
a.plot(x,np.ones_like(x)*B,color=blue,ls='--',label='modulation, generator')
a.plot(x,np.ones_like(x)*D,color=orange,label='current, energy')
a.plot(x,D/x,color=orange,ls='--',label='current, generator')
a.set(xlabel='Scale in one sector',ylabel='Excess in reference units',title='The two controls weight scales differently')
a.legend(fontsize=8)
for key,col,offset in [('mod_ratio',blue,-.17),('current_ratio',orange,.17)]:
    b.bar(np.arange(5)+offset,[r[key] for r in comparisons[:5]],width=.34,
          color=col,label='modulation' if offset<0 else 'current')
b.set(xticks=np.arange(5),xticklabels=['fixed','shared','held out','weaker','adjusted'],
      ylabel='Energy per generator unit',ylim=(0,1.22),title='An unknown constant gain cancels')
b.tick_params(axis='x',labelsize=8)
b.legend(ncol=2,fontsize=8)
finish(fig,name)
