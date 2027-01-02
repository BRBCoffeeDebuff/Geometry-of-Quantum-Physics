"""Triples in a finite band. The cable and drive are generated independently."""
from common import np,save,figure,finish,blue,green,gray,orange
name='threecalibrations'
rng=np.random.default_rng(8407)
p,q=np.log(2.),np.log(3.)
r=q-p
A=np.log(8/3)
y=(p+A-r)/2
center=[]
while True:
    y=(y+r)%p
    center.append(y)
    if y>A-r: break
else:
    raise ValueError
width=min(min(abs(t-(A-r)),abs(t-p),abs(t)) for t in center)*.35
def bump(t):
    v=np.zeros_like(t)
    for a in center:
        d=((t-a+p/2)%p-p/2)/width
        v+=np.maximum(0.,1-d*d)**3
    return v
def short(t):
    return bump(np.where(t<=A+p,t,t-q))
def H(t,which):
    amp,phase=0.,.37*np.exp(t)+np.pi/4
    if which=='short': amp=.2*short(t)
    if which=='phase': phase+=.55*np.exp(t)*np.sin(2*np.pi*t/p)
    if which=='grid': amp=.2*np.sin(2*np.pi*64*t/q)*np.sin(2*np.pi*64*(t-p)/q)
    if which=='almost': amp=.2*np.sin(2*np.pi*53*t/p)
    return np.exp(t/2+amp+1j*phase)

def compare(t,which):
    h=H(t+np.array([0.,p,q])[:,None],which)
    # A common unknown reciprocal line at all physical frequencies.
    w=t+np.array([0.,p,q])[:,None]
    g=(.70+.16*np.cos(3*w))*np.exp(1j*(np.exp(w)*.5+.21*np.sin(w)))
    c={0:.45}
    for j in [1,2]:
        c[j]=.10*np.exp(1j*rng.uniform(-np.pi,np.pi,len(t)))
        c[-j]=c[j].conjugate()
    def f(a,b):
        v,hv=g[abs(b)-1],h[abs(b)-1]
        if b<0:
            v,hv=v.conjugate(),hv.conjugate()
        return g[a-1]*v*c[a-b]*h[a-1]/hv
    y=f(2,1)/f(1,2)
    z=f(3,1)/f(1,3)
    adj=f(3,2)/f(2,3)/y
    P=f(1,-1)*f(3,1).conjugate()*f(3,2)*f(1,2)*f(2,2).conjugate()
    v=np.array([np.log(abs(y)/2),np.log(abs(z)/3),np.angle(adj),np.angle(-1j*P)])
    check=np.array([2*np.log(abs(h[1]/h[0])/np.sqrt(2)),2*np.log(abs(h[2]/h[0])/np.sqrt(3)),
               np.angle((h[2]*h[0]/h[1]**2)**2),np.angle(-1j*(h[0]**2/h[1])**2)])
    assert abs(np.exp(1j*(check-v))-1).max()<1e-9 and abs(check[:2]-v[:2]).max()<1e-9
    return v
data=[]
for M in [64,255,4096,32768]:
    for b in (8.,9.):
        t=np.linspace(0,np.log(b/3),M+1)
        for key in ['true','short','phase','grid','almost']:
            v=abs(compare(t,key))
            a=v.max(axis=1)
            if key=='true' or (key=='short' and b==8) or (key=='grid' and b==9 and M==64):
                assert max(a)<1e-9
            if key=='almost': assert max(a)<.01
            i,j=np.unravel_index(v.argmax(),v.shape)
            data.append(dict(model=key,ratio=b,intervals=M,double=a[0],triple=a[1],
                     adj=a[2],five=a[3],largest_at=np.exp(t[j]),criterion=i+1))
save(name+'-data',data)
peak=[]
for n in (1,2,5,12,41,53,306,665,15601):
    z=4*.2*abs(np.sin(np.pi*n*q/p))
    peak.append(dict(cycles=n,double=0.,triple=z,maximum_log_departure=.2,
                     slope=2*np.pi*n*.2/p,pass01=int(z<.01)))
save(name+'-near',peak)
save(name+'-cuts',[dict(center=w,width=width,first_hole=A-r,last_hole=p) for w in center])
trials=[]
idx=next(z for z in data if z['ratio']==9. and z['intervals']==4096 and z['model']=='short')
witness=idx['largest_at']
for key in ('true','short','grid','almost'):
    err=compare(np.array([np.log(witness)]),key)[0,0]
    trials.append(dict(model=key,x=witness,double=err,lower=err-.01,upper=err+.01,
                            excludes=int(abs(err)>.02)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A perfect imitation on a short band',(10.45,4.15))
t=np.linspace(0,2*q,10001)
a.plot(np.exp(t),abs(H(t,'short'))*np.exp(-t/2),color=orange,lw=1.9)
a.axvline(8,color=gray,ls=':')
a.set(xlabel='Frequency / lowest frequency',ylabel='Magnitude / square root',title='Hidden change of scale',xlim=(1,9))
t=np.linspace(0,q,8011)
f=compare(t,'short')
b.plot(np.exp(t),f[0],color=blue,lw=2)
b.axvspan(1,8/3,color=green,alpha=.10)
b.axvline(8/3,color=gray,ls=':')
b.set(title='Reversed ratio for the first two tones',xlabel='Lowest tone in the triple',
      ylabel='Log ratio error',xlim=(1,3))
b.text(1.08,.26,'All triples within 8 : 1 pass',color=green)
finish(fig,name)
print(center,width,idx)
