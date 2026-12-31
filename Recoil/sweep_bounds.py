"""28J. Integer enclosures over all durations for the specified sweep."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import csv
import numpy as np
from train_bounds import S,I,PI,const,trig

N=1024
R=10**9
CELLS=64
LIMIT=64
PAD=7*R//1000


def absmax(v):
    return max(-v.a,v.b)


def root(v):
    assert v.a>0
    return I(isqrt(v.a*S),isqrt(v.b*S)+1)


def inv(v):
    assert v.a>0
    return const(Q(S,v.b),Q(S,v.a))


def coefficients():
    # d and x at the exact midpoints used for the propagator.
    # Also enclose v' in each s-cell for the adiabatic tail proof.
    one=const(1)
    scale=[const(Q(1,5))*root(const(Q(j+2,2))) for j in range(3)]
    tot=[0]*3
    zvec,xvec=[],[]
    width=PI*const(Q(1,N))
    pad=I(-width.b,width.b)
    for k in range(N):
        m=Q(2*k+1,2*N)
        s=const(Q(k,N),Q(k+1,N))
        cm=trig(2*m,0,0)
        cz,sz=cm+pad,trig(2*m,0,1)+pad
        midz=Q(7,10)*(3*m*m-2*m**3)-Q(7,20)
        zvec.append(int(midz*R))
        z=const(midz)+const(-Q(21,40*N),Q(21,40*N))
        zp=const(Q(21,5))*s*(one-s)
        zpp=const(Q(21,5))*(one-const(2)*s)
        xrow=[]
        for j,h in enumerate(scale):
            xm=h*(one-cm)
            assert (xm.b-xm.a)*R<S
            xrow.append((xm.a+xm.b)*R//(2*S))
            x=h*(one-cz)
            xp=const(2)*PI*h*sz
            xpp=const(4)*PI.square()*h*cz
            sq=x.square()+z.square()
            assert sq.a>const(Q(9,100)).b
            r=root(sq)
            vprime=((z*xpp-x*zpp)*sq-const(3)*(z*xp-x*zp)*(x*xp+z*zp))*inv(const(4)*r*sq.square())
            tot[j]+=absmax(vprime)
        xvec.append(xrow)
    tail=[Q(x,N*S) for x in tot]
    assert max(tail)<18
    return zvec,xvec,tail


def cells(zvec,xvec):
    """Enclose f and g by computing the midpoint state to a uniform norm radius."""
    t=2*np.arange(LIMIT*CELLS,dtype=np.int64)+1
    a=np.full((3,len(t)),R,dtype=np.int64)
    b,c,d=np.zeros((3,*a.shape),dtype=np.int64)
    for z,x in zip(zvec,xvec):
        p=z*t//(2*CELLS*N)
        q=np.array(x,dtype=np.int64)[:,None]*t//(2*CELLS*N)
        h=(p*p+q*q)//R
        # Third-order Taylor step, scalar cos and effective vector of sine terms.
        k=R-h//2
        p=p-p*h//(6*R)
        q=q-q*h//(6*R)
        a,b,c,d=((k*a+p*b+q*d)//R,(k*b-p*a-q*c)//R,
                 (k*c+q*b-p*d)//R,(k*d-q*a+p*c)//R)
        assert max(a.max(),b.max(),c.max(),d.max(),-a.min(),-b.min(),-c.min(),-d.min())<2*R
    tm=Q(LIMIT)
    mid=(tm*13/24+tm*tm*Q(7,10)*Q(21,10)/6)/N**2
    local=(tm*Q(7,10)/N)**4/24+Q(12,R)
    approx=N*(local+Q(2,R))/(1-N*local)
    radial=Q(7,20*CELLS)
    assert N*local<1 and approx+mid+radial<Q(PAD,R)
    assert np.max(abs(b))<=PAD
    return a,c,d,(approx,mid,radial)


def magnitude(x,y):
    r=isqrt(int(x)**2+int(y)**2)
    return max(0,r-PAD),min(R,r+1+PAD)


def analyze(a,c,d):
    cc,bb,wide=[],[],[]
    for i in range(a.shape[1]):
        f=[magnitude(v,0) for v in a[:,i]]
        g=[magnitude(x,y) for x,y in zip(c[:,i],d[:,i])]
        # Necessary last-sweep test after maximizing the coherent terms over earlier weights.
        # Lower-bound the cost terms using positive denominators, upper-bound the benefit.
        high=3*Q((f[1][1]*g[1][1])**2,R**4)-Q(1,4)
        high-=Q((g[1][0]*f[0][0])**2,2*(R*g[0][1])**2)
        high-=Q((f[1][0]*g[2][0])**2,2*(R*f[2][1])**2)
        if high>0:
            cc.append(i)
        if 3*f[0][1]*f[1][1]>=2*g[0][0]*g[1][0]:
            bb.append(i)
        if (5*f[0][1]*f[1][1]>=g[0][0]*g[1][0] and
            f[0][0]*f[1][0]<=6*g[0][1]*g[1][1]):
            wide.append(i)
    print("C cells",len(cc),min(cc)/CELLS,(max(cc)+1)/CELLS)
    print("B candidates by lower bound",min(bb)/CELLS,(max(bb)+1)/CELLS)
    def qlim(i):
        f=[magnitude(v,0) for v in a[:,i]]
        g=[magnitude(x,y) for x,y in zip(c[:,i],d[:,i])]
        return Q(f[2][0]*g[1][0],f[1][1]*g[0][1]),Q(f[2][1]*g[1][1],f[1][0]*g[0][0])
    print("C ratios",float(min(qlim(i)[0] for i in cc)),float(max(qlim(i)[1] for i in cc)))
    assert all(qlim(i)[0]>Q(2,3) and qlim(i)[1]<2 for i in cc)
    bb=[i for i in bb if magnitude(a[0,i],0)[0]*magnitude(a[1,i],0)[0] <=
        2*magnitude(c[0,i],d[0,i])[1]*magnitude(c[1,i],d[1,i])[1]]
    print("B cells",len(bb),min(bb)/CELLS,(max(bb)+1)/CELLS)
    assert all(8*CELLS<=i<13*CELLS for i in cc)
    assert all(2*CELLS<=i<5*CELLS for i in bb)
    assert all(a[1,i]<-PAD and a[2,i]<-PAD for i in cc)
    assert all(a[0,i]>PAD and a[1,i]>PAD for i in bb)

    assert all((a[0,i]>PAD and a[1,i]>PAD) or (a[0,i]<-PAD and a[1,i]<-PAD)
               for i in wide)

    def margin(i):
        # For H=g1*conj(g0) prove Re H > |Im H|.
        x,y,u,v=map(int,(c[1,i],d[1,i],c[0,i],d[0,i]))
        return Q(x*u+y*v-abs(y*u-x*v)-2*(2*R*PAD+PAD**2),R**2)

    bounds=[min(margin(i) for i in sel) for sel in (bb,cc,wide)]
    assert min(bounds)>0
    print("Phase cone margins",list(map(float,bounds)))
    return bb,cc,wide,bounds


if __name__=="__main__":
    z,x,tail=coefficients()
    print("Tail bounds",list(map(float,tail)))
    a,c,d,errs=cells(z,x)
    print("Errors",list(map(float,errs)))
    bb,cc,wide,bounds=analyze(a,c,d)
    with Path(__file__).with_name("sweep-bounds.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["quantity","bound","units_in_1e-9"])
        for label,seq in (("tail",tail),("error",errs)):
            for i,q in enumerate(seq):
                w.writerow([label+str(i),"upper",-((-q*R)//1)])
        for label,sel,v in zip("BCW",(bb,cc,wide),bounds):
            w.writerow([label+"_start","lower",min(sel)*R//CELLS])
            w.writerow([label+"_end","upper",(1+max(sel))*R//CELLS])
            w.writerow([label+"_phase_margin","lower",int(v*R)])
    with Path(__file__).with_name("sweep-cells.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["cell","B_possible","C_possible","wide_B"]+[str(v)+str(j) for v in ("f","real_g","imag_g") for j in range(3)])
        bset,cset,wset=set(bb),set(cc),set(wide)
        for i in range(a.shape[1]):
            w.writerow([i,int(i in bset),int(i in cset),int(i in wset),*a[:,i],*c[:,i],*d[:,i]])
