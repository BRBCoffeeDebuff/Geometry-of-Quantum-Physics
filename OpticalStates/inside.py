"""42F. Finite window concentration, escape of one member and split detection."""
from fractions import Fraction as F
from math import pi, factorial, ceil, log, exp, atan
import numpy as np
from scipy.integrate import solve_ivp
from spread import gl,decision
from common import save

# Unit bins spanning frequencies 0..20 in the frame with carrier 10.
CENTERS=np.arange(-10,10)+.5
BINS=np.array([17,44,40,-4,-59,-74,-8,139,310,1000],dtype=int)
TRIAL=np.r_[BINS,BINS[::-1]]
C=TRIAL/np.linalg.norm(TRIAL)


def bracket():
    # Rational Rayleigh lower bound. P''(v) = sin(v)/v up to Taylor error.
    lo,hi=F(314159265,10**8),F(314159266,10**8)
    def primitive(x):
        return sum(F((-1)**j*x**(2*j+2),factorial(2*j+1)*(2*j+1)*(2*j+2)) for j in range(66))
    P=[primitive(x) for x in range(21)]
    w=[int(x) for x in TRIAL]
    z=sum(x*x for x in w)
    time=F()
    for j,x in enumerate(w):
        for k,y in enumerate(w):
            d=abs(j-k)
            time+=x*y*(P[d+1]+P[abs(d-1)]-2*P[d])
    tail=F(20**132,factorial(133))
    num=time-tail*sum(map(abs,w))**2
    assert num>0
    bot=F(1,2)+(num/hi+2*10**6)/(2*z)
    # HS^2 of the concentration operator on the two-unit band.
    # Sinc^2(d) = (1-cos(2d))/(2d^2). Stop on a positive term.
    hs=2*sum(F((-1)**j*2**(4*j+3),factorial(2*j+2)*(2*j+1)*(2*j+2))
             for j in range(15))/lo**2
    base=10**6
    bottom=int(bot*base)
    top=ceil((1+float(hs)**.25/2)*base)
    assert (2*F(top-base,base))**4>hs and F(bottom,base)<bot
    return bottom/base,top/base


def boundary():
    low,high=bracket()
    out=[]
    for n in (1,2,4,8,16,32,64):
        x,w=gl(n)
        v=np.sqrt(w/2)
        U=np.exp(-1j*np.outer(x,CENTERS))*np.sinc(x[:,None]/(2*pi))/np.sqrt(2*pi)
        H=U.conj().T@(w[:,None]*U)+np.diag(1.*(abs(CENTERS)<1.))
        trial=(1+np.vdot(C,H@C).real)/2
        r=(1+np.linalg.eigvalsh(H)[-1])/2
        K=(v[:,None]*v[None,:])*np.sinc((x[:,None]-x[None,:])/pi)*2/pi
        full=1+np.sqrt(np.linalg.eigvalsh(K)[-1])/2
        out.append(dict(nodes=n,trial=trial,bin_optimum=r,full_line=full,
                        certified_lower=low,certified_upper=high))
    assert low<trial<=r<full<high and trial-low<1.e-6
    save("inside-edge",out)


def arrival(t,k):
    u=np.exp(-1j*np.outer(t,CENTERS))@C*np.sinc(t/(2*pi))/np.sqrt(2*pi)
    v=np.sinc(t/pi-k)/np.sqrt(pi)
    return np.stack((u,v),axis=-1)


def marginal(k,n):
    t,w=gl(n)
    M=w@abs(arrival(t,k))**2
    return M+np.array([2*C[9]**2,1.])


def via_time(k,nt,na):
    # Causal ODE at all pitches, analytic time waves.
    x,w=gl(nt)
    a,v=gl(na)
    def rhs(t,z):
        inp=arrival(np.array([t]),k)
        return (-(.5+8j*a[:,None])*z.reshape(-1,2)+inp).ravel()
    sol=solve_ivp(rhs,(-72.,6.),np.zeros(na*2,complex),t_eval=6*x,rtol=2.e-10,
                  atol=2.e-12,method="DOP853")
    assert sol.success
    return sol.y.T.reshape(nt,na,2),np.outer(w,v)/4


