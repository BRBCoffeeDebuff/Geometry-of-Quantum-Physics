"""No repository imports. Compile star.cpp as described in run.sh."""
import ctypes as ct
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

root=Path(__file__).resolve().parent
lib=ct.CDLL(str(root/'star.so'))
ptr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
lib.star.argtypes=[ct.c_int,ptr,ct.c_double,ct.c_double,ct.c_int,ct.c_double,ptr]
lib.star.restype=None

def evolve(x,T,p=.7,step=.8,power=2,angle=np.pi/4):
    x=np.atleast_1d(x)
    d=np.ascontiguousarray(np.column_stack([x/(x+p),(1-x)/(2-x-p)]),dtype=float)
    q=np.empty((len(x),3))
    assert power in (1,2) and T>0 and step>0
    lib.star(len(x),d,T,min(step,T/40),power,angle,q)
    assert np.max(abs(q.sum(1)-1))<1e-8
    return q

def direct(x,T,p=.7,angle=np.pi/4,power=2,offset=(0.,0.),undo=False,loss=0.,links=1.):
    # Propagate columns directly in unshifted frame and integrate torque,
    # including the return. loss attenuates branch 2 only, both legs.
    d=np.array([x,1-x]); d=d/(d+[p,1-p])
    def leg(y,back):
        active=not back or undo
        g=.4*links*np.array([np.cos(angle),np.sin(angle)])*np.exp(1j*np.array(offset)*active)
        def rhs(t,y):
            s=1-t/T if back else t/T
            a=-.2+1.4*(3*s**2-2*s**3)
            b=g*np.sin(np.pi*s)**power
            h=np.diag(np.r_[a,d]).astype(complex)
            h[1:,0]=b
            h[0,1:]=b.conj()
            v=y[:3]
            sign=-1 if back else 1
            dy=-1j*sign*(h@v)
            dy[2]-=loss*v[2]
            return np.concatenate([dy,sign*active*2*np.imag(v[1:].conj()*b*v[0])])
        sol=solve_ivp(rhs,(0,T),y,method='DOP853',rtol=3e-12,atol=1e-14,t_eval=[T])
        assert sol.success
        return sol.y[:,-1]
    mid=leg(np.array([1,0,0,0,0],complex),False)
    end=leg(mid,True)
    return abs(mid[:3])**2,end[3:].real,abs(end[0])**2
