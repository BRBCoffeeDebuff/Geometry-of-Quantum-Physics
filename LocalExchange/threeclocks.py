"""Compare distinct-sample products without a fitted pulse scale."""
from fractions import Fraction as F
from itertools import product
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.integrate import quad
from scipy.linalg import expm
name='threeclocks'
def g(x,n):
    return (1+x)**2*((5+5*x)/(6+x))**(1/(n+1))
def avg(d,p,n):
    if d==0: return g(1,n)**p
    return d*quad(lambda x:g(x,n)**p*(1-x)**(d-1),0.,1.,epsrel=1e-13,epsabs=1e-13)[0]
def number(m,n):
    return (m-2)/(m-1)*avg(m-3,2,n)/avg(m-2,1,n)**2
# Rational brackets by integer powers with no decimal root calls.
def brackets(M,n,m):
    S=10**7
    def root(i):
        lo,hi=0,2*S
        y=S**(n+1)*(5*M+5*i)
        while hi>lo+1:
            j=(lo+hi)//2
            if j**(n+1)*(6*M+i)<=y: lo=j
            else: hi=j
        assert lo**(n+1)*(6*M+i)<=y<hi**(n+1)*(6*M+i)
        return tuple(F((M+i)**2*j,M**2*S) for j in (lo,hi))
    points=[root(i) for i in range(M+1)]
    def mean(d,p,side):
        if d==0: return points[-1][side]**p
        total=sum(((M-i)**d-(M-i-1)**d)*points[i+side][side]**p for i in range(M))
        return total/M**d
    return [F(m-2,m-1)*mean(m-3,2,s)/mean(m-2,1,1-s)**2 for s in (0,1)]
rows,tests=[],[]
def bound(x,up):
    v=x*10**6
    return (-((-v.numerator)//v.denominator) if up else v.numerator//v.denominator)/10**6
for n in [4,2]:
    for M in (32,128,512,2048):
        intervals={}
        for m in (3,4,8):
            L,U=brackets(M,n,m)
            intervals[m]=L,U
            val=number(m,n)
            assert L<val<U
            rows.append(dict(n=n,cells=M,m=m,low=bound(L,0),high=bound(U,1),quad=val))
        a,b=intervals[3]
        c,d=intervals[4]
        tests.append(dict(n=n,cells=M,lower=bound(a/d,0),upper=bound(b/c,1),quad=number(3,n)/number(4,n)))
        if M>=128: assert a>d
save(name+'-data',rows)
save(name+'-trials',tests)
# Finite genealogy check. Independently evolve block counts and sample first events.
rng=np.random.default_rng(8418)
examples=[]
for mode in ('binary','half','all','mixture'):
    # states are 1,2,3 separate ancestral lines
    if mode=='binary': Q=np.array([[0.,0,0],[1,-1,0],[0,3,-3]])
    else:
        u={'all':1.,'half':.5,'mixture':.5}[mode]
        Q=np.array([[0.,0,0],[1,-1,0],[u,3*(1-u),-(3-2*u)]])
    for t in (.25,1.,2.,3.):
        if mode=='mixture':
            # Choose the process once, then keep the unobserved rate class.
            P=(expm(Q*t*.5)+expm(Q*t*1.5))/2
            factor=rng.choice([.5,1.5],size=200000)
        else:
            P=expm(Q*t)
            factor=np.ones(200000)
        p2,p3=np.diag(P)[1:]
        x=[(rng.exponential(size=len(factor))>t*factor*rate).mean() for rate in (1,-Q[2,2])]
        for v,w in zip(x,[p2,p3]):
            assert abs(v-w)<6*np.sqrt(w*(1-w)/len(factor))
        examples.append(dict(mode=mode,t=t,R2=p2,R3=p3,MC2=x[0],MC3=x[1],ratio=p3/p2**2,
                              trials=len(factor)))
save(name+'-process',examples)
fig,(a,b)=figure(name,'A clock change cannot remove this discrepancy',(10.45,4.15))
for mode,c,label in [('binary',gray,'Pair mergers'),('half',blue,'Half copied'),('all',orange,'One jump')]:
    sel=[z for z in examples if z['mode']==mode]
    a.plot([z['R2'] for z in sel],[z['R3'] for z in sel],'o-',label=label,color=c)
a.set(xscale='log',yscale='log',xlabel='Normalized pair product',ylabel='Normalized triple product',title='One process, different clocks')
a.legend(fontsize=8.7)
for n,c,label in [(4,blue,'Quadratic link'),(2,orange,'Linear link')]:
    M=np.arange(3,17)
    b.plot(M,[number(j,n)/number(4,n) for j in M],'.-',color=c,label=label)
b.axhline(1,color=gray,ls=':')
b.set(xlabel='Physical port count',ylabel='Ratio relative to four ports',title='Sweep limit after canceling the clock')
b.set_xticks([3,4,6,8,10,12,14,16])
b.legend(fontsize=9)
finish(fig,name)
print(tests[3],tests[-1])
