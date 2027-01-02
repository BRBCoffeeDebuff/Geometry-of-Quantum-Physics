"""50W. A billed reference, two real axes and one vacuum input."""
from itertools import product
from math import exp,sqrt
import numpy as np
from common import save
from paidref import forecast,score

signs=np.array(list(product([-1,1],repeat=2)))
W=np.column_stack([np.ones(4),signs,signs.prod(axis=1)])/2
assert np.allclose(W.T@W,np.eye(4),rtol=0,atol=1.e-14)


def best(B,h):
    c=(sqrt(1+h)+sqrt(1-h))/2
    return 1-.5*exp(-B)*(1+B*(1-c))


def responses(tag,B,eta=1.,nu=0.,phase=0.,fixed=False):
    if fixed:
        assert B==1
    records=[]
    for axis,s in product(range(2),[-1,1]):
        x=np.zeros(4,dtype=complex)
        x[0]=1
        x[axis+1]=s*np.exp(1j*phase)
        means=abs(W@x)**2*B*eta/2
        for bits in product([0,1],repeat=4):
            which=np.array(bits,dtype=bool)
            if fixed:
                assert nu==0
                prob=1-eta if not which.any() else (means[which].sum() if which.sum()==1 else 0.)
            else:
                off=np.exp(-means-nu)
                prob=np.prod(np.where(which,1-off,off))
            win=np.mean(signs[which,axis]==s) if which.any() else .5
            records.append(dict(case=tag,B=B,eta=eta,dark=nu,phase=phase,axis=axis,sign=s,
                                pattern="".join(str(a) for a in bits),prob=prob,win=win))
        assert abs(sum(z["prob"] for z in records[-16:])-1)<1.e-12
    return records,sum(z["prob"]*z["win"] for z in records)/4


def main():
    data=[]
    for B in [0.,.01,.1,.5,1.,2.,5.,12.]:
        for h in [0.,.57,1.,-1.]:
            for r in np.linspace(0.,1.,21):
                raw=forecast(B*r,B*(1-r),h)
                a=best(B,h)
                assert raw["late"]<=a+1.e-10
                if r==.5:
                    assert abs(raw["late"]-a)<1.e-10
                data.append(dict(B=B,hand=h,signal_share=r,limit=a,actual=raw["late"],gap=a-raw["late"]))
    save("fourlamps-splits",data)
    rec=[]
    results=[]
    for z in [("coherent",1.),("loss",1.,.9),("dark",1.,.9,.001),
              ("unlocked",1.,1.,0.,np.pi/2),("reversed",1.,1.,0.,np.pi),
              ("Fock",1.,1.,0.,0.,True),("Fock_loss",1.,.9,0.,0.,True)]:
        rows,P=responses(*z)
        rec+=rows
        results.append(dict(case=z[0],score=P))
    print(results)
    save("fourlamps-patterns",rec)
    save("fourlamps-controls",results)
    assert abs(results[3]["score"]-.5)<1.e-10 and abs(results[4]["score"]+best(1,0)-1)<1.e-10
    assert abs(results[5]["score"]-1)<1.e-10 and abs(results[6]["score"]-.95)<1.e-10
    rows=[]
    for B in np.linspace(0.,3.,151):
        _,P=responses("scan",B)
        _,Q=responses("loss",B,.9)
        assert max(abs(P-best(B,0.)),abs(Q-best(.9*B,0.)))<1.e-10
        k=int(B)
        a=score(k,.5,0)[1]*(k+1-B)+score(k+1,.5,0)[1]*(B-k)
        assert abs(a-min(1.,.5+.5*B))<1.e-10
        rows.append(dict(B=B,balanced=P,single=best(B,1.),fixed_mean=a,loss=Q,
                         fluctuating=.5*(.5+best(2*B,0.))))
    save("fourlamps-data",rows)


if __name__=="__main__":
    main()
