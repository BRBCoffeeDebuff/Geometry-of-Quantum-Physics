"""Unit detector responses on the action half-circle and their harmonic costs."""
import numpy as np
from common import save


def close(x,y,tol=1e-9):
    assert np.max(np.abs(np.asarray(x)-y))<tol,(x,y)


def prices(f):
    n=len(f)
    k=np.fft.fftfreq(n,1/n)
    F=np.fft.fft(f,axis=0)/n
    price=np.dot(abs(k),(abs(F)**2).sum(axis=1))
    speed=np.sqrt(np.dot(k*k,(abs(F)**2).sum(axis=1)))
    return float(price),float(speed)


def differences(f):
    # Periodic piecewise quadrature of the real-space kernel. A single Fourier
    # mode k has weight |k|(1-|k|/n), so extrapolate this O(1/n) correction.
    n=len(f)
    total=0.
    for j in range(1,n):
        total+=np.sum(abs(f-np.roll(f,j,axis=0))**2)/(4*np.sin(np.pi*j/n)**2)
    return total/n**2


def interpolate(n):
    pins=np.array([0.,.1,.8,1.])*np.pi
    goal=np.array([0,0,1,1])*np.pi/2
    j=np.arange(1,n+1)
    gram=np.sum(np.cos((pins[:,None]-pins)[:,:,None]*j)/j,axis=2)
    alpha=np.linalg.solve(gram,goal)
    bound=.5*goal@alpha
    coef=np.exp(-1j*j[:,None]*pins)@alpha/j

    def check(t):
        return np.real(np.exp(1j*np.asarray(t)[:,None]*j)@coef)

    close(check(pins),goal)
    close(np.sin(check(pins))**2,[0,0,1,1])
    close(bound,.5*np.dot(j,abs(coef)**2))
    return coef,bound,np.sin(check([.9*np.pi])[0])**2


def monotone(n):
    j=np.arange(1,n+1)
    H=np.sum(1/j[::2])
    coef=-np.where(j%2==1,np.pi/(4*H*j),0.)
    close(np.sum(coef),-np.pi/4)
    close(np.dot(coef,(-1.)**j),np.pi/4)
    t=np.pi/4+np.dot(coef,np.cos(.9*np.pi*j))
    return coef,np.pi**2/(32*H),np.sin(t)**2


def make(case,n,m):
    if case=="mobius":
        r=1-1/n
        z=np.exp(2j*np.pi*np.arange(m)/m)
        b=(z+r)/(1+r*z)
        f=np.column_stack(((1+b)/2,(1-b)/2))
        bound=.5
        p=abs((1-(np.exp(.9j*np.pi)+r)/(1+r*np.exp(.9j*np.pi)))/2)**2
    else:
        coef,bound,p=(monotone if case=="whole" else interpolate)(n)
        a=np.zeros(m,complex)
        a[1:n+1]=coef
        theta=(np.fft.ifft(a)*m).real
        if case=="whole":
            theta+=np.pi/4
            assert np.min(np.diff(theta[:m//2+1]))>-1e-10
        f=np.column_stack((np.cos(theta),np.sin(theta)))
    close(np.sum(abs(f)**2,axis=1),np.ones(m))
    close(abs(f[[0,m//2],1])**2,[0.,1.])
    price,speed=prices(f)
    assert price<=bound+1e-9
    if case=="mobius":
        close(price,.5)
    return f,dict(case=case,cutoff=n,samples=m,cost=price,bound=bound,
                  rms_speed=speed,hidden=p,two_step=10/7 if case=="split" else 1.,
                  spatial="")


def main():
    data=[]
    for case in ["whole","split","mobius"]:
        for n in [4,8,16,32,64,128,256,512,1024,2048]:
            m=max(1024,64*n)
            f,p=make(case,n,m)
            g,q=make(case,n,2*m)
            close(p["cost"],q["cost"])
            close(p["rms_speed"],q["rms_speed"],1e-7)
            if n<=16:
                v=2*differences(g)-differences(f)
                close(v,q["cost"])
                q["spatial"]=v
            data.extend([p,q])
    save("pinmeter-data",data)
    print(len(data),[d for d in data if d["samples"]==262144])


if __name__=="__main__":
    main()
