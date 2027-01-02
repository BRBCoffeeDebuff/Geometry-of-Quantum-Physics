"""65B. Price the width of a modular date receiver using its integer histogram."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eig_banded
from itertools import combinations

pi=np.pi
rng=np.random.default_rng(65002)
ntrials=200000


def predicted(n):
    r=n**(-.5)
    return (n*n-1)/48*(1+2*r)/(2+2*r)


def performance(v,n):
    m=np.arange(len(v))-len(v)//2
    p=np.sum(v[m%n==0]**2)
    q=np.sum(np.convolve(v,np.ones(n)/n)**2)
    var=(v*v)@(m*m)-((v*v)@m)**2
    return p,q,var


def analyze(n,width,kind,tail=10):
    b=int(np.ceil(max(2*n,width*tail)))
    m=np.arange(-b,b+1)
    r=1/np.sqrt(n)
    penalty=predicted(n)/width**4
    if kind=='free':
        # Direct finite section for maximizing the two scores minus penalty*m^2.
        a=np.zeros((n,len(m)))
        a[0]=(m%n==0)+1./n-penalty*m*m
        for d in range(1,n):
            a[d,:-d]=(n-d)/(n*n)
        val,u=eig_banded(a,lower=True,select='i',select_range=(2*b,2*b))
        v=abs(u[:,0])
    else:
        v=np.exp(-.25*(m/width)**2)
        if kind=='dial':
            v*=(m%n==0)+r
    v=v/np.linalg.norm(v)
    p,q,var=performance(v,n)
    if kind=='free':
        assert abs(p+q-penalty*var-val[0])<1.e-8
    loss=1+r-p-q
    return dict(dates=n,kind=kind,parameter=width,tail=tail,
                std=np.sqrt(var),p=p,q=q,loss=loss,product=loss*var,
                predicted=predicted(n),ratio=loss*var/predicted(n)),v


def experiment(v,n,phase_only=False):
    length=2*n
    theta=2*pi*np.arange(length)/length
    # Every date j has the same integer report m-j noise, even in a pair test.
    shifts=np.column_stack([np.pad(v,(j,n-1-j)) for j in range(n)])
    forward=shifts[:,None,:]*np.exp(1j*theta[:,None]*np.arange(n))/np.sqrt(length)
    frame=forward.reshape(-1,n)
    assert abs(frame.conj().T@frame-np.eye(n)).max()<1.e-10
    for j in range(n):
        observed=(abs(forward[:,:,j])**2).sum(axis=1)
        assert abs(observed[j:j+len(v)]-v**2).max()<1.e-12
    if phase_only:
        forward=np.exp(1j*theta[:,None]*np.arange(n))[None,:,:]/np.sqrt(length)
    cases=[]
    for i,j in combinations(range(n),2):
        for k in range(4):
            phi=k*pi/2
            wave=(forward[:,:,i]+np.exp(1j*phi)*forward[:,:,j])/np.sqrt(2)
            prob=(abs(wave)**2).sum(axis=0)
            score=1/n+2*(1-1/n)*np.cos(phi+(j-i)*theta)
            cases.append((prob,score))
    hits=rng.multinomial(ntrials,np.ones(len(cases))/len(cases))
    expected=np.mean([p@s for p,s in cases])
    simulated=sum(rng.multinomial(c,p)@s for c,(p,s) in zip(hits,cases))/ntrials
    return expected,simulated


rows=[]
for n in [2,3,4,5,8]:
    for width in [1,2,4,8,16,32,64]:
        for method in ['plain','dial','free']:
            row,_=analyze(n,width,method)
            rows.append(row)
            if width==64 and method!='plain':
                assert abs(row['ratio']-1)<.01
save('dialwidth-data',rows)
grid=[]
for m in ['dial','free']:
    for a in [3,4,6,8,10]:
        row,_=analyze(4,32,m,a)
        grid.append(row)
save('dialwidth-tail',grid)
trials=[]
row,v=analyze(4,2,'dial')
for key in ['same','pair_switch']:
    # A control secretly swaps in a perfect phase analyzer on the pair trials.
    switch=key=='pair_switch'
    expected,obs=experiment(v,4,phase_only=switch)
    assert abs(expected-(1 if switch else row['q']))<1.e-10
    trials.append(dict(rule=key,histogram_ceiling=row['q'],phase=expected,
                       observed=obs,reject=int(obs>row['q']+.03)))
save('dialwidth-trials',trials)
fig,(a,b)=figure('dialwidth','A good dial spreads the date over many cycles')
for width,color in [(2,orange),(6,blue)]:
    _,v=analyze(4,width,'dial')
    x=np.arange(len(v))-len(v)//2
    a.vlines(x,0,v**2,color=color,linewidth=2,label=f'Width {width}')
    a.scatter(x,v**2,color=color,s=8)
a.set(xlabel='Timestamp error in slots',ylabel='Probability',xlim=(-16.5,16.5))
a.legend(fontsize=8)
for m,c,k in [('plain',gray,'Smooth histogram'),('dial',blue,'Modulated histogram'),('free',green,'Optimized')]:
    z=[r for r in rows if r['dates']==4 and r['kind']==m]
    b.plot([i['std'] for i in z],[i['loss'] for i in z],marker='o',fillstyle='none',color=c,label=k)
x=np.geomspace(.85,64,200)
b.plot(x,predicted(4)/x**2,'--',color=orange,label='Sharp large-width law')
b.set(xscale='log',yscale='log',xlabel='Timestamp standard deviation in slots',ylabel='Shortfall in one window')
b.legend(fontsize=8)
finish(fig,'dialwidth')
