"""A separating plane, conformal inversion, and finite measurement budgets."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize_scalar
from scipy.special import erf
from matplotlib.patches import Circle
rng=np.random.default_rng(71008)
name='betweenballs'
def q(r,s,d):
    C=(d*d-r*r-s*s)/(2*r*s)
    return 1/(C+np.sqrt((C-1)*(C+1)))
def wedge(x,r):
    return r/(x+np.sqrt((x-r)*(x+r)))
def sphere(x,r,n):
    b=np.sqrt((x-r)*(x+r))
    v=rng.normal(size=(n,3))
    v/=np.linalg.norm(v,axis=1)[:,None]
    e=np.array([1.,0,0])
    plane=rng.normal(size=(n,3))*b
    plane[:,0]=0
    def invert(t):
        u=t+b*e
        return 2*b*u/np.sum(u*u,axis=1)[:,None]-e
    err1=abs(np.linalg.norm(invert(x*e+r*v),axis=1)/wedge(x,r)-1).max()
    err2=abs(np.linalg.norm(invert(plane),axis=1)-1).max()
    return max(err1,err2)

rows=[]
tests=[]
P=np.diff(erf(np.array([0,.035,.4,np.inf])[None,:]/
              np.sqrt(2*np.array([.0001,.02,2.9799])[:,None])),axis=1)
s3=np.linalg.svd(P.T@P/3,compute_uv=False)[-1]
for r,s,d in [(1,1,2.0001),(1,1,3),(1,1,3.3),(1,1,4),(1,1,6),
              (1,1.5,4.8),(1,.1,1.3),(.1,1,2),(1,5,10),(1,2,150)]:
    x=(d*d+r*r-s*s)/(2*d)
    ratio=q(r,s,d)
    score=lambda t:wedge(t,r)*wedge(d-t,s)
    fit=minimize_scalar(score,method='bounded',bounds=(r,d-s),options={'xatol':1e-13})
    assert abs(fit.fun/ratio-1)<1e-8 and abs(score(x)/ratio-1)<1e-8
    for n in [100,2000]:
        err=max(sphere(x,r,n),sphere(d-x,s,n))
        assert err<1e-8
        rows.append(dict(r=r,s=s,d=d,x=x,optimized=fit.x,ratio=ratio,numeric=fit.fun,
                         samples=n,surface_error=err,asymptotic=(r*s/d**2)**2,
                         bound=ratio**2,one_side=wedge(x,r)**2))
    delta=ratio**2/2+.003
    risk=lambda gap:min(1.,18*np.exp(-2*30000*max(0.,gap-delta)**2/9))
    tests.append(dict(r=r,s=s,d=d,field=delta-.003,total=delta,certified=int(delta<=.01),
                      null_risk=risk(.06),alternative_risk=risk(s3-.06)))
save(name+'-data',rows)
save(name+'-trials',tests)
fig,(a,b)=figure(name,"A separating plane gives a tighter spacing rule",(10.8,4))
r,s,d=1.,1.5,4.8
x=(d*d+r*r-s*s)/(2*d)
for z,radius,col in [(0,r,blue),(d,s,orange)]:
    a.add_patch(Circle((z,0),radius,color=col,alpha=.12))
    a.add_patch(Circle((z,0),radius,fill=False,color=col,lw=2))
    a.plot([z,z],[0,radius],color=col)
    a.text(z+.12,radius/2,str(radius),color=col)
    a.scatter([z],[0],color=col)
a.axvline(x,color=green,ls='--')
a.plot([0,d],[0,0],color=gray,lw=.9)
a.text(x*.5,-.37,f"{x:.2f}",ha='center',bbox=dict(facecolor='white',alpha=.94,edgecolor='none',pad=1))
a.text((x+d)/2,-.37,f"{d-x:.2f}",ha='center',bbox=dict(facecolor='white',alpha=.94,edgecolor='none',pad=1))
a.text(x,1.22,'optimal plane',ha='center',color=green,bbox=dict(facecolor='white',edgecolor='none'))
a.set(xlim=(-1.25,6.6),ylim=(-2,2),aspect='equal',title="Unequal meter regions at a common time")
a.axis('off')
t=np.linspace(2.001,6,220)
b.semilogy(t,.5*(2/t)**4,color=gray,label="two enlarged balls")
b.semilogy(t,.5*q(1,1,t)**2,color=blue,label="separating plane")
b.axhline(.007,color=orange,ls='--',label="field budget")
b.set(xlabel="Distance / radius for equal meters",ylabel="Joint table error bound",title="Same budget at shorter separation")
b.legend()
finish(fig,name)
