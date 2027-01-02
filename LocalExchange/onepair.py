"""One pair of axes. Direct geometry, quantum amplitudes and a conditional search."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,differential_evolution
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.stats import binom
pi=np.pi
name='onepair'
rng=np.random.default_rng(80019)
def central(l):
    return (2*l+np.sin(2*l))/pi
def quant(r):
    return brentq(lambda t:central(t)-(1-r)/2,0,pi/2)
def balance(r):
    t=quant(r)
    return r/(1-r*r)-pi*np.sin(t)/(8*np.cos(t)**3)
r=brentq(balance,0,.99)
threshold=np.arcsin(np.sqrt(1-r*r)*np.cos(quant(r)))
z,w=roots_legendre(96)
def mass(opt,L):
    # epsilon is the separation from -n, q=b.n and phi the final transverse bearing.
    # Direct longitude quadrature with analytic integrals over tilted latitude slices.
    eps,q,phi=opt
    theta=eps-2*np.arcsin(np.sin(eps/2)*np.sqrt((1+z)/2))
    A=q*np.sin(theta)+np.sqrt(1-q*q)*np.cos(phi)*np.cos(theta)
    B=np.sqrt(1-q*q)*np.sin(phi)
    R=np.hypot(A,B)
    half=np.arccos(np.minimum(1,np.sin(L)/np.maximum(R,1e-14)))
    mid=np.arctan2(B,A)
    p=np.clip(mid-half,-pi/2,pi/2)
    v=np.clip(mid+half,-pi/2,pi/2)
    return (w/2)@((v-p+.5*(np.sin(2*v)-np.sin(2*p)))/pi)
search=[]
for d in [45.,60.,65.,np.degrees(threshold)-.1,np.degrees(threshold),70.,75.]:
    L=np.radians(d)
    res=differential_evolution(lambda x:(1+x[1])/2-mass(x,L),
                  [(1e-6,pi),(-.75,.75),(0,pi)],seed=80019,tol=1e-7,
                  atol=2e-9,popsize=9,maxiter=140)
    search.append(dict(cap=d,limit=np.degrees(threshold),best_r=r,
                       eps=np.degrees(res.x[0]),q=res.x[1],phi=np.degrees(res.x[2]),
                       conditional_gap=-res.fun))
assert abs(search[4]['conditional_gap'])<1e-5 and abs(search[4]['q']+r)<.002
def formula(eps):
    return np.sin(eps)**3/2-np.cos(eps)*(eps-np.sin(eps)*np.cos(eps))/pi
def check(eps):
    # Polar coordinates around the reported axis, integrate the conditional longitude.
    def density(u):
        c=np.cos(eps)/np.cos(u)
        return np.sin(eps-u)*central(np.arccos(min(c,1)))/2
    return quad(density,0,eps,epsabs=1e-13,epsrel=1e-12)[0]
def dot(x,y):
    return np.sum(x*y,axis=-1)
def disk(n):
    rad=np.sqrt(rng.random(n))
    phi=rng.uniform(-pi,pi,n)
    return np.column_stack([rad*np.cos(phi),rad*np.sin(phi),np.sqrt(1-rad**2)])
def design(d):
    eps=np.radians(90-d)
    p= formula(eps)
    q=(1-np.cos(eps))/4
    return dict(turn=d,epsilon=90-d,forced=p,integral=check(eps),quantum=q,
                gap=p-q,first_plus=2*q)
data=[]
trials=[]
risks=[]
n=650000
for d in [60,45,55,65]:
    row=design(d)
    data.append(row)
    eps=np.radians(90-d)
    L=np.radians(d)
    assert abs(row['integral']-row['forced'])<1e-10
    # Sample all launches, with no branch postselection. Force the final
    # answer negative whenever possible by a rotation in the x/transverse plane.
    s=np.array([np.sin(eps),0.,-np.cos(eps)])
    x=disk(n)@np.array([[-np.cos(eps),0.,-np.sin(eps)],[0.,1.,0.],s])
    t=np.arcsin(x[:,0])
    move=np.where(t>0,L,0.)
    y=x.copy()
    y[:,0]=np.sin(t-move)
    y[:,1:]*=(np.cos(t-move)/np.cos(t))[:,None]
    assert abs(dot(y,y)-1).max()<1e-9
    assert dot(x,y).min()>=np.cos(L)-1e-10
    first=x[:,2]>0
    forced=(first&(y[:,0]>0)).mean()
    # Known second state from the first sign.
    out=disk(n)
    out[:,2]*=np.where(first,1.,-1.)
    redraw=(first&(out[:,0]>0)).mean()
    # Compute amplitudes as two projector operations and sample their joint law.
    vec=np.array([np.cos((pi-eps)/2),np.sin((pi-eps)/2)],dtype=complex)
    P=np.diag([1.,0.])
    Q=np.ones((2,2))/2
    ideal=np.linalg.norm(Q@P@vec)**2
    prob=np.mean(rng.random(n)<ideal)
    assert abs(ideal-row['quantum'])<1e-14
    assert max(abs(forced-row['forced']),abs(redraw-ideal),abs(prob-ideal))<.0025
    trials.append(dict(turn=d,n=n,first=first.mean(),passive=(first&(x[:,0]>0)).mean(),
                     turn_all_possible=forced,independent=redraw,spinor=prob,exact=ideal))
    if d in [60,45]:
        N,bias,k=(240000,.0005,8520) if d==60 else (8000,.004,743)
        null=row['forced']-bias
        alt=ideal+bias
        risks.append(dict(turn=d,n=N,bias=bias,reject_at_most=k,null_lower=null,
                          alternative_upper=alt,false_reject=binom.cdf(k,N,null),
                          miss=binom.sf(k,N,alt)))
# Additional noncoplanar cases. The interval endpoints are attained by turning
# along opposite meridians toward or away from the last pole.
held=[]
N=380000
for eps,q,phi,d in [(1.5,.1,.59,61),(.7,-.3,.4,49),(2.3,.4,2.4,35),(.5,-.25,.17,52)]:
    p=rng.random(N)
    u=eps-2*np.arcsin(np.sin(eps/2)*np.sqrt(p))
    v=disk(N)[:,0]
    R=np.sqrt(1-v*v)
    x=np.column_stack((R*np.cos(u),v,R*np.sin(u)))
    b=np.array([np.cos(phi)*np.sqrt(1-q*q),np.sin(phi)*np.sqrt(1-q*q),q])
    est=(x@b>np.sin(np.radians(d))).mean()
    pred=mass([eps,q,phi],np.radians(d))
    assert abs(est-pred)<.005
    held.append(dict(eps=eps,q=q,phi=phi,cap=d,computed=pred,sampled=est))
for k,vals in [('data',data),('trials',trials),('risk',risks),('grid',search),('held',held)]:
    save(name+'-'+k,vals)
fig,(a,b)=figure(name,'One fixed pair gives a larger signal for a tighter turn limit',(11.1,4.25))
v=np.linspace(0,.95,240)
a.plot(v,np.degrees([np.arcsin(np.sqrt(1-u*u)*np.cos(quant(u))) for u in v]),color=blue)
a.scatter([r],[np.degrees(threshold)],color=orange,zorder=4)
a.annotate(f'{np.degrees(threshold):.2f}°',(r,np.degrees(threshold)),xytext=(8,4),
           textcoords='offset points')
a.set(xlabel='Tilt away from the first pole, −n · b',ylabel='Limiting testable cap (degrees)',ylim=(0,77))
for j,d in enumerate([45,55,60]):
    z=design(d)
    for idx,lab,col,key in [(0,'minimum under cap',blue,'forced'),(1,'projection',orange,'quantum')]:
        b.bar(j+(idx-.5)*.35,z[key]*100,width=.35,color=col,label=lab if j==0 else None)
b.set_xticks([0,1,2],['45°','55°','60°'])
b.set(xlabel='Turn limit, with complementary preparation tilt',ylabel='Joint positive probability (%)',ylim=(0,13))
b.legend(fontsize=8)
finish(fig,name)
print(search[4],data[0],risks)
