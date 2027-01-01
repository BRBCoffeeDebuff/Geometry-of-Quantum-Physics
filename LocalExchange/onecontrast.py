"""One phase contrast. Test state-vector dynamics separately from the scalar bound."""
from itertools import product
from scipy.optimize import brentq,linprog
from common import np,save,figure,finish,blue,orange,green,gray
name='onecontrast'
rng=np.random.default_rng(74002)
eps=1e-9
h=brentq(lambda u:np.tan(u/2)-u,1.,3.)
c=1-np.cos(h)
mu=.75
opposite=np.array([[1.,-1.]])
balanced=np.array([[1.,1.,-1.,-1.],[1.,-1.,1.,-1.],[1.,-1.,-1.,1.]])
def effort(x,S):
    return (1-np.cos(h*(x@S.T))).mean(axis=-1)/c
def separation(S):
    return min(np.mean(a!=b) for j,a in enumerate(S.T) for b in S.T[j+1:])
def expected(x,w,S):
    total=x.sum(1)
    defect=w@(total-effort(x,S))
    waste=w@(total-x.max(1))
    assert defect>=-eps and defect+eps>=separation(S)*waste
    # State vector in two reference arms. The detector amplitudes can have arbitrary phases.
    vec=np.sqrt(w)*np.exp(1j*rng.uniform(-np.pi,np.pi,len(w)))
    rates=[]
    for signs in S:
        u=vec.copy()
        for i,s in enumerate(signs):
            angle=s*h*x[:,i]
            u=u*(np.cos(angle)+1j*np.sin(angle))
        prob=abs((vec-u)/2)**2
        other=abs((vec+u)/2)**2
        assert abs(sum(prob+other)-1)<eps
        assert max(abs(prob+other-w))<eps
        imag=sum(abs((vec-1j*u)/2)**2)-sum(abs((vec+1j*u)/2)**2)
        rates.append([sum(prob),imag,abs(np.vdot(vec,u))**2])
    q,imag,return2=np.mean(rates,0)
    assert abs(q-(w@total-defect)*c/2)<eps
    return dict(mean=w@total,second=w@(total**2),minus=q,quadrature=imag,squared_return=return2,
                deficit=defect,off_largest=waste,split_freq=w@(total>x.max(1)),
                amount_outside=w@(total*(abs(total-1)>=.25)),min_separation=separation(S))
def binary(share=.7,split=0.):
    return np.array([[0.,0.],[1.,0.],[0.,1.],[.5,.5]]),np.array([.25,(mu-split)*share,(mu-split)*(1-share),split])
def single(total,weights):
    return np.column_stack((total,np.zeros(len(total)))),np.array(weights)
def radial(eta):
    l=1-eta
    r=1+eta
    return 1-max((1-np.cos(h*l))/(c*l),(1-np.cos(min(h*r,np.pi)))/(c*r))
models={'ordinary':binary(),'reversed':binary(.3),'split':binary(split=.1),
        'all_split':binary(split=.75),'fraction':single([.5,1.5],[.75,.25]),
        'wave':(np.array([[.525,.225]]),np.ones(1)),
        'rare':single([0,1,100000],[.25+.01-1e-7,mu-.01,1e-7]),
        'scale':single([0,1.5],[.5,.5])}
for e in [.01,.0001,1e-7]:
    # Every launch nonempty and split, but the normalized deficit tends to zero.
    models[f'tiny{e}']=(np.array([[1-e,e],[e,e]]),np.array([(mu-2*e)/(1-2*e),.25/(1-2*e)]))
data,errors,checks,profiles,lp,scans,power,trials,controls=[],[],[],[],[],[],[],[],[]
for key,(x,w) in models.items():
    row=expected(x,w,opposite)
    assert abs(row['mean']-mu)<eps
    assert row['deficit']+eps>=2*row['off_largest']
    assert row['deficit']+eps>=row['amount_outside']*radial(.25)
    if key=='ordinary':
        assert abs((mu+row['quadrature']/np.sin(h))/2-.525)<eps
    data.append(dict(case=key,**row))
