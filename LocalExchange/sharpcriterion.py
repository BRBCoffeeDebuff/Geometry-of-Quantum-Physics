"""Exact graph projection by rational moments vs Gauss-Laguerre."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_genlaguerre
from math import factorial
from fractions import Fraction as F

def project(k,d):
    def moment(i,b):
        return F(factorial(k+i)*(b+k+i+1),b**(k+i+2))
    A=[[moment(i+j,1) for j in range(d+1)]+[moment(i,2)] for i in range(d+1)]
    for j in range(d+1):
        A[j]=[x/A[j][j] for x in A[j]]
        for i in range(d+1):
            if i!=j:
                A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
    c=[r[-1] for r in A]
    err=1-sum(x*moment(j,2) for j,x in enumerate(c))/moment(0,3)
    return np.array(list(map(float,c))),float(err),float(moment(0,3))

name="sharpcriterion"
rng=np.random.default_rng(70026)
rows=[]
fig,(a,b)=figure(name,"An unbounded scale can still give unique local field observables",(10.9,4))
degrees=[0,2,5,9,14]
for k,col in zip([0,1,4,10],[blue,green,orange,gray]):
    integrated=[]
    tails=[]
    for d in degrees:
        coeff,err,target=project(k,d)
        assert not integrated or err<integrated[-1]
        integrated.append(err)
        residual=lambda x:np.polynomial.polynomial.polyval(x,coeff)-np.exp(-x)
        tails.append(abs(residual(120.)))
        for n in [48,120]:
            x,w=roots_genlaguerre(n,k)
            numeric=w@((1+x)*residual(x)**2)/target
            if n==120:
                assert abs(numeric-err)<1e-8
            rows.append(dict(k=k,d=d,order=n,exact=err,quadrature=numeric,
                             diff=abs(numeric-err),point1=abs(residual(1.)),point120=tails[-1]))
    a.semilogy(degrees,integrated,'o-',color=col,label=f"k = {k}")
    b.semilogy(degrees,tails,'o-',color=col)
a.set(xlabel="Polynomial degree",ylabel="Relative squared error",title="The weighted average improves")
a.legend(ncol=2)
b.set(xlabel="Polynomial degree",ylabel="Absolute error at v = 120",title="An extreme point can get worse")
save(name+"-data",rows)
rows=[]
for key,mu in [('fixed',np.exp(-2)),('exponential',1/3)]:
    risk=np.exp(-5000*(abs(mu-.235)-.01)**2/2)
    assert risk<.001
    for n in (25000,250000):
        gain=1 if key=='fixed' else rng.exponential(size=n)
        y=np.cos(2*np.sqrt(gain)*rng.normal(size=n))
        se=y.std(ddof=1)/np.sqrt(n)
        assert abs(y.mean()-mu)<5*se
        rows.append(dict(case=key,n=n,mean=y.mean(),se=se,exact=mu,risk5000=risk))
save(name+"-trials",rows)
finish(fig,name)
