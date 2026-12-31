"""51N. Energy from intensities and the analytic wave on the disk."""
from math import pi
import numpy as np
from common import save


def energy(f):
    n=f.size
    F=np.fft.fft(f)/n
    return np.dot(np.arange(n),abs(F)**2).real


def reconstruct(p):
    m=len(p)
    logf=np.fft.fft(np.log(p))/m
    logf[0]/=2
    logf[m//2:]=0
    return np.exp(np.fft.ifft(logf)*m)


def boundary(p):
    # Off-diagonal sum over differences. The diagonal limit is 4 p'^2 / p.
    n=p.size
    k=np.fft.fftfreq(n,1./n)
    der=np.fft.ifft(1j*k*np.fft.fft(p)).real
    diag=4*np.mean(der**2/p)
    l=np.log(p)
    result=0.
    for i in range(1,n):
        result+=np.mean((p-np.roll(p,i))*(l-np.roll(l,i)))/np.sin(pi*i/n)**2
    return (diag+result)/(8*n),result/(8*n)


def test(n):
    z=np.exp(2j*pi*np.arange(n)/n)
    f=(1+.57j*z)*(1+.36*np.exp(.63j)*z**3)
    reverse=(z-.3)/(1-.3*z)
    hold=np.exp(.42j*z+.12*z**4-.33*np.exp(.1j)*z**7)
    rows=[]
    for name,ref,actual in [("flat",z*0+1,z**3),("direct",1+.7*z,1+.7*z),
            ("reverse",1+.7*z,.7+z),("complex",f,f),("hidden",f,f*reverse),
            ("held",hold,hold),("mix",None,None)]:
        if ref is None:
            p=.4*abs(f)**2/np.mean(abs(f)**2)+.6*abs(hold)**2/np.mean(abs(hold)**2)
            raw=.4*energy(f)/np.mean(abs(f)**2)+.6*energy(hold)/np.mean(abs(hold)**2)
            expect=None
        else:
            ref=ref/np.sqrt(np.mean(abs(ref)**2))
            actual=actual/np.sqrt(np.mean(abs(actual)**2))
            expect=energy(ref)
            p=abs(actual)**2
            raw=energy(actual)
            assert max(abs(abs(ref)**2-p))<1.e-11
        rebuilt=reconstruct(p)
        cost=energy(rebuilt)
        C,no_diag=boundary(p)
        err=max(abs(abs(rebuilt)**2-p))
        if n>=512:
            assert err<1.e-8 and abs(cost-C)<1.e-8 and C<=raw+1.e-8
            if expect is not None:
                assert abs(expect-C)<1.e-8
        rows.append(dict(case=name,n=n,original=raw,reference=expect,outer=cost,
                         boundary=C,without_diagonal=no_diag,profile_error=err))
    return rows


def main():
    rows=sum([test(n) for n in [32,64,128,256,512,1024]],[])
    save("edgeclock-data",rows)
    z=np.exp(2j*pi*np.arange(256)/256)
    ratio=.7
    a,b=(1+ratio*z)/np.sqrt(1+ratio**2),(ratio+z)/np.sqrt(1+ratio**2)
    save("edgeclock-angles",[dict(turn=j/256,first=abs(x)**2,second=abs(y)**2,
         real_first=x.real,imag_first=x.imag,real_second=y.real,imag_second=y.imag)
         for j,(x,y) in enumerate(zip(a,b))])
    rd=[]
    for x in np.arange(1,201)/200:
        p=(1+x*z)/np.sqrt(1+x*x)
        low=energy(p)
        high=energy((z+x)/np.sqrt(1+x*x))
        assert abs(low-x*x/(1+x*x))+abs(high-1/(1+x*x))<1.e-10
        rd.append(dict(ratio=x,contrast=2*x/(1+x*x),minimum=low,reverse=high))
    save("edgeclock-contrast",rd)
    print(max(abs(a["boundary"]-a["outer"]) for a in rows if a["n"]>=512))


if __name__=="__main__":
    main()
