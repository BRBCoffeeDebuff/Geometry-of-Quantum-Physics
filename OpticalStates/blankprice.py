"""Energy-preserving reset dilations in the fixed-total-energy sector."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.special import xlogy
from common import save


def controller(m,prob):
    # Coordinate (s, sink, j) includes battery number L-j, determined by j.
    q=len(prob)
    length=m*(m+1)*q
    src=np.zeros((length,m))
    dst=np.zeros_like(src)
    for h in range(m):
        src[h*(m+1)*q,h]=1.
        dst[(h+1)*q:(h+2)*q,h]=np.sqrt(prob)
    H=1j*(dst@src.T-src@dst.T)
    return H,src,dst


def binary_entropy(p):
    return -xlogy(p,p)-xlogy(1-p,1-p)


def main():
    rows=[]
    for bits in (1,2,3,4):
        m=2**bits
        for name,prob in [("quiet",[1.,0.,0.]),("one",[0.,1.,0.]),
                          ("two",[0.,0.,1.]),("either",[.5,0.,.5]),
                          ("spread",[.2,.35,.45])]:
            H,src,dst=controller(m,prob)
            # Independent exponential in the full sector, including unused vectors.
            U=expm(-1j*H*np.pi/2)
            out=U@src
            assert np.max(abs(out-dst))<1e-10
            half=np.ptp(np.linalg.eigvalsh(H))/2
            # Choi input. Columns index an inert reference entangled with the register.
            psi=out.reshape(m,m+1,3,m)/np.sqrt(m)
            p=np.sum(abs(psi)**2,axis=(0,1,3))
            mem=np.sum(abs(psi)**2,axis=(1,2,3))
            ref=np.einsum('abci,abcj->ij',psi,psi.conj())
            retained=np.einsum('abci,adcj->bdij',psi,psi.conj())
            target=np.eye(m+1,m,k=-1)/np.sqrt(m)
            f=np.einsum('bi,bdij,dj->',target,retained,target).real
            energy=p@np.arange(3)
            work=p@np.arange(2,-1,-1)-2
            assert abs(mem[0]-1)+abs(f-1)+np.max(abs(ref-np.eye(m)/m))<1e-10
            assert abs(energy+work)+abs(half-1)+np.max(abs(p-prob))<1e-10
            rows.append(dict(bits=bits,variant=name,reset=mem[0],reference_fidelity=f,
                             halfwidth_time=half*np.pi/2,mean_number=energy,
                             store_change=work,variance=p@np.arange(3)**2-energy**2,
                             no=p[0],one=p[1],two=p[2]))
    save("blankprice-data",rows)
    H,src,dst=controller(2,[.2,.35,.45])
    exact=expm(-1j*H*np.pi/2)@src[:,1]
    errors=[]
    for tol in (1e-5,1e-8,1e-12):
        # Smooth pulse of area pi/2 over [0,1].
        r=solve_ivp(lambda t,x:-1j*np.pi*np.sin(np.pi*t)**2*(H@x),(0.,1.),
                    src[:,1].astype(complex),method="DOP853",rtol=tol,atol=tol*.1)
        err=np.max(abs(exact-r.y[:,-1]))
        errors.append(dict(tol=tol,steps=len(r.t)-1,error=err))
    assert errors[-1]["error"]<1e-9
    save("blankprice-checks",errors)
    # A literal inverse undoes the deposit. A half-length pulse leaves half the nonblank input.
    assert np.linalg.norm(expm(1j*H*np.pi/2)@exact-src[:,1])<1e-10
    half=expm(-1j*H*np.pi/4)@src[:,1]
    assert abs(np.linalg.norm(half.reshape(2,3,3)[1])**2-.5)<1e-10
    # Thermal comparison: SWAP a uniform bit and an independent excited-state biased bit.
    swap=np.eye(4)[[0,2,1,3]]
    thermal=[]
    for gap in np.arange(.05,10.001,.05):
        e=1/(1+np.exp(gap))
        prob=np.kron([.5,.5],[1-e,e])
        final=(swap@prob).reshape(2,2)
        heat=gap*(final[:,1].sum()-e)
        entropy=np.log(2)-binary_entropy(final[1].sum())
        kl=-.5*np.log(4*e*(1-e))
        assert abs(heat-entropy-kl)<1e-10
        thermal.append(dict(gap=gap,error=final[1].sum(),bath_heat=heat,entropy_reduction=entropy,
                            bath_relative_entropy=kl))
    save("blankprice-thermal",thermal)
    print("ODE",errors,"thermal",thermal[79])


if __name__=="__main__":
    main()
