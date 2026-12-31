"""Strengths in the eigenbasis of a biased source. No energy-gap or kernel inputs."""
from math import ceil,exp,log
import numpy as np
from scipy.linalg import eigh
from common import save
from ladder import matrices


def sample(case,z,cut):
    N,B=matrices(case,cut)
    H=np.diag(N)-z*B-z.conjugate()*B.T
    d,V=eigh(H)
    w=d[1:]-d[0]
    g=V[:,0]
    assert min(w)>0
    zdir=z/abs(z) if abs(z)>0 else 1.
    R=zdir*B+zdir.conjugate()*B.T
    A=1j*(zdir*B-zdir.conjugate()*B.T)
    ops=[B.T,B,R,A]
    amp=[V[:,1:].T.conj()@(M@g) for M in ops]
    down,up,rad,ang=W=np.array([abs(a)**2 for a in amp])
    for i,M in enumerate(ops):
        v=M@g
        assert abs(sum(W[i])-np.linalg.norm(v-np.vdot(g,v)*g)**2)<1e-10
    ret=dict(case=case,r=abs(z),phase=np.angle(z),cut=cut,gap=w[0],down=sum(down),
             up=sum(up),rad_static=sum(rad/w),ang_static=sum(ang/w),
             rad_metric=sum(rad/w**2),ang_metric=sum(ang/w**2),
             down_metric=sum(down/w**2),up_metric=sum(up/w**2),
             rad_subunit=sum(rad[w<1-1e-7]),down_above_one=sum(down[w>1+1e-7]))
    lines=[dict(case=case,r=abs(z),j=i+1,freq=w[i],down=down[i],up=up[i],
                radial=rad[i],angular=ang[i]) for i in range(len(w))]
    return ret,lines


def exact(case,r):
    u=r*r
    if case=="usual" or u==0:
        return 0.,1.,1.
    F=1+u+.5*u*u*exp(u)
    b=.5*u*u*np.expm1(u)/F
    return u*u*(1+u)/(2*F), 1+u*u/F+4*b*(1-b)/u, 1-u*u/F


def spectrum():
    rows=[]
    lines=[]
    cutoffs=[]
    for case in ("usual","fold"):
        for z in (0.,.3,.5,.5j,1.,1.5):
            for cut in (3,4,6,10,14,20,30,42):
                s,table=sample(case,z,cut)
                p,rad,ang=exact(case,abs(z))
                err=max(abs(s["down"]-p),abs(s["rad_metric"]-rad),
                      abs(s["ang_metric"]-ang),abs(s["rad_static"]-1),
                      abs(s["ang_static"]-1))
                cutoffs.append(dict(case=case,r=abs(z),phase=np.angle(z),cut=cut,error=err,
                                    down=s["down"],rad_metric=s["rad_metric"]))
            assert err<1e-8
            assert abs(s["up_metric"]-s["down_metric"]-1)<1e-8
            if z in (.5,1.):
                lines.extend(table)
            rows.append(s)
    save("dark-data",rows)
    save("dark-cutoff",cutoffs)
    save("dark-lines",lines)
    assert rows[2]["up"]>.9 and rows[6]["down"]<1e-10


def finite_difference():
    # Recompute the ground at nearby controls, independently of the spectral sums.
    rows=[]
    for case in ("usual","fold"):
        N,B=matrices(case,30)
        def eig(z):
            return eigh(np.diag(N)-z*B-z.conjugate()*B.T)[1][:,0]
        v=eig(.5)
        s,_=sample(case,.5,30)
        for name,d in (("rad_metric",1.),("ang_metric",1j)):
            for h in (1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4,3e-5,1e-5,3e-6):
                val=0.
                for t in (h,-h):
                    w=eig(.5+t*d)
                    val+=.5*np.linalg.norm(w-v*np.vdot(v,w))**2/h**2
                rows.append(dict(case=case,component=name,h=h,metric=val,
                                 ref=s[name],err=abs(s[name]-val)))
            assert abs(s[name]-val)<1e-8
    save("dark-step",rows)


def missing():
    rows=[]
    for f in (1.,.1,.01,.001,.0001):
        for power in (1e-8,1e-6,1e-4,f*f):
            rows.append(dict(frequency=f,weight=power,static=power/f,metric=power/f**2))
    save("dark-missed",rows)


def test():
    rows=[]
    for r in (.5,1.):
        delta=exact("fold",r)[0]
        sd=.1
        bias=delta/4
        n=ceil(2*sd**2*log(100)/bias**2)
        rows.append(dict(r=r,delta=delta,cut=delta/2,bias=bias,scale=sd,n=n,
                    risk=exp(-n*bias**2/(2*sd**2))))
    save("dark-test",rows)


if __name__=="__main__":
    spectrum()
    finite_difference()
    missing()
    test()
