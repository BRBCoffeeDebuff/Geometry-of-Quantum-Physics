"""Three matched readers on a uniformly oriented complex splitter."""
from math import comb
import numpy as np
from common import save

rng=np.random.default_rng(55610)
rows=[]


def near(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def occupations(n):
    return np.array([(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)])


def records(f,n):
    p=f[occupations(n)]
    a,b,c=p.T
    none=(1-a)*(1-b)*(1-c)
    one=a*(1-b)*(1-c)+b*(1-a)*(1-c)+c*(1-a)*(1-b)
    both=a*b*(1-c)+b*c*(1-a)+c*a*(1-b)
    return np.array([none,one,both,a*b*c]).T


def score(f,n):
    return records(f,n)@np.array([1,0,1,4])


def average(f,n):
    v=score(f,n)
    return v.mean()


def response_score(f,n):
    # Triangular quadratic form, allowing a last enumeration axis.
    i=np.arange(n+1)
    w=(n+1-i)
    a=np.outer(i*0+1,i*0+1)*(np.add.outer(i,i)<=n)
    t=comb(n+2,2)
    return 1+(-3*(f@w)+6*((f@a)*f).sum(axis=-1))/t


def optimize(n):
    # High occupations are linear. For fixed total of the low responses at
    # most one low coordinate needs to be fractional. Scan all choices.
    X=((np.arange(2**(n+1))[:,None]>>np.arange(n+1))&1).astype(float)
    best=1e20
    for j in range(n//2+1):
        z=X[X[:,j]==0].copy()
        y0=response_score(z,n)
        z[:,j]=1.
        y1=response_score(z,n)
        a=6/comb(n+2,2)
        z[:,j]=np.clip((a+y0-y1)/(2*a),0,1)
        vals=response_score(z,n)
        i=vals.argmin()
        if vals[i]<best:
            best=vals[i]
            opt=z[i].copy()
    near(average(opt,n),best)
    return best,opt


def integrate(f,n,num):
    # Stick coordinates with their Jacobian and direct multinomial amplitudes.
    t,w=np.polynomial.legendre.leggauss(num)
    t=(1+t)/2
    w=w/2
    k=occupations(n)
    coeff=np.array([comb(n,i)*comb(n-i,j) for i,j,_ in k],float)
    U=score(f,n)
    total=0.
    for a,v in zip(t,w):
        P=np.array([np.full_like(t,a),(1-a)*t,(1-a)*(1-t)]).T
        mass=(P[:,None,:]**k).prod(axis=2)*coeff
        near(mass.sum(axis=1),1.)
        total+=2*(1-a)*v*(w@mass@U)
    return total


def haar(f,n,L):
    x=rng.normal(size=(L,3,2))
    p=(x*x).sum(axis=2)
    p/=p.sum(axis=1)[:,None]
    a=rng.binomial(n,p[:,0])
    b=rng.binomial(n-a,p[:,1]/(1-p[:,0]))
    u=np.stack((a,b,n-a-b),axis=1)
    y=(rng.random(u.shape)<f[u]).sum(axis=1)
    v=(y-1)**2
    return v.mean(),v.std(ddof=1)/np.sqrt(L)


def put(case,n,exact,other="",se="",extra=""):
    rows.append(dict(case=case,n=n,score=exact,comparison=other,se=se,extra=extra))


def main():
    for n in range(14):
        v,f=optimize(n)
        assert n==1 or v>=.1-1e-8
        if n in [0,1,2,3]:
            near(v,[.625,0.,.25,.1][n])
        put("optimum",n,float(v),average(f,n),extra=" ".join("%.7g"%x for x in f))
    for n in [2,3,4,5,7,11,20,37]:
        for i in range(4):
            f=rng.random(n+1)
            v=average(f,n)
            a,b=integrate(f,n,21),integrate(f,n,31)
            near([a,b,response_score(f,n)],v)
            put("quadrature",n,v,a,extra=b)
    for n in [1,2,3,5,10,37,128,400]:
        k=np.arange(n+1)
        for label,f in [("any",np.sign(k)),("two",(k>1).astype(float)),
                        ("parity",k%2),("threshold",(k>3*n/7).astype(float))]:
            v=average(f,n)
            near(v,response_score(f,n))
            for L in [10000,160000]:
                m,se=haar(f,n,L)
                assert abs(m-v)<=6*se+1e-8
                put(label,n,v,m,se,L)
        # A predetermined or secretly chosen active reader.
        put("one_active",n,2/(n+2),extra=(2/3)**n)
    for n in [3,5,7,21,201]:
        y=np.arange(n+1)
        assert np.all(y%2+(n-y)%2==1)
        put("two_ports",n,0)
    for n in [3,7,20,35]:
        f=(np.arange(n+1)>3*n/7).astype(float)
        k=occupations(n)
        pm=np.array([comb(n,i)*comb(n-i,j)/3**n for i,j,_ in k])
        near(pm.sum(),1.)
        put("balanced",n,pm@score(f,n),average(f,n))
    save("threereaders-data",rows)
    print(len(rows),rows[:5])


if __name__=="__main__":
    main()
