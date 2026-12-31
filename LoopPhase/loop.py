"""29A. A relative phase loop and a separate mean-work measurement."""
from math import pi,sqrt,exp,cos,log,ceil,factorial
import numpy as np
from scipy.linalg import expm
from common import save

M=np.array([[1.2,.50],[0.,.75]])
STEP=1.70
KAPPA=np.linalg.det(M)
V=np.array([1.,0.])
W=np.array([0.,1.])
TOL=1.e-9


def column(v,n,initial=None):
    a=np.diag(np.sqrt(np.arange(1,n,dtype=float)),1)
    alpha=complex(*v)/sqrt(2)
    mat=expm(alpha*a.T-alpha.conjugate()*a)
    return mat[:,0] if initial is None else mat@initial


def kick(v,n,level=0):
    return column(v,n,np.eye(n)[:,level])


def sequence(path,n,level=0):
    initial=np.eye(n)[:,level]
    state=initial
    for step in path:
        state=column(step,n,state)
    return np.vdot(initial,state)


def classical(path,start=(0.,0.)):
    # Midpoint line integral is exact along each segment.
    point=np.array(start)
    ang=0.
    for delta in path:
        x,y=point+delta/2
        ang+=(x*delta[1]-y*delta[0])/2
        point=point+delta
    return np.exp(1j*ang),point


def loop(mat,u=V,v=W,miss=0.):
    a,b=mat@u,mat@v
    return [a,b,-a,-(1-miss)*b]


def calibrate(mat,n):
    def measured(u):
        prob=abs(kick(mat@u,n))**2
        return STEP*np.arange(n)@prob
    a,b,c=[measured(u) for u in (V,W,V+W)]
    g=np.array([[2*a,c-a-b],[c-a-b,2*b]])
    # Use a half-area, unwrapping on the independently bounded branch.
    arg=np.angle(sequence(loop(mat,.5*V,W),n))
    slope=2*arg
    return g,slope,sqrt(max(0.,np.linalg.det(g)))/abs(slope)


def score(mu):
    return exp(-2*mu),cos(pi*mu),1.


def test_loops():
    rows=[]
    for theta in (.4,pi,2*pi):
        clock=np.exp(-1j*theta*np.arange(72))
        turn=np.array([[cos(theta),np.sin(theta)],[-np.sin(theta),cos(theta)]])
        for level in (0,2):
            psi=kick(M@(V+W),72,level)*clock*clock[level].conjugate()
            assert np.linalg.norm(psi-kick(turn@M@(V+W),72,level))<TOL
    for bad in (np.zeros((2,2)),np.diag([1.,0.])):
        assert abs(sequence(loop(bad),72)-1)<TOL
    for label,mat in [("calibration",M),("reverse",M[:,::-1]),
                      ("shear",M@np.array([[1.,.65],[-.25,1.]])),
                      ("units",M@np.diag([.7,1.3]))]:
        g,k,step=calibrate(mat,72)
        assert np.max(abs(g-STEP*mat.T@mat))<TOL and abs(step-STEP)<TOL
        assert abs(k-np.linalg.det(mat))<TOL
        for a,b in [(1.,1.),(-1.,1.),(.7,1.6),(.25,.125),(0.,1.)]:
            path=loop(mat,a*V,b*W)
            ang1,point=classical(path,(.61,-.91))
            amp=sequence(path,72)
            excited=sequence(path,72,2)
            error=max(abs(amp-np.exp(1j*a*b*k)),abs(ang1-amp),abs(amp-excited))
            assert error<TOL and np.linalg.norm(point-[.61,-.91])<TOL
            rows.append(dict(case=label,a=a,b=b,G11=g[0,0],G12=g[0,1],G22=g[1,1],
                             kappa=k,spacing=step,cosine=amp.real,sine=amp.imag,error=error))
    save("loop-data",rows)
    print("Closed and recalibrated",max(r["error"] for r in rows))


