"""Independent parity exchange checks. Signed auxiliary measures are never sampled."""
from common import np,save,figure,finish,blue,green,orange,gray
from math import sqrt,pi,comb
from fractions import Fraction as Q
from scipy.special import eval_gegenbauer as gegen,roots_jacobi,eval_legendre
from scipy.interpolate import PchipInterpolator
name='switchdegrees'
def J(m,x):return gegen(m,.75,x)/gegen(m,.75,1.)
def slope(m):return 1.5*gegen(m-1,1.75,0.)/gegen(m,.75,1.)
def eig(m):return m*(m+1.5)
def coef(o,e):
    delta=eig(e)-eig(o)
    return delta/slope(o),delta/(eig(o)*J(e,0))
def ratio(o,e):return (1+.5/eig(e))/(1+.5/eig(o))
def nodes(n,a,b):
    x,w=roots_jacobi(n,b-1,a-1)
    return (1+x)/2,w/w.sum()
def shape(o,e,r,edge,n,swapped=True):
    # A=meter with atom, B=source with band; weights divided by positive factors.
    d=.75 if edge else .25
    a,b=coef(o,e) if swapped else (0.,0.)
    t,w=nodes(n,1,d)
    x=r[:,None]*t
    common=(1+x)**.25
    if edge:return 1+a*r*((common*J(o,x))@w)/d
    return (common*(1+b*J(e,x)))@w
scan=[]
for o in range(1,24,2):
    for e in [o-1,o+1]:
        if not e:continue
        r=np.linspace(0,1,1001)
        A=shape(o,e,r,True,48)
        B=shape(o,e,r,False,48)
        scan.append(dict(odd=o,even=e,min_A=A.min(),min_B=B.min(),neg_A=int(A.min()<0),
             neg_B=int(B.min()<0),r_A=r[A.argmin()],r_B=r[B.argmin()],alignment_ratio=ratio(o,e)))
save(name+'-scan',scan)

# Exact polynomial bound. A and B differ from polynomials only by (1+x)^(1/4).
def add(f,g):
    u=[Q(0)]*max(len(f),len(g))
    for i,t in enumerate(f):u[i]+=t
    for i,t in enumerate(g):u[i]+=t
    return u
def scale(f,b):return [v*b for v in f]
def poly(m):
    p=[Q(1)];q=[Q(0),Q(1)]
    if m==0:return p
    for k in range(1,m):
        p,q=q,scale(add([Q(0)]+scale(q,2*(k+Q(3,4))),scale(p,-k)),1/(k+Q(3,2)))
    return q
def mul(p,q):
    out=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return out
def certify(o,e,edge,n=16,N=80):
    E=e*(e+Q(3,2));O=o*(o+Q(3,2))
    a=(E-O)/poly(o)[1];b=(E-O)/(O*poly(e)[0])
    d=Q(3,4) if edge else Q(1,4)
    aux=scale(poly(o),a/d) if edge else add([Q(1)],scale(poly(e),b))
    c=[Q(1)]
    for j in range(n+1):c.append(c[-1]*(Q(1,4)-j)/(j+1))
    f=mul(aux,c[:-1])
    # E t^j with t~Beta(1,d)
    moments=[Q(1)]
    for j in range(1,len(f)+1):moments.append(moments[-1]*j/(j+d))
    f=[v*moments[j] for j,v in enumerate(f)]
    if edge:f=[Q(1)]+f
    err=abs(c[-1])*moments[n+1]*(abs(a)/d if edge else 1+abs(b))
    bc=[sum(v*Q(comb(i,j),comb(N,j)) for j,v in enumerate(f) if j<=i) for i in range(N+1)]
    lo=min(bc)-err;hi=max(bc)+err
    return dict(odd=o,even=e,side='meter' if edge else 'source',a=str(a),b=str(b),
                binomial_degree=n,bernstein_degree=N,tail=float(err),lower=float(lo),
                upper=float(hi),endpoint_upper=float(bc[-1]+err),exact_lower=str(lo),exact_upper=str(hi))
cert=[certify(o,e,edge) for o,e in [(1,2),(3,4)] for edge in (True,False)]
assert cert[1]['endpoint_upper']<0 and min(t['lower'] for t in cert[2:])>0
save(name+'-proof',cert)

def law(n,edge,change):
    r,w=nodes(n,.75,.5) if edge else nodes(n,1.25,1)
    val=np.sqrt((1-r)/2 if edge else (1+r)/2)
    w*=shape(3,4,r,edge,48,change)/(1+r if edge else val)
    return val,w/w.sum()
