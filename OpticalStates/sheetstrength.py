"""Instantaneous locality on a time cycle, compared with the continuum."""
import numpy as np
from math import asin,pi
from scipy.linalg import circulant
from common import save

rng=np.random.default_rng(55617)
rows=[]


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def put(case,m,h,a,b="",c="",ref="",se="",N=""):
    rows.append(dict(case=case,size=m,step=h,value=a,second=b,third=c,reference=ref,se=se,launches=N))


def cycle(m):
    j=np.arange(m)
    I=np.eye(m)
    B=I-np.roll(I,1,axis=1)
    L=B.T@B
    d,R=np.linalg.eigh(L)
    close(d[0],0.)
    k=np.sqrt(d[1:])
    R=R[:,1:]
    y=R@R.T
    close(y,I-1/m)
    low=np.outer(j,j)
    F=np.cos(2*pi*low/m)/np.sqrt(m)
    G=np.sin(2*pi*low/m)/np.sqrt(m)
    c=2*np.sin(pi*j/m)
    c[0]=1.
    w=1.0+4*(abs(j-m*.5)==m*.5-1)
    for kind,q in [("flat",np.ones_like(k)),("derivative",1+.09*d[1:]),
                   ("slow",1+4*np.isclose(k,k[0]))]:
        Q=(R*q)@R.T
        V=(R*(q/(2*k)))@R.T
        t={"flat":np.ones(m),"slow":w,"derivative":1+.09*c*c}[kind].copy()
        t[0]=0.
        close(Q,circulant(np.fft.ifft(t).real))
        close(V,(F*(t/(2*c)))@F.T+(G*(t/(2*c)))@G.T)
        D=B@Q@B.T
        e=np.max(abs(D[0,2:-1]))
        if kind=="flat":
            close(e,0.)
            close(B@V@B.T,(R*(k/2))@R.T)
        if kind=="derivative":
            close(e,.09)
        put(kind,m,0,e,Q[0,1],D[0,m//2])
        if m!=8 or kind=="derivative":
            continue
        for h in [1.,.25,.0625,.015625,.001,1.e-6]:
            T=(R*np.exp(-k*h))@R.T
            Vin=(R*(q*(-np.expm1(-2*k*h))/(2*k)))@R.T
            W=(2*V-T@V-V@T.T)/h
            close(W,((T-y)@V@(T-y).T+Vin)/h)
            D=B@W@B.T
            target=2/pi*asin(D[0,4]/D[0,0])
            put(kind+"_lag",m,h,D[0,4],D[0,0],target)
            if h==.0625:
                for N in [5000,120000]:
                    x=rng.normal(size=(N,len(k)))*np.sqrt(q/(2*k))
                    z=np.exp(-k*h)*x+rng.normal(size=x.shape)*np.sqrt(q*(-np.expm1(-2*k*h))/(2*k))
                    u=(x-z)@R.T@B.T
                    s=np.sign(u[:,0]*u[:,4])
                    se=s.std(ddof=1)/np.sqrt(N)
                    assert abs(s.mean()-target)<6*se
                    put(kind+"_sign",m,h,s.mean(),"","",target,se,N)


def gate():
    # Orthonormal sine functions in dx on [0,2*pi].
    n=np.arange(1,2**20,2,dtype=float)
    for ell in [0,.03,.1,.3]:
        v=(1+(ell*n)**2)/(2*n)
        step=(4/np.sqrt(pi)/n)**2
        a=np.cumsum(step*v)
        b=np.cumsum(step*v/n**2)
        for j in range(2,21):
            i=2**(j-1)-1
            put("gate",2**j,ell,a[i],b[i],a[i]-a[(i-1)//2],4/pi*ell**2*np.log(2))
        close(a[-1]-a[len(n)//2-1],4/pi*ell**2*np.log(2))
    # A few smooth probes and the derivative-field prediction.
    for w in [.02,.06,.2,.5]:
        n=np.arange(1,1025,dtype=float)
        f=np.exp(-w*n)
        for ell in [0,.1]:
            V=(1+(ell*n)**2)/(2*n)
            a=n@(f*f)
            b=V@((n*f)**2)
            if ell==0:
                close(2*b,a)
            put("probe",len(f),w,2*b/a,ell,a)


def main():
    for m in [6,7,8,12,16,32,63,79]:
        cycle(m)
    gate()
    save("sheetstrength-data",rows)
    print(len(rows))


if __name__=="__main__":
    main()
