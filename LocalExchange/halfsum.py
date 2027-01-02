"""An all-angle copy of the pair fringe and a four-connection order test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
name='halfsum'
rng=np.random.default_rng(77015)
threshold=.8-.48/np.sqrt(2)
def direct(phi,eta):
    # In the two-particle sector labelled by first-exit count 0,1,2.
    gen=np.diag(np.sqrt([2,2]),1)
    U=expm((gen.T-gen)*np.pi/4)
    state=np.stack([np.exp(2j*phi),np.zeros_like(phi),np.ones_like(phi)])/np.sqrt(2)
    return 1-(1-eta)**np.arange(3)@abs(U@state)**2
def quant(phi,eta):
    return eta-.5*eta**2*np.cos(phi)**2
# The independent hidden offset distribution is sampled either by direct integration
# on a uniform angle grid or by inversion from independent uniform draws.
def threshold_pair(phi,u,w):
    out=[]
    for t in phi:
        r=.48*np.cos(t-u)
        out.append(.5*((.8+r>threshold)@w+(.8-r>threshold)@w))
    return np.array(out)
def model(phi,e,d,f):
    one=np.mean(np.array([.8,1.6])/2>threshold)
    return d+(1-d)*(e**2*f+2*e*(1-e)*one)
def direct_switch(eta):
    return np.array([0,.5,.5,1])*(1-(1-eta)**2)
def hidden_switch(eta):
    x=np.array([1.44,.16,.8,0,1.6,0,0])
    y=np.array([.16,1.44,0,.8,0,1.6,0])
    w=np.r_[[eta**2/2]*2,[eta*(1-eta)/2]*4,(1-eta)**2]
    return (np.array([0*x,x,y,x+y])>threshold)@w
grid=[]
phi=np.linspace(0,2*np.pi,721)
for n in [64,256,1024,4096,16384]:
    u=((np.arange(n)+.5)/n-.5)*np.pi/2
    w=np.cos(2*u)
    f=threshold_pair(phi,u,w/w.sum())
    for e,d in [(1.,0),(.8,.01),(.92,.01)]:
        truth=quant(phi,e)
        raw=direct(phi,e)
        measured=d+(1-d)*raw
        hidden=model(phi,e,d,f)
        grid.append(dict(steps=n,phases=len(phi),eta=e,dark=d,field_max_error=max(abs(hidden-measured)),
                         number_error=max(abs(truth-raw)),switch_error=max(abs(direct_switch(e)-hidden_switch(e)))))
        assert grid[-1]['number_error']<1e-8 and grid[-1]['switch_error']<1e-8
    assert n<16384 or max(x['field_max_error'] for x in grid[-3:])<.0005
save(name+'-grid',grid)
draw=np.arcsin(2*rng.random(131072)-1)/2
samples=[]
for n in [1024,8192,131072]:
    ang=2*np.pi*np.arange(73)/73
    v=threshold_pair(ang,draw[:n],np.ones(n)/n)
    samples.append(dict(draws=n,angles=len(ang),max_error=max(abs(v-quant(ang,1))),
                        rms=np.mean((v-quant(ang,1))**2)**.5))
save(name+'-samples',samples)
profile=[]
for i,t in enumerate(phi):
    profile.append(dict(degrees=np.rad2deg(t),quantum=direct(phi,1.)[i],fixed_brightness=f[i],
                        old_threshold=np.mean([.8+.48*np.cos(t+s)>.6 for s in [0,np.pi]]),
                        lossy=quant(phi,.8)[i],lossy_mimic=model(phi,.8,0,f)[i]))
save(name+'-fringe',profile)
def click(s,d=0):
    return d+(1-d)*s
def score(r):
    return .5+(r[...,0]+r[...,1]-r[...,2]-r[...,3])/4
def photons(s,b,h,d=0):
    return click(np.array([s,s,1-(1-b)**2,1-(1-h)**2]),d)
rows=[]
def case(label,r):
    rows.append(dict(case=label,left=r[0],right=r[1],total=r[2],dimmed=r[3],success=score(r)))
for e in [.6,.8,.9,1.]:
    case('matched %.2f'%e,photons(e,e,e/2))
case('proposed with dark',photons(.92,.94,.48,.01))
# The ideal copy at complementary bright settings always sends both above threshold.
case('fixed threshold copy, ideal',np.array([1.,1.,1.,float(.8>threshold)]))
case('gain error, classical threshold',np.array([1.,1.,1.,float(.98>=1.)]))
case('response turns down',np.array([1.,1.,0.,1.]))
save(name+'-data',rows)
cal=[]
# A classical pulse crossing a hard threshold at 1. Check common and mismatched settings.
for s,b,h in [(1,1,.5),(.92,.94,.48),(1,1,.49),(1,.99,.5)]:
    x,y=np.meshgrid(np.linspace(0,2.5,501),np.linspace(0,2.5,501))
    z=np.stack([s*x,s*y,b*(x+y),h*(x+y)],axis=-1)
    for label,v in [('threshold',(z>=1).astype(float)),('Poisson',-np.expm1(-z)),('linear cap',np.minimum(z,1.))]:
        p=score(v)
        j=np.unravel_index(np.argmax(p),p.shape)
        cal.append(dict(single=s,total=b,dim=h,reader=label,x=x[j],y=y[j],peak=p[j]))
        if b>=s and 2*h>=s:
            assert p.max()<=.5+1e-13
save(name+'-checks',cal)
N=30000
p0=.5+.004
p1=.99*rows[4]['success']-.004
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
trials=[]
for label,p in [('null with allowance',p0),('full contrast',rows[4]['success']),
                ('controlled floor',p1),('matched .8',rows[1]['success'])]:
    toss=rng.binomial(N,p,100000)
    trials.append(dict(case=label,p=p,N=N,cut=cut,false_or_power=binom.sf(cut-1,N,p),
                  miss=binom.cdf(cut-1,N,p),sim_reject=np.mean(toss>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Every phase agrees. One dimmed connection changes the prediction.',(11.55,4.15))
a.plot(np.rad2deg(phi),direct(phi,1.),color=blue,lw=2.5,label='Shared pair')
a.plot(np.rad2deg(phi[::30]),f[::30],'o',ms=5,color=orange,mfc='none',label='Wave with threshold')
a.set(xticks=[0,90,180,270,360],xlabel='Phase shift in degrees',ylabel='Chance of a click',
      title='One exit of a balanced mixer',ylim=(.42,1.16))
a.legend(loc='upper center',ncol=2,fontsize=8)
j=np.arange(4)
for i,dx,c,l in [(3,-.18,blue,'Shared pair'),(5,.18,orange,'Wave with threshold')]:
    b.bar(j+dx,[rows[i][k] for k in ['left','right','total','dimmed']],width=.36,color=c,label=l)
b.set(xticks=j,xticklabels=['First exit','Other exit','Total','Half total'],ylabel='Chance of a click',
      ylim=(0,1.25),title='At 90° with ideal detection')
b.legend(loc='upper center',ncol=2,fontsize=8)
finish(fig,name)
