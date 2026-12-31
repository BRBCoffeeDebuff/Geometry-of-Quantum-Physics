"""Opposite-port selection with a charge for two simultaneous low readings."""
from math import sqrt,exp
from itertools import product
from scipy.integrate import quad
from common import np,save,figure,finish,blue,green,orange,gray

n,B,p,K,c,t=192,4000,1/3,.5,1.5,.5
lam=(3+sqrt(5))/6
rng=np.random.default_rng(67015)
cut,bias=.013,.003

def integrals(h,r):
    low,up=h-r,h+r
    quiet=np.clip((t-low)/(2*r),0,1)
    # Integral of min(y,c) from x to up, divided by total length
    def part(x):
        x=min(up,max(x,low))
        return (up**2-x**2-max(0,up-c)**2+max(0,x-c)**2)/(4*r)
    return quiet,part(t),part(low)

def law(r,e):
    values=[integrals(h,r) for h in range(3)]
    q=direct=bright=debit=0.
    for m,w in enumerate([.001,.998,.001]):
        for f in product(range(3),repeat=m):
            a,b=f.count(1),f.count(2)
            freq=w*(1-e)**(m-a-b)*e**(a+b)
            prob=p*freq*.5**(a+b)
            qa,va,ma=values[a]
            qb,vb,mb=values[b]
            q+=prob*((1-qa)*qb+(1-qb)*qa)
            direct+=prob*(va*qb+vb*qa)
            debit+=prob*2*r*qa*qb
            bright+=freq*(1-p)*.998**a*.002**b*ma
    runs=(n*q+1-(1-q)**n)/2
    return direct+bright-debit-lam-K*(1+runs)/n,q,debit

def record(name,d,ya,yb,energy,r,expected=None,penalty=True):
    highA,highB=ya>t,yb>t
    names=np.where(d&(highA^highB),1+highB,0)
    charge=np.where(d, np.where(names>0,np.minimum(c,np.maximum(ya,yb)),
                           -2*r*penalty*(~highA&~highB)),np.minimum(c,ya))
    last,runs=np.zeros(B,int),np.zeros(B,int)
    for curr in names.T:
        runs+=(curr>0)&(last!=curr)
        last=np.where(curr==0,last,curr)
    z=(charge.sum(axis=1)-K*(runs+1))/n-lam*energy
    se=z.std(ddof=1)/sqrt(B)
    if expected is not None:
        assert abs(z.mean()-expected)<5*se+1e-9
    trials.append(dict(case=name,mean=z.mean(),se=se,runs=runs.mean(),
                        forecast=expected if expected is not None else ''))

def photons(r,e):
    d=rng.random((B,n))<p
    sent=rng.choice(3,size=d.shape,p=[.001,.998,.001])
    paid=rng.binomial(sent,e)
    a=rng.binomial(paid,np.where(d,.5,.998))
    b=paid-a
    ya=a+rng.uniform(-r,r,d.shape)
    yb=b+rng.uniform(-r,r,d.shape)
    record(f'photon r={r} e={e}',d,ya,yb,(a+b+(sent-paid)).mean(axis=1),r,law(r,e)[0])

def checks():
    rows=[]
    for r in (.4,.5,.51,.6,.8):
        for h in (0,.15,.49,.5,.73,1.,1.42,1.9,2.,3.1):
            points=[q for q in (t,c) if h-r<q<h+r]
            functions=[lambda u:float(u<=t),lambda u:min(c,u)*(u>t),lambda u:min(c,u)]
            integr=[quad(f,h-r,h+r,points=points)[0]/(2*r) for f in functions]
            diff=max(abs(np.array(integr)-integrals(h,r)))
            assert diff<1e-9
            rows.append(dict(radius=r,h=h,error=diff))
    save('opposite-grid',rows)
    h,k=rng.uniform(0,3,(2,120000))
    i,j=rng.uniform(-.5,.5,(2,len(h)))
    u,v=h+i,k+j
    a,b=u>t,v>t
    pay=np.where(a^b,np.minimum(c,np.maximum(u,v)),-1.*(~a&~b))
    ref=np.where(a^b,np.minimum(c,np.where(a,h,k)),0.)
    err=i*(h<c)*~b+j*(k<c)*~a
    assert np.max(pay-ref-err)<1e-9

