"""One auxiliary spin, ideal detuning n per unit time. Design and forward propagation."""
from functools import lru_cache
from math import pi
import numpy as np
from regions import save

T=2*pi
MESH=(4,8,16,32,64,128,256,512,1024,2048,4096)


@lru_cache(None)
def factor(m,oversample=32):
    """Minimum-phase completion after removing the simple boundary zero."""
    n=oversample*m
    k=np.arange(1,n//2+1)
    x=k/n
    ratio=np.sinc(m*x)/np.sinc(x)
    F=np.r_[(m*m-1)/12,(1-ratio**2)/(4*np.sin(pi*x)**2)]
    assert min(F)>0
    # Real, even boundary log. Keep the analytic half and half the constant.
    coeff=np.fft.irfft(np.log(F),n)[:m]
    C=np.empty(m-1)
    C[0]=np.exp(.5*coeff[0])
    jlog=np.arange(m)*coeff
    for i in range(1,m-1):
        C[i]=(jlog[1:i+1]@C[i-1::-1])/i
    a=np.r_[C,0.]-np.r_[0.,C]
    return a


@lru_cache(None)
def design(m,oversample=32):
    a=factor(m,oversample)
    b=np.full(m,1/m)
    angles=[]
    max_drop=0.
    for j in range(m):
        angle=np.arctan2(b[0],a[0])
        angles.append(angle)
        co,si=np.cos(angle),np.sin(angle)
        x,y=co*a+si*b,-si*a+co*b
        max_drop=max(max_drop,abs(y[0]),0 if len(x)==1 else abs(x[-1]))
        a,b=x[:-1],y[1:]
    return np.array(angles[::-1]),max_drop


def poly(angles):
    # Reconstruct both polynomials by chronological rotations and waits.
    a,b=np.array([1.]),np.array([0.])
    for i,theta in enumerate(angles):
        if i:
            a,b=np.r_[a,0.],np.r_[0.,b]
        C,S=np.cos(theta),np.sin(theta)
        a,b=C*a-S*b,S*a+C*b
    return a,b


def hard(angles,offset):
    """Instantaneous drives separated by pure phase waits."""
    x=np.atleast_1d(offset)
    a,b=np.ones_like(x,dtype=complex),np.zeros_like(x,dtype=complex)
    z=np.exp(-1j*T*x/len(angles))
    for theta in angles:
        C,S=np.cos(theta),np.sin(theta)
        a,b=C*a-S*z*b,S*a+C*z*b
    return a,b


def spread(angles,offset,duration=T):
    """Constant drive on each cell. Direct two-level solution with simultaneous drift."""
    x=np.atleast_1d(offset)
    a,b=np.ones_like(x,dtype=complex),np.zeros_like(x,dtype=complex)
    phase=x*duration/(2*len(angles))
    for theta in angles:
        r=np.hypot(phase,theta)
        s=np.sin(r)/r
        C=np.cos(r)+1j*phase*s
        S=theta*s
        a,b=C*a-S*b,S*a+np.conj(C)*b
    common=np.exp(-1j*x*duration/2)
    return common*a,common*b


def main():
    design_rows,errors,samples,profiles=[],[],[],[]
    for m in MESH:
        angles,lost=design(m)
        h=T/m
        u=angles/h
        a,b=poly(angles)
        aa=factor(m)
        p_err=max(max(abs(aa-a)),max(abs(b-1/m)))
        h_err=max(abs(np.fft.fft(b)-np.eye(1,m).ravel()))
        fine=design(m,64)[0]/h
        assert p_err<1e-7 and h_err<1e-7 and min(angles)>0
        assert abs(sum(angles)-pi/2)<1e-8
        design_rows.append(dict(m=m,first=u[0],center=u[m//2],max_slope=max(abs(np.diff(u)))/h,
                                symmetry=max(abs(u-u[::-1])),area=sum(angles),fluence=angles@angles/h,
                                log_fluence=-2*np.log(aa[0])/h,poly_err=p_err,residue_err=h_err,
                                discarded=lost,grid_diff=max(abs(u-fine))))
        if m in (8,32,128,1024,4096):
            for i,y in enumerate(u):
                profiles.append(dict(m=m,index=i,t=(i+.5)*h,drive=y,angle=angles[i]))
        nums=np.arange(1,3*m+2)
        av,bv=spread(angles,nums)
        err=abs(bv)**2
        norm=max(abs(abs(av)**2+err-1))
        assert norm<1e-8
        errors.append(dict(m=m,max_n=nums[-1],worst_n=nums[np.argmax(err)],
                           max_false_vac=max(err),false1=err[0],false2=err[1],false_m=err[m-1],
                           false2m=err[2*m-1],unitarity=norm,phase12=np.angle(av[1]/av[0]),
                           echo_residual=max(2*err*(1-err))))
        test=np.unique(np.r_[0.,.37,1.,2.,2.25,7.,31.,m-1.,m,m+1.,2*m,5*m,11*m+2])
        q,r=spread(angles,test)
        a0,b0=hard(angles,test)
        for x,A,B,H in zip(test,q,r,b0):
            samples.append(dict(m=m,x=x,ground_re=A.real,ground_im=A.imag,
                                phase=np.angle(A) if abs(A)>1e-10 else "",
                                flip_re=B.real,flip_im=B.imag,spread=abs(B)**2,
                                hard=abs(H)**2,limit=np.sinc(x)**2,
                                amplitude_diff=abs(B-np.exp(-1j*pi*x)*np.sinc(x))))
    save("probe-design",design_rows)
    save("probe-errors",errors)
    save("probe-samples",samples)
    save("probe-pulses",profiles)
    assert max(abs(r["spread"]-r["limit"]) for r in samples if r["m"]==MESH[-1])<1e-5


if __name__=="__main__":
    main()
