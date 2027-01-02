"""Randomly assign each input cell to a meter. No event count model in scoring."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
name='randomexits'
rng=np.random.default_rng(8326)
signs=np.array([-1.,0,1.,2.])
def settings(x):
    t=1/np.asarray(x,float)
    return np.column_stack((t/2-t*t/6,1-t+t*t/2,(t-t*t)/2,t*t/6))

def read(meters):
    h=meters.sum(axis=1)
    z=meters@signs
    w=1/np.maximum(1,h)**3
    return np.column_stack((w*h,w*z**2,w*z**3))
def score(m):
    return m[...,0]-2*m[...,1]+m[...,2]

def exact(x,e):
    p=settings(x)
    codes=np.array(list(product(range(4),repeat=len(e))))
    prob=p[np.arange(len(e)),codes].prod(axis=1)
    meters=np.column_stack([(codes==j)@e for j in range(4)])
    row=read(meters)
    return prob@row, prob@score(row)**2

N=300000
budget=.005+12*np.sqrt(np.log(200)/(2*N))
controls=[('whole',[(.5,[1],[1]),(.5,[2],[2])]),
          ('halves',[(.5,[1,1],[.5,.5]),(.5,[2,2],[1,1])]),
          ('unknown',[(.4,[1.3],[.91]),(.6,[1,1.7,2.9],[.7,1.19,2.03])]),
          ('mixed',[(.2,[1],[0]),(.35,[1.1,1.9],[.6,1.9]),(.45,[1.25,2.3,3.1],[1.5,2.3,.3])]),
          ('merged',[(.5,[1],[1]),(.5,[2],[2])]),
          ('double',[(.5,[1],[2]),(.5,[2],[4])]),
          ('calibration',[(.5,[1],[1]),(.5,[1.6],[2])])]
data,trials=[],[]
for label,types in controls:
    moments=np.zeros(3)
    second=0.
    inputs=rng.choice(len(types),size=N,p=[t[0] for t in types])
    outputs=np.zeros((N,4))
    for j,(mass,col,amt) in enumerate(types):
        x,e=np.array(col),np.array(amt)
        pred=np.array([sum(e),e@(e/x),e@((e/x)**2)])/max(1.,sum(e))**3
        direct,sq=exact(x,e)
        err=max(abs(direct-pred))
        assert err<1e-10
        moments+=mass*direct
        second+=mass*sq
        data.append(dict(test=label,case=j,weight=mass,colors=' '.join(map(str,x)),
                         energies=' '.join(map(str,e)),A=direct[0],B=direct[1],C=direct[2],
                         gap=score(direct),algebra_err=err))
        mask=inputs==j
        m=mask.sum()
        for i,c in enumerate(x):
            route=rng.choice(4,size=m,p=settings([c])[0])
            outputs[mask,route]+=e[i]
    scores=read(outputs)
    est=scores.mean(axis=0)
    obs=score(est)
    se=np.sqrt((second-score(moments)**2)/N)
    assert abs(obs-score(moments))<6*se+1e-10
    assert np.all(abs(moments-est)<6*scores.std(axis=0)/np.sqrt(N)+1e-10)
    A,B,C=moments
    trials.append(dict(test=label,n=N,expected=score(moments),simulated=obs,se=se,
                       threshold=budget,fail=int(abs(obs)>budget),fit=B/A,estimated_fit=est[1]/est[0],
                       least_score=C-B*B/A,estimated_min=est[2]-est[1]**2/est[0]))
save(name+'-data',data)
save(name+'-trials',trials)
# n=2: exact distribution over the cells in a lossless fanout, from squared
# coefficients of normalized two-boson output states. Compare with random routes.
refine=[]
for m in [1,2,4,8,16,32,64,128,256]:
    i,j=np.triu_indices(m)
    fock=np.where(i==j,1.,np.sqrt(2.))/m
    prob=fock**2
    assert abs(sum(prob)-1)<1e-10
    two=np.where(i==j,.25,0.)
    expectation=two@prob
    bunch=rng.integers(m,size=(N,2))
    together=bunch[:,0]==bunch[:,1]
    ctr=.25*together.mean()
    assert abs(ctr-expectation)<6*.25*np.sqrt((1/m)*(1-1/m)/N)+1e-10
    # Continuous fields spread equal energy over m cells.
    single=(1/m-1)**2
    wave2=.25*(2/m-1)**2
    refine.append(dict(m=m,quantum2=expectation,packets2=ctr,wave1=single,wave2=wave2,
                       halves_shared_switch=0,halves_independent=.25))
save(name+'-refine',refine)
settings_scan=[]
for x0 in np.linspace(1,4,121):
    p=settings([x0])[0]
    assert p.min()>=0 and abs(p.sum()-1)<1e-12
    assert max(abs(p@(signs[:,None]**[1,2,3])-[0,1/x0,1/x0**2]))<1e-12
    settings_scan.append(dict(x=x0,minus=p[0],zero=p[1],plus=p[2],twice=p[3]))
save(name+'-routing',settings_scan)
band=[]
for relative in [.001,.01,.05,.10,.25]:
    vals=[]
    for ratio in (1-relative,1+relative):
        moment,_=exact(np.array([1.3]),np.array([1.3*ratio]))
        vals.append(score(moment)/moment[0])
    band.append(dict(relative=relative,down=vals[0],up=vals[1],bound=relative**2))
    assert max(abs(np.array(vals)-relative**2))<1e-12
save(name+'-band',band)
fig,(a,b)=figure(name,'Four energy readings and a check on resolution',(10.65,4.15))
for key,color,title in zip(['minus','zero','plus','twice'],[blue,gray,orange,green],
                            ['−1','0','+1','+2']):
    a.plot([r['x'] for r in settings_scan],[r[key] for r in settings_scan],
           lw=2.5,label='Meter '+title,color=color)
a.set(xlabel='Frequency in reference units',ylabel='Routing probability',title='Choose one meter for each cell')
a.legend(fontsize=9,ncol=2,loc='center right')
for label,color,title in [('quantum2',blue,'Two photons'),('wave2',orange,'Classical wave, same energy')]:
    b.plot([r['m'] for r in refine],[r[label] for r in refine],marker='o',ls='-',label=title,color=color)
b.set(xscale='log',xlabel='Cells at one color',ylabel='Mean score for unit action',title='Two photons can land in one cell')
b.set_xticks([1,4,16,64,256],labels=[1,4,16,64,256])
b.legend(fontsize=9,loc='center right')
finish(fig,name)
print(trials[:3])
