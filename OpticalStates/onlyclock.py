"""51T. Equality and the differences of occupied orders."""
from math import pi
import numpy as np
from scipy.linalg import eigh
from common import save


def trial(n,m,t):
    j=np.arange(n)
    W=np.eye(n)-np.sinc((j[:,None]-j)/m)/m
    v,U=eigh(np.diag(j)+t*W,subset_by_index=[0,0])
    c=U[:,0]*np.sign(U[0,0])
    f=np.exp(1j*j*pi/m)@c
    pred=-t*np.imag(f*np.exp(-1j*j*pi/m))/pi
    mid=slice(n//4,n//2)
    delta=np.max(abs((j*j*c-pred)[mid]))
    diffmin=min(np.max(abs(c[k:]*c[:-k])) for k in range(1,51))
    assert diffmin>1.e-14
    return c,pred,dict(m=m,n=n,t=t,mean=j@(c*c),error=c@W@c,
                       edge_re=f.real,edge_im=f.imag,asymptotic_error=delta,
                       smallest_link=diffmin)


def checks(c,m,t):
    n=len(c)
    j=np.arange(n)
    d=j[:,None]-j
    # Compression of a dial with density 1 + b cos(h phi)
    # has off-diagonals b/2 exactly on occupied differences h.
    grid=np.arange(4*n)*pi/(2*n)
    A=np.exp(1j*np.outer(grid,j))
    z=np.exp(1j*grid)
    f=A@c
    hidden=f*(z-.4)/(1-.4*z)
    k=np.arange(len(f))
    new=k@abs(np.fft.fft(hidden)/len(f))**2
    energy=j@(c*c)
    assert new>energy and max(abs(abs(hidden)**2-abs(f)**2))<1.e-10
    # A matched change of phase in the source and analysis basis.
    rephase=np.exp(1j*np.sin(2*j+.22))
    same=(A*rephase.conj())@(rephase*c)
    assert max(abs(f-same))<1.e-10
    result=[]
    for h in [1,2,5,17,50]:
        coeff=np.fft.fft(1+.6*np.cos(h*grid))/len(grid)
        gram=coeff[d]
        assert np.max(abs(gram-(np.eye(n)+.3*(abs(d)==h))))<1.e-8
        sparse=gram[::2,::2]
        err=max(abs(np.fft.fft(abs(f)**2)/len(f)-np.fft.fft(abs(same)**2)/len(f)))
        result.append(dict(m=m,t=t,h=h,matched_error=err,nonuniform_defect=np.max(abs(gram-np.eye(n))),
                      even_defect=np.max(abs(sparse-np.eye(len(sparse)))),
                      overlap_weight=np.max(abs(c[h:]*c[:-h])),extra_energy=new-energy))
    return result


def main():
    refs=[]
    samples=[]
    controls=[]
    for m in [2,3,7]:
        for t in [1.,3.7637]:
            for n in [128,256,512,1024]:
                c,pred,data=trial(n,m,t)
                refs.append(data)
                if n==256:
                    controls+=checks(c,m,t)
                if n==1024 and t>1:
                    samples.extend(dict(m=m,j=j,actual=j*j*c[j],jump=pred[j],mass=c[j]**2)
                                   for j in range(512))
    save("onlyclock-data",refs)
    save("onlyclock-tail",samples)
    save("onlyclock-controls",controls)
    print([round(r["asymptotic_error"],6) for r in refs if r["m"]==2])


if __name__=="__main__":
    main()