def controls():
    rows=[]
    for n in (6,12,24,48,72,112):
        for label,scale,miss in [("unit",1.,0.),("strong",2.35,0.),("open",1.,.2)]:
            path=loop(M,scale*V,scale*W,miss)
            amp=sequence(path,n)
            classical_ref,point=classical(path)
            target=classical_ref*exp(-point@point/4)
            excited=sequence(path,n,2)
            psi=kick(scale*M@(V+W),n)
            mu=np.linalg.norm(scale*M@(V+W))**2/2
            dist=abs(psi)**2
            err=max(abs(amp-target),abs(np.arange(n)@dist-mu),
                    abs(np.cos(pi*np.arange(n))@dist-exp(-2*mu)))
            rows.append(dict(case=label,cutoff=n,loop_real=amp.real,loop_imag=amp.imag,
                             fringe=abs(amp),level2_fringe=abs(excited),maximum_error=err))
            if n>=72:
                assert err<TOL
                if miss:
                    assert abs(amp-excited)>.01
            if n==6 and label=="unit":
                assert err>1.e-4
    save("loop-cutoff",rows)
    alias=KAPPA+2*pi
    assert abs(np.exp(1j*KAPPA)-np.exp(1j*alias))<TOL
    assert abs(np.exp(.5j*KAPPA)-np.exp(.5j*alias))>1.99
    print("Alias step",STEP*KAPPA/alias,"largest refined error",
          max(r["maximum_error"] for r in rows if r["cutoff"]>=72))


def open_readings():
    rows=[]
    for mu in (0.,.05,.25,1.,2.3,5.):
        u=np.linalg.solve(M,sqrt(2*mu)*np.array([.60,.80]))
        prob=abs(kick(M@u,72))**2
        ladder=np.arange(len(prob))
        hidden=np.outer(prob,[.5,.5])
        energy=np.outer(ladder,[0.,2.])
        _,position=classical([M@u])
        cont=position@position/2
        means=[prob@ladder,cont,np.sum(hidden*energy)]
        scores=[prob@np.cos(pi*ladder),cos(pi*cont),np.sum(hidden*np.cos(pi*energy))]
        assert max(abs(np.array(means)-mu))<TOL
        assert max(abs(np.array(scores)-score(mu)))<TOL
        rows.append(dict(mu=mu,knob1=u[0],knob2=u[1],mean=STEP*means[0],
                         sharp=scores[0],continuous=scores[1],doubled=scores[2]))
    save("loop-energy",rows)
    # Sharp stationary nonlinear meter passing three calibration means and vacuum.
    nodes=[np.linalg.norm(M@u)**2/2 for u in (V,W,V+W)]
    poly=np.polynomial.polynomial.polyfromroots([0.]+nodes)
    delta=np.array([factorial(n)*v for n,v in enumerate(poly)])
    ladder=np.arange(72,dtype=float)
    changed=ladder.copy()
    changed[:len(delta)]+=.01*delta
    assert np.all(np.diff(changed)>0.)
    means=[]
    for mu in nodes+[1.,3.,5.]:
        prob=abs(kick(np.array([sqrt(2*mu),0.]),72))**2
        estimate=prob@changed
        if mu in nodes:
            assert abs(estimate-mu)<TOL
        assert abs(estimate-mu-.01*exp(-mu)*np.polynomial.polynomial.polyval(mu,poly))<TOL
        means.append(dict(mu=mu,calibration=int(mu in nodes),changed=estimate,
                          error=estimate-mu,first=changed[1],second=changed[2]))
    save("loop-finite",means)
    print("Finite meter",changed[:6])


def design():
    low=exp(-2*1.01)*cos(pi*1.01*.01)
    high=exp(-.99*(2-.5*(pi*.01)**2))
    cont=-cos(pi*.0201)
    even=1-(pi*.01)**2*(1.01+1.01**2)
    gap=min(low-cont,even-high)-.04
    n=ceil(2*((sqrt(log(200))+sqrt(log(20)))/gap)**2)
    half=.02+sqrt(2*log(200)/n)
    print("Ranges",low,high,cont,even,"n",n,"accept",low-half,high+half)


if __name__=="__main__":
    test_loops()
    controls()
    open_readings()
    design()
