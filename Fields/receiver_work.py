"""Free endpoint energy accounting for the line and oscillator in their vacua."""
import numpy as np
from scipy.fft import fft2, rfft
from scipy.special import beta, betainc
from receiver import envelope, control, covariance, mass, pi
from regions import grid, save


def seed(x,m,d):
    h,hp=envelope(x,m)
    D=d+(1-d)*betainc(2*m+1,2*m+1,x/2)
    a=np.sqrt((1-d)*d/mass(m))/D
    return a*h,a*(hp-(1-d)*h**3/(mass(m)*D))


def seed_flux(m,c,d,n,pad):
    # Positive half of the spectrum. Envelope real, Fourier convention immaterial.
    x=2*np.arange(n)/n
    B=seed(x,m,d)[0]
    freq=pi/pad*np.arange(n*pad//2+1)
    spec=abs(rfft(B,n*pad)*2/n)**2
    return np.sum(np.maximum(0.,freq-c)**2*spec)/(2*c*pad),sum(freq**2*spec)/pad


def field_flux(m,c,d,n,pad):
    x=2*np.arange(n)/n
    h=envelope(x,m)[0]
    D=d+(1-d)*betainc(2*m+1,2*m+1,x/2)
    K=(1-d)*np.outer(h/D,h)*np.sin(c*np.maximum(0,x[:,None]-x))/(mass(m)*c)
    # Keep both frequencies positive. No copy at the Nyquist frequency.
    w=np.arange(n*pad//2)*pi/pad
    A=fft2(K,s=(n*pad,n*pad))[:len(w),:len(w)]*(2/n)**2
    # A diagonal kink copies power from opposite signs into the corner
    # when the two frequencies approach Nyquist together. Keep the failed
    # full box for comparison, and refine a growing interior square.
    def box(k):
        return (w[:k]**2)@(abs(A[:k,:k])**2)@w[:k]/pad**2
    return box(len(w)//2),box(len(w)),box(3*len(w)//4)


def triangle(m,c,d,cap,n):
    # Independent continuous quadrature on 0 < y < x < 2, no grid kink.
    a,b=grid(n)
    x=2*a
    y=x[:,None]*a
    w,v=cap*a,cap*b
    D=d+(1-d)*betainc(2*m+1,2*m+1,a)
    K=((1-d)*envelope(x,m)[0]/(mass(m)*c*D)*2*b*x)[:,None]*(
        envelope(y,m)[0]*b*np.sin(c*(x[:,None]-y)))
    inner=np.array([np.exp(1j*np.outer(w,z))@k for z,k in zip(y,K)])
    A=np.exp(1j*np.outer(w,x))@inner
    return (v*w**2)@(abs(A)**2)@(v*w)/pi**2


def asymptotic(m,c,d):
    I=mass(m)
    a=2*m+1
    ell=(d*I*a/((1-d)*4**m))**(1/a)
    u,w=grid(64)
    edges=np.r_[0,ell*2**np.arange(0,np.log2(2/ell)),2.]
    x=np.concatenate([l+(r-l)*u for l,r in zip(edges,edges[1:])])
    weight=np.outer(np.diff(edges),w).ravel()
    b,bp=seed(x,m,d)
    g,gp,spring,_=control(x,m,c,d)
    norm=weight@(b*b)
    deriv=weight@(bp*bp)
    assert abs(norm-(1-d))<1e-10
    assert abs(weight@(g*g)+np.log(d))<1e-9
    # integral of [y^(m-1) (m - (m+1)y^a) / (1+y^a)^2]^2
    J=sum(v*beta(k+1-2/a,3+2/a-k) for k,v in enumerate(
        (m*m,-2*m*(m+1),(m+1)**2)))/a
    leading=a*J/(2*c*ell**2)
    # Reverse triangle inequality for the multiplier (|frequency|-c)_+
    lower=max(0,np.sqrt(deriv)-c*np.sqrt(norm))**2/(2*c)
    upper=deriv/(2*c)
    return dict(m=m,c=c,delta=d,ell=ell,seed_norm2=norm,derivative2=deriv,
                int_g2=weight@(g*g),sample_peak_g=np.max(g),sample_peak_omega=np.sqrt(max(spring)),
                g_rms_freq=np.sqrt(weight@(gp*gp)/(-np.log(d))),
                leading=leading,seed_lower=lower,seed_upper=upper,
                ratio_lower=lower/leading,ratio_upper=upper/leading)


if __name__=="__main__":
    rows=[]
    for m,c in [(3,3),(4,3)]:
        for power in [1,2,3,4,5,6,7,8,10,12,14,16,18,21,24,28,32,36]:
            r=asymptotic(m,c,10.**-power)
            rows.append(r)
        assert rows[-1]["ratio_lower"]>.98 and rows[-1]["ratio_upper"]<1.02
    save("receiver-edge",rows)
    data=[]
    for m,c,d in [(3,3,.01),(3,1,.01),(3,6,.01),(4,3,.01),(3,3,.5),(3,3,.0001),
                  (3,3,1.),(3,3,1e-6),(3,3,1e-8),(3,3,1e-10)]:
        E=covariance(m,c,d)["osc_energy"]
        deriv=asymptotic(m,c,d)["derivative2"] if d<1 else 0.
        res=[(128,4),(256,4),(512,4),(256,2),(256,8),(256,12)] if d==.01 and m==c==3 else [(256,4),(512,4)]
        for n,pad in res:
            Ws,D=seed_flux(m,c,d,n*4,pad*4)
            Wf,raw,wide=field_flux(m,c,d,n,pad)
            row=dict(m=m,c=c,delta=d,n=n,pad=pad,osc=E,seed=Ws,field=Wf,total=E+Ws+Wf,field_full_box=raw,field_wide=wide,
                     deriv_rel_err=abs(deriv-D)/max(1,deriv))
            data.append(row)
    save("receiver-work",data)
    alt=[]
    for cap,n in [(24,96),(48,144),(96,192),(96,256)]:
        val=triangle(3,3,.01,cap,n)
        alt.append(dict(cap=cap,n=n,field=val,total=val+data[5]["osc"]+data[5]["seed"]))
    save("receiver-triangle",alt)
    assert abs(alt[-1]["total"]/data[5]["total"]-1)<.01
    assert abs(data[2]["total"]/data[1]["total"]-1)<.01
    assert abs(data[4]["total"]/data[5]["total"]-1)<.01
