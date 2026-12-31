"""49V. Compare the three aligned signs with a classical record of the input."""
from math import sqrt,pi,ceil,log
from itertools import product
import numpy as np
from phaseprice import maps,out
from twodials import quantum,S
from sixrays import effective,vectors
from common import save

C=1/sqrt(2)
PRICE=2*C-1
H,L=5/8,3/8
HIGH,LOW=39/40,1/8
STRONG=np.abs(S.sum(axis=1))==3
SGN=np.sign(S.sum(axis=1))


def parent(r):
    # Rows and columns in the order plus, minus, no directional record.
    t=max(0,2*r-1)
    P=np.zeros((3,3,3))
    for i,u in enumerate([1,-1]):
        P[i,2]=(r-t)*np.array([1,u,0])/2
        P[2,i]=(r-t)*np.array([1,0,u])/2
        for j,v in enumerate([1,-1]):
            P[i,j]=t*np.array([1,C*u,C*v])/4
    P[2,2,0]=1-2*r+t
    return P


def checkparent():
    rows=[]
    for r in np.linspace(0,1,41):
        P=parent(r)
        amp=r-max(0,2*r-1)*(1-C)
        ref=np.array([[r/2,amp/2,0],[r/2,-amp/2,0],[1-r,0,0]])
        low=np.min(P[:,:,0]-np.linalg.norm(P[:,:,1:],axis=2))
        err=max(abs(P.sum(1)-ref).max(),abs(P.sum(0)-ref[:,[0,2,1]]).max())
        assert max(err,-low)<1.e-10
        rows.append(dict(rate=r,amplitude=amp,minimum=low,error=err,quantum=r*HIGH))
    save("unanimous-parent",rows)


def forecasts():
    rows=[]
    for eta,v in [(1.,1.),(.98,.995),(.95,.995),(.90,1.)]:
        r=H*eta**3
        mean=r*(HIGH*v-PRICE)
        limit=1-C
        gap=mean-limit
        margin=gap-.01
        n=ceil(4*(sqrt(log(100))+sqrt(log(10)))**2/margin**2) if margin>0 else 0
        cut=limit+.005+2*sqrt(log(100)/n) if n else 0.
        rows.append(dict(efficiency=eta,visibility=v,rate=r,score=mean,limit=limit,gap=gap,n=n,cut=cut))
    save("unanimous-design",rows)
    print(rows)
    # Independent score from the full 8 probabilities for the diagonal input design.
    test=rows[1]
    q=[]
    for t,a in product(pi/4+np.arange(4)*pi/2,[0,pi/2]):
        r=quantum(out(maps()["pair"],t),[a]*3)
        z=quantum(out(maps()["pair"],t+pi),[a]*3)
        p=(1+test["visibility"])*r/2+(1-test["visibility"])*z/2
        vals=np.where(STRONG,2*SGN*np.cos(t-a)-PRICE,0.)
        q.append(p@vals*test["efficiency"]**3)
    assert abs(np.mean(q)-test["score"])<1.e-10


def main():
    rng=np.random.default_rng(4922)
    rows=[]
    for a in [0,pi/2,*rng.uniform(-pi,pi,12)]:
        E=effective(np.full(3,a))
        p=np.where(STRONG,H/2,L/6)
        c=SGN*np.where(STRONG,HIGH,LOW)
        err=np.max(abs(E-np.column_stack([p,(p*c)[:,None]*vectors(a),np.zeros(8)])))
        for x in [0.,pi/2,pi,*rng.uniform(0,2*pi,9)]:
            obs=quantum(out(maps()["pair"],a+x),[a]*3)
            single=obs@S[:,0]
            maj=obs@SGN
            agree=obs[STRONG].sum()
            mean=obs@(SGN*STRONG)
            gap=max(abs(obs-p*(1+c*np.cos(x))))
            assert max(err,gap,abs(agree-H),abs(single-H*np.cos(x)),abs(maj-21/32*np.cos(x)),
                       abs(mean-H*HIGH*np.cos(x)))<1.e-10
            rows.append(dict(axis=a,delta=x,individual=single,majority=maj,agreement=agree,
                             signed_agreement=mean,conditional=mean/agree,effect=err,error=gap))
    save("unanimous-data",rows)
    checkparent()
    forecasts()


if __name__=="__main__":
    main()
