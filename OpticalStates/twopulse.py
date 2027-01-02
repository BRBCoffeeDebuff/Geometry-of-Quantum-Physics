"""53S. Compare independent input excitations with two uses of the same drive."""
from twopulse_exact import integers,make,verify,search,partition
from common import read,save
import numpy as np


def direct(x,cuts):
    # Each component is a subnormalized pure optical amplitude.
    parts=[]
    i=0
    for j in cuts:
        y=np.zeros_like(x)
        y[i:j]=x[i:j]
        parts.append(y.ravel())
        i=j
    # Opposite exchange sign at a balanced splitter for a coincidence.
    prob=0.
    for u in parts:
        for v in parts:
            a=(np.outer(u,v)-np.outer(v,u))/2
            prob+=np.sum(abs(a)**2)
    return prob


def paired(x,shared):
    # Keep different reservoir shifts in separate columns. Absorb the common source offset in J.
    m=2*len(x)
    v=x.flatten()
    a,b=np.indices((m,m))
    shifts=(a//2+b//2 if shared else 9*(a//2)+b//2)
    amp=np.zeros((m,m,int(shifts.max())+1))
    amp[a,b,shifts]=np.outer(v,v)
    dip=np.linalg.norm((amp-amp.transpose(1,0,2))/2)**2
    u=amp.reshape(m,-1)
    rho=u@u.T
    assert abs(np.trace(rho)-1)<1e-12
    # Compare with a mixture of shared or independent uniform time origins.
    phase=np.arange(32)*2*np.pi/32
    h=np.exp(1j*np.outer(phase,np.arange(m)//2))*v
    if shared:
        ref=np.einsum("ij,ik->ijk",h,h).reshape(len(h),-1)
        two=ref.T@ref.conj()/len(h)
    else:
        single=h.T@h.conj()/len(h)
        two=np.kron(single,single)
    f=amp.reshape(m*m,-1)
    assert np.max(abs(f@f.T-two))<1e-10
    return dict(shared=int(shared),single_purity=np.trace(rho@rho),coincidence=dip)


def run():
    z=integers()
    p=[a*a+b*b for a,b in z]
    x=np.array(z)/np.sqrt(float(sum(p)))
    save("twopulse-dual",[r for d in range(1,10) for r in make(p,d)])
    y=read("twopulse-dual")
    rows=[]
    for d in range(1,10):
        hi=float(verify(p,y,d)/sum(p)**2)
        cuts=partition(p,d)[1]
        dip=direct(x,cuts)
        assert abs(hi+2*dip-1)<1e-10
        old=2*search(p,d,False)[0]+sum(t*t for t in p)/sum(p)**2
        rows.append(dict(width=d,purity=hi,coincidence=dip,relaxed=old,slack=old-hi,
                         block_ends=" ".join(map(str,cuts))))
    save("twopulse-data",rows)
    both=[paired(x,b) for b in (False,True)]
    assert abs(both[0]["coincidence"]-rows[0]["coincidence"])<1e-10
    assert abs(both[1]["coincidence"])<1e-10
    save("twopulse-reuse",both)
    cases=[]
    for label,p in [("uniform",[1]*9),("hole",[1,2,0,3,1,4,2,1,3]),("peak",[1,1,2,2,90,2,2,1,1])]:
        for d in range(1,10):
            attained=partition(p,d)[0]/sum(p)**2
            hi=2*search(p,d,True)[0]+sum(t*t for t in p)/sum(p)**2
            cases.append(dict(case=label,width=d,attained=attained,relaxation=hi,slack=hi-attained))
    save("twopulse-others",cases)
    print(both,max(v["slack"] for v in cases))


if __name__=="__main__":
    run()
