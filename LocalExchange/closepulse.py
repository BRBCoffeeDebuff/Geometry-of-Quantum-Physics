"""Fixed action, finite band. Exact samples and one optical mixture identity."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.special import roots_legendre,roots_hermitenorm
from scipy.integrate import quad
from math import pi
name='closepulse'
rng=np.random.default_rng(79001)
def rect(x):return np.sinc(x/pi)
def outer(u):return np.outer(u,u.conj())
def report(k,tag,x,expected):
    # k is the complex amplitude overlap from independent spectral quadrature.
    n=abs(k)
    s=np.sqrt(max(0,1-n*n))
    if x==0:k=1;s=0
    U=outer(np.array([1,0],complex))
    V=outer(np.array([k,s],complex))
    w,Z=np.linalg.eigh(U-V)
    minus=outer(Z[:,0])
    plus=outer(Z[:,1])
    err=np.linalg.norm(U-V+s*(minus-plus),ord=2)/(1+s)
    probs=np.real([np.trace(plus@m) for m in [U,V,plus,minus]])
    balance=abs(probs[0]-probs[1]+s*(probs[3]-probs[2]))/(1+s)
    assert abs(w[1]-expected)<1e-9 and max(err,balance)<1e-9
    # No pair of normalized auxiliaries can erase the following remaining eigenvalue.
    short=s/2
    rest=np.linalg.eigvalsh((U-V+short*(minus-plus))/(1+short))[-1]
    assert abs(rest-(s-short)/(1+short))<1e-10
    return dict(profile=tag,argument=x,overlap=n,distance=expected,by_matrix=w[1],
                quantum_best=(1+w[1])/2,mix=s/(1+s),residual=err,event_gap=balance,
                half_ratio_remaining=rest,unrestricted_best=1. if x else .5)
rows=[]
for order in [12,24,96]:
    t,w=roots_legendre(order)
    for x in np.r_[0,np.geomspace(1e-4,pi,121),.004,4.5]:
        k=(w@np.exp(-1j*t*x)/2)*np.exp(1j*.73)
        e=np.sqrt(max(0,1-rect(x)**2))
        if order==12 and abs(abs(k)-abs(rect(x)))>1e-10:raise AssertionError('quadrature')
        rows.append(dict(order=order,**report(k,'rectangular',float(x),e)))
    t,w=roots_hermitenorm(order)
    x=.04 # 4 ps * 1/(100 ps)
    k=(w@np.exp(-1j*t*x))/np.sqrt(2*pi)
    rows.append(dict(order=order,**report(k,'Gaussian',x,np.sqrt(-np.expm1(-x*x)))))
save(name+'-data',rows)

B=.001 # rad/ps
W=2100
n=20000
phase=np.exp(1j*rng.uniform(0,2*pi,n))
actions=10.**rng.uniform(-3,0,n)
t,w=roots_legendre(48)
def samples(d):
    # Direct band integral, no inversion formula used to generate the field.
    a=np.exp(1j*B*np.outer(d,t))@(w/2)
    return abs(np.sqrt(B*actions/pi)*phase*a)**2
def read(early,late):
    ratio=late/(early+late)
    lo=np.zeros(len(early));hi=lo+W
    for j in range(53):
        mid=(lo+hi)/2
        left=rect(B*mid)**2
        right=rect(B*(W-mid))**2
        flag=ratio>right/(left+right)
        lo=np.where(flag,mid,lo)
        hi=np.where(flag,hi,mid)
    return (lo+hi)/2
def compare(tag,times,truth,offset):
    left=samples(-times);right=samples(W-times)
    scale=B*actions/pi
    if tag=='entire_interval':
        control=actions*rect(B*times)**2*B/pi
        assert max(abs(left-control))<1e-15
    for level in [0,1e-6,1e-5,1e-4,1e-3,.01]:
        if level:
            # Bounded multiplicative errors on the two observations.
            a=left*(1+rng.uniform(-level,level,n))
            b=right*(1+rng.uniform(-level,level,n))
        else:a,b=left,right
        recovered=read(a,b)
        err=abs(times-recovered)
        predicted=(a+b)/(rect(B*recovered)**2+rect(B*(W-recovered))**2)*pi/B
        rel=abs(predicted/actions-1)
        def dist(z):return abs((z+1.25)%2.5-1.25)
        base=recovered-55-1.25
        wrong=(dist(base-4)<dist(base-offset))!=truth
        if not level:
            assert max(err)<.001 and max(rel)<1e-10
            if tag!='entire_interval':assert not wrong.any()
        trials.append(dict(case=tag,n=n,relative_error=level,median_ps=np.median(err),
                           max_ps=max(err),max_action_error=max(rel),min_signal_fraction=np.min(np.minimum(left,right)/scale),
                           label_errors=np.sum(wrong) if tag!='entire_interval' else 'na'))
trials=[]
compare('entire_interval',np.linspace(0,W,n),np.zeros(n,bool),0)
for i,e in enumerate('13 15 17 24 25 28 34 37 48 78'.split()):
    bits=rng.random(n)<.5
    # Cover the entire peak family in 78Z including the edges of every bump.
    t0=rng.integers(0,100,n)*10+55+1000*int(e in ('13','28'))
    original=t0+rng.integers(-16,16,n)*2.5+1.25+rng.uniform(-.025,.025,n)
    times=original+np.where(bits,4,.4*i)
    assert min(times)>=0 and max(times)<=W
    compare(e,times,bits,.4*i)
assert sum(int(r['label_errors']) for r in trials if r['relative_error']==.01 and r['case']!='entire_interval')>0
save(name+'-trials',trials)
controls=[]
for x in [1e-4,.004,.04,.3]:
    # Phase blind continuous threshold on normalized intensity at a single fixed time.
    gap=1-rect(x)**2
    s=np.sqrt(gap)
    for steepness in [1,1e3,1e6,1e10]:
        controls.append(dict(argument=x,intensity_gap=gap,slope_factor=steepness,
             smooth_difference=np.tanh(steepness*gap/2),ray_distance=s,
             mixture_reader1=1/(1+s),mixture_reader2=-1/(1+s),mixture_pooled=0))
save(name+'-controls',controls)
widths=[.05,.5,1.,2.1,4.,10.]
save(name+'-gate',[dict(length_ns=L,action_fraction_centered=quad(lambda t:rect(t)**2,-L/2,L/2)[0]/pi)
                   for L in widths])
fig,(a,b)=figure(name,'What does a small change in a pulse mean for a detector?',(11.6,4.2))
ts=np.linspace(-.5,2.6,501)
for shift,c in [(.55,blue),(1.4,orange)]:
    a.plot(ts,rect(ts-shift)**2,color=c,lw=2,label=f'Arrival at {shift:.2f} ns')
    a.plot([0,2.1],rect(np.array([0,2.1])-shift)**2,'o',ms=7,color=c)
for x in [0,2.1]:a.axvline(x,ls=':',color=gray,lw=1)
a.set(xlabel='Time (ns)',ylabel='Intensity relative to peak',title='Two intensity readings locate the peak',ylim=(-.01,1.09))
a.legend(fontsize=9,loc='lower center')
a.set_xlim(-.48,2.58)
xs=np.geomspace(1e-4,pi,300)
b.semilogx(xs,np.ones(len(xs)),color=orange,label='Exact field reader',lw=2)
b.semilogx(xs,(1+np.sqrt(1-rect(xs)**2))/2,color=blue,label='One photon, best measurement',lw=2)
b.semilogx(xs,(1+np.tanh(1e6*(1-rect(xs)**2)/2))/2,ls='--',color=green,label='Steep smooth response',lw=2)
b.set(title='Which of two known times?',ylabel='Success probability',xlabel='Angular half-bandwidth × delay',ylim=(.475,1.03))
b.legend(fontsize=8.5,loc='center right')
finish(fig,name)
