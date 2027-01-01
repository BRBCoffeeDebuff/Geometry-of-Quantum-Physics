"""Matched share and angle tests. No inputs, fits or file dependencies beyond common.py."""
from common import np,save,figure,finish,blue,orange,gray,green
from math import sqrt,pi,exp,log
from scipy.special import j1
from scipy.integrate import quad
name='justtheshares'
rng=np.random.default_rng(79009)
a=sqrt(3/5)
A=.99
eta=1-A
def signed(t):
    return (3*t/a-(t/a)**3)/2
def ring_W(m):return 1/3+(1-m)/6-sqrt(1-m*m)*j1(pi/2)/pi
def scalar_W(m):return .5-1/(6*m)
# Direct angular average, multiple discretizations, including deliberately off-root tilt.
angle=[]
zlist=np.unique(np.r_[np.linspace(-1,1,25),-.7753,.073,.4523,.859])
for n in [2,3,4,13,127]:
    az=np.cos(2*pi*np.arange(n)/n+.021)
    for z in zlist:
        for u in [a,.96]:
            t=u*z+sqrt((1-z*z)*(1-u*u))*az
            pred=(signed(t).mean()+1)/2
            if n>=4 and u==a:assert abs(pred-(1+z)/2)<1e-8
            angle.append(dict(nodes=n,height=z,ring=u,rate=pred,target=(1+z)/2,
                       diff=abs(pred-(1+z)/2)))
assert max(r['diff'] for r in angle if r['nodes']==127 and r['ring']!=a)>.04
assert abs(quad(lambda t:t*signed(t),0,1)[0]-1/(3*a))<1e-11
save(name+'-angles',angle)
def trial(model,n,z=None):
    if z is None:z=rng.uniform(-1,1,n)
    rho=1.
    if model=='hemisphere':u=np.sqrt(rng.random(n))
    elif model=='aligned':u=1.
    elif model=='cubic':u=a
    elif model=='clipped':u=1.;rho=.9985
    elif model=='memory':
        u=rng.uniform(-1,1,n)
        rho=rng.uniform(0,1,n)
    else:u=A
    # Generate source and analyzer azimuths independently.
    phi=rng.uniform(-pi,pi,n)
    psi=rng.uniform(-pi,pi,n)
    radial=np.cos(phi)*np.cos(psi)+np.sin(phi)*np.sin(psi)
    t=rho*(z*u+np.sqrt((1-z*z)*(1-u*u))*radial)
    if model=='informed':yes=radial>-np.sin(pi*z/2)
    elif model=='memory':yes=np.sin(15*t+u)*np.sign(u)>.2
    elif model=='cubic':yes=2*rng.random(n)-1<signed(t)
    elif model in ('aligned','clipped'):yes=2*rng.random(n)-1<t/rho
    else:yes=t>0
    y=2*yes.astype(float)-1
    return t,z,y,rho,u
def score(s):return s-1.5*s*s
candidates=['aligned','hemisphere','cubic','clipped','memory','unadjusted','informed']
results=[];fixed=[]
for model in candidates:
    n=250000
    t,z,y,rho,u=trial(model,n)
    S=y*(t-z)/2
    m=float(np.mean(rho*u))
    defect=float(np.mean(1-rho*u))
    imp=float(np.mean(1-rho**2))
    W=np.abs((y-t)/2)
    known={'aligned':1/3,'hemisphere':.25,'cubic':scalar_W(a),
           'clipped':.5-.9985/6,'unadjusted':.25,'informed':ring_W(A)}
    if model in known:assert abs(known[model]-W.mean())<.006
    if model!='informed':
        assert abs(S.mean())<=defect/4+.006 and score(S).mean()<=imp/8+.006
    if model not in ('memory','unadjusted'):assert abs(np.mean(z*y)-1/3)<.006
    assert abs(np.mean(S*S)-(defect/6-imp/12))<.006
    results.append(dict(model=model,n=n,alignment=m,impurity=imp,angular=(z*y).mean(),
                  moment=(t*y).mean(),score=S.mean(),squared=np.mean(S*S),defect_bound=defect/4,
                  adjusted=score(S).mean()-imp/8,transfer=W.mean(),
                  expected=known.get(model,''),se=W.std(ddof=1)/sqrt(n)))
    if model=='memory':continue
    for z in [-1.,-.93,-.77,-.46,-.031,0.,.19,.51,.72143,.98,1.]:
        t,_,y,_,_=trial(model,160000,z)
        p=(1+z)/2
        value=np.mean(y>0)
        if model!='unadjusted':assert abs(value-p)<.006
        fixed.append(dict(model=model,z=z,n=len(t),yes=value,target=p,error=abs(value-p)))
