"""Continuous division on a triangle, including arbitrary binned responses."""
import numpy as np
from common import save

rng=np.random.default_rng(55611)
data=[]


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def put(tag,setting,val,check="",se="",number=""):
    data.append(dict(case=tag,setting=setting,score=val,comparison=check,se=se,launches=number))


def triangle(f):
    k=len(f)
    i=np.arange(k)
    P=(np.add.outer(i,i)<k-1)*2.+(np.add.outer(i,i)==k-1)
    P/=k*k
    close(P.sum(),1.)
    return 1-3*(P.sum(axis=1)@f)+6*(f@P@f)


def best(k):
    # Exact triangle areas. All high responses can be binary, then at
    # most one low response is fractional at a global minimum.
    m=k//2
    high=((np.arange(1<<m)[:,None]>>np.arange(m))&1).astype(float)
    y=np.cumsum(high,axis=1)[:,::-1]
    i=np.arange(m)
    c=-3*(2*k-2*i-1)+12*(2*y-high[:,::-1])
    order=np.argsort(c,axis=1)
    c.sort(axis=1)
    e=k*k-3*(high@(2*m-2*i-1))
    ans=1e9
    for j in range(m):
        f=np.clip(-c[:,j]/24-j,0,1)
        a=e+c[:,:j].sum(axis=1)+c[:,j]*f+12*(j+f)**2
        idx=a.argmin()
        if a[idx]<ans:
            ans=a[idx]
            low=np.zeros(m)
            low[order[idx,:j]]=1.
            low[order[idx,j]]=f[idx]
            close(triangle(np.r_[low,high[idx]]),ans/k**2)
    return ans/k**2


def threshold(t):
    return 1-3*(1-t)**2+6*max(0,1-2*t)**2


def draw(n):
    a=rng.normal(size=(n,3,2))
    a=(a*a).sum(axis=2)
    return a/a.sum(axis=1,keepdims=True)


def main():
    for k in range(2,33,2):
        v=best(k)
        assert v>=1/7-1e-8
        if k%14==0:
            close(v,1/7)
        for i in range(k+1):
            close(triangle((np.arange(k)>=i).astype(float)),threshold(i/k))
        for i in range(200):
            assert triangle(rng.random(k))>=v-1e-8
        put("optimized_bins",k,v,threshold(round(3*k/7)/k))
    for i in range(101):
        put("threshold",i/100,threshold(i/100))
    close(threshold(3/7),1/7)
    for L in [10000,250000]:
        p=draw(L)
        pulse=np.exp(rng.normal(size=L))[:,None]
        for name,f in [("optimal",(p>3/7)*1.),("soft",p),
                       ("dim",1-np.exp(-p)),("noisy",(p*pulse>3/7)*1.),
                       ("scaled",(p*pulse>pulse*3/7)*1.),
                       ("global",np.eye(3)[p.argmax(axis=1)]),
                       ("parity",np.floor(7*p)%2)]:
            C=(rng.random(p.shape)<f).sum(axis=1)
            u=(C-1)**2
            s=u.std(ddof=1)/np.sqrt(L)
            t=u.mean()
            th={"optimal":1/7,"scaled":1/7,"soft":.5,"global":0.}.get(name,"")
            if th!="":
                assert abs(t-th)<6*s+1e-8
            put(name,1,t,th,s,L)
            if name=="optimal":
                close(sum(np.bincount(C,minlength=4))/L,1.)
                for j,v in enumerate(np.bincount(C,minlength=4)):
                    put("frequency",j,v/L,[4/49,42/49,3/49,0][j],"",L)
    # Fixed unequal menu. The response memorizes the (unique) largest entry of
    # each possible splitter, with no need to identify the other two entries.
    p=draw(24)
    assert len(set(p.ravel()))==p.size
    lights=np.isin(p,p.max(axis=1))
    close(lights.sum(axis=1),1.)
    put("menu",24,0.)
    for h in [.25,.5,.75,.9,1.]:
        put("single_photon",h,1-h)
        put("balanced",h,1-3*h+6*h*h)
    save("continuousports-data",data)
    print(len(data),data[:8],data[-22:-18])


if __name__=="__main__":
    main()
