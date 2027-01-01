"""Form the entire binary instruction before seeing the input. No shared data files."""
from common import np,save,figure,finish,blue,orange,gray,green
from math import pi,sqrt,acos
from scipy.special import roots_legendre
from scipy.optimize import linprog
from scipy.integrate import quad
from itertools import product
name='hiddenplans'
rng=np.random.default_rng(79005)
cut=sqrt(2/3)
def cost(t):return (1+2*t*t-3*t**4)/16
def total(h):
    return h/16+quad(cost,h,1)[0]
floor=(4-cut**3)/60
assert abs(total(cut)-floor)<1e-14
# Independent sign integral: average over tilt and azimuth, integrating the missing wedge.
# t u/h is the CDF of t where u^2=1-h^2+t^2 is the squared normal height.
def interior(z,h,n):
    if z<0:return 1-interior(-z,h,n)
    if z==0:return .5
    if z>=h:return 1.
    x,w=roots_legendre(n)
    p=(x+1)*pi/4
    d=sqrt((h-z)*(h+z))
    t=d*np.sin(p)
    u=np.sqrt(1-h*h+t*t)
    r=np.sqrt(h*h-t*t)
    arg=z*u/(sqrt(1-z*z)*r)
    missing=np.arccos(np.clip(arg,0,1))/pi
    return 1-pi/4*(w@(missing*d*np.cos(p)*(1-h*h+2*t*t)/(h*u)))
def tails(z,h):
    # Direct length of the intersection with each outer threshold interval.
    return (max(0,min(z,-h)+1)+max(0,min(z,1)-h))/2
rows=[]
hs=[0,.29,.603,cut,.92,1.]
for h in hs:
    zs=np.unique(np.r_[np.linspace(-1,1,81),-h,h,np.clip([h-1e-6,h+1e-6],0,1)])
    for z in zs:
        vals=[tails(z,h)+h*interior(z,h,n) for n in (12,48,192)]
        target=(1+z)/2
        assert abs(vals[-1]-target)<1e-8,(z,h,vals,target)
        rows.append(dict(cut=h,z=z,theory=target,order12=vals[0],order48=vals[1],
                         order192=vals[2],err=abs(vals[2]-target)))
save(name+'-data',rows)
# Generate a complete decision table as parameters (direction, level).
def draw(h,n,broken=False):
    level=rng.uniform(-1,1,n)
    x=np.zeros((n,3));x[:,2]=1
    use=abs(level)<h
    k=use.sum()
    if k:
        r=rng.random(k)
        t2=2*(h*r)**2/((1-h*h)+np.sqrt((1-h*h)**2+4*(h*r)**2))
        if broken:t2=(h*r)**2
        z=np.sqrt(1-h*h+t2)
        a=rng.uniform(-pi,pi,k)
        radial=np.sqrt(h*h-t2)
        x[use]=np.column_stack((radial*np.cos(a),radial*np.sin(a),z))
        level[use]=0.
    return x,level
samples=[]
for h in hs+[cut]:
    broken=len(samples)>=len(hs)*13
    n=150000
    X,b=draw(h,n,broken)
    for z in np.r_[-1.,-.937,-.83,-cut,-.6,-.23,0.,.13,.48,.72,cut,.94,1.]:
        phi=rng.uniform(0,2*pi)
        dot=X@np.array([sqrt(1-z*z)*np.cos(phi),sqrt(1-z*z)*np.sin(phi),z])
        p=np.mean(dot>b)
        if not broken:assert abs(p-(1+z)/2)<.007
        samples.append(dict(case='uniform t' if broken else 'candidate',cut=h,n=n,height=z,
                     yes=p,born=(1+z)/2,error=abs(p-(1+z)/2),mean_cost=cost(b).mean()))
assert max(r['error'] for r in samples if r['case']=='uniform t')>.02
save(name+'-trials',samples)
# Unconstrained least squares on a Fibonacci lattice. No moment formula in the fit.
def grid(n):
    z=(2*np.arange(n)+1)/n-1
    phase=np.arange(n)*pi*(sqrt(5)-1)
    r=np.sqrt(1-z*z)
    return np.c_[r*np.cos(phase),r*np.sin(phase),z]
def fit(points,binary):
    A=np.c_[np.ones(len(points)),points]
    coeff=np.linalg.lstsq(A,binary,rcond=None)[0]
    return np.mean((A@coeff-binary)**2,axis=0),coeff
