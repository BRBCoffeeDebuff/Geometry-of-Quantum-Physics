"""Static delay optics on the lossless two-detuning experiment."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss
pi=np.pi
a=.5;k=a*np.sqrt(2-np.sqrt(3))
b=a*a-k*k;l=2*a*k
T=2*pi/np.sqrt(3*b)
W=2*pi/T;scale=np.sqrt(3*T*l*l/4)
def arms(t):
    z=np.sin(W*t/2)**2
    return z,W/2*np.sin(W*t),W*W/2*np.cos(W*t)
def wave(t,s):
    u,d,dd=arms(t)
    return np.where((t>=0)&(t<=T),(dd+(b+1j*s*l)*u)/scale,0j)
def incoming(t):
    u,d,dd=arms(t)
    return (dd+2*k*d+(a*a+k*k)*u)/scale
sols={}
for s in [1,-1]:
    res=solve_ivp(lambda t,z:-(k+1j*a*s)*z+np.sqrt(2*k)*incoming(t),(0,T),[0j],
                  rtol=2.e-13,atol=1.e-14,dense_output=True,method='DOP853')
    assert res.success
    sols[s]=res.sol
def direct(t,s):
    u=np.clip(t,0,T)
    return np.where((t>=0)&(t<=T),incoming(u)-np.sqrt(2*k)*sols[s](u)[0],0j)
def pair(wave,t,s,r,theta):
    return abs((wave(t,s)+np.array([[1],[-1]])*np.exp(1j*theta)*wave(t-r*T,s))/2)**2
def sample(r,theta=pi/2,shift=0.,eff=1.,wave=wave,n=32):
    end=T*(1+r);mid=end/2
    stops=np.unique(np.clip([0,T,r*T,mid,mid+shift*T,end],0,end))
    u,v=leggauss(n)
    t=np.concatenate([x+(u+1)*(y-x)/2 for x,y in zip(stops,stops[1:])])
    w=np.concatenate([v*(y-x)/2 for x,y in zip(stops,stops[1:])])
    P,Q=[eff*pair(wave,t,s,r,theta) for s in [1,-1]]
    choose=np.array([t<mid+shift*T,t>=mid+shift*T])
    shared=(t>r*T)&(t<T)
    tv=.5*sum(abs(P-Q)@w)
    yes=sum((P*choose)@w)+(1-eff)/2
    no=sum((Q*~choose)@w)+(1-eff)/2
    return dict(r=r,phase=theta,shift=shift,eff=eff,low=yes,high=no,TV=tv,
                best=.5+.5*tv,first_low=P[0]@w,first_high=Q[0]@w,
                selected=sum((P*shared)@w),selected_correct=sum((P*choose*shared)@w),
                defect=max(abs(sum(P@w)-eff),abs(sum(Q@w)-eff)))
values=[]
for r in [0.,.2,1/3,.5,.8,1.,1.3]:
    for phi in [0,pi/4,pi/2]:
        val=sample(r,phi,wave=direct)
        analytic=np.sqrt(2)/pi*np.sin(pi*r)*(1+np.cos(pi*r))*abs(np.sin(phi)) if r<1 else 0.
        assert max(abs(val['TV']-analytic),val['defect'],abs(val['first_low']-val['first_high']),
                   abs((val['low']+val['high'])/2-val['best']))<1.e-8
        values.append(val)
for kw in [dict(shift=.12),dict(eff=.75),dict(shift=.6)]:
    values.append(sample(1/3,wave=direct,**kw))
save('fixed-data',values)
steps=[]
for n in [3,4,6,8,12,24,48]:
    v=sample(1/3,wave=direct,n=n)
    steps.append(dict(n=n,total=v['defect'],tv_error=abs(v['TV']-3*np.sqrt(6)/(4*pi))))
assert max(steps[-1]['total'],steps[-1]['tv_error'])<1.e-8
save('fixed-steps',steps)
curve=[sample(r) for r in np.linspace(0,1,301)]
save('fixed-series',curve)
opt=minimize_scalar(lambda r:-sample(r)['best'],bounds=(.05,.92),method='bounded',options={'xatol':1.e-12})
assert opt.success and abs(opt.x-1/3)<1.e-7
fig,(A,B)=figure('fixed','One fixed delay reveals part of the answer',size=(10.1,3.72))
for s,col,style,label in [(1,blue,'-','Low gap'),(-1,orange,'--','High gap')]:
    for u,v in [(0,1/3),(1/3,1),(1,4/3)]:
        x=np.linspace(u+1.e-8,v-1.e-8,251)
        A.plot(x,T*pair(direct,x*T,s,1/3,pi/2)[0],color=col,ls=style,label=label if u==0 else None)
A.axvline(2/3,ls=':',color=gray)
A.set(xlabel='Arrival time / pulse duration',ylabel='First-port density',ylim=(0,2.15))
A.legend(fontsize=8,ncol=2)
B.plot([r['r'] for r in curve],[r['best'] for r in curve],color=blue,label='Port and time')
B.axhline(.5,color=gray,ls='--',label='Port alone')
B.scatter([1/3],[-opt.fun],color=orange)
B.set(xlabel='Delay / pulse duration',ylabel='Probability of correct decision',ylim=(.45,.91))
B.legend(fontsize=8)
finish(fig,'fixed')
print(values[8],opt.x)
