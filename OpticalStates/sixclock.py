"""51Z. Joint versus separate measurements using six phases and two settings."""
from math import pi,sqrt,comb
from itertools import product
import numpy as np
from scipy.stats import binom
from common import save


centers=np.arange(3)*2*pi/3
angles=np.arange(6)*pi/3
orders=np.arange(3)
c=np.array([3.,sqrt(6.),1.])/4
psi=np.exp(1j*np.outer(angles,orders))*c
sgn=np.sign(np.cos(angles[:,None]-centers))
joint=.5-sqrt(2)/4
separate=.5-sqrt(6)/6


def rows(phi):
    V=np.exp(-1j*np.outer(phi,orders))/sqrt(len(phi))
    assert abs(V.conj().T@V-np.eye(3)).max()<1.e-12
    return abs(psi@V.T)**2


def witnesses():
    pair=[(i,j) for i,j in product(range(3),repeat=2) if i!=j]
    phi=np.angle([np.exp(1j*centers[i])-np.exp(1j*centers[j]) for i,j in pair])
    common=rows(phi)
    x,y,z=c
    D=sqrt(3)/6*np.diag([x*y,x*y+y*z,y*z])
    assert abs(.5-np.trace(D)-joint)<1.e-12
    checks=[]
    for i,j in product(range(3),repeat=2):
        reward=psi.T@(((sgn[:,i]-sgn[:,j])/24)[:,None]*psi.conj())
        eig=np.linalg.eigvalsh(D-reward)
        assert eig[0]>-1.e-12
        checks.append(dict(first=i,second=j,lowest=eig[0],middle=eig[1],highest=eig[2]))
    save("sixclock-dual",checks)
    full=[]
    for b in range(2):
        M=np.eye(3)[[p[b] for p in pair]]
        early=rows(centers+pi*b)
        delayed=common@M
        wrong=(1-(-1)**b*sgn)/2
        for k in range(6):
            full.append(dict(setting=b,input=k,
                       direct0=early[k,0],direct1=early[k,1],direct2=early[k,2],
                       common0=delayed[k,0],common1=delayed[k,1],common2=delayed[k,2],
                       direct_error=early[k]@wrong[k],common_error=delayed[k]@wrong[k],
                       random_error=wrong[k].mean(),label_error=wrong[k].min()))
    for label,ref in [("direct",separate),("common",joint),("random",.5),("label",0.)]:
        assert abs(np.mean([r[label+"_error"] for r in full])-ref)<1.e-12
    save("sixclock-data",full)


def threshold():
    n=3000
    s=term=43**n
    den=50**n
    k=0
    while True:
        term,r=divmod(term*7*(n-k),43*(k+1))
        assert r==0
        if (s+term)*40>den:
            break
        k+=1
        s+=term
    assert s*40<=den and abs(binom.cdf(k,n,.14)-s/den)<1.e-10
    return k,s/den


def loss(eta):
    from triplet import masks,enumerate_clicks,scramble
    stats=[]
    for b in range(2):
        p=rows(centers+pi*b)
        m=masks(p,eta)
        assert abs(m-enumerate_clicks(p,eta)).max()<1.e-10
        m=m*(1-scramble)+scramble*m.mean(axis=0)
        singles=m[:,[1,2,4]]
        scores=singles+(1-singles.sum(axis=1))[:,None]/3
        e=np.sum(scores*(1-(-1)**b*sgn)/2,axis=1)
        stats.append([m[:,0].mean(),singles.sum(axis=1).mean(),
                      m[:,[3,5,6]].sum(axis=1).mean(),m[:,7].mean(),e.mean()])
    return np.mean(stats,axis=0)


def main():
    witnesses()
    assert .98*joint-.003>.14
    k,size=threshold()
    scan=[]
    for r in range(80,101):
        p0,p1,p2,p3,e=loss(r/100)
        assert abs(p0+p1+p2+p3-1)<1.e-10
        scan.append(dict(eta=r/100,no_click=p0,one=p1,two=p2,three=p3,
               risk=e,cutoff=k,size=size,power=binom.cdf(k,3000,e)))
    save("sixclock-loss",scan)
    print(joint,separate,scan[15])


if __name__=="__main__":
    main()