def controls():
    size=(B,n)
    d=rng.random(size)<p
    x=.01
    ya=np.where(d,x+.5*rng.choice([-1,1],size),x/2)
    yb=np.where(d,0,x/2)
    bad=p*(x+.5)/2+(1-p)*x/2-lam*x-K*(2-(1-p/2)**n)/n
    record('no debit',d,ya,yb,x,.5,bad,False)
    record('with debit',d,ya,yb,x,.5,bad-p/2)
    for label,choices,weights in [
            ('independent',[(.5,-.5),(-.5,.5),(.5,.5),(-.5,-.5)],[.25]*4),
            ('zero covariance',[(.25,-.25),(-.25,.25),(.5,.5),(-.5,-.5)],[.4,.4,.1,.1]),
            ('opposite errors',[(.5,-.5),(-.5,.5)],[.5,.5])]:
        a,b=np.array(choices).T
        assert abs(weights@a)+abs(weights@b)<1e-12
        both=(a<=0)&(b<=0)
        q=p*(weights@((a>0)^(b>0)))
        run=(n*q+1-(1-q)**n)/2
        exact=p*(weights@np.where((a>0)^(b>0),.5+np.maximum(a,b),-1.*both))+1-p-lam-K*(run+1)/n
        row=rng.choice(len(a),size=size,p=weights)
        record(label,d,np.where(d,.5+a[row],1.),np.where(d,.5+b[row],0.),1,.5,exact)
        noise.append(dict(case=label,covariance=weights@(a*b),
            cross_A=weights@(a*(b<=0)),cross_B=weights@(b*(a<=0)),mean=exact))

trials,noise=[],[]
checks()
for r,e in ((.5,.99),(.51,.99),(.6,.99),(.5,.95)):
    photons(r,e)
controls()
save('opposite-trials',trials)
save('opposite-controls',noise)
r=.5
mu=law(r,.99)[0]
false=exp(-2*B*n*(cut-bias)**2/((c+K)**2+(4*r)**2))
width=c+max(2*r,2*K-t,r)+2*lam
miss=exp(-2*B*n*((mu-cut-bias)/width)**2)
assert mu>cut+bias and miss<.05 and false<.001
save('opposite-check',[dict(excess=mu,false_upper=false,miss_upper=miss,
   allowed_cross_each_if_only_bias=bias/(2*p))])
rows=[]
for r in np.linspace(.35,.65,121):
    z,q,debit=law(r,.99)
    rows.append(dict(radius=r,expected=z,name=q,debit=debit,loss=law(r,.95)[0]))
save('opposite-data',rows)
fig,(x,y)=figure('opposite','Can one thermometer per lamp be enough?')
r=[row['radius'] for row in rows]
x.plot(r,[v['expected'] for v in rows],color=blue,label='99% absorption')
x.plot(r,[v['loss'] for v in rows],color=green,label='95% absorption')
x.axhline(cut,color=orange,ls='--',label='Cutoff')
x.set(xlabel='Maximum absolute thermometer error',ylabel='Mean excess per launch',title='When hot and cold readings overlap')
x.legend(loc='lower left',fontsize=8.5)
width=.35
idx=np.arange(len(noise))
y.bar(idx-width/2,[r['covariance'] for r in noise],width,color=blue,label='Covariance (units²)')
y.bar(idx+width/2,[r['cross_A'] for r in noise],width,color=orange,label='Selected error (units)')
y.set(xticks=idx,xticklabels=['Independent','Zero covariance','Opposite'],title='Zero covariance can hide bias')
y.legend(loc='lower left',fontsize=8.5)
for ax in (x,y):
    ax.axhline(0,color=gray,lw=.75)
finish(fig,'opposite')
