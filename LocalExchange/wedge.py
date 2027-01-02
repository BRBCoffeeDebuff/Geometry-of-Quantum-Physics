"""Finite halfspace certificate at 90 degrees. Integer enumeration includes all ties."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction
from math import atan,cos,sin,pi,sqrt,ceil,log
from mpmath import iv
from scipy.stats import binom
import sys
if '--discover' in sys.argv:
    import numpy as np
    from scipy.optimize import linprog
    import math
    def fit(D,rs,slopes,ts,yt=(),margin=False):
        # x=X/W, y=|Y|/W, x>t+s*y and x>t-s*y, including wedge x>D+r*y
        pairs=[(s,t) for t in ts for s in slopes]
        p=np.array([.5*(1-t/(1+t*t+s*s)**.5) for s,t in pairs]+[1-z/(1+z*z)**.5 for z in yt]+[1.])
        I=[(r,D) for r in rs]+[(ss,t) for s,t in pairs for ss in [s,-s]]
        m=np.array([v[0] for v in I])
        t=np.array([v[1] for v in I])
        P=[];n=len(rs)
        for i, (s,v) in enumerate(I):
            # all intervals of y along boundary x=s*y+v
            ok=(m!=s)
            e=(t[ok]-v)/(s-m[ok])
            yy=np.unique(np.round(np.r_[0,e[e>1e-10],yt],8))
            yy=(yy+np.r_[yy[1:],yy[-1]+2])/2
            val=(s-m[None,:])*yy[:,None]+(v-t[None,:])
            for part in [val>1e-10,val>=-1e-10]:
                P.append(np.column_stack([part[:,:n],part[:,n::2]*.5+part[:,n+1::2]*.5,yy[:,None]>np.array(yt),np.ones(len(yy))]))
        v=np.unique(np.vstack(P),axis=0)
        hs=1-(2*np.arctan(np.array(rs)/np.sqrt(1+D*D))+np.sin(2*np.arctan(np.array(rs)/np.sqrt(1+D*D))))/np.pi
        A=v[:,n:];B=v[:,:n]
        A0=np.column_stack([A[:,:-1],-A[:,:-1],np.ones(len(v)),-B])
        A1=np.r_[np.ones(2*len(p)-2),np.zeros(n+1)]
        ret=linprog(np.r_[-p[:-1],p[:-1],-1,hs],A_ub=np.vstack([A0,A1]),b_ub=np.r_[np.zeros(len(A0)),1.],bounds=[(0,None)]*(len(p)*2-2)+[(None,None)]+[(0,None)]*n,method='highs')
        k=len(p)-1
        return ret.x[:k]-ret.x[k:2*k],ret.x[2*k],ret.x[2*k+1:],-ret.fun

    rs=[1,1.5,2,2.5,3,4,6,8]
    for D,N,h in [(.04,5,.4),(.07,5,.4),(.08,6,.4),(.1,6,.3)]:
        slopes=[0,.5,1,2,3,4,6,8]
        ts=np.arange(-N,N+1)*h+D
        yt=np.arange(1,N*2+1)*h/2
        q,k,v,g=fit(D,rs,slopes,ts,yt)
        if g>0:
            pos=k+sum(np.maximum(0,q))+sum(np.maximum(0,q[-len(yt):]))
            norm=pos+sum(abs(q))+sum(abs(q[-len(yt):]))
            print(D,N,h,g,pos,norm,g/norm*D,sum(abs(q)>1e-7),flush=True)
            print('rounded list',np.rint(1e7*np.r_[q,k,v]).astype(int).tolist())
        else:
            print('no',D,N,h,flush=True)

    sys.exit(0)
name='wedge'
rng=np.random.default_rng(80018)
iv.dps=26
D=.1
eps=atan(D)
branch=.5*(1-cos(eps))
# Frozen exploratory solution, rounded at 10^7. The intercept will be re-certified.
v=np.array([0,0,0,0,0,38041,0,48979,0,0,-28084,0,25790,77731,79021,152605,-5365,0,-56168,-23789,0,36356,34918,123341,-8810,0,-86395,-92062,20675,0,71387,0,-74933,-53810,-171511,-321737,-66310,0,87858,288124,-60891,-57031,-207970,-371655,-209637,-54308,196286,28283,-4830,0,9686,381706,770768,1206219,48070,58014,54452,53810,204753,324816,266942,118844,-25362,0,71713,57031,177949,324662,146696,56499,-140045,-255427,28663,0,96056,102494,0,0,-27437,0,0,0,62607,30227,0,-17331,23922,-170652,0,0,34523,0,-25785,-71283,-105548,-205592,0,0,6439,0,0,-45261,-3699,-62735,-85641,-172942,-94351,-118101,-43198,-88975,-14042,-74933,0,-48028,0,-121379,-596162,32612,14927,392443,55096,834536,1339177,98801,180096],dtype=np.int64)
slopes=[0,1,2,4,6,8,12,16]
cuts=[2,3,4,5,6,8,12,16]
w=v[:104].reshape(13,8)
ver=v[104:116]
weights=v[117:]
assert min(weights)>=0
# r=|V|/(2h W), z=(-U/W-D)/h, h=.3. Every sloped line is z=i+m*r.
# Indicators are strict. Integer scale 2*10^7. Include both members even for m=0.
lines=[]
probes=[]
for i in range(-6,7):
    for j,m in enumerate(slopes):
        for sign in [1,-1]:
            val=int(w[i+6,j])
            if val:
                lines.append((i,sign*m,val))
                probes.append(((-10,-5*sign*m,-(1+3*i)),val))
for j,a in enumerate(ver,1):
    for sig in [1,-1]:
        if a:
            probes.append(((0,20*sig,-3*j),2*int(a)))
for m,a in zip(cuts,weights):
    lines.append((0,m,-2*int(a)))
# Sort distinct rational crossings. At fixed r, sweep z over the entire real line.
knots={Fraction(0)}
for j in range(1,13):
    knots.add(Fraction(j,4))
for i,m,_ in lines:
    for j,b,_ in lines:
        if m!=b:
            z=Fraction(i-j,b-m)
            if z>0:
                knots.add(z)
knots=sorted(knots)
points=sorted(knots+[(x+y)/2 for x,y in zip(knots,knots[1:])]+[knots[-1]+1])
def sweep(r):
    n,d=r.numerator,r.denominator
    total=sum(2*int(x) for j,x in enumerate(ver,1) if 4*n>j*d)
    event={}
    for i,m,w in lines:
        z=i*d+m*n
        event[z]=event.get(z,0)+w
    peak=total
    for z in sorted(event):
        # Before a jump is also the score on its line, even for concurrent jumps.
        total+=event[z]
        peak=max(peak,total)
    return peak,len(event)+1
values=[sweep(x) for x in points]
A=max(p for p,count in values)
B=2*sum(int(t) for t in weights)
assert A>=0
# W<=0 receives a separate observed penalty. Merge repeated probes.
combine={}
for u,q in probes:
    combine[u]=combine.get(u,0)+q
K=max(0,sum(max(0,q) for q in combine.values())-A)
combine[(0,0,1)]=K
S=sum(abs(q) for q in combine.values())
offset=sum(max(0,-q) for q in combine.values())
settings=[]
quantum=0.
qiv=iv.mpf(0)
for (x,y,z),q in combine.items():
    norm=sqrt(x*x+y*y+z*z)
    p=.5*(1+z/norm)
    quantum+=q*p
    qiv+=q*(1+z/iv.sqrt(x*x+y*y+z*z))/2
    settings.append(dict(x=x,y=y,z=z,weight=q,sampling=abs(q)/S,ideal_plus=p))
budget=0.
hiv=iv.mpf(0)
tail=[]
for m,q in zip(cuts,weights):
    t=m*5/sqrt(101)
    l=atan(t)
    H=1-(2*l+sin(2*l))/pi
    budget+=2*int(q)*H
    z=5*m/iv.sqrt(101)
    hiv+=2*int(q)*(1-(2*iv.atan2(z,1)+2*z/(1+z**2))/iv.pi)
    tail.append(dict(m=m,weight=2*int(q),degrees=np.degrees(l),tail=H))
conditional0=(budget+A+K+offset)/S
conditional1=(quantum+offset)/S
gap=(qiv-hiv-A-K)/S
assert gap>iv.mpf('.0006')
data=[dict(directions=len(settings),lines=len(lines),knots=len(knots),
           thresholds=len(points),cells_checked=sum(count for p,count in values),
           intercept=A,penalty=K,total=S,offset=offset,old_intercept=-2*int(v[116]),
           demand=quantum-A-K,supply=budget,conditional0=conditional0,
           conditional1=conditional1,conditional_gap=conditional1-conditional0,
           branch=branch,launch_gap=branch*(conditional1-conditional0))]
# Check against direct poststate samples, broken leave-alone and deliberately
# boundary-supported examples. Held-out checks are independent of fitted axes.
n=370000
axes=np.array(list(combine.keys()),float)
axes/=np.linalg.norm(axes,axis=1)[:,None]
q=np.array(list(combine.values()))
j=rng.choice(len(q),size=n,p=abs(q)/S)
u=axes[j]
test=np.array([[.6,0.,.8],[0.,-.8,-.6],[-.6,.8,0.]])
rows=[]
for model in ['redraw','unmoved','pole','on_equator']:
    if model=='redraw':
        r=np.sqrt(rng.random(n))
        a=2*pi*rng.random(n)
        zz=np.column_stack((r*np.cos(a),r*np.sin(a),np.sqrt(1-r*r)))
    elif model=='unmoved':
        # Draw height using a fresh uniform disk coordinate.
        y=np.sqrt(rng.random(n))*np.cos(2*pi*rng.random(n))
        r=np.sqrt(1-y*y)
        t=pi/2-eps+2*np.arcsin(np.sin(eps/2)*np.sqrt(rng.random(n)))
        zz=np.column_stack((r*np.sin(t),y,r*np.cos(t)))
    elif model=='pole':
        zz=np.tile([0.,0.,1.],(n,1))
    else:
        zz=np.tile([-1.,0.,0.],(n,1))
    match=((np.sum(zz*u,axis=1)>0)==(q[j]>0))
    error=abs(np.mean(zz@test.T>0,axis=0)-(1+test[:,2])/2)
    rows.append(dict(model=model,n=n,conditional=match.mean(),se=match.std()/np.sqrt(n),
                     max_error_reserved=error.max()))
    if model=='redraw':
        assert abs(match.mean()-conditional1)<.006 and error.max()<.006
    if model in ['unmoved','pole']:
        assert match.mean()<=conditional0+.006
# Independent sparse scan for transcription errors on a rectangle, not a proof.
grids=[]
for N in [30,100,300]:
    X,Y=np.meshgrid(np.linspace(-3.5,3.5,N+1),np.linspace(0,3,N+1))
    score=np.zeros_like(X)-A
    for i,m,wt in lines:
        score+=wt*(X>i+m*Y)
    for j,wt in enumerate(ver,1):
        score+=2*wt*(Y>j/4)
    grids.append(dict(n=N,nominal_samples=X.size,largest=score.max()))
    assert score.max()<=0
# Binomial tails with an independent absolute all-launch bias budget of 2e-7.
p0=branch*conditional0+2e-7
p1=branch*conditional1-2e-7
assert p1>p0
T=(p0+p1)/2
def kl(x,p):
    return x*log(x/p)+(1-x)*log((1-x)/(1-p))
N=ceil(log(1000)/min(kl(T,p0),kl(T,p1)))
crit=ceil(T*N)
risk=[dict(n=N,threshold=crit,accept_prob_max=p0,alternative_min=p1,
           false_reject=binom.sf(crit-1,N,p0),miss=binom.cdf(crit-1,N,p1))]
for key,vals in [('data',data),('settings',settings),('trials',rows),('tails',tail),
                 ('risk',risk),('grid',grids)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'A finite comparison survives, with a small effect per launch',(11.2,4.1))
for sign,color,lab in [(1,blue,'reward positive'),(-1,orange,'reward negative')]:
    take=q*sign>0
    a.scatter(axes[take,1],axes[take,2],s=8+500*abs(q[take])/S,color=color,alpha=.78,label=lab)
a.set(xlabel='Transverse component along k',ylabel='Component along first pole')
a.legend(fontsize=8)
b.bar([0,1],[1e6*branch*conditional0,1e6*branch*conditional1],color=[blue,orange],width=.52)
b.set_xticks([0,1],['90° upper bound','projection'])
b.set(ylabel='Expected rewards per million launches',ylim=(0,1.35e6*branch*conditional1))
for i,f in enumerate([conditional0,conditional1]):
    b.text(i,1.06e6*branch*f,f'{1e6*branch*f:.2f}',ha='center')
finish(fig,name)
print(data,gap,risk)
