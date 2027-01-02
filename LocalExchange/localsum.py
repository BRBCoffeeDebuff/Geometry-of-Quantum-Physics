"""Ideal local homodyne sums. Simulate all measured quadratures before thresholding."""
from common import np,figure,finish,save,green,blue,orange,gray
from scipy.special import ndtr
from scipy.integrate import quad
name='localsum'
eta=.60
mu=.25
c=eta/(1+2*mu)
def phi(x):return np.exp(-x*x/2)/np.sqrt(2*np.pi)
blank=2*ndtr(-1.)
delta=2*c*phi(1)
def fock(y,m):
    # y is the quadrature standardized relative to thermal blank.
    x=y*np.sqrt(1+2*mu)
    h0=0.;h1=1.;q=0.
    for k in range(m):
        P=(mu/(1+mu))**k/(1+mu)
        q+=P*(1+eta*(k-mu)/(mu*(1+mu)))*h1*h1
        h0,h1=h1,(x*h1-np.sqrt(k)*h0)/np.sqrt(k+1)
    return q*phi(x)*np.sqrt(1+2*mu)
grid=np.linspace(-6,6,201)
checks=[]
for m in (22,32,46):
    d=max(abs(fock(grid,m)-phi(grid)*(1+c*(grid**2-1))))
    tot=2*quad(lambda y:fock(y,m),0,20,epsabs=1e-12)[0]
    a=2*quad(lambda y:fock(y,m),1,20,epsabs=1e-12)[0]
    assert max(d,abs(tot-1),abs(a-blank-delta))<1e-8
    checks.append(dict(levels=m,max_pdf_difference=d,normalization=tot,hit=a,formula=blank+delta))
save(name+'-checks',checks)
rng=np.random.default_rng(8507)
rows=[];trials=[]
for n in (1,2,8,64):
    for label,mean in [('fixed',1.),('common',1.),('opposite',float(n==1)),('shuffled',1/n),
                       ('drift',1/n+(1-1/n)*np.exp(-.8**2))]:
        a=blank+mean*delta
        local=blank+delta/n
        rows.append(dict(n=n,reference=label,overlap=mean,blank=blank,hit=a,
                         contrast=a-blank,one_site=local))
        ans=[]
        for rep in range(30):
            size=2048
            phase={'fixed':lambda:np.zeros((1,n)),
                   'opposite':lambda:np.pi*(np.arange(n)%2)[None,:],
                   'common':lambda:rng.uniform(-np.pi,np.pi,(size,1))*np.ones(n),
                   'shuffled':lambda:np.pi*rng.integers(0,2,(size,n)),
                   'drift':lambda:rng.normal(0,.8,(size,n))}[label]()
            cs=np.cos(phase);sn=np.sin(phase)
            take=(rng.random(size)<(cs**2).mean(axis=1))
            direction=np.where(take[:,None],cs,sn)
            direction/=np.linalg.norm(direction,axis=1)[:,None]
            x=rng.normal(size=(size,n))
            # Draw the occupied quadrature from a first-excited oscillator.
            y=rng.choice([-1.,1.],size)*np.sqrt(rng.chisquare(3,size))
            xi=x+(y-(direction*x).sum(axis=1))[:,None]*direction
            bath=np.sqrt(1-eta+2*mu)*rng.normal(size=x.shape)
            def read(q):return (np.sqrt(eta)*q+bath)/np.sqrt(1+2*mu)
            h=read(xi);v=read(x)
            ans.append(np.column_stack([abs(h.sum(axis=1)/np.sqrt(n))>1,
                              abs(v.sum(axis=1)/np.sqrt(n))>1,abs(h[:,0])>1]))
        sample=np.concatenate(ans)
        for j,(key,p) in enumerate([('sum',a),('blank',blank),('first',local)]):
            obs=sample[:,j].mean()
            se=np.sqrt(p*(1-p)/len(sample))
            assert abs(obs-p)<6*se
            trials.append(dict(n=n,reference=label,read=key,N=len(sample),expected=p,
                               measured=obs,se=se,z=(obs-p)/se))
save(name+'-data',rows);save(name+'-trials',trials)
fig,(a,b)=figure(name,'Shared reference beams and classical addition',(10.6,4.0))
x=np.linspace(-3.6,3.6,400)
a.plot(x,phi(x),color=gray,label='Blank')
a.plot(x,phi(x)*(1+c*(x**2-1)),color=blue,label='Aligned sum')
for s in [-1,1]: a.axvline(s,color=orange,ls=':')
a.set(title='Alarm outside the two lines',xlabel='Sum in blank standard deviations',ylabel='Probability density')
a.legend(fontsize=8)
for k,l,col in [('fixed','Aligned or common drift',blue),('drift','Independent drift, 0.8 rad',orange),
                ('shuffled','Independent random signs',green)]:
    r=[t for t in rows if t['reference']==k]
    b.semilogx([t['n'] for t in r],[t['contrast'] for t in r],'o-',color=col,label=l)
b.set(xticks=[1,2,8,64],xticklabels=['1','2','8','64'],ylim=(-.01,.216),
      title='A shared phase relation matters',xlabel='Paths',ylabel='Alarm probability difference')
b.legend(fontsize=8)
finish(fig,name)
print(max(abs(r['z']) for r in trials))
