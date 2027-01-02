"""Conserving two-site maps with a shared finite label inside each energy level."""
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq
from common import save


def check(x,y):
    assert abs(x-y)<1e-9,(x,y)


def cap(p,b):
    return np.dot(p,np.sqrt(1-b))**2+np.sum(np.sqrt(p[1:]*p[:-1]*b[:-1]))**2


def best_one(m):
    t=brentq(lambda t:1-m/(1+t)-m*t/(1-t)**2,0.,1-1e-12)
    x=m/(1-t*t)
    return np.array([x,1-x]),np.array([m/x,0.])


def grid(m,n):
    x=np.linspace(m,1,n+1)
    return np.max((1-x+np.sqrt(x*(x-m)))**2+m*(1-x))


def words(b,j,d):
    if d==0:
        yield (),1.
        return
    for u,w in enumerate((1-b[j],b[j])):
        if w>0:
            for tail,v in words(b,j+u,d-1):
                yield (u,)+tail,w*v


def reader(site,K,key):
    j,word=key
    u=word[0]
    before=j if site==0 else K-j
    after=before+(1-2*site)*u
    receipt=1-u if site==0 else u
    assert 0<=after<=K and after+receipt==before+1-site
    return (after if site==0 else K-after,word[1:]),receipt


def test(p,b,D,broken):
    K=len(p)-1
    # Matched local labels indexed by the left charge and length-l word.
    state={}
    for d in range(1,D+1):
        a=np.sqrt(2/(D+1))*np.sin(d*np.pi/(D+1))
        if broken and d%4 in (2,3):
            a*=-1
        for j,w in enumerate(p):
            for word,v in words(b,j,d):
                if w*v>0:
                    state[(j,word)]=a*np.sqrt(w*v)
    check(sum(v*v for v in state.values()),1.)
    used=[set(),set()]
    out=[defaultdict(float),defaultdict(float)]
    for z,a in state.items():
        L=reader(0,K,z)
        R=reader(1,K,z)
        for side,key in enumerate((L,R)):
            assert key not in used[side]
            used[side].add(key)
        assert L[0]==R[0] and L[1]+R[1]==1
        out[R[1]][R[0]]+=a
    rate=[sum(a*a for a in y.values()) for y in out]
    check(sum(rate),1.)
    check(rate[1],p@b)
    F=sum(sum(state.get(z,0.)*a for z,a in y.items())**2 for y in out)
    bound=cap(p,b)
    assert F<=(1-(rate[1]/K)**2)+1e-9
    if not broken:
        check(F,bound*np.cos(np.pi/(D+1))**2)
    else:
        assert F<.15*bound
    labels=len(set(state)|set(out[0])|set(out[1]))
    return dict(K=K,depth=D,labels=labels,broken=int(broken),M=rate[1],F=F,
                charge_cap=bound,simple_cap=1-rate[1]*(1-rate[1]),mean_cap=1-(rate[1]/K)**2)


def main():
    data=[]
    for m in (.08,.23,.5,.7,.97):
        p,b=best_one(m)
        a1,a2=grid(m,200),grid(m,20000)
        assert a1<=a2+1e-10 and -1e-10<cap(p,b)-a2<1e-7
        for D in (4,8,16,32,64,128):
            for broken in (False,True):
                data.append(dict(law="one",grid200=a1,grid20000=a2,**test(p,b,D,broken)))
    for kind,p,b in [("flat",np.ones(3)/3,np.array([.75,.75,0.])),
                     ("unequal",np.array([.21,.31,.36,.12]),np.array([.8,.6,.24,0.])),
                     ("forced",np.array([.5,.5,0.]),np.array([1.,1.,0.]))]:
        for D in (4,8,12,16,20,24,32):
            for broken in (False,True):
                z=test(p,b,D,broken)
                if kind=="flat" and D>=20 and not broken:
                    assert z["F"]>.75
                data.append(dict(law=kind,grid200="",grid20000="",**z))
    save("levelmemory-data",data)
    for z in data:
        if not z["broken"] and abs(z["M"]-.5)<1e-9 and z["depth"] in (20,128):
            print(z)


if __name__=="__main__":
    main()
