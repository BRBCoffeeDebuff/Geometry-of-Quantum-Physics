"""Dark probability for a bounded continuous density. Check via two independent optimizations."""
import sys
from fractions import Fraction as F
def floorcheck(N=512):
    if not __debug__:raise RuntimeError("Run without -O.")
    def atan(x,n):
        return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n+1))
    # Alternating bounds in Machin's identity.
    p=F(31415926535,10**10)
    assert p<16*atan(F(1,5),9)-4*atan(F(1,239),2)
    assert (16*atan(F(1,5),8)-4*atan(F(1,239),1))**2<10
    def lower(k):
        x=p*k/N
        a=z=x
        for i in range(1,8):
            z*=-x*x/((2*i)*(2*i+1))
            a+=z
        assert a>=0
        return int(10**12*a*a)
    s=[lower(k) for k in range(N//2+1)]
    # Positive-part integral upper bound via piecewise linear interpolation.
    K=11*N;t=F(701,1000);l=F(684,10000)
    assert t<11*l
    B=F()
    for k in range(K+1):
        r=k%N
        g=F(s[min(r,N-r)],10**12)
        B+=max(F(),t-l*k/N-g)*(1 if k==0 or k==K else 2)
    bound=t-4*l-(B/(2*N)+F(110,4*N**2))/4
    print('rational dual lower',float(bound))
    assert bound>F(1559,10000)
    return bound
if __name__=='__main__' and '--check' in sys.argv:
    floorcheck()
    sys.exit(0)
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,linprog
from math import pi,sin,asin,ceil
name="broadshift"
def primitive(x):return x/2-sin(2*pi*x)/(4*pi)
def bands(t,l):
    def loss(x):return sin(pi*x)**2+l*x-t
    if l>=pi:
        return [(0.,brentq(loss,0,(t+1)/l))]
    a=asin(l/pi)/(2*pi)
    out=[]
    x=0.
    for n in range(1+int(t/l)):
        for y in [n+.5+a,n+1-a,n+1]:
            u=loss(x);v=loss(y)
            if u<0 or v<0:
                if max(u,v)<=0:out.append((x,y))
                else:
                    z=brentq(loss,x,y,xtol=2.e-15)
                    out.append((x,z) if u<0 else (z,y))
            x=y
            if x>=t/l:return out
    return out
def stats(I,D):
    return (D*sum(b-a for a,b in I),D*sum((b-a)*(b+a)/2 for a,b in I),
            D*sum(primitive(b)-primitive(a) for a,b in I))
def find(mu,D):
    if 2*D*mu<1:raise ValueError("No density fits the budget")
    if 2*D*mu==1:return 4/D+sin(pi/D)**2,4.,[(0.,1/D)]
    def at(l):
        t=brentq(lambda s:stats(bands(s,l),D)[0]-1,0,1.1+l/D,xtol=1.e-14)
        return t,bands(t,l)
    def f(l):return stats(at(l)[1],D)[1]-mu
    l=pi
    while f(l)<=0:l/=2
    lam=brentq(f,l,2*l,xtol=1.e-15)
    t,I=at(lam)
    return t,lam,I
def lp(mu,D,N,H):
    x=np.arange(N*H)/N
    cost=.5-N*np.diff(np.sin(2*pi*np.r_[x,H]))/(4*pi)
    res=linprog(cost,A_eq=np.ones((1,len(x))),b_eq=[1],bounds=(0,D/N),A_ub=[x+.5/N],
             b_ub=[mu],method='highs',options={'primal_feasibility_tolerance':1.e-9,
                                            'dual_feasibility_tolerance':1.e-10})
    assert res.success,res.message
    return res.fun
cases=[(4,.25),(4,.5),(4,1),(4,2),(.25,2),(.25,4),(.25,10)]
def run():
    exact=floorcheck()
    rows=[];areas=[];trials=[]
    try:find(.25,1)
    except ValueError:pass
    else:raise AssertionError('accepted infeasible law')
    for m,d in cases:
        t,l,I=find(m,d)
        p,mean,cost=stats(I,d)
        assert abs(p-1)<1.e-9 and abs(mean-m)<1.e-9
        if m==4 and d==.25:assert float(exact)<cost<.156
        A=[]
        for a,b in I:
            if A and A[-1][1]==a:A[-1]=(A[-1][0],b)
            else:A.append((a,b))
        for a,b in A:areas.append(dict(mean=m,cap=d,left=a,right=b,mass=(b-a)*d))
        for n in [32,128,512]:
            v=lp(m,d,n,ceil(t/l)+1)
            trials.append(dict(mean=m,cap=d,N=n,grid_upper=v,difference=v-cost))
            assert v-cost>=-1.e-8
        assert abs(v-cost)<.0001
        rows.append(dict(mean=m,cap=d,threshold=t,penalty=l,count=len(A),
                 mass=p,first_moment=mean,minimum=cost,LP512=v))
    save(name+'-data',rows);save(name+'-intervals',areas);save(name+'-trials',trials)
    fig,(a,b)=figure(name,'How closely can a continuous shift imitate whole steps?',(11,3.85))
    x=np.linspace(0,11,2401)
    a.plot(x,np.sin(pi*x)**2,color=blue,lw=1.35,label='Dark rate at each shift')
    a.plot(x,rows[0]['threshold']-rows[0]['penalty']*x,color=orange,label='Threshold after mean penalty')
    for v in areas:
        if v['cap']==.25:a.axvspan(v['left'],v['right'],color=green,alpha=.22)
    a.set(xlabel='Shift in calibrated units',ylabel='Dark probability',title='Fill the green intervals at density 0.25',
          xlim=(0,10.6),ylim=(-.05,1.2))
    a.legend(fontsize=8,loc='upper center',ncol=2)
    for m,col in [(4,blue),(.25,orange)]:
        sub=[r for r in rows if r['mean']==m]
        b.loglog([r['cap'] for r in sub],[r['minimum'] for r in sub],'o-',color=col,label=f'Mean at most {m}')
    b.set(title='A taller allowed peak lowers the floor',xlabel='Maximum density per shift unit',ylabel='Minimum dark probability')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