def via_spectrum(k,nt,na,m,band):
    # Integrate each rectangular bin for f. For the traveling wave use
    # a single central band with its own, separately refined quadrature.
    x,w=gl(nt)
    y,v=gl(na)
    a=8*y
    def signal(r,weight):
        return (1j/np.sqrt(2*pi)*np.exp(-6j*np.outer(x,r))*weight)@(
                1/(r[:,None]-a[None,:]+.5j))
    r,d=gl(m)
    f=signal((CENTERS[:,None]+.5*r).ravel(),(.5*C[:,None]*d).ravel())
    u,z=gl(band)
    g=signal(u,z*np.exp(1j*k*pi*u)/np.sqrt(2))
    return np.stack((f,g),axis=-1),np.outer(w,v)/4


def outcomes(Z,w):
    r,s=Z[...,0],Z[...,1]
    a,b=abs(r)**2,abs(s)**2
    avg=lambda t: (w*t).sum()
    # For a symmetric product of orthogonal f and g the two assignments
    # interfere. For the mixture average the two identical products.
    return np.array([2*avg(a*b),.5*(avg(a)*avg(b)+abs(avg(r*s.conj()))**2),
                     .5*avg(a*a+b*b),.25*(avg(a)**2+avg(b)**2),avg(a*a),avg(b*b)])


def examples():
    data=[]
    grids=[]
    escapes=[]
    for k in [1,2,4,8,16,32,64,128]:
        a,b=marginal(k,64)
        nt,na=128,256
        modes,w=via_spectrum(k,nt,na,32,384)
        out=outcomes(modes,w)
        data.append(dict(k=k,shift=k*pi,f_sum=a,g_sum=b,pair_sum=.5*(a+b),
                         same=out[0],split=out[1],mixed_same=out[2],mixed_split=out[3],
                         product_f=out[4],product_g=out[5]))
        if k in [1,8,128]:
            for pt,pa,m,band in [(16,256,32,384),(128,32,32,384),(128,256,8,48),
                                  (128,256,32,384),(176,320,48,512)]:
                z,weights=via_spectrum(k,pt,pa,m,band)
                values=outcomes(z,weights)
                grids.append(dict(k=k,nt=pt,na=pa,bin=m,band=band,same=values[0],
                                  split=values[1],error=max(abs(values-out))))
            assert max(abs(values-out))<1.e-7
            v,weights=via_time(k,nt,na)
            err=np.max(abs(v-modes))
            diff=max(abs(outcomes(v,weights)-out))
            assert max(err,diff)<1.e-7
            escapes.append(dict(k=k,amplitude_error=err,probability_error=diff))
    save("inside-data",data)
    save("inside-grid",grids)
    save("inside-time",escapes)
    finite=[]
    for n in (1,2,4,8,16,32):
        # Finite subspace spanned by f and the first n-1 delayed band waves.
        # Inspect the single filter ensemble E, for which the independent
        # two-arm minimum in this finite subspace is half its smallest
        # eigenvalue squared.
        t=gl(112)
        y=gl(208)
        f,w=via_spectrum(1,112,208,32,160)
        u,z=gl(144)
        j=np.arange(1,n)
        e=np.exp(-6j*np.outer(t[0],u))*z/np.sqrt(2)
        V=1/(u[:,None]-8*y[0][None,:]+.5j)
        Y=np.stack([f[...,0]]+[1j/np.sqrt(2*pi)*(e*np.exp(1j*k*pi*u))@V for k in j],axis=-1)
        A=Y.reshape(-1,n)
        spectrum=np.linalg.eigvalsh(A.conj().T@(w.reshape(-1,1)*A))
        finite.append(dict(modes=n,least_numerical=spectrum[0],top=spectrum[-1],
                           split_min=.5*spectrum[0]**2 if spectrum[0]>1.e-14 else ""))
    save("inside-finite",finite)


def design():
    rows=[]
    beta=1.e-5
    cal=ceil((2/.8)**2*log(400)/(2*.02**2))
    for s in (1.60,1.70,1.80,1.90):
        delta=2-s+exp(-3)+2/pi*atan(.125)
        for label,p,fac in [("split",.5*(2*pi/192)**2*max(0.,1-2*delta),2),
                            ("broad",max(0.,2*s-3),1)]:
            r=decision(fac*p,beta)
            n=ceil(log(200)/r["exponent"]) if r["exponent"]>0 else 0
            rows.append(dict(sum_min=s,receiver=label,cal_each=cal,pair=p,score=r["score"],
                         midpoint=r["mid"],bias=beta,n=n if n else "",risk=exp(-n*r["exponent"]) if n else ""))
    save("inside-test",rows)


if __name__=="__main__":
    boundary()
    examples()
    design()
