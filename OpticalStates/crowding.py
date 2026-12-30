"""46O. Distance of calibrated profiles to mixtures and optical failure rates."""
from math import ceil,log2,pi,sqrt
import numpy as np
from scipy.spatial.distance import pdist
from scipy.stats import binom
from common import save
from arcaddress import arc,bits,choi

C=8*(1+sqrt(2))**2
W=.5


def sphere(d):
    # Three coordinate axes plus a patch of a normalized square grid.
    k=ceil(sqrt(d-3))
    extra=np.array([(x,y,1.) for x in np.linspace(.35,.95,k)
                    for y in np.linspace(.35,.95,k)])[:d-3]
    return np.hstack([np.eye(3),(extra/np.linalg.norm(extra,axis=1)[:,None]).T])


def parity(d):
    k=ceil(log2(d+1))
    Y=np.array([[(i&j).bit_count()%2 for j in range(1,d+1)]
                for i in range(1,2**k)],float)
    assert np.all((Y.sum(axis=1)>0)&(Y.sum(axis=1)<d))
    rng=np.random.default_rng(461500+d)
    if len(Y)<=8*k:
        return Y
    for attempt in range(10000):
        S=Y[rng.choice(len(Y),8*k,replace=False)]
        if np.min(pdist(np.vstack([np.zeros(len(S)),S.T]),'hamming'))>=.25:
            return S
    raise ArithmeticError


def project(points):
    """Active set projection of zero onto hull of offset points in rows.
    At each step use a supporting direction to certify the remaining error.
    """
    n=len(points)
    active=[np.argmin(np.sum(points**2,axis=1))]
    w=np.array([1.])
    for step in range(2000):
        r=w@points[active]
        dist=np.linalg.norm(r)
        lb=0. if dist<1.e-13 else max(0.,np.min(points@(r/dist)))
        if dist-lb<1.e-10:
            weights=np.zeros(n)
            weights[active]=w
            assert min(weights)>=-1.e-12 and abs(sum(w)-1)<1.e-10
            return lb,dist,weights
        i=int(np.argmin(points@r))
        assert i not in active
        active.append(i)
        w=np.r_[w,0.]
        for inner in range(n+1):
            P=points[active]
            b=np.linalg.lstsq((P[1:]-P[0]).T,-P[0],rcond=None)[0]
            u=np.r_[1-b.sum(),b]
            if u.min()>=0:
                w=u
                break
            step_size=min(w[u<0]/(w[u<0]-u[u<0]))
            w=w+step_size*(u-w)
            keep=w>1.e-13
            active=[i for i,k in zip(active,keep) if k]
            w=w[keep]/w[keep].sum()
        else:
            raise ArithmeticError
    raise ArithmeticError


def compare(d,name,Y,details):
    m=len(Y)
    supply=np.vstack([Y.T,np.zeros(m)])
    opt=[]
    for j in range(d):
        rest=np.delete(supply,j,axis=0)
        low,high,choice=project((rest-Y[:,j])/sqrt(m))
        opt.append((high,j,low,np.insert(choice,j,0.)))
    high,j,_,choice=min(opt,key=lambda v:v[0])
    low=min(a[2] for a in opt)
    assert high-low<=1.e-6
    if name=="arc":
        assert abs(high-(1-np.cos(pi/(2*(d-1))))/sqrt(2))<1.e-9
    if name=='redundant' and len(Y)==2**ceil(log2(d+1))-1:
        assert abs(high**2-(m+1)*(d+1)/(4*m*d))<1.e-9
    if name=="duplicate":
        assert high<1.e-9
    X=np.eye(d)
    X[:,j]=(1-W)*X[:,j]+W*choice[:d]
    phase=pi/2*(Y@X[:,j]-Y[:,j])
    miss=2*(d-1)/d**2*np.mean(np.sin(phase/2)**2)
    prop=choi(Y,X).mean()/2
    floor=(W*low)**2/(d*C)
    upper=pi**2/(8*d)*(W*high)**2
    assert abs(miss-prop)<1.e-9 and floor<=miss+1.e-11 and miss<=upper+1.e-11
    for i,x in enumerate(choice):
        if x>1.e-10:
            details.append(dict(d=d,design=name,path=j,replace_by=i if i<d else 'spill',
                                fraction_of_removed=x))
    return dict(d=d,design=name,settings=m,low=low,high=high,max_gap=max(a[0]-a[2] for a in opt),
                worst_path=j,spill=W*choice[-1],guarantee=floor,adversary=miss,
                optical=prop,upper=upper)


def decision(rows):
    out=[]
    for design in ('redundant','arc'):
        r=next(t for t in rows if t['d']==17 and t['design']==design)
        # Exact frame or chord radius yields the mathematical bound for this test.
        delta2=(32*18/(4*31*17)) if design=='redundant' else (1-np.cos(pi/32))**2/2
        q=W**2*delta2/(17*C)
        assert abs(q-r['guarantee'])<1.e-11
        for tol in (.0002,.000001):
            record=dict(design=design,bias=tol,guarantee=q,example=r['adversary'],
                        budget=0,cut=0,alpha='',beta='',status='overlap')
            if q>2*tol:
                for n in range(1000,5000001,1000):
                    k=int(binom.ppf(.99,n,tol))+1
                    a=binom.sf(k-1,n,tol)
                    b=binom.cdf(k-1,n,q-tol)
                    if max(a,b)<=.01:
                        record.update(budget=n,cut=k,alpha=a,beta=b,status='separated')
                        break
                else:
                    raise ArithmeticError
            out.append(record)
    save('crowding-test',out)


def main():
    rows=[]
    details=[]
    keys=[]
    for d in (4,5,8,16,17,32,64):
        bad=arc(d)
        bad[:,1]=bad[:,0]
        R=parity(d)
        for i,row in enumerate(R):
            keys.append(dict(d=d,row=i,pattern=''.join(str(int(x)) for x in row)))
        for name,Y in [('arc',arc(d)),('patch',sphere(d)),('binary',bits(d)),
                       ('redundant',R),('duplicate',bad)]:
            rows.append(compare(d,name,Y,details))
    save('crowding-data',rows)
    save('crowding-splits',details)
    save('crowding-bits',keys)
    decision(rows)


if __name__=="__main__":
    main()
