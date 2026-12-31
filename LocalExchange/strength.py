"""Bounds from conserved generator moments. Do not optimize over time for the lower bound."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import minimize,brentq
from pathlib import Path
import csv
rng=np.random.default_rng(620507)
def H(g,h,split=1.):
    return np.array([[0.,0.,g],[0.,split,h],[g,h,0.]])
def limits(a,b):
    c=np.sqrt(1-a-b)
    first=b/(2*c*np.sqrt(a+b))
    return first,np.hypot(first,np.sqrt(a*b/(a+b))/(1+c))
def moments(M,z):
    y=M@z
    return np.array([np.vdot(z,y).real,np.vdot(y,y).real])
def brute(a,b):
    # Independent optimization, constrained by direct moments of two physical states.
    def eq(q):
        g,h,phi,psi=q
        M=H(g,h)
        z=np.sqrt([a,b,1-a-b])*np.array([np.exp(1j*phi),np.exp(1j*psi),-1])
        return moments(M,z)-moments(M,np.eye(3)[2])
    costs=[]
    for j in range(12):
        start=np.r_[rng.uniform(.02,1.5,2),rng.uniform(-.85,.85,2)]
        out=minimize(lambda q:q[:2]@q[:2],start,method='SLSQP',bounds=[(0.,None)]*2+[(None,None)]*2,
                     constraints={'type':'eq','fun':eq},options={'ftol':1.e-12,'maxiter':180})
        if out.success and np.linalg.norm(eq(out.x))<1.e-9: costs.append(np.sqrt(out.fun))
    assert costs and abs(min(costs)-limits(a,b)[1])<1.e-7
    return min(costs),len(costs)
rates,designs,tests,random,approach=[],[],[],[],[]
for a in [.12,.4,.64]:
    for b in np.linspace(.001,.997-a,201):
        s,t=limits(a,b)
        rates.append(dict(a=a,b=b,first=s,both=t))
with (Path(__file__).resolve().parent/'late-data.csv').open() as fp:
    for row in csv.DictReader(fp):
        a,b,g,h=map(float,[row[j] for j in ['a','b','g','h']])
        s,t=limits(a,b)
        c=np.sqrt(1-a-b)
        assert np.hypot(g,h)>=t-1.e-9
        assert abs(g*g+h*h-t*t-float(row['kappa'])**2*(1-c)/(1+c))<1.e-8
        result,ok=brute(a,b)
        designs.append(dict(case=row['case'],a=a,b=b,first=s,lower=t,coupling=np.hypot(g,h),numeric=result,converged=ok))
for a,b,label in [(.64,.16,'test'),(.625,.145,'lower corner'),(.75,.1875,'swap')]:
    s,t=limits(a,b)
    z,ok=brute(a,b)
    designs.append(dict(case=label,a=a,b=b,first=s,lower=t,coupling='',numeric=z,converged=ok))

for lo,hi in [(-2.,-.5),(-.5,.5),(.5,1.5)]:
    minimum,err=1.e9,0.
    for j in range(600):
        g,h=10**rng.uniform(lo,hi,2)
        M=H(g,h)
        t=10**rng.uniform(-1,2)
        z=expm(-1j*t*M)[:,2]
        a,b,c=abs(z)**2
        assert c>1.e-12
        err=max(err,np.linalg.norm(moments(M,z)-moments(M,np.eye(3)[2]))/(1+g*g+h*h))
        minimum=min(minimum,np.hypot(g,h)-limits(a,b)[1])
    assert err<1.e-9 and minimum>-1.e-9
    random.append(dict(log_min=lo,log_max=hi,trials=600,relative_moment_error=err,minimum_margin=minimum))

for label,g,h,T in [('odd',np.sqrt(7/108),np.sqrt(5/27),2*np.pi),
                    ('mixed',np.sqrt(119/675),np.sqrt(88/675),5*np.pi/4),
                    ('single',0.,.75,np.pi/np.sqrt(1+4*.75**2)),
                    ('changed',.3,.3,np.pi/(2*np.sqrt(.18)))]:
    M=H(g,h,0. if label=='changed' else 1.)
    l,O=np.linalg.eigh(M)
    v=O[:,0]
    S=np.eye(3)-2*np.outer(v,v)
    a,b=abs(S[:2,2])**2
    U=expm(-1j*T*M)
    x,y=abs(U[:2,2])**2
    if label in ['odd','mixed']:
        assert abs(limits(a,b)[1]-np.hypot(g,h))<1.e-9
        if label=='odd': assert np.hypot(x-a,y-b)<1.e-9
        else: assert np.hypot(x-a,y-b)>.1
    if label=='single': assert abs(limits(x,y)[1]-h)<1.e-9
    if label=='changed': assert abs(y-.5)<1.e-9 and abs(x+y-1)<1.e-9
    tests.append(dict(case=label,g=g,h=h,time=T,reflection_a=a,reflection_b=b,actual_a=x,actual_b=y))
# Approach the mixed-parity design by the phase-matching family of 62D with s -> 0.
a,b=tests[1]['reflection_a'],tests[1]['reflection_b']
c=np.sqrt(1-a-b)
u=np.sqrt([a,b])/(1+c)
w=np.r_[u,-1.]
L=u[1]**2/(1-u@u)
S=np.eye(3)-2*np.outer(w,w)/(w@w)
def dynamics(s):
    z=np.array([L,1+L])+1j*s
    M=H(*(u*abs(z)))
    D=np.diag(np.r_[z.conj()/abs(z),1])
    V=D@S@D
    l,O=np.linalg.eigh(M)
    z=np.diag(O.T@V@O)
    return M,l[1:]-l[0],np.pi-np.angle(-z[1:]/z[0])
for upper in [.3,.15,.075,.0375,.01875]:
    _,d,ph=dynamics(upper)
    slope=d[1]/d[0]-2
    offset=(d[1]/d[0]*ph[0]-ph[1])/(2*np.pi)
    n=int(np.ceil((1+abs(offset-.5))/abs(slope)))
    m=2*n+(1 if slope>0 else 0)
    def rootfun(s):
        _,d,ph=dynamics(s)
        return (d[1]/d[0]-2)*n+(d[1]/d[0]*ph[0]-ph[1])/(2*np.pi)-(m-2*n)
    s=brentq(rootfun,0.,upper,xtol=1.e-14)
    M,d,ph=dynamics(s)
    t=(ph[0]+n*2*np.pi)/d[0]
    U=expm(-1j*t*M)
    err=np.max(abs(abs(U[:2,2])**2-[a,b]))
    assert err<1.e-9
    approach.append(dict(upper=upper,s=s,turns=n,time=t,excess=np.linalg.norm(M[:2,2])-limits(a,b)[1],error=err))

save("strength-data",rates)
save("strength-minima",designs)
save("strength-tests",tests)
save("strength-random",random)
save("strength-turns",approach)
fig,(a,b)=figure("strength","How much coupling does a given split require?",size=(10.,3.8))
rows=[x for x in rates if x['a']==.64]
for col,name,color in [('first','Mean alone',orange),('both','Two moments',blue)]:
    a.plot([r['b'] for r in rows],[r[col] for r in rows],label=name,color=color)
a.plot(.16,.27,'o',color=green,label="Proposed ceiling")
a.set(xlabel="Probability at the higher energy",ylabel="Coupling / splitting",ylim=(0,1.0),title="First entrance probability 0.64")
a.legend(fontsize=8,loc='upper left')
b.loglog([r['time'] for r in approach],[r['excess'] for r in approach],marker='o',color=blue)
b.set(xlabel="Selected time in units of ℏ / splitting",ylabel="Excess above the infimum",title="A sequence approaching an unattainable limit")
finish(fig,"strength")
print(designs[-2],approach[-1])
