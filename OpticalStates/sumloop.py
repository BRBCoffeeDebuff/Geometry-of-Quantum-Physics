"""48D. Accumulating a real shift in a single leaky memory."""
from math import exp,sqrt
import numpy as np
from scipy.stats import binom
from common import save


def scatter(eta,compensate=True):
    # Columns of O map initial oscillator and fresh vacua to final oscillator and lost taps.
    # Columns of X map applied control labels to displacements of the same outputs.
    m=len(eta)+1
    O=np.eye(m)
    X=np.zeros_like(O)
    for j,t in enumerate([*eta,1.]):
        X[0,j]=1/sqrt(np.prod(eta[j:])) if compensate else 1.
        if j==m-1:break
        B=np.array([[sqrt(t),sqrt(1-t)],[sqrt(1-t),-sqrt(t)]])
        for a in O,X:
            a[[0,j+1]]=B@a[[0,j+1]]
    assert np.max(abs(O.T@O-np.eye(m)))<1.e-10
    return O,X


def propagate(eta,n,x,sgn=1):
    O,X=scatter(eta)
    m=len(x)
    assert np.allclose(X[0],1)
    p=np.eye(m+1)/2
    p[0,0]+=n
    p[-1,-1]+=n
    p[0,-1]=p[-1,0]=-sqrt(n*(n+1))
    # Momentum transfer, including retained partner after inverse two-mode squeezing.
    B=np.eye(m+1)
    B[:m,:m]=O
    k=O[0,0]*sqrt(n/(n+1))
    B[[0,-1]]=np.array([[1,k],[k,1]])@B[[0,-1]]/sqrt(1-k*k)
    cov=B@p@B.T
    assert abs(cov[0,0]-.5)<1.e-8 and np.linalg.norm(cov[0,1:])<1.e-8
    g=X[1:]@x
    h=np.r_[0.,g,0.]
    before=exp(-h@cov@h)
    h[-1]=-sgn*(h@cov[:,-1])/cov[-1,-1]
    after=exp(-h@cov@h)
    # Output signal for labels differing by one, on the isolated pure mode.
    gap=X[0,0]/sqrt(1-k*k)
    err=(1-sqrt(1-exp(-gap*gap)))/2
    return before,after,err


def project(eta,n,x):
    w=np.cumprod([1.,*eta])
    t=w[-1]
    if t==1:return 1.,1.,0.
    mass=-np.diff(w)/(1-t)
    running=np.cumsum(x)[:-1]
    a=running@mass
    r=(1-t)/t
    d=r*(mass@(running-a)**2)
    return exp(-d/2),exp(-(d+r*a*a/(1+2*n*(1-t)))/2),(1-sqrt(1-exp(-1/(1-t))))/2


def test():
    rows=[]
    controls=[]
    for tag,E in [('two',[.75,2/3]),('first',[.5,1]),('last',[1,.5]),('none',[1.,1.]),
                  ('unequal',[.94,.83,.7,.9]),('deep',[.5,.5,.5,.5])]:
        m=len(E)+1
        for i,j in [(0,1),(0,m-1),(1,m-1),(-1,-1)]:
            x=np.zeros(m)
            if i<0:x[[0,1,m-1]]=[1.,-2.,1.]
            else:x[[i,j]]=[2.,-2.]
            O,X=scatter(E,False)
            controls.append(dict(taps=tag,i=i,j=j,unadjusted_gap=X[0]@x,
                                 vacuum=exp(-np.linalg.norm(X@x)**2/2)))
            for n in (0,1,5,50,500):
                raw,v,err=propagate(E,n,x)
                wrong=propagate(E,n,x,-1)[1]
                cap,pred,limit=project(E,n,x)
                assert abs(pred-v)<1.e-8 and raw<=v+1.e-9 and wrong<=raw+1.e-9
                assert err>=limit-1.e-9
                rows.append(dict(taps=tag,i=i,j=j,n=n,ceiling=cap,recovered=v,projected=pred,
                                 raw=raw,wrong=wrong,dark=(1-v)/2,readerr=err,readlimit=limit))
    save("sumloop-data",rows)
    save("sumloop-control",controls)
    def risk(tag):
        return next(r['dark'] for r in rows if r['taps']==tag and r['n']==50 and (r['i'],r['j'])==(0,1))
    a=risk('first')+.003
    b=risk('two')-.003
    for n in range(1,2000):
        k=int(binom.ppf(.99,n,a))+1
        alpha=binom.sf(k-1,n,a)
        beta=binom.cdf(k-1,n,b)
        if max(alpha,beta)<.01:break
    assert max(alpha,beta)<.01
    save('sumloop-test',[dict(n=n,cut=k,alpha=alpha,beta=beta,small=a,large=b)])


def scan():
    rows=[]
    for z in np.linspace(0,1,101):
        w=1-.5*z
        E=[w,min(1.,.5/w)]
        x=[2.,-2.,0.]
        cap,_,_=project(E,50,x)
        vals=[propagate(E,n,x)[1] for n in (0,1,5,50)]
        rows.append(dict(fraction=z,limit=cap,vacuum=vals[0],one=vals[1],five=vals[2],fifty=vals[3]))
    save("sumloop-scan",rows)


if __name__=="__main__":
    test()
    scan()
