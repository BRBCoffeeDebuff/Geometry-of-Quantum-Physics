"""Unknown color response. Independently enumerate, tilt and sample positive measures."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import root
from itertools import product

name='shiftedcolors'
rng=np.random.default_rng(8325)
x=np.array([1.,2.,3.])
eye=np.eye(3)
k=2
N=100000
r1=.003+np.sqrt(np.log(400)/N)
r2=.003+np.sqrt(np.log(400)/(2*N))
cases=[np.array([.45,.40,.15]),np.array([.14,.27,.59])]
def source(mu,d,mode):
    h=x-d
    rows=[]
    if mode=='random':
        aux=list(zip(mu,k*d*eye/h))
    elif mode=='lower':
        aux=[(1.,k*d*eye[0]/h)]
    else:
        aux=[(1.,k*d*mu/h)]
    for i,j in product(range(3),repeat=2):
        for w,v in aux:
            rows.append((mu[i]*mu[j]*w,eye[i]+eye[j]+v))
    weights=np.array([w for w,v in rows])
    actions=np.array([v for w,v in rows])
    energy=actions@h
    assert max(abs(energy-np.rint(energy)))<1e-10
    if mode!='lower':
        assert max(abs((weights@actions)*h/x-2*mu))<1e-10
    return weights,actions,energy

def evaluate(w,a,e,p):
    prob=w*np.prod(p**a,axis=1)
    q=prob.sum()
    dist=np.bincount(np.rint(e).astype(int)-2,weights=prob/q,minlength=5)
    return q, prob@e/q,dist

def theory(mu,p):
    posterior=mu*p/(mu@p)
    return (mu@p)**2,2*(posterior@x),np.convolve(posterior,posterior)

scan,controls,monte=[],[],[]
for case,mu in enumerate(cases):
    alpha=4*(mu@(x-mu@x)**2)/8
    for mode,d in [('common',0),('steady',.2),('random',.2),('lower',.2)]:
        w,a,e=source(mu,d,mode)
        for t in np.linspace(0,2*np.pi,101):
            p=abs((1+.5*np.exp(-1j*t*x))/1.5)**2
            prob,avg,dist=evaluate(w,a,e,p)
            q,mean,target=theory(mu,p)
            error=max(abs(dist-target))
            assert abs(avg-mean)<1e-9 and error<1e-9
            assert prob<=q+1e-10
            scan.append(dict(case=case,mode=mode,t=t,prob=prob,reference_prob=q,
                             mean=avg,reference_mean=mean,max_hist_error=error))
        p=.5*np.ones(3)
        prob,avg,dist=evaluate(w,a,e,p)
        q,mean,target=theory(mu,p)
        assert max(abs(target-dist))<1e-10
        for loss in ([0,.04] if mode=='common' else [0]):
            # Here a rejected excitation can go unregistered. For the common law
            # the measured no-report probability per incident excitation is .5+.5*loss.
            measured=prob if not loss else (.5+.5*loss)**2
            energies=rng.choice(e,size=(N//2,2),p=w)
            score=(energies[:,0]-energies[:,1])**2/16
            dmean=score.mean()
            assignments=rng.choice(len(w),size=N,p=w)
            ok=np.all(rng.random((N,3))<(.5+.5*loss)**a[assignments],axis=1)
            expected=alpha/k
            exact_scores=(e-e[:,None])**2/16
            sd=np.sqrt(w@((exact_scores-expected)**2)@w/(N//2))
            sq=np.sqrt(measured*(1-measured)/N)
            assert abs(dmean-expected)<6*sd and abs(ok.mean()-measured)<6*sq
            possible=[j for j in range(1,101) if abs(alpha/j-dmean)<=r1]
            assert dmean-r1>alpha/100
            assert possible==[2]
            monte.append(dict(case=case,mode=mode,miss=loss,n_first=N,n_second=N,
                paired=dmean,target=expected,paired_se=sd,paired_budget=r1,unique_k=possible[0],
                quiet=ok.mean(),quiet_se=sq,ideal=prob,expected=measured,quiet_budget=r2,
                reject_common=int(abs(ok.mean()-.25)>r2),
                exclude_shift_ge_02=int(ok.mean()-r2>.5**(2+.4/2.8))))
        controls.append(dict(case=case,mode=mode,d=d,mean_1=avg,quiet=prob,
            energy_min=e.min(),energy_max=e.max(),power_min=a.sum(axis=1).min(),
            power_max=a.sum(axis=1).max(),action_mean_error=max(abs((w@a)*(x-d)/x-2*mu))))
# Simple zeros are followed rather than enforcing the anticipated residue.
residues=[]
for kappa in [0.,.08,-.05]:
    h=x-.2+kappa*(x-1)*(x-2)/2
    z=1j*np.pi/(h[1]-h[0])
    for level in [0,.002,.01,.03,.075,.15,.20]:
        v=np.array([1.,1.,level])
        def fun(y):
            val=v@np.exp((y[0]+1j*y[1])*h)
            return [val.real,val.imag]
        sol=root(fun,[z.real,z.imag],tol=1e-12)
        z=sol.x[0]+1j*sol.x[1]
        terms=v*np.exp(z*h)
        residual=abs(terms.sum())
        ratio=2*(terms@x)/(terms@h)
        assert residual<1e-10
        if kappa==0: assert abs(ratio-2)<1e-9
        if level>.009 and kappa!=0: assert abs(ratio-2)>.0001
        residues.append(dict(extra_energy=kappa,relative_weight=level,real_z=z.real,imag_z=z.imag,
            zero_error=residual,res_real=ratio.real,res_imag=ratio.imag,drift=abs(ratio-2)))

save(name+'-data',scan)
save(name+'-trials',monte)
save(name+'-checks',controls)
save(name+'-residues',residues)
fig,(a,b)=figure(name,'A model can match every accepted energy and still fail',(10.4,4.1))
for mode,label,color,ls in [('common','Common scale',blue,'-'),('steady','Fixed background',orange,'--'),('random','Random background',green,':')]:
    rows=[r for r in scan if r['case']==0 and r['mode']==mode]
    t=[r['t'] for r in rows]
    a.plot(t,[r['mean'] for r in rows],ls,color=color,lw=2.6,label=label)
    rat=np.linspace(.1,1,120)
    w,tot,e=source(cases[0],.2 if mode!='common' else 0,mode)
    prob=(rat[:,None]**tot.sum(axis=1))@w
    b.plot(rat,prob/rat**2,ls,color=color,lw=2.5,label=label)
a.set(xlabel='Delay in reference units',ylabel='Accepted mean energy',title='Reshape the spectrum')
b.set(xlabel='Uniform power transmission',ylabel='Rate / common-scale rate',title='Count how often every monitor is quiet',ylim=(.2,1.05))
b.axvline(.5,ls=':',color=gray)
b.legend(loc='lower right',fontsize=9)
finish(fig,name)
print(monte[:3],residues[-1])
