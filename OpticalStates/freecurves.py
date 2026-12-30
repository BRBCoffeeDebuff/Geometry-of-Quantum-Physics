"""50J. Exact rank certificate for arbitrary planar statistics at contact."""
from itertools import permutations
from math import pi
import numpy as np
from common import save
from phaseprice import maps,out
from twodials import quantum,S

# Tensor slots 0,1,2 stand for constant, x and y. Exclude pure input slots.
IDX=np.indices([3]*4).reshape((4,81)).T
COL=np.flatnonzero((IDX[:,1:]!=0).any(axis=1))
CONTROL=[4,5,8]  # a pair's xx, xy, yy
IT=list(permutations([0,2,-2]))


def spin(a,b,p):
    return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)


def ring():
    # Modulo 13, sqrt(3) maps to 4. Rotation by 30 degrees is (2,7).
    v=[(1,0)]
    for j in range(12):
        v.append(spin(v[-1],(2,7),13))
    assert v[-1]==v[0] and len(set(v[:-1]))==12
    return v[:-1]


def system(directions,step):
    mat=[]
    n=len(directions)
    for i in range(n):
        for perm in IT:
            points=[directions[(i+n//2)%n]]+[directions[(i+step*j)%n] for j in perm]
            for d in range(-1,4):
                factors=[[0,-y,x] if j==d else [1,x,y] for j,(x,y) in enumerate(points)]
                mat.append(np.einsum("i,j,k,l->ijkl",*factors).ravel())
    return np.array(mat)


def pivots(mat,p):
    # Return a reproducible set of independent original row indices.
    A=mat.copy()%p
    labels=np.arange(len(A))
    idx=[]
    for j in range(A.shape[1]):
        i=len(idx)
        nz=np.flatnonzero(A[i:,j])
        if not len(nz):
            continue
        r=i+nz[0]
        A[[i,r]]=A[[r,i]]
        labels[[i,r]]=labels[[r,i]]
        idx.append(labels[i])
        A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        A[i+1:]=(A[i+1:]-A[i+1:,j,None]*A[i])%p
    return idx


def grid(n):
    t=np.arange(n)*2*pi/n
    return system(list(zip(np.cos(t),np.sin(t))),n//12)


def operators(x,y):
    # Real and imaginary cross terms between the two outer channels.
    a,b,c=maps()["pair"]
    z=x+1j*y
    assert abs(z)<=1+1.e-10
    return [a+z*c,b,np.sqrt(max(0,1-abs(z)**2))*c]


def matrix(ops):
    # Affine interpolation in each of the four arguments from three trine samples.
    phi=2*pi*np.arange(3)/3
    V=np.stack([np.ones(3),np.cos(phi),np.sin(phi)],axis=1)
    vals=np.empty([3]*4)
    for ij in np.ndindex(3,3,3,3):
        vals[ij]=8*quantum(out(ops,phi[ij[0]]),phi[list(ij[1:])])[0]
    W=np.linalg.inv(V)
    return np.einsum("ai,bj,ck,dl,ijkl->abcd",W,W,W,W,vals).ravel()


def certificate():
    M=system(ring(),1)
    free=[i for i in COL if i not in CONTROL]
    ix=pivots(M[:,free],13)
    print(len(ix),len(pivots(M[:,COL],13)))
    assert len(ix)==75
    save("freecurves-pivots",[dict(pivot=j,row=r,rotation=r//30,permutation=(r%30)//5,
                                   derivative=r%5-1,column=free[j]) for j,r in enumerate(ix)])
    H=grid(36)
    assert np.linalg.matrix_rank(H[:,COL],tol=1.e-10)==75
    return H


def main():
    H=certificate()
    rows=[]
    for x,y in [(0.,0.),(1.,0.),(0.,1.),(.6,.8),(-.6,-.5)]:
        ops=operators(x,y)
        assert abs(sum(K.T.conj()@K for K in ops)-np.eye(2)).max()<1.e-10
        v=matrix(ops)
        e=abs(H@v).max()
        pair=v[0:9].reshape(3,3)[1:,1:]
        single=v.reshape((3,3,3,3))[1:,0,0,1:]
        assert abs(np.trace(pair)-1)<1.e-10 and abs(np.trace(single)-1.25)<1.e-10
        assert abs(np.diag(pair)-[.5+x/4,.5-x/4]).max()<1.e-10
        assert abs(pair[0,1]-y/4)<1.e-10 and abs(single-.375*np.eye(2)-.5*pair).max()<1.e-10
        assert e<1.e-10
        rows.append(dict(real=x,imag=y,xx=pair[0,0],xy=pair[0,1],yy=pair[1,1],
                         rx=single[0,0],ry=single[1,1],bias=max(abs(v[[1,2,3,6,9,18]])),
                         allplus=quantum(out(ops,pi),[0.,0.,0.])[0],error=e))
    save("freecurves-data",rows)
    trial=[]
    v0=matrix(operators(0.,0.))
    diff=matrix(operators(1.,0.))-v0
    for x in np.arange(25)/20:
        vec=v0+x*diff
        p=np.einsum("ijkl,i,j,k,l",vec.reshape([3]*4),[1,-1,0],*[ [1,1,0] ]*3)/8
        assert abs(p-(1-x)/128)<1.e-10
        trial.append(dict(d=x/4,weak=.625-x/8,strong=.625+x/8,opposite=p))
    save("freecurves-axes",trial)
    print(rows[-1])


if __name__=="__main__":
    main()
