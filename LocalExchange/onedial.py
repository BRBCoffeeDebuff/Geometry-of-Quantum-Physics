"""A fixed noisy binary sensor on each packet. No packet coincidence measurement."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import expit,ndtr,eval_hermitenorm,factorial,roots_hermitenorm
from scipy.integrate import quad
rng=np.random.default_rng(72009)
name="onedial"
def phi(x):
    return np.exp(-x*x/2)/np.sqrt(2*np.pi)
def coef(r,l):
    y=np.sqrt(expit(-l))
    return 2*phi(y)*eval_hermitenorm(2*r-1,y)*expit(l)**r/np.sqrt(factorial(2*r))
def calc(D,M,k):
    x,w=roots_hermitenorm(k)
    L=np.arange(D+3)
    l=-2+4*L[:,None]+2*x
    G=np.exp(-2.*np.subtract.outer(np.arange(D+1),np.arange(D+1))**2)
    c=np.zeros((3,3))
    terms=[]
    for r in range(1,M+1):
        moments=coef(r,l)@w/np.sqrt(2*np.pi)
        A=moments[np.add.outer(np.arange(r,D+1),np.arange(3))]*G[r:,:3]
        term=2*A.T@np.linalg.solve(G[r:,r:],A)
        c+=term
        terms.append(dict(r=r,vac=term[0,0],weighted=term[1,1],off=np.exp(8)*term[0,2],
                          defect=np.exp(8)*term[0,2]-term[1,1]))
    return dict(degree=D,pairs=M,nodes=k,vac=c[0,0],weighted=c[1,1],off=np.exp(8)*c[0,2],
                defect=np.exp(8)*c[0,2]-c[1,1]),terms
rows=[]
for D,M,k in [(6,2,32),(6,2,64),(12,2,64),(12,4,64),(12,4,128),(20,4,128),
              (20,10,128),(36,10,128),(36,10,256),(36,10,512)]:
    row,terms=calc(D,M,k)
    rows.append(row)
for key in ['vac','defect']:
    assert abs(rows[-1][key]-rows[-4][key])<1.e-8
save(name+'-data',rows)
save(name+'-terms',terms)
# Infinite-dimensional lower bound using only an elementary tilted-Gaussian event
# and the rank-one projection onto the first available monomial.
rho=2*np.exp(-2)/(1-np.exp(-6))
lam=1-rho
def envelope(k,i):
    return np.exp(-2*(k-i)**2+1.5-2*(k+i))/np.sqrt(np.pi)
def fac(l):
    return expit(l)**1.5*np.exp(-.5*expit(-l))
def norm(k,i):
    return envelope(k,i)/np.sqrt(1-np.exp(-8*(k-i+1)))
def gram(l):
    return np.exp(-2*l*l)/np.sqrt(1-np.exp(-4*(2*l+1)))
lowerx=envelope(1,0)*.5*fac(0)
lowery=envelope(1,2)*.75*fac(4)
corr=gram(1)
loss=(norm(2,0)/lowerx+corr)*(norm(2,2)/lowery+corr)/lam
lead=2*np.exp(8)*lowerx*lowery*(1-loss)
sub=2*norm(1,1)**2/lam
second=1.5*(np.exp(8)*norm(2,0)*norm(2,2)+norm(2,1)**2)/lam
tail=.5*(np.exp(8)*gram(3)*gram(1)+gram(2)**2)/lam
lower=lead-sub-second-tail
assert loss<1 and rows[-1]['defect']>lower>0.
save(name+'-certificate',[dict(xmin=lowerx,ymin=lowery,cross_loss_fraction=loss,offmin=lead,
                              weightedmax=sub,secondmax=second,highermax=tail,lower=lower)])
checks=[]
for v in [.05,1.,5.,100.]:
    for r in range(1,7):
        def fn(x):
            g=ndtr(np.sqrt(v)*x-1)+ndtr(-np.sqrt(v)*x-1)
            return phi(x)*g*eval_hermitenorm(2*r,x)/np.sqrt(factorial(2*r))
        direct=quad(fn,-14.,14.,points=[-1.,0.,1.],epsabs=1.e-13,epsrel=1.e-12)[0]
        expected=coef(r,np.log(v))
        assert abs(direct-expected)<1.e-10
        checks.append(dict(v=v,r=r,direct=direct,predicted=expected))
save(name+'-coeff',checks)
# Direct finite positive support. Full-rank tail spans recover every column.
v=np.array([.6,.8,1.,1.3,1.6])
for r in range(1,9):
    Q=np.linalg.qr(v[:,None]**(r+np.arange(5)))[0]
    F=np.diag(coef(r,np.log(v)))
    for mult in [0.,2.]:
        T=mult*F@Q@Q.T@F
        assert abs(np.ones_like(v)@T@(v*v)-v@T@v)<1.e-10
scan=[]
for e in np.geomspace(1.e-5,1.,81):
    change=2*ndtr(e)-1
    scan.append(dict(scale=e,largest=change,required_l1=2/change,sign_gap=2.))
save(name+'-scan',scan)
trials=[]
for N in [500,2000]:
    for mu in [1.,-1.]:
        p=ndtr(mu)
        freq=(rng.normal(mu,1.,size=N)>0).mean()
        se=np.sqrt(p*(1-p)/N)
        assert abs(freq-p)<5*se+1/N
        null=-N*(.30-.06)**2
        miss=-N*(2*ndtr(1.)-1-.30-.06)**2
        if N==2000:
            assert 2*ndtr(1.)-1>.36 and max(null,miss)<np.log(.001)
        trials.append(dict(shift=mu,n=N,theory=p,observed=freq,se=se,log_false=null,log_miss=miss))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Fixed detector noise leaves an exact test, with a cost',(11.2,4.35))
x=np.linspace(-3.,3.,301)
for t,c in [(-1.,orange),(0.,green),(1.,blue)]:
    a.plot(x,ndtr(x-t),color=c,label=f'Threshold {t:g}')
a.set(title='One noisy upper-tail reading',xlabel='Input along the chosen direction',ylabel='Probability')
a.legend(fontsize=8)
b.loglog([r['scale'] for r in scan],[r['required_l1'] for r in scan],color=blue)
b.set(title='To separate two nearly silent packets',xlabel='Amplitude of each component',
      ylabel='Minimum sum of absolute weights')
b.grid(which='major',alpha=.15)
finish(fig,name)
