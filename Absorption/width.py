"""30K. A real continuum of payments with a relative time gate."""
from math import pi,exp,sqrt
import numpy as np
from scipy.special import roots_legendre
from common import save
from comb import safe
from room import cap

SEED=3001101
MODES=(1,2,4,8,7,16)
PRODUCTS=(.25,1.,2.,8.,32.,3.7)
TOL=1.e-9


def plane(b):
    return np.exp(-.5j*b)*np.sinc(b/(2*pi))


def amplitude(w,j):
    return (plane(w-j*pi)-plane(w+j*pi))/(2j*sqrt(pi))


def integrate(k,M,order,shift=0.):
    # Direct transform of each sine mode, then integrate intensity over the gate.
    z,mass=roots_legendre(order)
    w=M*pi*z
    j=np.arange(1,k+1)
    F=amplitude(w[:,None]-shift*pi,j)
    direct=(F.conj().T*(mass*M*pi))@F
    # Independently integrate the time concentration kernel on the energy interval.
    v=(1+z)/2
    wt=mass/2
    B=sqrt(2)*np.sin(pi*np.outer(v,j))*np.exp(1j*pi*shift*v[:,None])
    G=M*np.sinc(M*(v[:,None]-v))
    kernel=(B.conj().T*wt)@G@(wt[:,None]*B)
    gram=(B.conj().T*wt)@B
    err=max(np.max(abs(gram-np.eye(k))),np.max(abs(direct-kernel)))
    assert err<TOL
    # The whole restricted Fourier transform has squared HS norm M per channel.
    assert abs(np.sum(wt*np.diag(G))-M)<TOL and np.trace(direct).real<=M+TOL
    eig=np.linalg.eigvalsh(direct)
    assert eig[0]>-TOL and eig[-1]<1+TOL
    # Check the kinetic form of the untruncated relative time second moment.
    derivative=(sqrt(2)*np.cos(pi*np.outer(v,j))*j*np.exp(1j*pi*shift*v[:,None])
                +1j*shift*B)
    second=(derivative.conj().T*wt)@derivative
    if not shift:
        assert np.max(abs(second-np.diag(j**2)))<TOL
        assert eig[0]>=1-(k/M)**2-TOL
    return direct,second,err


def study():
    rows=[]
    for k in MODES:
        for M in PRODUCTS:
            lo,_,_=integrate(k,M,128)
            A,H,err=integrate(k,M,256)
            step=np.max(abs(A-lo))
            assert step<1.e-6
            val=np.linalg.eigvalsh(A)
            coeff=np.exp(.3j*np.arange(k))/sqrt(k)
            rows.append(dict(modes=k,M=M,held=int(k in (7,16) or M==3.7),
                             first=A[0,0].real,highest_mode=A[-1,-1].real,
                             least=val[0],best=val[-1],trace=val.sum(),
                             coherent=np.vdot(coeff,A@coeff).real,
                             mixture=np.trace(A).real/k,
                             scaled_rms=sqrt(np.vdot(coeff,H@coeff).real),
                             error=err,step=step))
    save("width-data",rows)


def controls():
    rows=[]
    for L,Rpi in ((.02,100.),(.002,1000.),(.002,100.),(.2,10.)):
        for shift in (0.,6.):
            A,H,_=integrate(1,L*Rpi,256,shift)
            # Fourier transform in physical (dimensionless energy and time) variables.
            z,w=roots_legendre(160)
            energy=5+L*(1+z)/2
            mode=np.sqrt(2/L)*np.sin(pi*(energy-5)/L)*np.exp(1j*shift*pi*(energy-5)/L)
            residual=6.375-energy
            assert np.min(residual)>0 and np.max(abs(energy+residual-6.375))<TOL
            u=Rpi*pi*z
            F=np.exp(-1j*np.outer(u,energy))@(mode*w*L/2)/sqrt(2*pi)
            observed=pi*Rpi*(w@abs(F)**2)
            assert abs(A[0,0].real-observed)<TOL and abs(H[0,0].real-1-shift**2)<TOL
            rows.append(dict(width=L,radius_tau=Rpi/2,M=L*Rpi,ramp=shift,pass_gate=observed,
                             rms_tau=sqrt(H[0,0].real)/(2*L),error=abs(A[0,0].real-observed)))
    save("width-control",rows)
    # Trying to send k input directions to the same retained state.
    save("width-erase",[dict(k=k,norm_squared=np.linalg.norm(np.ones((1,k)),2)**2,
                             max_equal_probability=1/k) for k in MODES])


def design():
    N,m=65536,5500
    D=16384.
    bias=.003
    g=1-8*pi/(3*(2*pi)**3*(1-.25)**2)
    observed=integrate(1,2.,256)[0][0,0].real
    assert g<=observed
    p=cap(D,2)+bias
    q=safe(N,D)[0]*g-bias
    assert p<m/N<q
    size=exp(-(m-N*p)**2/(2*N))
    miss=exp(-(N*q-m+1)**2/(2*N))
    assert size<.01 and miss<.05
    rng=np.random.default_rng(SEED)
    rows=[]
    for tag,v in (("one_per_split",p),("extra_register",q)):
        sums=2*rng.binomial(N,(1+v)/2,50000)-N
        rows.append(dict(case=tag,D=D,sites=N if tag=="extra_register" else "any",
                         M=2.,gate_floor=g,first_mode=observed,bias=bias,adverse=v,launches=N,
                         cutoff=m,size_bound=size,power_bound=1-miss,
                         replications=len(sums),illustrative_hit=np.mean(sums>=m)))
    save("width-cost",rows)


if __name__=="__main__":
    study()
    controls()
    design()