x=np.array([[0.,0.,0.,0.],[.5,.5,0.,0.]])
w=np.array([.25,.75])
for lab,S in [('distinct',balanced),('collision',balanced[:1]),('bits',balanced[1:])]:
    data.append(dict(case=lab,**expected(x,w,S)))
assert abs(data[-2]['deficit'])<eps and data[-2]['off_largest']>.36
# Deliberate failures of independence and phase calibration.
# Given a row, a nonindependent source sends half to each of its two plus signs.
conditional=[]
for row in balanced:
    adapted=np.vstack((np.zeros(4),.5*(row>0)))
    conditional.append(expected(adapted,np.array([1-mu,mu]),row[None,:]))
assert max(abs(v['minus']-mu*c/2) for v in conditional)<eps
controls.append(dict(case='adapted_pair',actual_split=np.mean([v['split_freq'] for v in conditional]),
                     observed=np.mean([v['minus'] for v in conditional]),ideal=mu*c/2))
for gain in [.98,1.,1.02]:
    observed=mu*(1-np.cos(gain*h))/2
    controls.append(dict(case=f'gain{gain}',actual_split=0.,observed=observed,ideal=mu*c/2))
# The actual deposits split, but a separate binary signal applies the phase.
amounts=np.array([[0.,0.],[.5,.5]])
phase_generator=np.array([0.,1.])
freq=np.array([1-mu,mu])
controls.append(dict(case='unrelated_phase_label',actual_split=freq@np.all(amounts>0,axis=1),
                     observed=freq@np.sin(h*phase_generator/2)**2,ideal=mu*c/2))
# Different amounts with exactly the same squared overlap. Match a vacuum and one preparation.
# Alternate: vacuum plus one amount u>mu. Use fixed mean and adjust the separation.
loss=1-data[0]['squared_return']
def modulus(u):
    p=mu/u
    return 1-2*p*(1-p)*(1-np.cos(h*u))
u=brentq(lambda t:modulus(t)-(1-loss),1.4,2.4)
alt=expected(*single([0,u],[1-mu/u,mu/u]),opposite)
assert abs(alt['squared_return']-data[0]['squared_return'])<eps and alt['deficit']>.01
data.append(dict(case=f'modulus_{u:.12g}',**alt))
for eta in [.01,.05,.1,.2,.25,.4,.5,.8]:
    errors.append(dict(eta=eta,constant=radial(eta),action_bound_per_deficit=1/radial(eta)))
