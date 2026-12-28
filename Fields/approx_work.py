"""Time-domain upper bounds on the free energy contributions of Note 26J."""
import numpy as np
from scipy.integrate import cumulative_simpson
from approx import Target,pi
from regions import save


def bound(r,n):
    # Integrals in stretched time. All derivatives entering L are in lab time.
    s=np.linspace(-r.end,r.end,2*r.end*n+1)
    l=1+np.cosh(s)
    l1=np.sinh(s)
    weight=1/(l*n)
    weight[[0,-1]]*=.5
    c,w=r.c,r.w
    z=np.exp(1j*s[:,None]*c)@(-c*c*w)
    v,v1,A,B,V=r.wave(s)
    v2=r.scale*np.stack((z.real,z.imag),axis=-1)
    e,e1=r.env(s)
    y=np.clip(r.end-abs(s),0.,1.)
    fp=-np.sign(s)*30*y*y*(1-y)**2
    fpp=60*y*(1-y)*(1-2*y)
    p=-s*r.sigma**2
    e2=(p*p-r.sigma**2)*e+np.exp(.5*p*s)*(2*p*fp+fpp)
    K,Ks=r.pair(s)
    Kss=r.N*(e2[:,None]*v+2*e1[:,None]*v1+e[:,None]*v2)
    K1=l[:,None]*Ks
    K2=l[:,None]**2*Kss+(l*l1)[:,None]*Ks
    eta=1-r.d
    Ds=eta*.5*r.N**2*e*e*A
    D=r.d+cumulative_simpson(Ds,x=s,initial=0)
    D1=l*Ds
    D2=l*l1*Ds+.5*eta*r.N**2*l**2*(2*e*e1*A+e*e*B)
    g2=D1/D
    spring=V*l*l+g2*g2/4
    U=K/D[:,None]
    U1=(K1-D1[:,None]*U)/D[:,None]
    U2=(K2-2*D1[:,None]*U1-D2[:,None]*U)/D[:,None]
    seed=.5*eta*r.d*weight@np.sum(U1**2,axis=1)
    # L P and L^2 P vanish on the diagonal. Separate upper triangle is zero.
    norm1=norm2=0.
    for i in range(len(s)):
        def wedge(x,y):
            return x[:i,0]*y[i,1]-x[:i,1]*y[i,0]
        f=wedge(K1,U)+wedge(K,U1)
        h=wedge(K2,U)+2*wedge(K1,U1)+wedge(K,U2)
        norm1+=weight[i]*(weight[:i]@(f*f))
        norm2+=weight[i]*(weight[:i]@(h*h))
    # omega^2 nu/(omega+nu)^3 <= 4/27
    field=4/27*eta**2*np.sqrt(norm1*norm2)
    V=r.fourier()[0]
    osc=eta*(sum(V)-1)/2
    return dict(label=r.label,S=r.S,delta=r.d,n=n,clock_error=abs(D[-1]-1),
                sampled_max_g=np.sqrt(max(g2)),sampled_core_frequency=np.sqrt(max(spring)),
                final_osc=osc,seed_bound=seed,field_bound=field,total_bound=osc+seed+field)


if __name__=="__main__":
    save("approx-work",[bound(Target(lab,S,.01),n) for lab in ["single4","mix0"]
                        for S in [3,4,5,6,8,10] for n in [64,128]])