checks=[]
axes=rng.normal(size=(12,3));axes/=np.linalg.norm(axes,axis=1,keepdims=True)
levels=np.array([0,0,0,.05,-.3,.33,-.6,.73,cut,-cut,.93,-.99])
for n in [997,8191,65537,262147]:
    X=grid(n)
    Y=X@axes.T>levels
    bulk=np.c_[Y,X[:,0]*X[:,1]>0,abs(X[:,2])>.6,np.sin(6*X[:,1])>0]
    residual,coef=fit(X,bulk)
    for j,v in enumerate(residual):
        fraction=bulk[:,j].mean()
        lower=cost(1-2*fraction)
        theory=cost(levels[j]) if j<len(levels) else None
        if n>200000:
            assert v>lower-.00015
            if theory!=None:assert abs(v-theory)<.00015
        checks.append(dict(n=n,kind='cap' if theory!=None else 'other',map=j,level=levels[j] if theory!=None else '',
                     mass=fraction,fit=v,cap_same_mass=lower,analytic=theory if theory!=None else '',
                     fit_low=coef[0,j]-np.linalg.norm(coef[1:,j]),fit_high=coef[0,j]+np.linalg.norm(coef[1:,j])))
save(name+'-fit',checks)
# Independent finite problems. Optimize arbitrary bit tables on m settings and record dual bounds.
finite=[]
for k in (3,4,5,6):
    top=grid(k)
    X=np.vstack((top,-top))
    target=(1+X[:,2])/2
    for opposite in [False,True]:
        F=np.array(list(product([0.,1.],repeat=k if opposite else 2*k)))
        if opposite:F=np.c_[F,1-F]
        c,_=fit(X,F.T)
        A=np.vstack([np.ones(len(F)),F.T])
        b=np.r_[1.,target]
        out=linprog(c,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
        assert out.success
        d=out.eqlin.marginals
        assert max(A.T@d-c)<1e-9 and max(abs(A@out.x-b))<1e-9 and abs(c@out.x-b@d)<1e-9
        finite.append(dict(settings=len(X),opposite=int(opposite),instructions=len(F),
                              minimum=c@out.x,dual=b@d,active=(out.x>1e-9).sum()))
save(name+'-finite',finite)
# Integrate the lower envelope using a separate rule and intermediate cutoffs.
upper=[]
for h in np.linspace(0,1,101):
    t=np.linspace(0,1,100001)
    value=np.where(t<=h,1/16,cost(t)).mean()
    assert abs(value-total(h))<1e-6 and total(h)>floor-1e-13
    upper.append(dict(cut=h,analytic=total(h),mesh=value,cost_above_floor=total(h)-floor))
save(name+'-curve',upper)
fig,(a,b)=figure(name,'How much can a predetermined answer hide?',(11.6,4.3))
t=np.linspace(-1,1,1001)
a.plot(t,cost(t),color=blue,label='Threshold at that height',lw=2)
a.axhline(1/16,color=orange,ls='--',label='A hemisphere')
a.fill_between(t,0,np.minimum(cost(t),1/16),color=green,alpha=.14,label='Lower envelope')
for s in [-cut,cut]:a.axvline(s,color=gray,lw=.9,ls=':')
a.set(xlim=(-1,1),ylim=(0,.105),xlabel='Height of the cut',ylabel='Mean squared residual from an affine fit',
      title='Each instruction marks a cap or a hemisphere')
a.legend(fontsize=8,ncol=2,loc='upper center')
b.plot([u['cut'] for u in upper],[u['analytic'] for u in upper],color=blue,lw=2.6)
b.scatter([0,cut,1],[total(0),floor,total(1)],color=[orange,green,orange],zorder=5)
b.annotate('Threshold only',(.0,total(0)),xytext=(6,7),textcoords='offset points')
b.annotate('Hemisphere only',(1,total(1)),xytext=(-8,8),ha='right',textcoords='offset points')
b.annotate('Minimum at 81.65%',(cut,floor),xytext=(-10,-18),ha='right',textcoords='offset points',color=green)
b.set(xlim=(-.035,1.035),ylim=(.055,.0695),title='Every mixture on this curve gives the same rates',
      xlabel='Fraction of hemisphere instructions',ylabel='Mean cost over instructions')
finish(fig,name)
