"""Reusing a centered stretch. Covariances, scan Fourier integrals and broken loops."""
from decimal import Decimal, localcontext
from math import cos, sin, pi, sqrt, log, exp, ceil
import numpy as np
from scipy.special import roots_hermitenorm
from common import save
from reverse import CLOCK, response, I


def rot(t):
    return np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])


def S(g):
    return np.diag([g,1/g])


def passes(g,a,theta,c=0.,eta=1.,g2=None):
    # Composition of the inferred affine updates in vacuum variance units.
    V = I.copy()
    for j,h in enumerate((g,g if g2 is None else g2)):
        if j:
            V = eta*rot(theta)@V@rot(theta).T+(1-eta)*I
        V = S(h)@V@S(h).T+(1-a)*(I-S(h)@S(h).T)+np.array([[0,c],[c,0]])
    return response(I+V,np.zeros(2))


def closed(g,a,theta):
    return 1/sqrt(1+.25*a*(2-a)*(g**2-g**-2)**2*cos(theta)**2)


def passive_loss(g,a,theta):
    # Direct ideal wave propagation. The amplified and compressed axes can rotate.
    W=S(g)@rot(theta)@S(g)
    u=np.linalg.svd(W,compute_uv=False)[0]
    # A pure stretched vacuum has an even number series; sum no-count after loss.
    r=((u*u-1)/(u*u+1)*(1-a))**2
    term=2*u/(u*u+1)
    total=term
    for j in range(1,1025):
        term *= r*(2*j-1)/(2*j)
        total += term
    return total


def curves():
    data=[]
    for g in (2.,CLOCK,1.):
        for a in (0.,.5,.8,1.):
            for j in range(121):
                theta = pi*j/120
                value = passes(g,a,theta)
                exact = closed(g,a,theta)
                separate = passive_loss(g,a,theta)
                assert max(abs(value-exact),abs(separate-exact))<1e-11
                data.append(dict(g=g,a=a,angle=theta,degrees=180*j/120,
                                 composed=value,counts=separate,closed=exact))
    save("echo-data",data)
    ideal,loss = [closed(2.,u,0.) for u in (1.,.5)]
    threshold = (ideal+loss)/2
    save("echo-test",[dict(ideal=ideal,half=loss,threshold=threshold,bias=.002,
                           risk=.01,launches=ceil(log(100)/(2*(threshold-ideal-.002)**2)))])
    tab=[]
    for g in (2.,CLOCK):
        for a in (0.,.2,.5,.8,.99,1.,1.1):
            P=2/sqrt(4+a*(2-a)*(g-1/g)**2)
            det=4+a*(2-a)*(g-1/g)**2
            slope=P*a*(1-a)*(g-1/g)**2/det
            inferred=1-sqrt(max(0.,1-4*(P**-2-1)/(g-1/g)**2))
            with localcontext() as ctx:
                ctx.prec=60
                gd,ad=Decimal(str(g)),Decimal(str(a))
                L=(gd-1/gd)**2
                high=2/(4+ad*(2-ad)*L).sqrt()
                recovered=1-max(Decimal(0),1-4*(1/high**2-1)/L).sqrt()
            tab.append(dict(g=g,a=a,single_quiet=P,tap_slope=slope,inferred=inferred,
                            high_precision=float(recovered),
                            zero_angle=closed(g,a,0.),held_angle=closed(g,a,.31*pi)))
            if a<=1:
                assert slope>=0 and abs(inferred-a)<1e-7 and abs(float(recovered)-a)<1e-12
    save("echo-infer",tab)


def broken():
    table,small = [],[]
    g,a,c = 2.,.5,.24
    for delta in np.linspace(-.18,.18,181):
        phi = pi/2+delta
        table.append(dict(delta=delta,exact=passes(g,a,phi),
                          invalid=passes(g,a,phi,c),opposite=passes(g,a,phi,-c),
                          loss=passes(g,a,phi,eta=.96),
                          mismatch=passes(g,a,phi,g2=1.9)))
    save("echo-broken",table)
    assert max(r["invalid"] for r in table)>1.001
    for h in 10.**(-np.arange(1,8)):
        hi,lo = [passes(g,a,pi/2+d,c) for d in (h,-h)]
        deriv = (hi-lo)/(2*h)
        analytic = -.5*c*(g**2-g**-2)
        small.append(dict(step=h,right=hi,left=lo,finite_difference=deriv,
                          predicted=analytic,error=abs(deriv-analytic)))
    assert min(r["error"] for r in small)<1e-9
    save("echo-slope",small)


def non_gaussian():
    # Latent one-photon and 0/2 superposition; compare scan-transform predictions
    # with an independent oscillator wavefunction integral for squeeze then loss.
    # W orders the actual operations from right to left.
    tab=[]
    for a in (.4,.95,1.):
        for label,c0,c1,c2 in [("one",0.,1.,0.),("pair",.8,0.,.6j)]:
            for x,y in [(0.,0.),(.21,-.42),(.87,.64)]:
                k=np.array([x,y])
                W=S(1.54)@rot(.71)@S(1.54)@rot(-.29)
                k0=W.T@k
                for n in (4,8,16,32,64):
                    u,wt=roots_hermitenorm(n)
                    # Characteristic function of the observed input quiet scan.
                    # First integrate the underlying Husimi density over x,y (exp[-x^2-y^2]).
                    z=(u[:,None]+1j*u[None,:])/sqrt(2)
                    w=wt[:,None]*wt[None,:]/(2*pi)
                    p=abs(c0+c1*z.conj()+c2*z.conj()**2/sqrt(2))**2
                    q=np.sum(w*p*np.exp(1j*sqrt(a)*(k0[0]*z.real+k0[1]*z.imag)))
                    q*=exp(-(1-a)*(k0@k0)/4)
                    predicted=q*exp(-(2-a)*(k@k-k0@k0)/8)
                    # Independent quadrature characteristic. Rotate the readout axis
                    # and use the first three Hermite wavefunctions in vacuum units.
                    phase=np.arctan2(k0[1],k0[0])
                    prob=abs(c0+c1*exp_phase(-phase)*u+c2*exp_phase(-2*phase)
                             *(u*u-1)/sqrt(2))**2
                    latent=wt@(prob*np.exp(.5j*sqrt(a)*np.linalg.norm(k0)*u))/sqrt(2*pi)
                    independent=latent*exp(-(2-a)*(k@k)/8)
                    tab.append(dict(a=a,source=label,kx=x,ky=y,n=n,
                                    re=predicted.real,im=predicted.imag,
                                    oscillator_re=independent.real,
                                    oscillator_im=independent.imag,
                                    difference=abs(predicted-independent)))
                assert tab[-1]["difference"]<1e-10
    save("echo-other",tab)


def exp_phase(phi):
    return complex(cos(phi),sin(phi))


if __name__=="__main__":
    curves()
    broken()
    non_gaussian()
