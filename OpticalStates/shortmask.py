"""46V. A fixed 49-path array, one device per chosen exposure."""
from math import pi,atan,sin,sqrt
import numpy as np
from common import save
from averageclock import choose
from arcaddress import arc

d=49
C=arc(d)
step=pi/(2*(d-1))
w=atan(.75)


def law(q):
    p=.8*q*sin(step)
    g=1-p/5-.6j*p
    r=p*(1-p)/(5+3*p)
    u=atan((.6*p+r)/(1-p/5))
    assert abs((1-r)*np.exp(-1j*u)+1j*r-g)<1.e-12
    return p,g,r,u


def device(q):
    p,g,r,u=law(q)
    energies=np.zeros((d,2,d))
    states=[]
    decoder=[]
    ordinary=[]
    for j,x in enumerate(C.T):
        # Each tag carries a superposition of two joint energy eigenstates.
        end=j in (0,d-1)
        high=p if end else r
        offset=np.array([0.,2*pi-w]) if end else np.array([-u,pi/2])
        energies[j,1,j]=1.
        energies[j,1,d//2]+=sqrt(2)*offset[1]/q
        if end:
            energies[j,0,j]=1.
        else:
            # Use the adjacent chord leaning away from the center.
            i=j-1 if j<=d//2 else j
            energies[j,0,i:i+2]=np.linalg.solve(C[:,i:i+2],x-u/q)
        assert np.linalg.norm((C@energies[j].T-x[:,None])*q-offset)<1.e-9
        v=np.sqrt([1-high,high])
        a=np.exp(1j*offset)*v
        h=(a-g*v)/sqrt(1-abs(g)**2)
        states.append(v)
        decoder.append(np.vstack([v,h.conj()]))
        ordinary.append(np.vstack([v,[-v[1],v[0]]]))
    assert energies.min()>-1.e-10
    return energies,np.array(states),np.array(decoder),np.array(ordinary)


def optical(energy,v,W,probe,profile):
    # Exact state inside each path and common block-diagonal recovery.
    phase=energy@profile
    out=np.einsum('ijk,ik->ij',W,v*np.exp(1j*probe*phase))
    out*=np.exp(-1j*probe*profile[:,None])
    err=np.max(abs(out-out[0]))
    miss=np.sum(abs(out-out.mean(axis=0))**2)/d
    assert abs(miss-(1-np.linalg.norm(out.mean(axis=0))**2))<1.e-9
    return miss,err


def main():
    data=[]
    scans=[]
    levels=[]
    for q in (pi,pi/2,.25,.01,.001,.37):
        p,g,r,u=law(q)
        X,v,W,control=device(q)
        assert np.max(abs(W.conj().transpose(0,2,1)@W-np.eye(2)))<1.e-9
        prob=v**2
        total=X.sum(axis=2)
        mean=(total*prob).sum()/d
        formula=1+(2*p*sqrt(2)*(2*pi-w)+(d-2)*r*pi/sqrt(2)
                    -(1-r)*u*sum(sum(C[:,j])-abs(C[0,j]-C[1,j])*np.tan(step/2)
                                  for j in range(1,d-1)))/(q*d)
        assert abs(mean-formula)<1.e-9 and mean<=1.
        assert max(optical(X,v,W,k,c)[1] for k in (0.,q) for c in C)<1.e-9
        first=optical(X,v,W,q,C[0])
        half=optical(X,v,W,q/2,C[0])
        broken=optical(X,v,control,q,C[0])
        missing=optical(X,np.tile([1.,0.],(d,1)),control,q,C[0])
        data.append(dict(q=q,p=p,r=r,u=u,uniform=mean,peak=total.max(),
                         second_path=X[1,0,1],exact=first[0],residual=first[1],
                         half=half[0],unmatched=broken[0],no_high=missing[0]))
        for j in (0,1,10,d//2):
            levels.append(dict(q=q,path=j,high_prob=prob[j,1],base=total[j,0],
                               high=total[j,1],intended_base=X[j,0,j],intended_high=X[j,1,j]))
        for frac in np.r_[np.geomspace(1.e-6,.1,40),np.linspace(.11,1.,90)]:
            f=optical(X,v,W,frac*q,C[0])[0]
            alt=optical(X,v,W,frac*q,C[1])[0]
            assert abs(f-alt)<1.e-9
            scans.append(dict(q=q,fraction=frac,miss=f,scaled=f/frac**2))
    t=data[1]['half']
    save('shortmask-data',data)
    save('shortmask-levels',levels)
    save('shortmask-scan',scans)
    save('shortmask-test',[dict(q=pi/2,repeat=pi/4,miss=t,bias=.0002,**choose(t))])


if __name__=="__main__":
    main()
