"""Finite local bounds and an allocation control invisible in every pair."""
from math import sqrt,log,ceil
import numpy as np
from common import save
from weak import packets


def examine(n,kept,name):
    # Integrate independent addresses over the full grid. The correlated
    # ensemble is uniform over triples having even parity of leading bits.
    xyz = np.indices((n,n,n)).reshape(3,-1)
    mask = np.zeros(n,bool)
    mask[kept] = True
    p = mask.mean()
    sel = mask[xyz].sum(axis=0)
    parity = (xyz>=n//2).sum(axis=0)%2
    # An independent optical calculation for the grouped probability.
    q = abs(packets(np.array([[sqrt(1-p)],[sqrt(p)]]),3)[:,0])**2
    out = []
    for key,valid in (("independent",parity>=0),("parity",parity==0)):
        cnt = sel[valid]
        freq = np.bincount(cnt,minlength=4)/len(cnt)
        err = max(np.max(abs(np.bincount(xyz[i,valid]*n+xyz[j,valid],
                              minlength=n*n)/len(cnt)-1/n**2)) for i,j in ((0,1),(0,2),(1,2)))
        assert err<1e-12
        if key=="independent":
            assert max(abs(freq-q))<1e-9
        assert abs(cnt.mean()-3*p)<1e-9 and abs(cnt.var()-3*p*(1-p))<1e-9
        assert 1-freq[0]<=3*p+1e-10
        out.append(dict(cells=n,region=name,fraction=p,law=key,mean=cnt.mean(),variance=cnt.var(),
                        positive=1-freq[0],odd=freq[1]+freq[3],p0=freq[0],p1=freq[1],
                        p2=freq[2],p3=freq[3],pair_error=err))
    return out


def single(name,lam,h):
    # Choose ONE cell with probability lam[i]. The mark has the two conditional
    # values in h[i]. Compute all single-cell statistics, including the vacuum.
    lam,h = np.array(lam),np.array(h)
    assert np.all(h>=0) and abs(sum(lam)-1)<1e-12
    tau = lam*h.mean(axis=1)
    v = lam*(h*h).mean(axis=1)-tau*tau
    d = lam*(h>0).mean(axis=1)
    spread = lam@(((h-1)**2*(h>0)).mean(axis=1))
    error = lam@np.abs(h-np.rint(h)).mean(axis=1)
    assert max(v-lam)<1e-9 and max(d-lam)<1e-12 and abs(sum(tau)-1)<1e-10
    assert abs(spread-(sum(v)+sum(tau*tau)+sum(d)-2*sum(tau)))<1e-10
    assert spread<=tau@tau+1e-10 and error<=sqrt(spread)+1e-9
    assert np.max(tau-lam/np.sqrt(1-lam))<1e-10
    return dict(case=name,cells=len(lam),max_budget=max(lam),mean=sum(tau),
                max_deviation=max(abs(tau-lam)),sum_variance=sum(v),occupied=sum(d),
                squared_error=spread,squared_bound=tau@tau,coarse_error=error,
                coarse_bound=sqrt(tau@tau))


def main():
    masks = []
    for n in (4,8,16,32,64):
        for name,sel in (("right",slice(n//2,n)),("tiny",[0]),("alternating",slice(0,n,2))):
            masks.extend(examine(n,sel,name))
    for name,sel in (("three eighths",slice(0,6)),("five sixteenths",slice(0,5)),
                     ("scattered",[0,1,4,6,9,12,14])):
        masks.extend(examine(16,sel,name))
    save("local-data",masks)
    bounds = []
    for n in (4,8,16,32,64,128,256,512,1024,4096,16384):
        l = np.full(n,1/n)
        bounds.append(single("finite",l,np.tile([1-1/sqrt(n),1+1/sqrt(n)],(n,1))))
        # Saturate the one-cell mean bound on half and compensate in the others.
        a = 1/sqrt(1-1/n)
        h = np.repeat(np.array([a,2-a]),n//2)
        bounds.append(single("shift",l,np.stack([h,h],axis=1)))
    l = np.array([0.,.1,.3,.15,.45])
    h = np.column_stack((1-np.sqrt(l),1+np.sqrt(l)))
    bounds.append(single("uneven",l,h))
    save("local-bounds",bounds)
    # A fixed positive threshold lets a smooth deposit appear silent after enough splitting.
    save("local-threshold",[dict(cells=n,whole=1,ideal_occupied=n,measured_occupied=n*int(1/n>.02),
                           recorded_total=int(1/n>.02),true_total=1) for n in (4,8,16,32,64,128,256)])
    save("local-test",[dict(independent=.5,parity=0,threshold=.25,bias=.02,risk=.01,
                            trials=ceil(log(100)/(2*(.25-.02)**2)))])


if __name__=="__main__":
    main()
