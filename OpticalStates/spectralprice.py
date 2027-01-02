"""53O. Spectral exchange with a lower edge. Independent sine and image propagators."""
from math import pi,sqrt
import numpy as np
from scipy.fft import dst
from scipy.special import jv
from common import read,save
from onehump_search import wave


def angle(name,L,N,z):
    if name=="trial":
        return wave(z,N)
    th=2*pi*np.arange(N)/N
    m=L if name=="riding" else 1
    return (np.cos(m*th)-1)/(sqrt(2)*m)


def stats(y,k):
    p=np.sum(abs(y)**2,axis=1)
    m=p@k
    e=p@abs(k)
    d=p@(k*k)
    b=y[:,1]
    # Periodic gate on positive temporal frequencies, including all missed light.
    gate=.5*(np.vdot(b,b).real-np.vdot(b[1:],b[:-1]).real)
    return np.r_[p.sum(),m,e,d,gate]


def compare(name,L,H,z):
    # H-1 positive frequency modes and a sine transform on the open half period.
    a=angle(name,L,2*H,z)[1:H]
    n=np.arange(1,H)
    y=dst(np.sin(L*pi*n/H)[:,None]*np.column_stack((np.cos(a),np.sin(a))),
          axis=0,type=1)/H
    physical=stats(y,n-L)
    # Independent full-period Fourier propagation with a larger grid.
    N=8*H
    f=angle(name,L,N,z)
    x=np.column_stack((np.cos(f),np.sin(f)))
    c=np.fft.ifft(x,axis=0)
    ideal=stats(np.fft.fftshift(c,axes=0),np.arange(-N//2,N//2))
    assert abs(ideal[4]-np.mean(np.sin(f)**2*np.sin(pi*np.arange(N)/N)**2))<1e-12
    raw=c[n-L]
    image=raw-c[n+L]
    err=np.linalg.norm(y-image)
    if name!="trial":
        m=L if name=="riding" else 1
        # Compare the ideal coefficients in the circular basis with Bessel functions.
        k=np.arange(-12,13)
        b=1/(sqrt(2)*m)
        coeff=c[m*k,0]+1j*c[m*k,1]
        assert max(abs(coeff-np.exp(-1j*b)*1j**k*jv(k,b)))<1e-11
    rawloss=1-np.sum(abs(raw)**2)
    B=sqrt(ideal[3])
    first=(1+sqrt(2))*ideal[3]/L
    dist=sqrt(np.sum(abs(c[n+L])**2)+np.sum(abs(c[N//2:N-L+1])**2))
    assert err<1e-9 and max(abs(stats(image,n-L)-physical))<1e-9
    assert abs(physical[0]-1)<1e-11 and abs(ideal[1])<1e-11 and B<=.5000001
    assert abs(physical[2]-ideal[2])<=first+1e-10 and abs(physical[1])<=first+1e-10
    assert abs(physical[4]-ideal[4])<=dist+1e-10 and dist<=B/L+1e-10
    assert physical[3]<=2*ideal[3]+1e-9
    return dict(name=name,L=L,H=H,ideal_abs=ideal[2],physical_abs=physical[2],
                ideal2=ideal[3],physical2=physical[3],signed=physical[1],
                gate=physical[4],ideal_gate=ideal[4],state_error=dist,gate_bound=B/L,
                absolute_bound=first,discarded=rawloss,solver_error=err)


def run():
    z=np.array([2*int(r["integer"])/1e9 for r in read("onehump-trial") if r["variable"]=="angle"])
    data=[]
    for name in ("single","riding","trial"):
        for L in (1,2,3,4,7,8,16,32,64,128,256,512,1024):
            old=compare(name,L,8192,z)
            new=compare(name,L,16384,z)
            new["refinement"]=max(abs(new[k]-old[k]) for k in ("physical_abs","physical2","signed","gate"))
            assert new["refinement"]<1e-9
            data.append(new)
    save("spectralprice-data",data)
    print(data[0],data[25],data[-1])
    # Independent signed-ladder control. Multiplying just the unused input
    # by a phase retains the entire first-column spectrum.
    controls=[]
    for r in (-1,0,1):
        for t in (0,3):
            N=1024
            a=2*pi*np.arange(N)/N
            v=[]
            for m in [r,t]:
                c=np.fft.ifft(np.exp(-1j*m*a))
                k=np.fft.fftfreq(N,1/N)
                v.extend([round(abs(c)**2@k,10),round(abs(c)**2@abs(k),10)])
            controls.append(dict(input_ramp=r,other_ramp=t,signed=v[0],absolute=v[1],
                                 other_signed=v[2],other_absolute=v[3]))
    save("spectralprice-drive",controls)


if __name__=="__main__":
    run()
