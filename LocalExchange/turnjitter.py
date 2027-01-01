"""Fixed and randomized pulse timing. Test with measured Pauli products."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from itertools import combinations
from collections import Counter

name='turnjitter'
rng=np.random.default_rng(75005)
pi=np.pi
G=np.array([[0.,-.5],[.5,0.]])
A=np.kron(G,np.eye(2))
B=np.kron(np.eye(2),G)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
P=(np.eye(4)+np.kron(X,Z))/2
state=np.array([1.,0.,0.,1.])/np.sqrt(2)


def endpoints(h):
    lo=(h-np.sin(h))/(2*pi)
    hi=lo+(pi-h)*(1-np.cos(h))/(2*pi)
    f=(1-np.cos(h))/2
    return lo,hi,f,f+(pi-h)*np.sin(h)/2


def interval(m):
    if m<=1.e-13:
        return 0.,0.,0.,0.
    if m>=.5-1.e-13:
        return pi,pi,1.,1.
    h=brentq(lambda x:endpoints(x)[0]-m,0.,pi)
    d=brentq(lambda x:endpoints(x)[1]-m,0.,pi)
    return d,h,endpoints(h)[2],endpoints(d)[3]


def construct(m,w):
    d,h,lo,hi=interval(m)
    k=d+w*(h-d)
    if w==0:
        u=k
    elif w==1 or k==pi:
        u=0.
    else:
        rem=(m-endpoints(k)[0])*pi/(pi-k)
        u=np.arccos(np.clip(1-2*rem,-1,1))
    # Ascend to u, track for pi-k, then finish rising to k and catch up.
    return [(0.,0.),(u,0.),(u+pi-k,pi-k),(pi,pi-k),(pi,pi)]


def meter(points):
    total=np.zeros(3)
    for (a,b),(p,q) in zip(points,points[1:]):
        if abs(p-a)<1.e-14:
            continue

        def read(t):
            x=a+(p-a)*t
            y=b+(q-b)*t
            s=expm(x*A+y*B)@state
            # Unequal, positive XZ product, and absolute A current per radian.
            return (p-a)*np.array([s[1]**2+s[2]**2,s@P@s,
                                   abs(s[0]*s[2])+abs(s[1]*s[3])])
        value,err=quad_vec(read,0.,1.,epsabs=1.e-11,epsrel=1.e-11)
        total+=value
    return total/[pi,pi,1.]


data=[]
for m in [0.,.001,.01,.05,.10,.20,.30,.40,.49,.50]:
    d,h,lo,hi=interval(m)
    for w in [0.,.25,.50,.75,1.]:
        x,y,f=meter(construct(m,w))
        assert abs(x-m)<1.e-7 and abs(y-.5-f/pi)<1.e-7
        assert lo-1.e-7<=f<=hi+1.e-7
        if w==0 or w==1:
            assert abs(f-(lo if w else hi))<1.e-7
        data.append(dict(M=m,blend=w,lower_peak=h,upper_peak=d,meas_M=x,positive=y,
                         changes=f,lower=lo,upper=hi,jitter_floor=2*m))
save(name+'-data',data)

# Every ordering of n small A and n small B segments. Integrate each edge
# exactly from the two endpoint phases, cache identical histograms.
grid=[]
for n in (3,5,7,9,10):
    h=pi/n
    cache={}
    least=np.inf
    max_m=0.
    count=0
    leads=0
    for hits in combinations(range(2*n),n):
        edges=[i-(t-i) for i,t in enumerate(hits)]
        key=tuple(sorted(Counter(edges).items()))
        count+=1
        leads+=min(edges)>=0 and max(edges)<=n
        if key not in cache:
            m=f=0.
            for i,k in key:
                x=i*h
                m+=k*(h-np.sin(x+h)+np.sin(x))/(2*pi)
                f+=k*abs(np.cos(x)-np.cos(x+h))/2
            _,_,lo,hi=interval(m)
            assert lo-1.e-8<=f<=hi+1.e-8
            cache[key]=1
            least=min(least,f-lo,hi-f)
            max_m=max(max_m,m)
    grid.append(dict(steps=n,words=count,histograms=len(cache),max_m=max_m,
                     min_slack=least,always_leads=leads))
save(name+'-grid',grid)

random=[]
for k in range(24):
    t=np.column_stack([np.r_[0.,np.sort(rng.random(4)),1.] for _ in range(2)])*pi
    x,y,f=meter(t)
    d,h,lo,hi=interval(x)
    assert lo-1.e-7<=f<=hi+1.e-7
    random.append(dict(id=k,m=x,plus=y,F=f,lower=lo,upper=hi,
                       one_sign=(np.all(t[:,0]>=t[:,1]) or np.all(t[:,0]<=t[:,1]))))
save(name+'-holdout',random)
# Opposite signs of lag in the two halves, with identical M to the primary example.
k=interval(.05)[1]
assert k<pi/2
rev=meter([(0.,0.),(k,0.),(k,k),(k,2*k),(2*k,2*k),(pi,pi)])
assert abs(rev[0]-.10)<1.e-8 and abs(rev[1]-.5)<1.e-8

# Invert the same continuous lower curve once per observed count.
m=.1
n=8192
delta=.01+np.sqrt(np.log(2000)/(2*n))
p_fixed=meter(construct(.10,1.))[1]
p_alt=.8*meter([(0.,0.),(pi,pi)])[1]+.2*meter([(0.,0.),(pi,0.),(pi,pi)])[1]
trials=[]
for label,x,y in [('fixed',m,p_fixed),('fixed adverse',m+.01,p_fixed-.01),
                  ('mixture',m,p_alt),('mixture adverse',m-.01,p_alt+.01),
                  ('lead reversal',rev[0],rev[1])]:
    a,b=rng.binomial(n,[x,y],size=(20000,2)).T
    counts,inds=np.unique(a,return_inverse=True)
    lim=np.array([.5+interval(max(0.,u/n-delta))[2]/pi for u in counts])
    threshold=lim[inds]-delta
    trials.append(dict(law=label,M=x,plus=y,n=n,mean_M=a.mean()/n,mean_plus=b.mean()/n,
                       bias_sampling=delta,threshold=threshold.mean(),
                       reject=(b/n<threshold).sum(),repeats=len(b)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Two analyzer settings test whether the same delay repeats',(11.5,4.3))
for pts,title,col in [(construct(.1,1.),'Fixed pulse',blue),([(0.,0.),(pi,pi)],'80% together',green),
                      ([(0.,0.),(pi,0.),(pi,pi)],'20% apart',orange)]:
    v=np.array(pts)/pi
    a.plot(v[:,0],(v[:,0]-v[:,1]),lw=2.4,label=title,color=col)
a.set(xlabel='Alice’s angle / π',ylabel='Lead over Bob / π',xlim=(-.02,1.02),ylim=(-.04,1.04),
      title='Same 10% disagreement')
a.legend(loc='upper left',fontsize=8.5)
x=np.linspace(0,.5,501)
lo,hi=np.array([interval(m)[2:] for m in x]).T/pi+.5
b.fill_between(x,.5+2*x/pi,lo,color='#fbe0c6',label='Needs variable schedules')
b.fill_between(x,lo,hi,color='#c8e2f6',label='Fixed schedule possible')
b.plot(x,lo,color=blue,lw=1.5)
b.plot(x,.5+2*x/pi,color=orange,lw=1.5)
b.scatter([.1,.1],[p_fixed,p_alt],color=[blue,orange],zorder=4)
b.set(xlim=(0,.5),ylim=(.48,.945),xlabel='Unequal Z,Z readings',ylabel='Positive X,Z product',
      title='Provided Alice never trails')
b.legend(fontsize=8,loc='upper left')
finish(fig,name)
