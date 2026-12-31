"""50N. A finite angular average of independently completed density matrices."""
from itertools import product
from math import pi
import numpy as np
from common import save
from phaseprice import kron,I,X,Y,Z


def rot(t,m=3):
    c,s=np.cos(t/2),np.sin(t/2)
    return kron(*[np.array([[c,-s],[s,c]])]*m)


def ray(t):
    return np.array([np.cos(t/2),np.sin(t/2)])


def original(V,t):
    v=V@ray(t)
    return .7*np.outer(v,v.conj())+.3*np.eye(8)/8


def complete(V,t):
    # A nonaffine assignment invisible to all real-axis observables.
    H=np.cos(2*t)*kron(Y,Y,Z)+np.sin(4*t+.41)*kron(X,Y,Y)
    r=original(V,t)+.1*H/8
    assert np.linalg.eigvalsh(r).min()>0
    return r


def frame(V,n,extra=True):
    out=np.zeros((8,8))
    for t in np.arange(n)*2*pi/n:
        r=complete(V,t) if extra else original(V,t)
        U=rot(-t)
        out+=(U@r.real@U.T)/n
    return out


def orbit(A,t,m=3):
    U=rot(t,m)
    return U@A@U.T


def harmonics(arr):
    F=np.fft.fft(arr,axis=0)/len(arr)
    return np.linalg.norm(F,axis=(1,2))[:6]


TESTS=np.array([kron(*k) for k in product([I,X,Z],repeat=3)])
def visible(r):
    return np.einsum("nij,ji->n",TESTS,r).real


def main():
    rng=np.random.default_rng(5014)
    grid=np.arange(32)*2*pi/32
    data=[];examples=[]
    for i in range(20):
        v,_=np.linalg.qr(rng.normal(size=(8,2))+1j*rng.normal(size=(8,2)))
        five=frame(v,5)
        orig=frame(v,32,False)
        bare=frame(v,5,False)
        err=max(abs(visible(five-orig)))
        hidden=np.linalg.norm(five-bare)
        raw=np.array([complete(v,t) for t in grid])
        orbiting=np.array([orbit(five,t) for t in grid])
        spectra=harmonics(orbiting)
        raw_spectrum=harmonics(raw)
        check=max(max(abs(visible(orbit(five-orig,t)))) for t in grid)
        assert max(err,check,max(spectra[2:]))<1.e-9
        assert max(raw_spectrum[2:])>.01 and hidden>.01
        assert max(abs(visible(complete(v,.16)-original(v,.16))))<1.e-9
        assert np.linalg.eigvalsh(five).min()>0
        diff4=max(abs(visible(frame(v,4)-orig)))
        assert diff4>1.e-6
        data.append(dict(device=i,grid4=diff4,grid5=err,max_turn=check,
                         unseen=hidden,raw=max(raw_spectrum[2:]),extra=max(spectra[2:])))
        if i==0:
            examples=[dict(order=j,raw=raw_spectrum[j],turned=spectra[j]) for j in range(6)]
    save("phasecompletion-data",data)
    four=(np.eye(16)+.6*kron(Y,Y,Z,Z))/16
    assert np.linalg.eigvalsh(four).min()>0
    m=harmonics(np.array([orbit(four,t,4) for t in grid]))
    assert m[2]>.01
    for j,v in enumerate(m):
        examples[j]["four"]=v
    save("phasecompletion-harmonics",examples)
    print(data[0],m)


if __name__=="__main__":
    main()
