"""One rotating label, local harmonic identity and a genuine extra zero mode."""
from math import pi,sqrt,ceil,log,exp
import numpy as np
from scipy.special import j0,jv
from common import save


def features(z,N,stationary=True):
    r=abs(z)
    n=np.arange(1,N+1)
    angular=np.sqrt(.4)*jv(n,4*r)*np.exp(1j*n*np.angle(z))
    return np.r_[np.sqrt(.2)*(j0(4*r)-1)*stationary,np.sqrt(.3)*z,angular]


def cost(d):
    return .3*d**2+.4*(1-j0(4*d))


def circular(d,M):
    a=np.arange(M)*2*pi/M
    # Independent geometry on the circle, with wavevectors along each sampled angle.
    h=np.exp(4j*(d.real*np.cos(a)+d.imag*np.sin(a)))
    return .3*abs(d)**2+.2*np.mean(abs(1-h)**2)


def compare():
    mode=[]
    quad=[]
    for z,w in [(0j,.8+0j),(.12+.4j,.72-.4j),(-1.2j,1.2j),(.05-.1j,-.24+.34j)]:
        exact=cost(abs(z-w))
        for N in (1,2,4,8,12,16,24,32):
            def distance(z,w,zero):
                return np.linalg.norm(features(z,N,zero)-features(w,N,zero))**2
            d=distance(z,w,True)
            nozero=distance(z,w,False)
            vac=distance(0j,w-z,False)
            t=.37
            u=np.r_[0,1,np.arange(1,N+1)]
            err=np.linalg.norm(features(z*np.exp(-1j*t),N)-features(z,N)*np.exp(-1j*t*u))
            mode.append(dict(zr=z.real,zi=z.imag,wr=w.real,wi=w.imag,N=N,
                         exact=exact,computed=d,error=abs(exact-d),clock=err,
                         removed=nozero,offset_defect=nozero-vac))
        assert abs(exact-d)<1e-8 and err<1e-10
        for M in (4,8,16,32,64,128,256):
            v=circular(w-z,M)
            quad.append(dict(zr=z.real,zi=z.imag,wr=w.real,wi=w.imag,M=M,
                        exact=exact,computed=v,error=abs(v-exact)))
        assert abs(v-exact)<1e-8
    save("ground-modes",mode)
    save("ground-angular",quad)


def logs():
    # Zero of the displaced-one overlap on the circle when 2r >= 1.
    # Midpoint mesh avoids exact endpoints. No claim of uniform convergence at zeros.
    rows=[]
    for r in (.1,.2,.35,.48,.499,.5,.51,.6,.8,1.2):
        A=1-2*r*r
        B=2*r*r
        if r<=.5:
            mean=log((A+sqrt(max(0.,1-4*r*r)))/2)
        else:
            mean=log(B/2)
        excited_exact=4*log(abs(1-r*r))-2*mean
        for M in (8,16,32,64,128,256,1024,4096,16384,65536):
            theta=2*pi*(np.arange(M)+.5)/M
            d=2*r*abs(np.sin(theta/2))
            gp=np.mean(d*d)-2*r*r
            deg=np.mean(cost(d))-2*cost(r)
            deg_exact=-.4*(1-j0(4*r))**2
            excited=gp-2*np.mean(np.log(abs(1-d*d)))+4*log(abs(1-r*r))
            rows.append(dict(r=r,M=M,ordinary=gp,degenerate=deg,
                       deg_exact=deg_exact,deg_error=abs(deg-deg_exact),
                       displaced=excited,disp_exact=excited_exact,disp_error=abs(excited-excited_exact)))
        assert abs(gp)<1e-10 and abs(deg-deg_exact)<1e-8
        if r<.5:
            assert abs(excited-excited_exact)<1e-8
    save("ground-log",rows)


def experiment():
    rows=[]
    nu=cost(.4)/.4**2
    for r in (.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.1,1.2):
        full=exp(-cost(r))
        repeats=exp(-4*cost(r/2))
        rows.append(dict(r=r,ordinary=exp(-nu*r*r),degenerate=full,
                         four=repeats,gap=full-repeats,scale=nu))
    save("ground-data",rows)
    gap=abs(rows[8]["gap"])
    tol=gap/4-.005
    assert tol>0
    n=ceil(2*log(400)/tol**2)
    save("ground-test",[dict(gap=gap,threshold=gap/2,bias=.005,tol=tol,blocks=n,
              swaps=5*n,preparations=10*n,risk=4*exp(-n*tol**2/2))])


if __name__=="__main__":
    compare()
    logs()
    experiment()
