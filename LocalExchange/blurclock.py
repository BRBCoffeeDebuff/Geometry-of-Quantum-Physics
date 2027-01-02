"""Test a finite resolution spectral comparison with no minimum energy spacing."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.integrate import quad
rng=np.random.default_rng(72002)
T=8.
name='blurclock'

def flat(u):
    return np.sinc(u/(2*np.pi))*np.exp(.5j*u)

def amp(x):
    u=T*np.asarray(x)
    return np.sqrt(T/np.pi)*(flat(u+np.pi)-flat(u-np.pi))/(2j)

def kernel(x):
    return abs(amp(x))**2

def law(z):
    u=T*z
    return flat(u)-.5*(flat(u+2*np.pi)+flat(u-2*np.pi))

def exact(case):
    k,x,W,b=case
    C=W*x
    v=(C*law(b[:,None]-k)).sum(1)
    return max(0.,.5*(1-np.vdot(W@x,v).real))

def flag(case,t):
    k,x,W,b=case
    left=W@x
    right=(np.exp(-1j*t[:,None]*k)*x)@W.T
    corrected=np.exp(1j*t[:,None]*b)*right
    return np.sum(abs(left-corrected)**2,axis=1)/4

def draw_wait(n):
    blocks=[]
    count=0
    while count<n:
        a=rng.random(2*(n-count)+20)
        b=a[rng.random(len(a))<np.sin(np.pi*a)**2]
        blocks.append(b)
        count+=len(b)
    return T*np.concatenate(blocks)[:n]

def density(y,case):
    k,x,W,b=case
    ref=kernel(y[:,None]-k)@(abs(x)**2)
    obs=kernel(y[:,None]-b)@(abs(W@x)**2)
    return ref,obs

k=np.array([1.,3.])
x=np.ones(2)/np.sqrt(2)
I=np.eye(2)
U=np.array([[3.,1.],[-1.,3.]])/np.sqrt(10)
V=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
f=np.array([.9,1.,2.5,3.1])
def translated(shift):
    return (np.ones(1),np.ones(1),np.eye(1),np.array([1.+shift]))
cases={'ideal':(k,x,I,k),'shift':translated(.02),'tilt':(k,x,U,k),
       'close':(np.array([1.,1.00001]),x,np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),k),
       'complex':(f,np.exp(1j*np.arange(4)**2)/2,V,f+.1)}
for n in (32,64):
    z,w=roots_legendre(n)
    cases['band'+str(n)]=(1.5+.5*z,np.sqrt(.5*w),np.eye(n),1.58+.5*z)
# Independent integral checks for the analytic reference kernel.
q,h=roots_legendre(128)
t=(1+q)*T/2
h*=T/2
for u in np.r_[np.linspace(-40.,40.,41),np.pi,-np.pi]:
    a=h@(np.sqrt(1/(T*np.pi))*np.sin(np.pi*t/T)*np.exp(1j*u*t/T))
    assert abs(a-amp(u/T))<1.e-10
tail8=1-2*quad(kernel,0,8*np.pi/T,epsabs=1.e-12)[0]
assert 0<tail8<1/64
data=[]
trials=[]
curves=[]
for key,case in cases.items():
    p=exact(case)
    d=h@(2/T*np.sin(np.pi*t/T)**2*flag(case,t))
    assert abs(d-p)<1.e-10
    bound=2*np.sqrt(p*(1-p))
    grid=[]
    for step in (.02,.005):
        # Fixed 20-unit margin beyond both spectral supports.
        y=np.linspace(-20.,24.,round(44/step)+1)
        a,b=density(y,case)
        norm_error=max(abs(1-np.trapezoid(a,y)),abs(1-np.trapezoid(b,y)))
        remainder=np.pi**2/(20*T)**2
        tv=np.trapezoid(abs(a-b),y)/2
        assert norm_error<remainder and tv<bound+1.e-7
        grid.append(tv)
    data.append(dict(case=key,p=p,direct=d,tv20=grid[0],tv5=tv,change=abs(grid[1]-grid[0]),
                     bound=bound,deficit=norm_error,tail_budget=remainder))
    if key=='band32':
        continue
    for n in [4000,64000]:
        wait=draw_wait(n)
        if key=='band64':
            # Sample a genuinely continuous frequency, independent of the grid.
            freq=rng.uniform(1.,2.,n)
            p_run=abs(np.exp(1j*wait*(freq+.08))*np.exp(-1j*wait*freq)-1)**2/4
        else:
            p_run=flag(case,wait)
        count=np.sum(rng.random(n)<p_run)
        se=np.sqrt(p*(1-p)/n)
        assert abs(count/n-p)<5*se+1/n
        trials.append(dict(case=key,n=n,count=count,observed=count/n,expected=p,se=se))
assert abs(data[-2]['tv5']-data[-1]['tv5'])<1e-9
assert abs(data[-1]['p']-exact(translated(.08)))<1e-10
save(name+'-data',data)
save(name+'-trials',trials)

for offset in np.geomspace(.0001,.8,81):
    p=exact(translated(offset))
    # Crossing near zero is not the only crossing of the sidelobes.
    y=np.linspace(-20.,24.,22001)
    a,b=density(y,translated(offset))
    tv=np.trapezoid(abs(a-b),y)/2
    curves.append(dict(offset=offset,raw=1.,blur=tv,bound=2*np.sqrt(p*(1-p)),p=p))
save(name+'-scan',curves)
p0=(1-np.sqrt(1-.1**2))/2
risk=(1-p0+.0002)**3600
assert risk<.001
save(name+'-risk',[dict(p0=p0,bias=.0002,n=3600,false_pass=risk,perfect_miss=1-.9998**3600,
                         kernel_tail_8pi=tail8)])
fig,(a,b)=figure(name,'A finite clock compares spectra at a finite resolution',(11.,4.15))
y=np.linspace(-.7,2.7,800)
for off,col,lab in [(0.,blue,'Reference'),(.20,orange,'Shifted meter')]:
    a.plot(y,kernel(y-1.-off),color=col,label=lab)
    a.axvline(1+off,color=col,ls=':',alpha=.8)
a.set(xlabel='Reading divided by reference action',ylabel='Probability density',title='Two sharp lines, viewed with the same clock')
a.legend(fontsize=8)
for key,col,lab in [('raw',gray,'Sharp'),('blur',blue,'Smoothed'),('bound',orange,'Clock bound')]:
    b.semilogx([r['offset'] for r in curves],[r[key] for r in curves],color=col,label=lab)
b.set(title='An arbitrarily small shift separates sharp lines',xlabel='Frequency shift',ylabel='Total variation or upper bound',ylim=(-.03,1.08))
b.legend(fontsize=8,loc='center left')
finish(fig,name)