mom=[];rows=[]
settings=[('base',False,False),('exchange',True,True),('meter alone',False,True),('source alone',True,False)]
for n in [12,24,48,96]:
    d={}
    for key,newsource,newmeter in settings:
        v,w=law(n,False,newsource)
        t,p=law(n,True,newmeter)
        d[key]=w@v
        for l in range(1,34,2):
            F=w@eval_legendre(l,v)
            G=p@(eval_legendre(l-1,t)-eval_legendre(l+1,t))
            if n>=48 and newsource==newmeter:assert abs(F*G-(l==1))<1e-7
            mom.append(dict(case=key,order=n,l=l,source=F,meter=G,signed=F*G))
        rows.append(dict(case=key,order=n,alignment=w@v,transfer=(1+p@(t*t))/4,
                    slope=1.5*(w@v)*(1-p@(t*t)),upper_edge=1/sqrt(2)))
    if n>=48:assert abs(d['exchange']/d['base']-ratio(3,4))<1e-7
assert max(abs(r['signed']) for r in mom if r['l']==7 and r['order']==96 and r['case']=='meter alone')>.001
save(name+'-data',rows)
save(name+'-spectrum',mom)
# Sample the actual tilted source and actual threshold without a signed distribution.
rng=np.random.default_rng(79012)
def sample(n,edge,change):
    got=[];k=0
    while k<n:
        r=rng.beta(.75,.5,28000) if edge else rng.beta(1.25,1.,28000)
        val=np.sqrt((1-r)/2 if edge else (1+r)/2)
        y=shape(3,4,r,edge,16,change)/(1+r if edge else val)
        top=3 if edge else 4
        assert min(y)>=0 and max(y)<top
        take=val[rng.random(len(r))*top<y]
        got.append(take);k+=len(take)
    return np.concatenate(got)[:n]
trials=[]
for key,newsource,newmeter in settings:
    n=225000
    u=sample(n,False,newsource)
    T=sample(n,True,newmeter)*rng.choice([-1.,1.],n)
    az=rng.uniform(0,2*pi,n)
    pred=next(v for v in rows if v['case']==key and v['order']==96)
    assert abs(u.mean()-pred['alignment'])<.006
    for z in [-1.,-.934,-.831,-.68,-.39,-.12,0.,.281,.4,.543,.722,.857,.935,.988,1.]:
        x=z*u+np.sqrt((1-u*u)*(1-z*z))*np.cos(az-rng.uniform(0,2*pi))
        hit=np.mean(x>T)
        goal=(1+z)/2
        if newsource==newmeter:assert abs(hit-goal)<.006
        trials.append(dict(case=key,n=n,alignment=u.mean(),height=z,rate=hit,nominal=goal,
                           diff=hit-goal,bench_70=np.mean(T<.4)))
save(name+'-trials',trials)
# Distribution-free cross-check of the parity splitting via exact scalar products.
def powerint(p):
    # Half integral of W times odd polynomial p, unnormalized.
    assert all(v==0 for v in p[::2])
    c=Q(2,5);total=Q(0)
    for j,v in enumerate(p[1::2]):
        total+=c*v
        c*=Q(4*(j+1),4*j+9)
    return total
for o in range(1,24,2):
    for e in range(0,24,2):
        integral=powerint(mul(poly(o),poly(e)))
        assert integral==poly(o)[1]*poly(e)[0]/Q(int(2*eig(o)-2*eig(e)),2)
fig,(ax,bx)=figure(name,'Moving two angular terms between the wave and the meter',(11.6,4.35))
r=np.linspace(0,1,301)
for o,e,col in [(1,2,orange),(3,4,blue)]:
    ax.plot(r,shape(o,e,r,False,48),lw=2.3,label=f'Exchange {o} and {e}',color=col)
ax.axhline(0,ls='--',color=gray)
ax.set(title='A negative input density rules out the first try',xlim=(0,1),
       xlabel='Input coordinate  2U² − 1',ylabel='Source density after removing positive factors')
ax.legend(fontsize=8.5,loc='lower left')
for key,col,ls in [('base',gray,'--'),('meter alone',orange,'-'),('source alone',green,'-'),('exchange',blue,':')]:
    data=[v for v in mom if v['order']==96 and v['case']==key]
    z=np.linspace(-1,1,501)
    diff=sum(v['signed']*eval_legendre(v['l'],z) for v in data)-z
    bx.plot(z,50*diff,color=col,ls=ls,label=key.capitalize(),lw=2.2)
bx.set(title='Changing just one side spoils the rates',xlabel='Height of the analyzer setting',
       ylabel='Plus rate error in percentage points',xlim=(-1,1),ylim=(-1.6,2.45))
bx.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,name)
