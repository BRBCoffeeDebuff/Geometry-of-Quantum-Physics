"""45D. Three-path identities, passive budgeting and a finite witness."""
from fractions import Fraction as F
from math import sqrt,exp
import numpy as np
from scipy.optimize import linprog
from common import save


def response(x,tag):
    if tag=="single":
        return x
    if tag=="threshold":
        return 1-.2**x
    if tag=="linear":
        return np.sqrt(x)
    if tag=="edge":
        return np.maximum(0.,1-64*(1-x))
    raise ValueError(tag)


def rates(s,tag):
    return .002+.998*(.8 if tag!="threshold" else 1)*response(s,tag)


masks=((np.arange(8)[:,None]>>np.arange(3))&1)
sign=(-1.)**(3-masks.sum(axis=1))


def optics(arms,k=1):
    # Ordinary propagation except the explicit dial-multiplier control.
    z=np.asarray(arms,complex)
    w=np.abs(z)
    rem=1-w.sum(axis=1)
    assert min(rem)>-1e-12
    extra=np.sqrt(np.maximum(0,rem))
    col=np.column_stack((np.sqrt(w),extra,0*extra))
    row=np.column_stack((np.sqrt(w),0*extra,extra))
    phase=np.exp(1j*k*np.angle(z))
    x=np.column_stack((phase,np.ones((len(z),2))))
    slots=np.column_stack((masks,np.ones((8,2))))
    h=((col*x*row)@slots.T)
    q=abs(h)**2
    assert max(q.ravel())<1+1.e-12
    if k==1:
        assert np.max(abs(q-abs(z@masks.T)**2))<1e-10
    return q


def checks():
    tests=[]
    for n in (24,72,216):
        x,y=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,n+1))
        a=x.ravel()
        b=y.ravel()*(1-a)/2
        for family in ("perpendicular","aligned"):
            if family=="perpendicular":
                z=np.column_stack((a,1j*b,-1j*b))
            else:
                t=np.linspace(0,1,n+1)
                z=np.tile(t[:,None]/3,(1,3))
            q=optics(z)
            for tag in ("single","threshold","linear","edge"):
                p=rates(q,tag)
                D=p@sign
                if family=="perpendicular":
                    calc=2*(rates(a*a,tag)+rates(b*b,tag)-rates(a*a+b*b,tag)-.002)
                else:
                    calc=rates(t*t,tag)-3*rates(4*t*t/9,tag)+3*rates(t*t/9,tag)-.002
                assert np.max(abs(D-calc))<1e-8
                if tag=="single" or (tag=="linear" and family=="aligned"):
                    assert np.max(abs(D))<1.e-8
                tests.append(dict(n=n,case=tag,family=family,largest=np.max(abs(D)),
                                  compare=np.max(abs(D-calc))))
            bad=optics(z,3)
            assert np.max(abs(bad@sign))<1e-8
    save("thirdbeam-check",tests)
    z=np.array([[sqrt(.75),0.,0.],[.5,.5*np.exp(1j*np.pi/3),0.],
                [.75,0.,0.],[.25,.25,.25]])
    # Same resultant magnitudes but different decompositions.
    save("thirdbeam-context",[dict(i=i,ordinary=a[-1],triple=b[-1],I3=b@sign)
         for i,(a,b) in enumerate(zip(optics(z),optics(z,3)))])
    x=np.linspace(0.,1.,1001)
    save("thirdbeam-data",[dict(s=t,one=rates(t,"single"),coherent=rates(t,"threshold"),
                                 linear=rates(t,"linear"),edge=rates(t,"edge")) for t in x])
    rows=[]
    for k in (2,4,8,16,32,64,128,256,512,1024):
        # Search in the shrinking edge interval separately.
        a=1-np.linspace(0,1,2001)*min(1,2/k)
        b=(1-a)/2
        f=lambda s:np.maximum(0.,1-k*(1-s))
        peak=2*max(abs(f(a*a+b*b)-f(a*a)-f(b*b)))
        assert peak<=8/(9*k)+1e-12
        rows.append(dict(k=k,grid_peak=peak,upper=8/(9*k),half=f(.5),aligned=f(1)-3*f(4/9)+3*f(1/9)))
    save("thirdbeam-edge",rows)


def witness():
    # Construct equations from actual mask sums, not the reduction.
    settings=[("line",s) for s in (162,81,72,36)]+[("pair",s) for s in (18,32,8)]
    eq=[]
    for name,s in settings:
        a=sqrt(s/162)
        z=[a/3]*3 if name=="line" else [a/sqrt(2),1j*a/sqrt(2),-1j*a/sqrt(2)]
        values=162*optics([z])[0]
        assert max(abs(values-np.rint(values)))<1e-8
        eq.append(np.bincount(np.rint(values).astype(int),weights=sign,minlength=163))
    M=np.array(eq)
    goal=np.zeros(163)
    goal[[0,81,162]]=[-.5,1,-.5]
    coeff=np.linalg.lstsq(M.T,goal,rcond=None)[0]
    assert max(abs(coeff@M-goal))<1e-8
    save("thirdbeam-witness",[dict(name=kind,s=F(s,162),coefficient=F(float(w)).limit_denominator(),
                 nonzero=" ".join(f"{i}:{int(M[j,i])}" for i in np.flatnonzero(M[j])))
                 for j,((kind,s),w) in enumerate(zip(settings,coeff))])
    rows=[]
    for omit in (-1,0,1,2,3,4,5,6):
        for eps in (0.,1e-4,.001,.01):
            a=M if omit<0 else np.delete(M,omit,axis=0)
            bounds=[(0.,1.)]*163
            bounds[0]=(.002,.002)
            bounds[-1]=(.8004,.8004)
            def support(c):
                out=linprog(c,A_ub=np.vstack((a,-a)),b_ub=np.full(2*len(a),eps),
                            bounds=bounds,method="highs")
                assert out.success
                return out.fun
            lo=support(goal)
            hi=-support(-goal)
            if omit<0:
                assert max(abs(lo),abs(hi))<=sum(abs(coeff))*eps+1e-8
            rows.append(dict(omit=omit,epsilon=eps,lo=lo,hi=hi,
                             full_bound=eps*sum(abs(coeff))))
    save("thirdbeam-lp",rows)


def test():
    p=rates(.5,"single")
    q=rates(.5,"threshold")
    gap=(q-p)/2-.005
    save("thirdbeam-test",[dict(n=n,one=p,poisson=q,cut=(p+q)/2,gap=gap,risk=exp(-2*n*gap**2))
                           for n in (200,400,500,600,800)])


if __name__=="__main__":
    checks()
    witness()
    test()
