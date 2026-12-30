"""53W. A two-coordinate positive insertion versus a dark detector."""
from math import sqrt,pi,asin
import numpy as np
from scipy.optimize import linprog
from common import save


def theory(cap):
    k=min(cap,3+2*sqrt(2))
    if k<=1+sqrt(2):
        u=0.
    else:
        u=(k*(sqrt(2)-1)-1)/(k-1)
    D=1+(k-1)*u
    error=.5*(1-u)*D/(D+k)
    return k,u,error


def probes(u):
    t=asin(u)/2
    return np.unique([0.,t,pi/4,pi/2-t,pi/2])


def amplitudes(t):
    x=np.column_stack([np.cos(t),np.sin(t)])
    x[abs(x)<1e-15]=0
    balanced=x@np.array([[1,1],[-1,1]]).T/sqrt(2)
    return np.column_stack([x[:,0]**2,2*x[:,0]*x[:,1],x[:,1]**2]),balanced[:,1]**2


def lp(t,cap):
    # The independent optimization retains both endpoint coefficients per port.
    # Fix only the scale by setting mean endpoint denominator to one.
    z,f=amplitudes(t)
    total=np.hstack((z,z))
    a=np.hstack((z,z*0))
    balance=np.array([.5,1,.5]*2)
    eq=np.array([.5,0,.5]*2)
    # Symmetry pairs make the mean endpoint mass a valid normalization.
    # A finite cap restricts the balanced total versus that mean.
    def feasible(e):
        M=np.vstack([a-(f+e)[:,None]*total,(f-e)[:,None]*total-a])
        b=np.zeros(len(M))
        if np.isfinite(cap):
            M=np.vstack([M,balance])
            b=np.r_[b,cap]
        result=linprog(np.zeros(6),M,b,A_eq=eq[None,:],b_eq=[1.],
                       bounds=(0,None),method="highs",
                       options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        return result.success
    lo,hi=0.,.5
    for _ in range(32):
        e=(lo+hi)/2
        if feasible(e):
            hi=e
        else:
            lo=e
    return hi


def slices():
    out=[]
    # Enumerate normalized paths with length n on each side by transfer powers.
    T=np.array([[3.,2.],[2.,1.]])
    bias=np.array([.2,1.])
    for scale in [1,3]:
        v=np.array([scale,1.])
        M=T*v[None,:]/v[:,None]
        r=np.linalg.eigh(T)[1][:,-1]/v
        left=r*v*v
        pi=left*r/(left@r)
        for n in [0,1,2,4,8,16,32]:
            L=bias@np.linalg.matrix_power(M,n)
            R=np.linalg.matrix_power(M,n)@bias
            interior=(L*R)/sum(L*R)
            end=(L*bias)/sum(L*bias)
            if n==32:
                assert max(abs(interior-pi))<1e-10
            out.append(dict(scale=scale,n=n,cut=interior[0],terminal=end[0],
                            stationary=pi[0],right_square=r[0]**2/(r@r)))
    save("darkseam-cut",out)


def run():
    slices()
    comparisons=[]
    curves=[]
    for cap in (1.,1.5,2.,3.,5.,10.,np.inf):
        k,u,e=theory(cap)
        fit=lp(probes(u),cap)
        assert abs(fit-e)<1e-7
        vals=[]
        for n in (17,65,257):
            vals.append(lp(np.linspace(0,pi/2,n),cap))
        assert abs(vals[-1]-e)<1e-4
        z,f=amplitudes(np.linspace(0,pi/2,4097))
        A=np.array([k*e,0,k*e])
        B=np.array([1-k*e,k-1,1-k*e])
        best=(z@A)/(z@(A+B))
        signed=z@np.array([.5,-.5,.5])
        assert min(B)>=0 and max(abs(signed-f))<1e-13 and max(abs(best-f))<=e+1e-12
        label=str(cap)
        comparisons.append(dict(cap=label,contrast=k,angle=asin(u)*90/pi,
                                error=e,finite=fit,grid17=vals[0],grid65=vals[1],
                                grid257=vals[2],max_signed_error=max(abs(signed-f))))
        if cap in [1.,3.,np.inf]:
            for i in range(0,len(f),8):
                curves.append(dict(cap=label,degrees=i*90/4096,ideal=f[i],
                                   best=best[i],signed_error=best[i]-f[i]))
    save("darkseam-data",comparisons)
    save("darkseam-angle",curves)
    _,u,e=theory(np.inf)
    t=probes(u)
    z,f=amplitudes(t)
    save("darkseam-test",[dict(angle_deg=v*180/pi,side_fraction=r[2],ideal=y)
                          for v,r,y in zip(t,z,f)])
    print(comparisons[-1])


if __name__=="__main__":
    run()
