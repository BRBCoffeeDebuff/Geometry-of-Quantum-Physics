"""Best linear score over the time and analyzer choices, with an exact upper certificate."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from scipy.linalg import expm
from scipy.optimize import minimize_scalar, minimize
name='beststop'
pi=np.pi
phi=(1+np.sqrt(5))/2
K=phi/np.sqrt(2)
t0=np.arctan(1/K)
gap=np.sqrt((13-5*np.sqrt(5))/88)
# Each entry is A+B*sqrt(5), in order of increasing degree.
coeff=[(6656,-2560),(59904,-23040),(195648,-76224),(297664,-106688),
       (211176,-51156),(52368,2004),(4475,2216)]
def certify():
    # Verify identity of polynomials of degree <=8 by nine exact evaluations.
    assert all(a>0 and (b>=0 or a*a>5*b*b) for a,b in coeff)
    def mul(x,y):return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    for w in range(9):
        h=F(3*w,2*(1+w))
        u=h*h/2*(1-h*h/2)
        q=(1-h*h/8,h*h/8)
        v=(-F(1,2)-h/4+h*h/2,F(1,2)-h/4)
        p=mul((F(13,88),F(-5,88)),mul(q,q))
        for j in range(2):
            lhs=p[j]-u*mul(v,v)[j]/2-(u*u/4 if j==0 else 0)
            rhs=(w-2)**2*sum(ab[j]*w**i for i,ab in enumerate(coeff))
            assert 4*704*64*(1+w)**8*lhs==rhs
def observable(n,a):
    i=np.arange(n+1); p=i/n
    g=np.sqrt(a*(1-a))
    l=np.diag(g*np.sqrt(i[1:]*(n+1-i[1:]))/n,1)
    return np.diag(a+(1-2*a)*p)+l+l.T
def maximum(n,t,a):
    h=observable(n,a)
    if t>=pi/2 or a**n>=np.cos(t)**2:return 1.
    pen=np.zeros_like(h);pen[0,0]=1
    def dual(s):
        return np.linalg.eigvalsh(h+s*pen)[-1]-s*np.cos(t)**2
    return minimize_scalar(dual,bounds=(0,2+2/np.tan(t)),method='bounded',
                     options={'xatol':1.e-11}).fun
def candidate(t,a):
    s=np.sin(t);c=np.cos(t)
    u=np.array([c,s])
    v=np.array([c,s/np.sqrt(2),s/np.sqrt(2)])
    A=np.array([[0,-1],[1,0.]])
    B=np.array([[0,-1,-1],[1,0,0],[1,0,0]])/np.sqrt(2)
    assert max(np.linalg.norm(expm(t*A)[:,0]-u),np.linalg.norm(expm(t*B)[:,0]-v))<1.e-10
    return u@observable(1,a)@u,v@observable(2,a)@v
def opt(t):
    f=lambda a: maximum(1,t,a)-maximum(2,t,a)
    z=minimize_scalar(lambda a:-f(a),bounds=(0,np.cos(t)**2),method='bounded',
                      options={'xatol':1.e-10})
    return z.x,-z.fun
def comparison(t,angle):
    s,c=np.sin(t),np.cos(t)
    x,y=np.cos(angle),np.sin(angle)
    return np.hypot(.5*s*s*x*x,s*c-s*x*(c+s*y)/np.sqrt(2))
def run():
    certify()
    a0=(1-np.sin(t0)**2/(4*gap))/2
    S,Q=candidate(t0,a0)
    assert abs(S-Q-gap)<1.e-11
    tests=[]
    for t,a in [(t0,a0),(pi/4,.07667560922738126),(pi/4,.5),(.37,.15),(1.1,.06),(pi/2,.2)]:
        for n in [1,2,3,9,26]:
            v=maximum(n,t,a)
            if t==t0:
                assert v<=(S if n==1 else Q)+1.e-8
                if n<=2:assert abs(v-(S if n==1 else Q))<1.e-8
            tests.append(dict(time=t,source_fraction=a,n=n,mean_upper=v))
    save(name+'-trials',tests)
    times=np.linspace(.01,pi/2-.01,101)
    rows=[]
    for t in times:
        a,b=opt(t)
        trial=np.arctan(K*np.tan(t))
        rows.append(dict(time=t,tilt=a,numeric=b,certificate=comparison(t,trial),
                fixed_angle_attempt=comparison(t,pi/4),balanced=maximum(1,t,.5)-maximum(2,t,.5)))
        assert b<=rows[-1]['certificate']+1.e-8 and rows[-1]['certificate']<=gap+1.e-9
    save(name+'-data',rows)
    z=minimize(lambda x:maximum(2,*x)-maximum(1,*x),[.8,.1],method='Nelder-Mead',
            bounds=[(.01,1.55),(.001,.995)],options={'xatol':1.e-10,'fatol':1.e-13})
    assert z.success and abs(z.fun+gap)<1.e-8
    save(name+'-check',[dict(time=t0,source_fraction=a0,single=S,pair=Q,gap=gap,
                numeric_time=z.x[0],numeric_tilt=z.x[1],numeric_gap=-z.fun)])
    fig,(u,v)=figure(name,'The best one-output comparison stops a little before halfway',(10.5,4.05))
    u.plot(times*2/pi,[r['certificate'] for r in rows],color=gray,ls='--',label='Proof ceiling')
    u.plot(times*2/pi,[r['numeric'] for r in rows],color=blue,label='Optimized splitter')
    u.plot(times*2/pi,[r['balanced'] for r in rows],color=green,label='Balanced')
    u.scatter([t0*2/pi],[gap],color=orange,zorder=5)
    u.set(title='Single minus multiple maxima',xlabel='Fraction of the fastest full transfer time',
            ylabel='Largest separation',ylim=(-.005,.19))
    u.legend(loc='upper center',fontsize=8,ncol=2)
    p=np.linspace(0,1,151)
    for n,col,label in [(1,blue,'Single'),(2,orange,'Multiple')]:
        v.plot(p,[maximum(n,t0,a) for a in p],color=col,label=label)
    v.plot([a0,a0],[S,Q],color=green,lw=3,label='Best gap')
    v.set(title='One port at the optimal time',xlabel='Source transmission into this port',ylabel='Maximum measured fraction',ylim=(.36,1.13))
    v.legend(loc='upper center',fontsize=8,ncol=3)
    finish(fig,name)
if __name__=='__main__':run()
