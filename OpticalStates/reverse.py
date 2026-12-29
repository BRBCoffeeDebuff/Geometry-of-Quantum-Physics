"""Reversal on the accessible preparations, normalized scan comparison and controls."""
from math import ceil, exp, log, sqrt, pi
import numpy as np
from scipy.special import roots_hermitenorm
from common import save
from ruler import effect, stretch, law

I = np.eye(2)
CLOCK = sqrt(1+.0576)+.24


def response(A,z):
    r = np.einsum("...i,ij,...j->...",z,np.linalg.inv(A),z)
    return (2/np.sqrt(np.linalg.det(A)))*np.exp(-2*r)


def matrices(g,a,c=0):
    R = np.diag([g*g,g**-2])
    H = (1-a)*(I-R)
    H[0,1] = H[1,0] = c
    V,W = R+H,I-H
    assert min(np.linalg.det(V),np.linalg.det(W))>1-1e-10
    return V+I,W+R


def grid(n):
    u,w = roots_hermitenorm(n)
    nodes = np.stack(np.meshgrid(u,u),axis=-1)
    return nodes,np.outer(w,w)/(2*pi)


def integral(A,B,z,G):
    nodes,w = G
    x = nodes@np.linalg.cholesky(A).T/2
    return np.sum(w*response(B,z-x))


def jitter(g,A,n=128):
    v,t = law(g)
    x,w = roots_hermitenorm(n)
    return np.dot(w,response(A,np.stack((np.sqrt(v)*x,0*x),axis=1)))/sqrt(2*pi)


def trials():
    rows,mesh,sweep = [],[],[]
    gs = [2.,CLOCK,1.]
    grids = {n:grid(n) for n in [8,16,32,64,128,256]}
    for g in gs:
        h = g*g
        R = np.diag([h,1/h])
        D = I+R
        for a in [0.,.25,.5,.8,.95,.99,1.]:
            A,B = matrices(g,a)
            z = np.array([.27,-.44])
            for n,G in grids.items():
                left = integral(A,B,z,G)
                right = integral(2*I,2*R,z,G)
                target = response(2*D,z)
                mesh.append(dict(g=g,a=a,n=n,mixture=left,vacuum=right,
                                 analytic=target,error=max(abs(left-target),abs(right-target))))
            assert mesh[-1]["error"]<1e-9
            b = jitter(g,A)
            if g>1:
                x = stretch(128,g)
                v,t = law(g)
                if a==1:
                    assert abs(x@effect(128,v)@x-b)<1e-9
                assert abs(b-2/np.sqrt(np.linalg.det(A+np.diag([4*v,0]))))<1e-9
            for d in (0.,.1,.25,.5,1.):
                z = np.array([d,0.])
                f,r = response(A,z),response(B,-z)
                u,w = response(A,np.zeros(2)),response(B,np.zeros(2))
                gap = log(r/w)-log(f/u)
                # Physical comparison independently from variances after uniform loss.
                sx,sy = 1+a*(h-1),1+a*(1/h-1)
                norm = 2/sqrt((1+sx)*(1+sy))
                assert abs(f-norm*exp(-2*d**2/(1+sx)))<1e-12
                assert abs(r-norm*exp(-2*d**2/(h*(1+sy))))<1e-12
                rows.append(dict(g=g,a=a,d=d,forward=f,reverse=r,difference=r-f,
                                 log_gap=gap,peak=u,jitter=b))
        if g==2:
            for a in np.linspace(0,1,101):
                A,B=matrices(g,a)
                sweep.append(dict(a=a,jitter=jitter(g,A),peak=response(A,np.zeros(2)),
                                  forward=response(A,[1.,0.]),reverse=response(B,[1.,0.])))
    save("reverse-data",rows)
    save("reverse-mesh",mesh)
    save("reverse-sweep",sweep)
    test=[]
    for d in (1.,.25):
        gap = exp(-(d/2)**2)-exp(-d**2)
        n = ceil(log(100)/(gap/2-.004)**2)
        test.append(dict(d=d,ordinary_gap=gap,ideal_gap=0.,threshold=gap/2,
                         bias_per_arm=.002,risk=.01,per_arm=n,total=2*n))
    save("reverse-test",test)


def stress():
    # Stress the determinant inequalities on the larger set of allowed covariance pairs.
    # Select the two nonnegative determinant slacks by varying y and cross-correlation.
    rows=[]
    for g in [1.01,CLOCK,2.,3.]:
        h = g*g
        R = np.diag([h,1/h])
        for k in (.001,.05,.25,.5,.75,.95,.999):
            t = k*(h-1)
            ymin,ymax = 1/(h-t)-1/h,t/(1+t)
            for u in (.01,.2,.5,.8,.99):
                y = ymin+u*(ymax-ymin)
                cmax = sqrt(max(0,min((h-t)*(1/h+y)-1,(1+t)*(1-y)-1)))
                for frac in (-1.,-.5,0.,.9,1.):
                    c = frac*cmax
                    H = np.array([[-t,c],[c,y]])
                    V,W = R+H,I-H
                    A,B = V+I,W+R
                    assert min(np.linalg.det(V),np.linalg.det(W))>=1-1e-10
                    U = np.diag([1/g,g])
                    F = 2/sqrt(np.linalg.det(U@V@U+I))
                    for d in (.25,1.):
                        gap = log(response(B,[d,0])/response(B,[0,0]))-log(
                                  response(A,[d,0])/response(A,[0,0]))
                        lo = 2*d*d*t/(1+h)**2
                        upper = (h-1/h)*(1+h)**2*gap/(8*d*d)
                        assert gap>=lo-1e-12 and upper>=1-F-1e-11
                        rows.append(dict(g=g,t=t,y=y,c=c,d=d,gap=gap,lower=lo,
                                         target_weight=F,infidelity_bound=upper))
    save("reverse-stress",rows)


def controls():
    data=[]
    g=2.
    R=np.diag([4.,.25])
    A,B=matrices(g,1.)
    z=np.array([0.,0.])
    for sigma in [0.,.001,.01,.05,.1,.25,.5]:
        # Add independent displacement noise with real coordinate SD sigma
        # on the forward output only. Inverse gain acts on that noise as well.
        noisy=A+4*sigma*sigma*I
        undo=2*I+4*sigma*sigma*np.linalg.inv(R)
        actual=response(noisy+B,z)
        ideal=response(2*(I+R),z)
        matched=response(R@undo+2*I,z)
        assert abs(actual-matched)<1e-12
        data.append(dict(sigma=sigma,return_quiet=response(undo,z),
                         exchanged=actual,with_actual_return=matched,
                         ideal_return_mixture=ideal,jitter=jitter(g,noisy)))
    save("reverse-noise",data)


if __name__=="__main__":
    trials()
    stress()
    controls()
