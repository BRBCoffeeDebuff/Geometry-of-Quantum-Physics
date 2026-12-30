"""Coherent four-history filter and a separately measured half-turn record."""
from itertools import product
import numpy as np
from common import save


def close(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1e-8,(x,y)


def grid(d,m):
    return np.array(list(product(range(d),repeat=m)))


def spectral(d,m):
    k=grid(d,m)
    g=grid(2,m)
    a=k@g.T%d
    b=(k.sum(axis=1,keepdims=True)-a)%d
    good=((a==0)&(b==1))|((a==1)&(b==0))
    deg=((2*a-1)%d==0)&((2*b-1)%d==0)
    dark=(~good+.5*deg).mean(axis=1)/4
    bad=(k.sum(axis=1)!=1)
    wrong=(np.sum(k%2,axis=1)!=1) if d%2==0 else np.zeros(len(k))
    if d>=3:
        close(dark[~bad],0.)
        assert np.all(16*dark+1e-8>=bad)
        if m>=3 and (d%2==0 or d>3):
            close(min(dark[bad]),1/16)
    return dark,bad,wrong


def scalarcheck(d,m):
    k=grid(d,m)
    v=grid(d,2)
    u=np.exp(2j*np.pi*v/d)
    z=0
    for g in grid(2,m):
        h=np.outer(g,v[:,0])+np.outer(1-g,v[:,1])
        t=np.exp(2j*np.pi*(k@h%d)/d)
        r=(t*t-(u[:,0]+u[:,1])*t+u[:,0]*u[:,1])/4
        z=z+(abs(r)**2).mean(axis=1)/2**m
    close(z,spectral(d,m)[0])


def probes(d,F):
    m=F.ndim-1
    groups=grid(2,m)
    rates=[]
    for g in groups:
        for a,b in product(range(d),repeat=2):
            h=g*a+(1-g)*b
            U=np.exp(2j*np.pi*np.array([a,b])/d)
            first=np.roll(F,-h,axis=tuple(range(m)))
            last=np.roll(first,-h,axis=tuple(range(m)))
            r=(last-U[0]*first-U[1]*first+np.prod(U)*F)/4
            rates.append((abs(r)**2).sum(axis=-1).mean())
    # All binary control histories, then a Hadamard transformation.
    S=np.stack([np.roll(F,-b*(d//2),axis=tuple(range(m))) for b in groups])
    out=np.tensordot((-1.)**(groups@groups.T)/len(groups),S,axes=(1,0))
    probs=(abs(out)**2).sum(axis=-1)
    close(probs.sum(axis=0),1.)
    q=probs[groups.sum(axis=1)!=1].sum(axis=0)
    return np.mean(rates),q.mean(),q.flat[0]


def check(label,d,x,F):
    m=F.ndim-1
    close((abs(F)**2).sum(axis=-1),1.)
    V=np.fft.fftn(F,axes=tuple(range(m)),norm="forward")
    p=(abs(V)**2).sum(axis=-1).ravel()
    z,B,Q=spectral(d,m)
    close(p.sum(),1.)
    u,v,q=probes(d,F)
    close([u,v],[p@z,p@Q])
    if label=="sharp" and d>2:
        close([u,v],[1/16,1])
    if label=="binary":
        close([u,v],[0,1])
    if label=="spike":
        close([v,q],[2.5/d**3,5/16])
    if label=="paths":
        close([v,u,p@B],0.)
    return dict(case=label,levels=d,arms=m,parameter=x,dark=u,outside=p@B,
                wrong=v,at_zero=q,cap=16*u)


def main():
    rows=[]
    for d in [2,3,4,5,6,8]:
        for m in [2,3,4,5]:
            if d**m<=4096:
                scalarcheck(d,m)
                z,B,Q=spectral(d,m)
                rows.append(dict(case="all_modes",levels=d,arms=m,parameter=d**m,
                                 dark=min(z[B]),outside=1,wrong="",at_zero="",cap=16*min(z[B])))
    for d in [2,4,6,8,10,12,16]:
        t=2*np.pi*grid(d,3).reshape(d,d,d,3)/d
        U=np.exp(1j*t)
        s=U[...,0:1]*U[...,1:2]*U[...,2:3].conj()
        rows.append(check("binary" if d==2 else "sharp",d,0,s))
        rows.append(check("paths",d,0,U/np.sqrt(3)))
        if d>2:
            y=U[...,0:1].copy()
            y[0,0,0]*=-1
            rows.append(check("spike",d,0,y))
    d=6
    for x in np.linspace(0,3,17):
        A,B,C=(2*np.pi*grid(d,3).T/d).reshape(3,d,d,d)
        F=np.stack((np.exp(1j*A)*np.cos(x*np.sin(B-C)),
                    np.exp(1j*B)*np.sin(x*np.sin(B-C))),axis=-1)
        rows.append(check("interacting",d,x,F))
    save("twogroups-data",rows)
    print(len(rows),rows[-18],rows[-1])


if __name__=="__main__":
    main()
