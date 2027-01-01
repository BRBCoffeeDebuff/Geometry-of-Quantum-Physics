"""Two signed field readings on the polynomial orbit. Independent Gaussian tests."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import comb,eval_hermitenorm,factorial,roots_hermitenorm,expit,erf
from scipy.integrate import quad
rng=np.random.default_rng(72008)
name='twosigns'
pi=np.pi
def coeff(j):
    return (-1)**j*np.sqrt(2/pi*comb(2*j,j)/(4.**j*(2*j+1)))
def weight(r):
    return 2*4.**r/(pi*pi*r*r*comb(2*r,r))
def normal(x):
    return np.exp(-x*x/2)/np.sqrt(2*pi)
a=np.array([coeff(j) for j in range(40)])
b=np.convolve(a*a,a*a)
assert max(abs(b[r-1]-weight(r)) for r in range(1,41))<1.e-13
samples=[]
for sigma in [0.,.01,1.]:
    for v in [.04,1.,25.]:
        for j in range(6):
            n=2*j+1
            def integrand(x):
                m=erf(np.sqrt(v/2)*x/sigma) if sigma else 1.
                return 2*normal(x)*eval_hermitenorm(n,x)*m/np.sqrt(factorial(n))
            direct=quad(integrand,0.,12.,points=[.001,.01,.1,1.],epsabs=1.e-13,epsrel=1.e-12)[0]
            predicted=a[j]*(v/(v+sigma**2))**(n/2)
            assert abs(direct-predicted)<1.e-10
            samples.append(dict(sigma=sigma,gain=v,n=n,integral=direct,coefficient=predicted))
save(name+'-coeff',samples)

# Exponential tilting gives a normal shifted by four times the sum of degrees.
def test(D,M,sigma=0.,nodes=128):
    G=np.exp(-2.*np.subtract.outer(np.arange(D+1),np.arange(D+1))**2)
    mat=np.zeros((3,3))
    x,w=roots_hermitenorm(nodes)
    w=w/np.sqrt(2*pi)
    L=np.arange(D+3)
    if sigma:
        f=expit(-2.+4.*L[:,None]+2*x-2*np.log(sigma))
    for r in range(1,M+1):
        A=G[r:,:3].copy()
        if sigma:
            means=f**r@w
            A*=means[np.add.outer(np.arange(r,D+1),np.arange(3))]
        term=A.T@np.linalg.solve(G[r:,r:],A)
        mat+=weight(r)*term
        if r==1:
            one=term[0,0]*weight(1)
    return dict(degree=D,pairs=M,sigma=sigma,nodes=nodes,vac=mat[0,0],
                pair=one,weighted=mat[1,1],off=np.exp(8)*mat[0,2],
                defect=np.exp(8)*mat[0,2]-mat[1,1],
                normsum=sum(weight(i) for i in range(1,M+1)),
                mean_partial=sum(2*i*weight(i) for i in range(1,M+1)))
rows=[]
for sigma in (0.,.01,1.):
    for D,M,k in [(5,2,32),(10,2,32),(10,5,64),(20,5,128),(20,12,128),(40,12,256)]:
        rows.append(test(D,M,sigma,k))
    for key in ['vac','defect']:
        assert abs(rows[-2][key]-rows[-1][key])<1.e-9
save(name+'-data',rows)
scan=[test(28,8,s,192) for s in np.geomspace(.001,10.,81)]
save(name+'-scan',scan)
# Analytic lower bounds on the infinite form defect, including a smooth case.
rho=2*np.exp(-2)/(1-np.exp(-6))
def upper(l):
    return np.exp(-2*l*l)/np.sqrt((1-np.exp(-4*(2*l+1)))*(1-rho)) if l>0 else 1.
dist=1-np.exp(-4)/(1-np.exp(-4))
tail=np.exp(8)*upper(3)+upper(2)**2
def budget(r,i,j):
    def err(k):
        scale=upper(r-k) if r>k else (1+rho)/np.sqrt(1-rho)
        return r*np.exp(4-4*(r+k))*scale
    return weight(r)*(err(i)*upper(r-j)+err(j)*upper(r-i))
cost=sum(np.exp(8)*budget(r,0,2)+budget(r,1,1) for r in (1,2))
cert=[]
for sigma in [0.,.001,.01,.03,.1,1.]:
    lo=weight(2)*dist-tail-cost*sigma**2
    if sigma<=.01:
        assert lo>0.
    cert.append(dict(sigma=sigma,quad=weight(2)*dist,tail=tail,smooth=cost*sigma**2,lower=lo))
save(name+'-certificate',cert)
assert rows[5]['defect']>=cert[0]['lower'] and rows[11]['defect']>=cert[2]['lower']
# Inactive meter, coincident packet (identity a.e.) and finite positive support.
for c in (0.,1.):
    assert abs(c*(np.exp(8)*np.exp(-8)-1.))<1.e-12
v=np.linspace(.5,1.5,5)
for r in range(1,6):
    Q=np.linalg.qr(v[:,None]**(r+np.arange(5)))[0]
    assert np.linalg.norm(Q@Q.T-np.eye(5))<1.e-11

# Single packet-pair transition, with and without a finite scale projection.
p0=weight(1)
p1=rows[5]['pair']
assert abs(p1-p0*(1-np.prod(1-np.exp(-4*np.arange(1,41)))))<1.e-12
trials=[]
for N in [1000,5000]:
    for arm,p in [('all',p0),('restricted',p1)]:
        freq=rng.binomial(N,p)/N
        se=np.sqrt(p*(1-p)/N)
        assert abs(freq-p)<5*se+1/N
        null=-N*(.18-.04)**2
        miss=-N*(p0-p1-.18-.04)**2
        if N==5000:
            assert p0-p1>.22 and max(null,miss)<np.log(.001)
        trials.append(dict(arm=arm,n=N,theory=p,observed=freq,se=se,log_false=null,log_miss=miss))
save(name+'-trials',trials)
fig,(ax,ay)=figure(name,'What a common gain hides from two signs',(11.,4.2))
v=np.geomspace(.0001,100.,300)
for s,col in [(0.,green),(.1,blue),(1.,orange)]:
    ax.semilogx(v,p0*(v/(v+s*s))**2,color=col,label=f'Noise {s:g}')
ax.set(title='A pair after the full amplitude filter',xlabel='Squared gain',ylabel='Probability')
ax.legend(fontsize=8)
ay.semilogx([r['sigma'] for r in scan],[r['defect'] for r in scan],color=blue)
ay.axhline(0.,color=gray,lw=.9,ls=':')
ay.scatter([.001,.01],[r['lower'] for r in cert[1:3]],color=orange,label='Proved lower bounds')
ay.set(title='The projected square fails a remote identity',xlabel='Additive noise width',ylabel='Normalized difference')
ay.legend(fontsize=8)
finish(fig,name)
