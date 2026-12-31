"""46L. Optical projections after unknown storage and retrieval."""
from math import sqrt,pi,cos,sin,log,ceil
import numpy as np
from scipy.linalg import expm
from scipy.stats import wasserstein_distance
from common import save

a=np.array([1,0],complex)
p=np.array([1,1],complex)/sqrt(2)
u=np.array([1,1j],complex)/sqrt(2)


def bound(e):
    t=sqrt(max(e,0.))
    # Distance to normalized product on each successful projection.
    h=sqrt(2*e/(1+sqrt(max(0.,1-e))))
    # Bound product-state distances after replacing hidden vectors by a common one.
    D=sqrt(4*sqrt(2)*h)
    b=2*(D+h)+h
    k=b+(pi/2)*sqrt(2*h)
    return min(1.,k+k*k),min(1.,2*h/(cos(pi/8)-1/sqrt(2)))


def rotate(v):
    # Physical fraction 0 or 1, with a phase-skewed energy eigenbasis.
    w=sin(v)*np.exp(-1j*pi/4)
    return np.array([[cos(v),-w],[w.conjugate(),cos(v)]],complex)


def rate(V,W,x,s,t,theta):
    # Columns of V encode two pure paths into oscillator and auxiliary spaces.
    # A fixed W retrieves the optical bit, leaving unobserved labels.
    amp=W@(np.exp(1j*theta*x)*(V@s))
    Y=amp.reshape(2,-1)
    optical=Y@Y.conj().T
    prob=np.vdot(t,optical@t).real
    ortho=np.array([-t[1].conj(),t[0].conj()])
    miss=np.linalg.norm(ortho.conj()@Y)**2
    assert abs(prob+miss-1)<1.e-9
    return miss


def errors(V,W,x,theta=pi/2):
    z=np.array([1,np.exp(1j*theta)])/sqrt(2)
    return [rate(V,W,x,a,a,0.),rate(V,W,x,p,p,0.),rate(V,W,x,p,z,theta)]


def tilt():
    rows=[]
    for angle in np.geomspace(1.e-5,.4,129):
        V=rotate(angle)
        x=np.array([0.,1.])
        ea,ep,eu=errors(V,V.conj().T,x)
        d=max(ea,ep,eu)
        emax=np.linalg.norm(V.conj().T@np.diag(x)@V-np.diag(x),ord=2)
        expected=sin(angle)**4
        assert abs(eu-expected)<1.e-9 and abs(emax-sin(angle))<1.e-9
        rows.append(dict(angle=angle,failure=d,ideal_failure=expected,
                         actual=emax,bound=bound(d)[0]))
    save("threechecks-data",rows)


def randomtests():
    gen=np.random.default_rng(4612)
    rows=[]
    for n in (2,4,8,12):
        alpha=gen.normal(size=(n,n))+1j*gen.normal(size=(n,n))
        beta=gen.normal(size=(n,n))+1j*gen.normal(size=(n,n))
        K=(alpha-alpha.conj().T)/np.linalg.norm(alpha-alpha.conj().T,ord=2)
        Q=(beta-beta.conj().T)/np.linalg.norm(beta-beta.conj().T,ord=2)
        for strength in (0.,1.e-5,.002,.03,.13):
            x=np.linspace(0.,1.,n)
            x[[n//2,n-1]]=x[[n-1,n//2]]
            V=expm(strength*K)[:,[0,n//2]]
            W=expm(strength*Q)
            err=errors(V,W,x)
            # Extra branch label, traced after retrieval. This creates
            # a genuine classical mixture of two storage maps.
            if n==12:
                V2=expm(-strength*K)[:,[0,n//2]]
                w=np.concatenate([sqrt(.6)*V,sqrt(.4)*V2])
                w2=np.kron(np.eye(2),W)
                perm=np.arange(2*n).reshape(2,2,n//2).transpose(1,0,2).ravel()
                z=np.tile(x,2)
                eff=errors(w,w2[perm,:],z)
                assert np.max(abs(np.array(eff)-.6*np.array(err)-.4*np.array(errors(V2,W,x))))<1.e-9
                err=eff
                V,x=w,z
            e=max(err)
            limit,mass=bound(e)
            px=abs(V@p)**2
            central=px@((x>=.25)&(x<=.75))
            assert central<=mass+1.e-9
            for m in (4,12,20):
                worst=0.
                for i in range(m+1):
                    for phi in np.arange(2*m)*pi/m:
                        t=i/m
                        y=np.array([sqrt(1-t),sqrt(t)*np.exp(1j*phi)])
                        v=abs(V@y)**2
                        distance=wasserstein_distance(x,[0.,1.],v,[1-t,t])
                        worst=max(worst,distance)
                assert worst<=limit+1.e-9
                rows.append(dict(dimension=n,mixture=int(n==12),coupling=strength,
                           angles=2*m,miss_A=err[0],miss_P=err[1],miss_U=err[2],
                           observed=worst,law_bound=limit,inside=central,inside_bound=mass))
    save("threechecks-grid",rows)


def controls():
    rows=[]
    for name,x,t in [('correct',[0,1],pi/2),('reverse',[1,0],pi/2),
                     ('half_reverse',[1,0],pi),('constant',[.5,.5],pi/2),
                     ('no_cap',[.5,1.5],pi/2),('fake_generator',[0,1],pi/2)]:
        V=np.eye(2)
        e=errors(V,V,np.array(x),t)
        rows.append(dict(case=name,real_A=x[0] if name!='fake_generator' else .5,
                         real_B=x[1] if name!='fake_generator' else .5,
                         miss_A=e[0],miss_P=e[1],miss_U=e[2]))
    save("threechecks-control",rows)


def test():
    observed=1-(.01/3)**(1/20000)
    e=observed+.0001
    law,mass=bound(e)
    save("threechecks-test",[dict(per_setting=20000,bad=0,observed=observed,e=e,
                               law=law,inside=mass,fourth_root=e**.25)])


if __name__=="__main__":
    tilt()
    randomtests()
    controls()
    test()
