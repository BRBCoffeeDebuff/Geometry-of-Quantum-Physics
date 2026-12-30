"""50P. All four-point constraints versus direct affine interval fitting."""
from itertools import combinations,islice
from math import pi
import numpy as np
from scipy.optimize import linprog
from oneslot import matrix,bounds
from common import save


def circle(t):
    return np.column_stack([np.ones(len(t)),np.cos(t),np.sin(t)])


def linear(t,band):
    M=circle(t)
    A=np.column_stack([np.vstack((M,-M)),-np.ones(len(M)*2)])
    out=linprog([0.,0.,0.,1.],A_ub=A,b_ub=np.r_[band[:,1],-band[:,0]],
                bounds=3*[(None,None)]+[(0,None)],method="highs")
    assert out.success
    return out.fun


def crossing(t,band):
    # Enumerate sorted cyclic quadruples. Null coefficients on a circle
    # have alternating signs and magnitudes equal to the opposite areas.
    V=circle(t)[:,1:]
    best=0.;who=(0,1,2,3)
    gen=combinations(range(len(t)),4)
    while True:
        idx=np.array(list(islice(gen,50000)))
        if not len(idx):
            return best/2,who
        W=V[idx]
        A=np.roll(W,1,axis=1)-np.roll(W,2,axis=1)
        B=np.roll(W,3,axis=1)-np.roll(W,2,axis=1)
        areas=np.abs(A[:,:,0]*B[:,:,1]-A[:,:,1]*B[:,:,0])
        C=areas/areas[:,[0,2]].sum(axis=1)[:,None]
        assert abs((W*(C*[1,-1,1,-1])[:,:,None]).sum(axis=1)).max()<1.e-9
        mix=C[:,:,None]*band[idx]
        p=mix[:,0]+mix[:,2];q=mix[:,1]+mix[:,3]
        gap=np.maximum(p[:,0]-q[:,1],q[:,0]-p[:,1])
        i=np.argmax(gap)
        if gap[i]>best:
            best=gap[i];who=tuple(idx[i])


def main():
    rows=[]
    for n in [4,5,6,8,10,12,16,20,24,32,40,48]:
        for shift in [0.,.37]:
            t=2*pi*(np.arange(n)+shift)/n
            b=np.array([bounds(matrix(x)) for x in t])
            test,ix=crossing(t,b)
            fit=linear(t,b)
            assert abs(test-fit)<1.e-8
            rows.append(dict(n=n,offset=shift,fit=fit,half_gap=test,error=abs(test-fit),
                             i=ix[0],j=ix[1],k=ix[2],l=ix[3]))
    save("crossing-data",rows)
    test=[]
    t=np.arange(12)*pi/6
    for name,b in [("Phi",np.full((12,2),-1.)),("hidden",np.cos(3*t[:,None])*np.ones((1,2)))]:
        gap,ix=crossing(t,b)
        diag=(b[:6]+b[6:])/2
        diam=max(0.,max(diag[:,0])-min(diag[:,1]))
        assert abs(gap-linear(t,b))<1.e-8 and abs(diam)<1.e-8
        assert abs(gap-(1 if name=="hidden" else 0))<1.e-8
        test.append(dict(control=name,diameters=diam,all_chords=gap))
    save("crossing-controls",test)
    print(rows[0],rows[-2:],max(v["error"] for v in rows))


if __name__=="__main__":
    main()