for m in [2,3,4,8]:
    patterns=np.array([v for v in product([1.,-1.],repeat=m) if sum(v)==m%2])
    delta=separation(patterns)
    assert abs(delta-((m*m)//4)/(m*(m-1)/2))<eps
    x=rng.dirichlet(np.full(m,.45),size=6000)*rng.lognormal(0,1.4,(6000,1))
    v=x.sum(1)
    d=v-effort(x,patterns)
    waste=v-x.max(1)
    assert min(d-delta*waste)>-eps
    assert min(d-v*(abs(v-1)>=.25)*radial(.25))>-eps
    checks.append(dict(ports=m,settings=len(patterns),separation=delta,points=len(v),
                       min_split_slack=min(d-delta*waste),min_amount_slack=min(d-v*(abs(v-1)>=.25)*radial(.25))))
# Direct linear programs. Maximize hidden action at a fixed mean and contrast budget.
for den in [8,16,32,64]:
    x=np.array([(i/den,j/den) for i in range(2*den+1) for j in range(2*den+1-i)])
    v=x.sum(1)
    for limit in [0.,.001,.01]:
        q=(1-np.cos(h*(x[:,0]-x[:,1])))/c
        for index,obj in enumerate([np.min(x,axis=1),v*(abs(v-1)>=.25)]):
            bound=limit/(2 if index==0 else radial(.25))
            r=linprog(-obj,A_ub=[-q],b_ub=[limit-mu],A_eq=np.vstack((np.ones_like(v),v)),b_eq=[1,mu],
                      method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
            assert r.success and abs(-r.fun-bound)<eps
            lp.append(dict(den=den,grid=len(v),deficit=limit,quantity=['split','outside'][index],
                           max_action=-r.fun,analytic=bound))
for n in [100,1000,10000,100000]:
    u=np.linspace(0,2*np.pi,n+1)[1:]
    val=(1-np.cos(u))/u
    scans.append(dict(steps=n,angle=u[np.argmax(val)],slope=val.max(),error=c/h-val.max()))
for x in np.linspace(0,2.2,551):
    profiles.append(dict(x=x,unit=x,one=(1-np.cos(h*x))/c,split=(1-np.cos(h*.5*x))/c))
q0=mu*c/2
for n in [512,2048,8192,16000]:
    margin=.004+np.sqrt(np.log(1000)/(2*n))
    power.append(dict(n=n,null=q0,cut=q0-margin,minimum_split_for_999=4*margin/c,
                      enough=int(.1*c/2>2*margin)))
    if n in (512,8192):
        for key in ('ordinary','split','fraction','reversed','rare'):
            x,w=models[key]
            idx=rng.choice(len(x),n,p=w)
            phase=h*(x[idx,0]-x[idx,1])
            result=rng.random(n)<np.sin(phase/2)**2
            target=next(v['minus'] for v in data if v['case']==key)
            se=np.sqrt(target*(1-target)/n)
            assert abs(result.mean()-target)<5*se+.0001
            trials.append(dict(case=key,n=n,expected=target,observed=result.mean(),se=se,
                          cut=q0-margin,reject=int(result.mean()<q0-margin)))
for tag,rows in zip(('data','bounds','checks','curve','lp','scans','power','trials','controls'),
                    (data,errors,checks,profiles,lp,scans,power,trials,controls)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'One finite phase comparison tests amount and destination',(10.7,4.28))
for key,label,color,style in [('unit','Available action',gray,':'),('one','One port',blue,'-'),('split','75 / 25 split',orange,'--')]:
    ax.plot([v['x'] for v in profiles],[v[key] for v in profiles],color=color,ls=style,lw=2,label=label)
ax.scatter([1],[1],color=green,s=37,zorder=3)
ax.annotate('Single point of contact above zero',xy=(1,1),xytext=(.15,1.6),fontsize=8.7,arrowprops=dict(arrowstyle='->',color=green))
ax.set(xlabel='Total action in candidate units',ylabel='Normalized phase contrast',ylim=(-.06,1.82),title='Opposite phases in two ports')
ax.legend(fontsize=8.3,loc='lower right')
theta=np.linspace(0,2*np.pi,201)
bx.plot(np.cos(theta),np.sin(theta),color=gray,alpha=.7)
v=np.exp(1j*h)
for y,color,lab in [(v,blue,'First'),(v.conjugate(),orange,'Second')]:
    bx.plot([1,y.real],[0,y.imag],color=color,alpha=.75,lw=1.6)
    bx.scatter(y.real,y.imag,color=color)
    bx.text(y.real-.07,y.imag+.14*np.sign(y.imag),lab,ha='center',fontsize=9)
bx.scatter(1,0,color=green,zorder=3)
bx.text(.97,.12,'Blank',ha='center',fontsize=9)
for j in [0,1]:
    p=data[j]
    bx.scatter(1-2*p['minus'],p['quadrature'],s=38,color=gray if j else green,zorder=4)
    bx.text(1-2*p['minus']+.08,p['quadrature'],['70 / 30','30 / 70'][j],va='center',fontsize=9)
bx.plot([v.real,v.real],[-v.imag,v.imag],color=gray,lw=1)
bx.set(xlabel='In-phase reading',ylabel='Quarter-cycle reading',title='If the bound is met',aspect='equal',xlim=(-1.15,1.22),ylim=(-1.1,1.1))
finish(fig,name)
