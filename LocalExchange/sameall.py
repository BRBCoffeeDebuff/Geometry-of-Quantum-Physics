"""Two winners, one complete intensity vector. Integer residual certificate independent of the floating solver."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import comb,factorial
from fractions import Fraction as F
from scipy.optimize import brentq
from resolveall import intensity
name='sameall'
B=10**42
pi=F(3141592653589793238462643383279502884197169,10**42)
def arctan_bounds(q):
    n=40
    a=sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
    return a,a+F(1,(2*n+1)*q**(2*n+1))
lo,hi=arctan_bounds(5);l,h=arctan_bounds(239)
assert pi-F(1,B)<16*lo-4*h<16*hi-4*l<pi+F(1,B)
def floorB(x):return (x.numerator*B)//x.denominator
def cos_series(j,J,K):
    # cos(pi*(2s-1)) on s=(j+u)/J. Each coefficient at most (K+1)/B below the polynomial.
    A=2*j-J
    total=[0]*(2*K+1)
    for k in range(K+1):
        m=2*k
        q=(-1)**k*B*pi.numerator**m
        r=(pi.denominator*J)**m*factorial(m)
        for t in range(m+1):
            total[t]+=(q*comb(m,t)*A**(m-t)*2**t)//r
    return total
def prepare(T,j,J,K,d):
    # Effective real matrix times T/J. State stored as center and sqrt(3) times each leaf.
    H=[[] for _ in range(2*K+1)]
    def put(k,i,l,y):H[k].append((i,l,floorB(y)))
    s=F(j,J);t=F(1,J);dt=T*t
    for k,q in enumerate([-1+21*s*s-14*s**3,(42*s-42*s*s)*t,(21-42*s)*t*t,-14*t**3]):
        put(k,0,0,dt*q/5)
    for i,di in enumerate(d):put(0,i+1,i+1,dt*di)
    for k,y in enumerate(cos_series(j,J,K)):
        z=dt*(F(y,B)+int(k==0))/5
        for i in range(1,4):
            put(k,i,0,z);put(k,0,i,z/3)
    # Uniform sum of absolute coefficient/truncation errors in all matrix entries.
    tail=F(4**(2*K+2),factorial(2*K+2))
    eps=F((2*K+1)*(K+1)+1,B)+tail
    return H,6*dt*eps/5+F(sum(map(len,H)),B)
def segment(start,H,M):
    # Fixed point integer coefficients for real and imaginary parts.
    P=[start]
    defect=0
    for n in range(M+len(H)):
        target=[0]*8
        for k in range(max(0,n-M),min(n+1,len(H))):
            z=P[n-k]
            for i,l,c in H[k]:
                target[i]+=c*z[4+l]
                target[4+i]-=c*z[l]
        den=B*(n+1)
        v=[a//den for a in target] if n<M else [0]*8
        defect+=sum(abs(a-b*den) for a,b in zip(target,v))
        if n<M:P.append(v)
    mass=F(sum(abs(a) for row in P for a in row),B)
    return list(map(sum,zip(*P))),F(defect,B*B),mass
def cert(T,x,J=16,M=25,K=23):
    assert isinstance(x,F)
    shares=[F(1,5),x,F(4,5)-x]
    d=[a/(a+b) for a,b in zip(shares,[F(3,10),F(3,10),F(2,5)])]
    vl=[B]+[0]*7;err=F(0)
    for j in range(J):
        H,gap=prepare(T,j,J,K,d)
        vl,r,mass=segment(vl,H,M)
        err+=r+mass*gap
    q=[F(vl[i]**2+vl[4+i]**2,B*B*(1 if i==0 else 3)) for i in range(4)]
    return q,err*(2+err)
def physical(T,x,swap=False,broken=False):
    p=np.array([.31,.29,.4] if broken else [.3,.3,.4])
    new=np.array([.2,x,.8-x])
    if swap:new=new[[1,0,2]]
    y=intensity(p,new,T,'plain')[0]
    return np.r_[1-sum(y),y]
def diff(T,x):
    a=physical(T,x);return a[1]-a[2]
def test():
    rows=[];logs=[];pairs=[];curve={}
    def certify(T,x,tag):
        q,eps=cert(T,x)
        f=q[1]-q[2];sign=int(f>2*eps)-int(f<-2*eps)
        v=physical(T,float(x))
        delta=max(abs(np.array(list(map(float,q)))-v))
        assert delta<1.e-8
        rows.append(dict(tag=tag,T=T,x=float(x),difference=float(f),error_budget=float(2*eps),
                           sign=sign,ode_gap=delta,numerator=f.numerator,denominator=f.denominator))
        return sign
    for T in [4,1,8,16,32]:
        left=certify(T,F(35,100),'left');right=certify(T,F(51,100),'right')
        if T in [1,4]:assert left*right==-1
        if left*right<0:
            x=brentq(lambda a:diff(T,a),.35,.51,xtol=2.e-13)
            l=F(int(x*10**8)-1,10**8);h=l+F(3,10**8)
            assert certify(T,l,'near-left')*certify(T,h,'near-right')==-1
            for broken in [False,True]:
                v=physical(T,x,broken=broken);u=physical(T,x,True,broken)
                if not broken:assert max(abs(v-u))<1.e-8
                pairs.append(dict(T=T,broken=int(broken),x=x,center=v[0],q1=v[1],q2=v[2],q3=v[3],
                                  swap0=u[0],swap1=u[1],swap2=u[2],swap3=u[3],largest=max(abs(v-u))))
    for T in [1,4,8]:
        for x in np.linspace(.35,.51,33):
            v=physical(T,x)
            d=np.array([.2/(.2+.3),x/(x+.3)])
            var=1/12-1/(2*np.pi**2)
            lead=-(.4**2/12)*var*(d[0]-d[1])*(d.sum()-1)*T**4
            logs.append(dict(T=T,x=x,center=v[0],q1=v[1],q2=v[2],q3=v[3],difference=v[1]-v[2],leading=lead))
    save(name+'-data',logs);save(name+'-trials',rows);save(name+'-pairs',pairs)
    fig,(a,b)=figure(name,'Different strict winners can give the same complete record',(11.2,4.2))
    r=[i for i in logs if i['T']==4];X=[t['x'] for t in r]
    for i,col in [(1,blue),(2,orange)]:
        a.plot(X,[t[f'q{i}'] for t in r],color=col,label=f'Port {i}')
    x=pairs[0]['x']
    a.axvline(x,color=gray,lw=1,ls='--')
    a.scatter([x],[pairs[0]['q1']],color=green,s=38,zorder=4)
    a.legend(fontsize=8);a.ticklabel_format(useOffset=False,axis='y')
    a.set(xlabel='Share in branch 2',ylabel='Deposit / N',title='The crossing at T = 4')
    for ax,T,col in [(b,1,blue),(b,4,orange),(b,8,green)]:
        r=[i for i in logs if i['T']==T]
        ax.plot(X,[1.e6*t['difference']/T**4 for t in r],label=f'T = {T}',color=col)
    b.plot(X,[1.e6*t['leading']/8**4 for t in r],color=gray,ls='--',label='Short limit')
    b.axhline(0,color=gray,lw=.6)
    b.set(xlabel='Share in branch 2',ylabel='Difference × 10⁶ / T⁴',title='The bracket also fails at longer times')
    b.legend(ncol=2,fontsize=8)
    finish(fig,name)
if __name__=='__main__':test()
