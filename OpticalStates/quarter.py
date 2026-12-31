"""Two quadratures of a positive event and matched single-payment transitions."""
from math import exp,ceil,factorial,log,sqrt
import numpy as np
from common import save


def vec(u):
    return np.r_[np.real(u),np.imag(u)]


def tensor(u):
    x,y=vec(u),vec(1j*u)
    return (np.outer(x,x)+np.outer(y,y))/sqrt(2)


def crossing(u,v,t):
    # Average two opposite signs on each of the two axes.  Using sinh
    # avoids subtracting nearly equal vacuum probabilities.
    x=np.vdot(u,v)
    return ((np.sinh(t*x.real)/t)**2+(np.sinh(t*x.imag)/t)**2)


def arrays():
    rows=[]
    e=np.eye(2)
    for p in [.7,.5,.95]:
        for theta in [0.,np.pi/4,np.pi/2,np.pi]:
            u=np.array([np.sqrt(p),np.sqrt(1-p)*np.exp(1j*theta)])
            for name,V in [('ports',e),('mixed',np.array([[1,1],[1,-1]])/sqrt(2)),
                           ('trine',np.array([[np.cos(x),np.sin(x)]
                            for x in np.arange(3)*2*np.pi/3])*sqrt(2/3))]:
                # A real isometry interferes the signal into the physical ports.
                z=V@u
                I=np.eye(len(z))
                assert abs(np.vdot(z,z)-1)<1e-12
                for j,v in enumerate(I):
                    exact=abs(np.vdot(v,z))**2
                    angle=(tensor(z)*tensor(v)).sum()
                    assert abs(angle-exact)<1e-12
                    for t in [1.,.1,.01,.001,.0001,.00001]:
                        G=crossing(v,z,t)
                        if t==.00001:
                            assert abs(G-exact)<1e-9
                        rows.append(dict(p=p,phase=theta,analyzer=name,port=j+1,
                             strength=t,tensor=float(angle),probability=exact,
                             gram=G,error=abs(G-exact),
                             coherent_unconditional=exp(-1)*exact,
                             no_split_alternative=.36*exact+.64*exact**2))
    save('quarter-data',rows)


def tail(t,angles,n):
    # Coordinates for a real 2-vector of length sqrt(t), two indices.
    # Drop constant and first degree and average the remaining tensor.
    xs=np.sqrt(t)*np.cos(angles)
    ys=np.sqrt(t)*np.sin(angles)
    q=0.
    for j in range(2,n+1):
        for k in range(j+1):
            v=np.mean(xs**k*ys**(j-k))/t
            q+=v*v*2**j/(factorial(k)*factorial(j-k))
    return q


def finite():
    rows,errors=[],[]
    for m in [2,4,8,32]:
        ph=np.arange(m)*2*np.pi/(4 if m==2 else m)
        for t in [1.,.25,.1,.05,.01,.001]:
            x=2*t*np.cos(ph[:,None]-ph)
            q=np.mean(np.expm1(x)-x)/t**2
            for n in [2,4,8,12,18,24]:
                a=tail(t,ph,n)
                rows.append(dict(phases=m,t=t,degree=n,gram=q,features=a,error=abs(a-q)))
                if n==24:
                    assert abs(a-q)<1e-9
            for eps in [0.,1e-6,.0001,.001,.002]:
                h=t*exp(-t)
                g=max(0,1-eps/h)
                s=sqrt(max(0,q-1))
                lo=(g-s*sqrt(max(0,q-g*g)))/q
                errors.append(dict(phases=m,t=t,absolute_error=eps,probability=h,
                    tail=s,overlap_lower=lo,distance_upper=sqrt(max(0,2*(1-lo))),
                    transition_error=min(1,2*sqrt(max(0,2*(1-lo))))))
    save('quarter-grid',rows)
    save('quarter-weak',errors)


def angular():
    rows=[]
    for x in [0,.001,.01,.05,.1,.5]:
        for angle in [0,1,5,15,30,45,60,80,89,90]:
            theta=np.deg2rad(angle)
            den=1-abs(np.cos(theta))
            e=1 if angle==0 else min(1,2*x/den)
            rows.append(dict(shortfall=x,degrees=angle,overlap_lower=1-e,
                blind_second=np.cos(theta)**2/np.e,ideal=exp(-1),
                distance_upper=sqrt(2*e),transition_error=min(1,2*sqrt(2*e))))
    save('quarter-angle',rows)
    r=exp(-1)
    save('quarter-test',[dict(ideal=r,rival=0.,threshold=r/2,bias=.002,
       risk=.01,launches=ceil(log(100)/(2*(r/2-.002)**2)))])


def variants():
    rows=[]
    for t in [.001,.01,.1,.25,1.,2.,3.]:
        for theta in [0,np.pi/6,np.pi/4,np.pi/2,np.pi]:
            w=t*exp(-t)
            c=np.cos(theta)**2
            # Two independent jump streams. To land on 1 we need exactly one
            # unit jump and zero doubles. The mixed-level device has no such law.
            half=.6*t/2+.4*(t/2)**2
            alt=exp(-t)*(.6*t+.4*t**2)
            rows.append(dict(t=t,phase=theta,unit=w,blind=w*c,
                        independent=t*c*exp(-t*c)*exp(-t*(1-c)),
                        alternative=alt,half_plus_half=2*exp(-t)*half,
                        additive_defect=alt-2*exp(-t)*half,
                        blind_visible=.5,blind_hidden=.5))
    save("quarter-controls",rows)


if __name__=='__main__':
    arrays()
    finite()
    angular()
    variants()
