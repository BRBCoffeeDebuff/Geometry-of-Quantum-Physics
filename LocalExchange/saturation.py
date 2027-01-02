"""Exact part of the three-response test. Standard library only with --check."""
from fractions import Fraction as F
from math import isqrt
import sys
name='saturation'
q=F(1,5);c=F(3,5);w0=F(768,625)
def w(m):return w0*q**m
def sk(x,up=False):
    x=F(x);b=10**10
    return F(isqrt(x.numerator*b*b//x.denominator)+int(up),b)
def poly(m,x,y):
    # T, P for positive eigenvalue sum sqrt(T+2 sqrt(P)), m<=4.
    z=F(0)
    l=[(m*x*y,m*y,m*x)]
    if m>=2:l.append((2*(m-1)*x,F(2*(m-1)),z))
    for k in range(3,m+1):l.append((F(k*(m+1-k)),z,z))
    P=[z,z,z]
    for i in range(m):
        for j in range(i+2,m):
            P[0]+=l[i][0]*l[j][0]
            for h in (1,2):P[h]+=l[i][h]*l[j][0]+l[i][0]*l[j][h]
    return [sum(v) for v in zip(*l)],P
def dbox(l,h,r,t):
    # x in [l,h], y in [r,t]. Bound both partial derivatives.
    low=[F(),F()];high=[F(),F()]
    u=sk((1-h)/(1-r));v=sk((1-l)/(1-t),True)
    for m in range(1,5):
        a,b=poly(m,l,r);A,B=poly(m,h,t)
        p=sk(b[0]);P=sk(B[0],True) if m>2 else F()
        L=sk(a[0]+2*p);H=sk(A[0]+2*P,True)
        for j in range(2):
            lo=a[j+1]+(b[j+1]/P if P else 0)
            hi=A[j+1]+(B[j+1]/p if p else 0)
            low[j]+=w(m)*(lo/(2*H)-sk(m,True)*[1/u,v][j]/2)
            high[j]+=w(m)*(hi/(2*L)-sk(m)*[1/v,u][j]/2)
    R=w(5)*sk(5,True)*(1/(1-q)+q/(10*(1-q)**2))
    low[0]-=R/(2*u)
    low[1]-=R*v/2
    high[0]+=R*sk((t+2)/l,True)/2
    high[1]+=R*sk(h/r,True)/2
    return low,high
def diag2():
    x=F(42,100);y=F(193,1000)
    t=sk((1-x)/(1-y),True)
    g=F()
    for r in range(5):
        m=r+2
        Y=sk(x/(2*(1+y))) if r==0 else (2*(r+1)*x+3*r)/(2*m)
        Z=sk(3*r,True)/2+(m-1)*t/sk(m)
        g+=q**r*(Y-Z)
    # Z <= 2 sqrt(r+2) <= 2(r+2), omitted from r=5.
    g-=2*q**5*(7/(1-q)+q/(1-q)**2)
    return w0*g/7
def closebox():
    assert diag2()>-F(9,100),float(diag2())
    print('g2/a2 lower',float(diag2()))
    lo=[];hi=[];gy=[]
    for j in range(20):
        s=F(990+j,2000);S=s+F(1,2000)
        for i in range(120):
            x=F(840+i,2000);X=x+F(1,2000)
            y=c*x+1-c-S;Y=c*X+1-c-s
            L,H=dbox(x,X,y,Y)
            if i==0:lo.append(L[0]+c*L[1])
            if i==119:hi.append(H[0]+c*H[1])
            gy.append(L[1])
    print('left lower/right upper/g0 lower',float(min(lo)),float(max(hi)),float(min(gy)))
    assert min(lo)>0 and max(hi)<0 and min(gy)>F(9,100)
def bounds(e,M=10):
    # Rational spectral enclosures using LDL inertia. Isolate each positive root.
    lo=F();hi=F();tail=F(2,5)
    for m in range(1,M+1):
        tail-=w(m)*sum(range(m,0,-2))
        for v in [e,[1-z for z in e]]:
            dim=next((i for i in range(m+1) if v[i]==0),m+1)
            assert not any(v[dim:m+1])
            a=[j*(m+1-j)*v[j-1]*v[j] for j in range(1,dim)]
            def above(t):
                z=-t;pos=int(z>0)
                for b in a:
                    if not z:return None
                    z=-t-b/z
                    pos+=int(z>0)
                if not z:return None
                return pos
            for i in range(dim//2):
                l=F(0);h=F(m)
                for j in range(35):
                    t=(l+h)/2
                    while above(t) is None:t=(l+t)/2
                    if above(t)>i:l=t
                    else:h=t
                lo+=w(m)*l;hi+=w(m)*h
    return lo,hi+tail
def quarter():
    s=F(1,4)
    def score(x):
        return bounds([c*x+1-c-s,x]+[F(1)]*10)
    left,mid,right=map(score,[F(64,100),F(66,100),F(68,100)])
    assert max(left[1],right[1])<mid[0]
    cap=2*mid[1]-min(left[0],right[0])
    e=[F(0),F(45,100),F(76,100),F(85,100)]+[F(1)]*10
    e[0]=1-s-sum((1-e[j])*q**j*(4*j-1) for j in (1,2,3))
    good=bounds(e)
    print('quarter restricted upper and alternate lower',float(cap),float(good[0]),e[0])
    assert cap<F(3965,10000) and good[0]>F(397,1000)
    return cap,good[0]
def exact():
    if not __debug__:raise RuntimeError('Run without -O.')
    closebox()
    quarter()
if __name__=='__main__' and '--check' in sys.argv:
    exact()
    sys.exit(0)
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.optimize import brentq
def plus(A):
    if not A.size:return np.array([])
    l,V=np.linalg.eigh(A)
    return V**2@np.maximum(0,l)
def info(x,s,N=30):
    y=.6*x+.4-s
    g=np.zeros(N+1)
    score=0
    for m in range(1,N+1):
        j=np.arange(1,m+1)
        X=np.diag(np.sqrt(j*(m+1-j)),1)
        X=X+X.T
        E=np.ones(m+1); E[:2]=[y,x]
        t=np.sqrt((1-x)/(1-y))
        Y=plus(np.sqrt(E[:,None]*E)*X)/E
        Z=np.r_[np.sqrt(m)/2*np.array([t,1/t]),plus(X[2:,2:])]
        if m>1:Z[2]+=(m-1)*t/np.sqrt(m)
        w=1.2288*.2**m
        g[:m+1]+=w*(Y-Z)
        score+=w*(Y@E+Z@(1-E))
    return score,g/(.2**np.arange(N+1)*(4*np.arange(N+1)-1))

def contrast(e):
    score=0
    for m in range(1,len(e)):
        j=np.arange(1,m+1)
        X=np.diag(np.sqrt(j*(m+1-j)),1)
        X=X+X.T
        for d in (e[:m+1],1-e[:m+1]):
            score+=1.2288*.2**m*plus(X*np.sqrt(d[:,None]*d)).sum()
    return score
exact()
rows=[];trials=[]
for s in sorted(set(np.round(np.arange(.15,.851,.025),5))|{.495,.505}):
    def f(x):
        d=info(x,s,16)[1]
        return d[0]-d[1]
    x=brentq(f,max(0,(s-.4)/.6)+1e-8,1-1e-8,xtol=1e-13)
    y=.6*x+.4-s
    score,d=info(x,s,24)
    e=np.ones(25);e[:2]=[y,x]
    assert abs(contrast(e)-score)<1e-10
    if s==.5:assert abs(score-.3845661626576)<1e-6
    rows.append(dict(s=s,vacuum=y,one=x,restricted=score,multiplier=d[0],ratio2=d[2],
                     min_slack=min(d[2:]-d[0]),stationary_residual=abs(d[0]-d[1])))
    for j in (2,3,4):
        for eps in (1e-4,.01,.1):
            b=e.copy();b[j]-=eps;b[0]-=eps*.2**j*(4*j-1)
            if b[0]<0:continue
            trials.append(dict(s=s,j=j,step=eps,gain=contrast(b)-score))
save(name+'-data',rows);save(name+'-trials',trials)
fig,(a,b)=figure(name,'When is it safe to group all larger occupations?',(11.2,4.1))
x=np.array([r['s'] for r in rows])
for k,col,l in [('vacuum',blue,'Vacuum'),('one',orange,'One photon')]:
    a.plot(x,[r[k] for r in rows],color=col,label=l)
a.axhline(1,ls=':',color=green,label='Two or more (fixed)')
a.set(title='Best response under the grouping rule',xlabel='Early contrast fraction',ylabel='Probability of the early yes answer')
a.legend(fontsize=8,loc='lower left')
for j,col in [(2,orange),(3,blue),(4,green)]:
    d=[r for r in trials if r['j']==j and r['step']==.01]
    b.plot([r['s'] for r in d],[r['gain']*10000 for r in d],color=col,label=f'Change level {j}')
b.axhline(0,ls=':',color=gray)
b.set(title='Lower one yes probability by 0.01',xlabel='Early contrast fraction',ylabel='Change in phase contrast × 10,000')
b.legend(fontsize=8,loc='lower left')
for ax in [a,b]:ax.axvspan(.495,.505,color=blue,alpha=.16)
finish(fig,name)