save(name+'-data',results)
save(name+'-fixed',fixed)
# Fixed design. No optional stopping and no adjustment using simulated data.
n=2048
m=640
bets=[]
for model in ['aligned','hemisphere','cubic','clipped','unadjusted','informed']:
    runs=[]
    for j in range(m//32):
        t,z,y,_,_=trial(model,n*32)
        S=y*(t-z)/2
        # Adverse error under the null, opposite error under the specified alternative.
        adjustment=-.001 if model=='informed' else .001
        logfactor=np.log1p(.35*(score(S)+adjustment-.0015))
        runs.extend(logfactor.reshape(-1,n).sum(axis=1))
    for i,v in enumerate(runs):
        bets.append(dict(model=model,n=n,batch=i,log_product=v,threshold=log(100),
                         bias=adjustment,reject=int(v>log(100))))
save(name+'-trials',bets)
# Conservative power under the preselected informed ring, checked by quadrature.
R=sqrt(eta/2)
mu=1/3-ring_W(A)
b=.35*(R+1.5*R*R+.0025)
meanlog=.35*(mu-eta/4-.0025)-b*b
span=log((1+b)/(1-b))
assert b<.03 and span<.06 and meanlog>.0057
miss=exp(-2*n*(meanlog-log(100)/n)**2/.06**2)
assert miss<2e-6
val=quad(lambda x:sqrt(1-x*x)*np.cos(pi*x/2)/pi,0,1,epsabs=1e-12)[0]
assert abs(val-j1(pi/2)/pi)<1e-11
save(name+'-design',[dict(defect=eta,transfer=ring_W(A),score=mu,mean_log_lower=meanlog,
    span_max=span,n=n,upper_miss=miss,alpha=.01)])
expense=[]
for u in np.linspace(2/3,1,301):
    expense.append(dict(alignment=u,reference_aware=ring_W(u),scalar_if_possible=scalar_W(u),
                           minimum_share_only=1/3-(1-u)/4))
save(name+'-curve',expense)
fig,(ax,bx)=figure(name,'What information reaches the receiver?',(11.8,4.4))
u=np.linspace(.91,1,501)
ax.fill_between(u,1/3-(1-u)/4,1/3+(1-u)/4,color=blue,alpha=.13,label='Allowed using shares alone')
ax.plot(u,scalar_W(u),ls='--',lw=2.1,color=blue,label='Common rule if feasible')
ax.plot(u,[ring_W(w) for w in u],lw=2.3,color=orange,label='Uses analyzer direction')
ax.scatter([A],[ring_W(A)],color=orange)
ax.set(xlabel='Mean input polarization',ylabel='Mean fraction moved between pads',
       title='Same target rates at every angle',xlim=(.91,1.001),ylim=(.265,.385))
ax.legend(fontsize=8.5,loc='upper left')
labels=['aligned','hemisphere','cubic','clipped','unadjusted','informed']
for i,label in enumerate(labels):
    v=np.array([r['log_product'] for r in bets if r['model']==label])
    qs=np.quantile(v,[.05,.5,.95])
    col=orange if i==5 else blue
    bx.plot(qs[::2],[i,i],lw=2,color=col)
    bx.scatter([qs[1]],[i],color=col,s=27)
bx.axvline(log(100),ls='--',color=gray)
bx.set(yticks=range(6),yticklabels=['Aligned','Hemispheres','Cubic','Clipped','Wrong rates','Uses angle'],
       xlabel='Log of the test product, median and central 90%',title='640 batches of 2,048 launches each',ylim=(5.6,-.6))
bx.annotate('Reject to the right',(log(100),.55),xytext=(5,1),textcoords='offset points',fontsize=8,color=gray)
finish(fig,name)
# After the original run. Check the two equality strategies from the addendum.
rng=np.random.default_rng(790091)
n=200000
edges=[]
for A0 in [2/3,.715,.809,.9317,.99,.9999,1.]:
    for sign in [1,-1]:
        frac=(1-A0)/(1-sign*2/3)
        use=rng.random(n)<frac
        u=np.sqrt(rng.random(n))
        v=np.sqrt(1-u*u)
        tilt=rng.uniform(0,2*pi,n)
        coin=rng.uniform(-1,1,n)
        drawn=np.where(use,sign*u,1.)
        assert abs(drawn.mean()-A0)<.006
        def evaluate(z):
            cos=np.cos(tilt-rng.uniform(-pi,pi,n))
            t=u*z+v*np.sqrt(1-z*z)*cos
            y=np.where(use,t>0,z>coin)
            q=(1+np.where(use,sign*t,z))/2
            return y,abs(y-q)
        y,w=evaluate(rng.uniform(-1,1,n))
        theory=1/3-sign*(1-A0)/4
        assert abs(w.mean()-theory)<.006
        for z in [-1.,-.372,0.,.473,1.]:
            y,_=evaluate(z)
            assert abs(y.mean()-(1+z)/2)<.006
            edges.append(dict(alignment=A0,sign=sign,mix=frac,n=n,observed=drawn.mean(),
                       W=w.mean(),predicted=theory,se=w.std(ddof=1)/sqrt(n),
                       z=z,yes=y.mean(),target=(1+z)/2))
save(name+'-edges',edges)
