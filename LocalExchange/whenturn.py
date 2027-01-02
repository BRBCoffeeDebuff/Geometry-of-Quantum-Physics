"""Ramsey tests of a thermal occupation and a continuous detuning."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
name='whenturn'
M=4
k=np.arange(1,M)
tau=2*np.pi
def coeff(mu):
    return 1/(1+mu*(1-np.exp(1j*tau*k/M)))
def period(x,mu):
    return (1+2*(np.exp(-1j*tau/M*np.outer(x,k))@coeff(mu)).real)/M
def fit(mu):
    m0=M/2-M/np.pi*(coeff(mu).imag@(1/k))
    return (mu-m0)/M

def density(x,mu):
    w=fit(mu)
    return period(x,mu)*np.where(x<M,1-w,w)
def integral(n,mu):
    y,w=roots_legendre(n)
    x=M/2*(y+1)
    x=np.r_[x,x+M]
    return x,M/2*np.tile(w,2)*density(x,mu)
def probe(turns,x,w):
    # Prepare a balanced qubit. Propagate, then project on +x and +y.
    a=np.ones(len(x))/np.sqrt(2)
    b=a*np.exp(1j*tau*turns*x)
    return 2*(w@(abs(a+b)**2/2)) - 1 + 1j*(2*(w@(abs(a-1j*b)**2/2))-1)
def analytic(t,mu,continuous):
    if not continuous:return 1/(1+mu*(1-np.exp(1j*tau*t)))
    def h(a):return np.sinc(a*M)*np.exp(1j*np.pi*a*M)
    c=coeff(mu);w=fit(mu)
    return (1-w+w*np.exp(1j*tau*t*M))*(h(t)+h(t-k/M)@c+h(t+k/M)@c.conj())
mu=4
a,b=integral(64,mu)
c,d=integral(32,mu)
j=np.arange(256);p=.2*.8**j
assert abs(b.sum()-1)<1.e-12 and abs(b@a-mu)<1.e-12 and min(b)>0
def trial(t):
    z=probe(t,j,p);v=probe(t,a,b)
    q=probe(t,c,d)
    err=max(abs(v-q),abs(z-analytic(t,mu,False)),abs(v-analytic(t,mu,True)))
    assert err<1.e-9
    return dict(turns=t,integer_x=z.real,integer_y=z.imag,density_x=v.real,
         density_y=v.imag,gap=abs(z-v),dark_integer=(1-z.real)/2,
         dark_density=(1-v.real)/2,check=err)
data=[trial(t) for t in [0,.25,.5,.75,.625,.99,1.,1.01]]
assert max(r['gap'] for r in data[:4])<1.e-9 and data[6]['gap']>.99
save(name+'-data',data)
x=np.linspace(0,8,8001)
ctrl=[]
for m in [.25,1.,2.,4.]:
    z=period(x,m)
    ctrl.append(dict(mean=m,min_period=min(z),second_weight=fit(m),lower=(1-2*sum(abs(coeff(m))))/4,
                     match_mean=abs(integral(64,m)[0]@integral(64,m)[1]-m)))
assert ctrl[0]['min_period']<0
save(name+'-trials',ctrl)
t=np.linspace(0,1,401)
rows=[trial(s) for s in t]
save(name+'-scan',rows)
fig,(g,f)=figure(name,'Three phase checks and the mean can agree exactly',(11.25,4.0))
g.plot(x,density(x,mu),color=orange,label='Continuous density per unit')
g.vlines(j[:10],0,p[:10],color=blue,lw=1)
g.scatter(j[:10],p[:10],s=22,color=blue,label='Mass at each integer (first ten)')
g.set(title='Two possible hidden shifts',xlabel='Shift in calibrated units',ylabel='Density or point mass',ylim=(-.01,.3))
g.legend(fontsize=8)
f.plot(t,[r['dark_integer'] for r in rows],color=blue,label='Integer law')
f.plot(t,[r['dark_density'] for r in rows],color=orange,ls='--',label='Continuous fit')
f.scatter([.25,.5,.75],[r['dark_integer'] for r in data[1:4]],s=32,color=green,zorder=4,label='Fitted settings')
f.set(title='The return at a full turn separates them',xlabel='Phase spread in turns',ylabel='Dark probability',ylim=(-.02,.69))
f.legend(loc='upper left',ncol=3,fontsize=8,handlelength=1.35)
finish(fig,name)
