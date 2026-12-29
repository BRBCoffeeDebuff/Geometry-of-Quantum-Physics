"""Vacuum emission for a fixed clock change, and a channel with rare large gain."""
from math import pi,exp,log,ceil
import numpy as np
from scipy.special import jv, roots_hermite
from scipy.linalg import expm
from common import save


def clock(t,kind,b):
    if kind=="shift":
        return np.exp(1j*(t+b)),np.ones_like(t),np.zeros_like(t)
    if kind=="disk":
        z = np.exp(1j*t)
        d = abs(1-b*z)**2
        return (z-b)/(1-b*z),(1-b*b)/d,-2*b*np.sin(t)/d
    rate = 1+2*b*np.cos(2*t)
    return np.exp(1j*(t+b*np.sin(2*t))),rate,-4*b*np.sin(2*t)/rate


def sample(kind,b,N,M):
    t = np.arange(M)*(2*pi/M)
    g,rate,logprime = clock(t,kind,b)
    stress = np.mean(logprime**2+1-rate**2)/24
    nu = abs(np.fft.fftfreq(M,1/M))
    probe = sum(nu@(abs(np.fft.fft(f)/M)**2) for f in [g.real,g.imag])
    A,B = [np.zeros((N,N),complex) for _ in range(2)]
    idx = np.arange(1,N+1)
    f = np.ones_like(g)
    for j in idx:
        f *= g
        c = np.fft.fft(f)/M
        A[:,j-1] = np.sqrt(idx/j)*c[idx].conj()
        B[:,j-1] = np.sqrt(idx/j)*c[-idx]
    return A,B,stress,(probe-1)/2


def check(A,B,low):
    C,D = A[:,:low],B[:,:low]
    return max(abs(C.conj().T@C-D.T@D.conj()-np.eye(low)).max(),
               abs(C.conj().T@D-D.T@C.conj()).max())


def bessel(b,N):
    j = np.arange(1,N+1)
    m,n = j[:,None],j[None,:]
    k = m+n
    return np.where(k%2,0,np.sqrt(m/n)*jv(-(k//2),n*b))


def totals(B):
    y = abs(B)**2
    return y.sum(),np.arange(1,len(B)+1)@y.sum(axis=1)


def price(s,p):
    # One rare activated mode per launch at most. Exact for a finite list of squeezers.
    prob = p*s/s.sum()
    plus = 1+s*s/(np.hypot(1,s)+1)/prob
    minus = s/prob
    x,y = plus+minus,plus-minus
    gain_error = max(abs(1-prob+prob*plus-np.hypot(1,s)).max(),abs(prob*minus-s).max())
    click = prob@(1-1/np.sqrt((1+x*x)*(1+y*y)))
    mean = prob@(plus**2+minus**2)
    return click,mean,gain_error


def independent(s):
    # Build a single-mode squeezer from a quadratic Hamiltonian on a padded count space.
    rows = []
    r = np.arcsinh(s)
    for d in [4,8,16,32,64]:
        a = np.diag(np.sqrt(np.arange(1,d)),1)
        U = expm(.5*r*((a.T@a.T)-(a@a)))
        f = U.T@a@U
        rows.append(dict(method="unitary",grid=d,click=1-U[0,0]**2,mean=f[:,0]@f[:,0],
                         direct=f[0,1],conjugate=f[1,0]))
    assert abs(rows[-1]["click"]-(1-1/np.hypot(1,s)))<1e-10
    assert abs(f[1,0]-s)+abs(f[0,1]-np.hypot(1,s))<1e-10
    # Integrate a physical measure-and-prepare channel in its measurement coordinates.
    p = .2
    gx,gy = 1+np.expm1(r)/p,1+np.expm1(-r)/p
    for d in [4,8,16,32,64,128,256]:
        t,w = roots_hermite(d)
        g = gx*t[:,None]+1j*gy*t[None,:]
        weights = w[:,None]*w[None,:]/pi
        click = p*np.sum(weights*(-np.expm1(-abs(g)**2)))
        mean = p*np.sum(weights*abs(g)**2)
        # Shift the incident coherent field by 1 and i in two separate experiments.
        u = 1-p+p*np.sum(weights*(g+gx)).real
        v = 1-p+p*np.sum(weights*(g+1j*gy)).imag
        rows.append(dict(method="mixture",grid=d,click=click,mean=mean,
                         direct=(u+v)/2,conjugate=(u-v)/2))
    q,n,_ = price(np.array([s]),p)
    assert abs(click-q)+abs(mean-n)+abs((u-v)/2-s)<1e-8
    save("emission-verify",rows)


def main():
    data,mesh,modes,rare = [],[],[],[]
    for kind,b in [('shift',.6),('disk',.6),('ripple',.4),('ripple',.23)]:
        for mode,N,M in ([('band',n,8192) for n in [4,8,16,32,64,128,256,512]]+
                         [('time',128,m) for m in [256,384,512,768,1024,2048,4096]]):
            A,B,stress,probe = sample(kind,b,N,M)
            number,energy = totals(B)
            mesh.append(dict(kind=kind,b=b,vary=mode,N=N,M=M,number=number,energy=energy,
                             stress=stress,probe=probe,low_defect=check(A,B,4),
                             top_defect=abs(abs(A[:,-1])@abs(A[:,-1])-abs(B[:,-1])@abs(B[:,-1])-1)))
            if mode=="band" and N==512:
                fine=A,B,number,energy,stress,probe
        A,B,number,energy,stress,probe = fine
        assert abs(energy-stress)<1e-8 and check(A,B,4)<1e-8
        assert abs(probe-abs(B[:,0])@abs(B[:,0]))<1e-8
        if kind=="ripple":
            alt = bessel(b,len(A))
            assert abs(B-alt).max()<1e-8 and abs(energy-totals(alt)[1])<1e-8
        else:
            assert number<1e-8
        s = np.linalg.svd(B,compute_uv=False)
        click = -np.expm1(-np.log1p(s*s).sum()/2)
        y = abs(B)**2
        one = y[0].sum()+abs(A[0,0])**2+y[0,0]
        data.append(dict(kind=kind,b=b,probe_floor=probe,number=number,energy=energy,
                         stress=stress,click=click,B11=B[0,0].real,one_mean=one,
                         click_floor=y[0,0]/(1+one),singular_sum=s.sum()))
        for j in range(12):
            modes.append(dict(kind=kind,b=b,harmonic=j+1,output=y[j,:].sum(),
                              input=y[:,j].sum(),singular=s[j]))
        if kind=="ripple" and b==.4:
            independent(s[0])
            for cap in [1,4,16,64]:
                for p in [.2,.05,.01,.001,.0001]:
                    click_r,mean,err = price(s[:cap],p)
                    assert click_r<=p and mean>=s[:cap]@s[:cap] and err<1e-10
                    rare.append(dict(active_modes=cap,p=p,click=click_r,number=mean,
                                     gain_error=err,total_s=s[:cap].sum()))
    save("emission-data",data)
    save("emission-mesh",mesh)
    save("emission-modes",modes)
    save("emission-rare",rare)
    q = data[2]["click"]
    margin = q/2-.002
    N = ceil(log(100)/(2*margin**2))
    save("emission-test",[dict(ideal=q,quiet=0,midpoint=q/2,launches=N,
                               bias=.002,risk=exp(-2*N*margin**2))])


if __name__=="__main__":
    main()
