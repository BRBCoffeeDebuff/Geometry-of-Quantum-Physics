"""48T. A tailored receiver for the two hidden-polarization mixtures."""
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
from math import sqrt,pi
from darkmode import delay,count,threshold
from common import save

C=delay(np.zeros(3))
eff=.9


def gap(w):
    p=abs(w.conj()@C)**2
    x,y,z=p[...,0],p[...,1],p[...,2]
    return y*y*((y-x-z)**2-4*x*z)


def measure(w):
    return count(sqrt(eff)*(w.conj()@C)[None,:])


def pair(i,j,a,b):
    return np.cos(a)[...,None]*np.eye(4)[i]+(np.sin(a)*np.exp(1j*b))[...,None]*np.eye(4)[j]


def main():
    rng=np.random.default_rng(4820)
    r=sqrt(2)-1
    best=np.array([r,1,1,r])/sqrt(2+2*r*r)
    limit=1/(16*(1+r*r)**4)
    short=27/4096
    rows=[]
    test=[]
    for name,w in [('one',np.eye(4)[1]),('sum',pair(1,2,pi/4,0)),
                   ('difference',pair(1,2,pi/4,pi)),('pair',pair(1,2,pi/4,pi/3)),
                   ('equal',np.ones(4)/2),('optimal',best)]:
        p=measure(w)
        h=gap(w)
        if name=='optimal':assert abs(h+limit)<1.e-9
        if name=='pair':assert abs(h+short)<1.e-9
        if name in ['one','sum','difference']:assert abs(h)<1.e-12
        d=p[0]-p[1]
        assert np.max(abs(d-eff**4*h*np.array([1,-4,6,-4,1])/30))<1.e-8
        rows.append(dict(shape=name,H=h,TV=np.sum(abs(d))/2,threshold=abs(d[0]),
                         one_A=p[0,1],one_B=p[1,1],one_gap=d[1],odd_A=p[0,1::2].sum(),
                         odd_B=p[1,1::2].sum()))
        if name in ['pair','equal','optimal']:
            for bias in [.001,0.]:
                test.append(dict(shape=name,**threshold(p[1,1],p[0,1],bias)))
    save("shortmix-data",rows)
    save("shortmix-test",test)
    scan=[]
    for na,nb in [(18,53),(74,53),(74,211),(96,216)]:
        for i,j in combinations(range(4),2):
            a=np.linspace(0,pi/2,na+1)
            b=np.arange(nb)*2*pi/nb
            W=pair(i,j,a[:,None],b[None,:])
            Y=abs(gap(W))
            k,l=np.unravel_index(Y.argmax(),Y.shape)
            act=measure(W[k,l])
            assert abs(30*(act[0,0]-act[1,0])/eff**4-gap(W[k,l]))<1.e-8
            assert Y[k,l]<=short+1.e-8
            scan.append(dict(splits=na,phases=nb,first=i+1,second=j+1,peak=Y[k,l],
                             angle=a[k],phase=b[l]))
    save("shortmix-scan",scan)
    rows=[]
    for j in range(32):
        def vector(x):
            v=x[:4]+1j*x[4:]
            return v/np.linalg.norm(v)
        def score(x):
            u=vector(x)
            a,b,c=abs(np.convolve(u,[.5,.5],'valid'))
            return -(b**4*abs((b-a-c)*(b+a+c)*(b-a+c)*(b+a-c)))
        x=rng.normal(size=8)
        opt=minimize(score,x,method="BFGS",tol=1.e-10)
        w=vector(opt.x)
        act=measure(w)
        num=abs((act[0,1]-act[1,1])*30/4/eff**4)
        assert num<=limit+1.e-8 and abs(num+opt.fun)<1.e-8
        rows.append(dict(start=j,local=num,distance=limit-num,gradient=np.linalg.norm(opt.jac)))
    assert min(t["distance"] for t in rows)<1.e-8
    save("shortmix-fit",rows)
    save("shortmix-angle",[dict(phase=p,one_gap=-4*eff**4*gap(pair(1,2,pi/4,p))/30)
                           for p in np.linspace(0,pi,181)])


if __name__=="__main__":main()
