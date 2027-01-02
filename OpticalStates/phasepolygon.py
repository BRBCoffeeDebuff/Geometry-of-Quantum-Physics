"""50H. Positivity over the marked preparations and affine chart changes."""
from itertools import product
from math import pi,sqrt,cos,sin,atan
import numpy as np
from scipy.optimize import linprog
from common import save
from turncut import rates,K,P
from phaseprice import maps,out
from twodials import S,quantum

ALPHA=atan(2*sqrt(3)/15)
ARC=pi/6


def vec(x):
    return np.stack([np.cos(x),np.sin(x)],axis=-1)


def polar(points):
    # Each side of the polygon gives one corner of the polar.
    return np.array([np.linalg.solve([p,q],[1.,1.])
                     for p,q in zip(points,np.roll(points,-1,axis=0))])


def test(name,ang,chart):
    V=vec(ang)@chart.T
    H=polar(V)
    assert (V@H.T).max()<1+1.e-10
    pairs=[(i,j) for i,j in product(range(0,12,2),range(1,12,2))]
    support=np.array([vec(ARC*i)+vec(ARC*j) for i,j in pairs])@chart.T
    LP=[]
    for w in support:
        ans=linprog(-w,A_ub=-V,b_ub=np.ones(len(V)),bounds=(None,None),method="highs")
        assert ans.success
        LP.append(-ans.fun)
    err=max(abs(np.array(LP)-(support@H.T).max(axis=1)))
    assert err<1.e-10
    return dict(preparations=name,points=len(V),gap=2-max(LP),error=err,
                max_radius=np.linalg.norm(H@chart,axis=1).max())


def direct(regular):
    score=0.
    for v in rates(0.)+rates(ARC):
        if v["kind"]!="mixed":
            continue
        u=v["phase"]
        if regular:
            u=round(2*u/ARC)*ARC/2
        s=np.array([1 if x=="+" else -1 for x in v["signs"]])
        n=np.flatnonzero((S==s).all(axis=1))[0]
        t=v["origin"]+np.array([int(x)-1 for x in v["sites"]])*2*pi/3
        score+=quantum(out(maps()["pair"],u),t)[n]/3
    return score


def main():
    a=ARC*np.arange(12)
    b=np.sort(np.r_[a,a+ARC-ALPHA])
    given=[v["phase"] for v in rates(0.)+rates(ARC)]
    dist=np.linalg.norm(vec(b)[:,None]-vec(given)[None,:],axis=2)
    assert max(dist.min(axis=0).max(),dist.min(axis=1).max())<1.e-10
    charts=[np.eye(2),np.array([[1.5,2.],[-.4,.6]])]
    rows=[];vertices=[]
    mark=2-2*cos(ARC/2)*cos(ALPHA/2)/cos((ARC-ALPHA)/2)
    for name,angles,expected in [("references",a,0.),("marked",b,mark),
                                   ("regular",np.arange(24)*ARC/2,K)]:
        for chart,M in enumerate(charts):
            r=test(name,angles,M)
            r["chart"]=chart
            assert abs(r["gap"]-expected)<1.e-10
            rows.append(r)
        for h in polar(vec(angles)):
            vertices.append(dict(polygon=name,x=h[0],y=h[1]))
    save("phasepolygon-data",rows)
    save("phasepolygon-vertices",vertices)
    q=(16-15*cos(ARC/2)-2*sqrt(3)*sin(ARC/2))/32
    assert abs(direct(True)-q)<1.e-10 and abs(direct(False)-4*P)<1.e-10
    assert mark>0 and q<1/16
    # Label records for the twelve distinct antipodal mixtures are disjoint.
    H=np.eye(24)
    mix=.5*(H[:12]+H[12:])
    assert abs(vec(b[:12])+vec(b[12:])).max()<1.e-10
    assert abs(mix[0]-mix[1]).sum()==2
    print(mark,K,4*P,q)


if __name__=="__main__":
    main()
