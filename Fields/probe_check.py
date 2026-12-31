"""Independent ODE, fluence integral, phase echo, and control perturbations."""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from probe import design, spread, T
from regions import grid, save


def integrate(angles,x,tol):
    # Piecewise integration in the original probe basis, split at jumps.
    m=len(angles)
    y=np.zeros((2,len(x)),complex)
    y[0]=1
    h=T/m
    for t in angles:
        u=t/h
        def rhs(t,z):
            a,b=z.reshape((2,-1))
            return np.r_[-u*b,u*a-1j*x*b]
        sol=solve_ivp(rhs,(0,h),y.ravel(),method="DOP853",rtol=tol,atol=tol/30)
        assert sol.success
        y=sol.y[:,-1].reshape((2,-1))
    return y


def integral(cut,order):
    # Change variables x=y^2 on the first panel. The log singularity is integrable.
    # Integral from cut to infinity of sinc^2 = 1/(2*pi^2*cut)+O(cut^-3) at integer cuts.
    x,w=grid(order)
    z=pi*x*x
    small=z*z*(1/3-z*z*(2/45-z*z/315))
    h=np.where(z<.002,small,1-np.sinc(x*x)**2)
    s=-(w@(2*x*np.log(h)))
    for base in range(1,cut,1024):
        u=np.arange(base,min(base+1024,cut))[:,None]+x
        s-=np.sum(np.log1p(-np.sinc(u)**2)@w)
    return s/pi, (s+1/(2*pi*pi*cut))/pi


def echo(angles,n):
    # Probe-first ordering |g,0>, |g,1>, |e,0>, |e,1>.
    eye=np.eye(2)
    X=np.kron(np.array([[0.,1.],[1.,0.]]),eye)
    copy=np.eye(4)[[0,1,3,2]]
    def run(a):
        op=np.eye(4)
        for h in a:
            H=np.array([[0.,-1j*h],[1j*h,n*T/len(a)]])
            op=np.kron(expm(-1j*H),eye)@op
        return op
    W=run(angles)
    tagged=copy@W[:,0]
    out=X@run(angles[::-1])@X@tagged
    if n==0:
        ideal=eye[1]
    else:
        ideal=eye[0]
    return dict(m=len(angles),n=n,initial_flip=abs(tagged[3])**2,
                initial_ground_re=tagged[0].real,initial_ground_im=tagged[0].imag,
                flag_probability=abs(out[1])**2+abs(out[3])**2,
                restored_amplitude=out[:2]@ideal,probe_left_excited=np.linalg.norm(out[2:])**2,
                echo_identity_error=np.max(abs(out[:2]-abs(tagged[::3])**2)))


def main():
    offsets=np.array([0,.37,1.,2.,2.25,7.,31.])
    runs=[]
    for m in [8,32,128]:
        a=design(m)[0]
        for tol in [1e-8,1e-11]:
            y=integrate(a,offsets,tol)
            err=np.max(abs(y-np.array(spread(a,offsets))))
            runs.append(dict(m=m,rtol=tol,worst=err))
            if tol==1e-11:
                assert err<1e-7
    save("probe-ode",runs)
    energy=[]
    for n in [32,128,512,2048]:
        for order in [24,64,160,320]:
            raw,corr=integral(n,order)
            energy.append(dict(cut=n,order=order,raw=raw,tail_corrected=corr))
    save("probe-energy",energy)
    assert abs(energy[-1]["tail_corrected"]-design(4096)[0]@design(4096)[0]*4096/T)<1e-7
    phases=[]
    for m in [8,32,128,512]:
        for n in [0,1,2,7,m-1]:
            r=echo(design(m)[0],n)
            val=r.pop("restored_amplitude")
            r.update(restored_re=val.real,restored_im=val.imag)
            assert r["echo_identity_error"]<1e-9
            phases.append(r)
    save("probe-echo",phases)
    controls=[]
    for m in [32,128,4096]:
        a=design(m)[0]
        x=np.array([0.,1.,2.,7.,31.,m-1,m])
        for mode,angles,y in [
            ("nominal",a,x),("flat",np.ones(m)*pi/(2*m),x),
            ("drive+1pct",1.01*a,x),("slope+1pct",a,x*1.01),
            ("offset+0.01",a,x+.01),("curved",a,x/(1+.002*x))]:
            A,B=spread(angles,y)
            for n,z,b in zip(x,y,B):
                controls.append(dict(m=m,mode=mode,n=n,detuning=z,vacuum_assignment=abs(b)**2,
                                     error=abs(float(n==0)-abs(b)**2)))
    save("probe-controls",controls)


if __name__=="__main__":
    main()
