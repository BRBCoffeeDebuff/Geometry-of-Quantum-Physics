"""52Q. One random dial twice, allowing arbitrary second-arm occupation."""
from fractions import Fraction as F
from math import comb, isqrt, pi, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from common import save
from signedbit import legendre


def high():
    caps=[1000,502,267,440,297,267,330,267,267,270]
    for item,b in zip(legendre(),caps):
        assert max(abs(item["low"]),abs(item["high"]))<=b/1000
    extra=sum((2*l+1)*(b-267) for l,b in enumerate(caps))
    limit=F(267,1000)+F(extra,81000)
    assert limit<F(9,16)**2
    print("tail",extra,float(limit))


def upward(x):
    return F(1+isqrt(x.numerator*10**24//x.denominator),10**12)


def coeff2(N,a,b):
    # Coefficient of u^b in (sqrt(3)-u)^(N-a) (1+sqrt(3)*u)^a
    r=N-a+b
    c=sum((-1)**l*comb(N-a,l)*comb(a,b-l)*3**(r//2-l)
          for l in range(max(0,b-a),min(b,N-a)+1))
    return F(3**(r%2)*c*c*comb(N,a),4**N*comb(N,b))


def small(N):
    var=[F(N*(N+2)-(N-2*i)**2,8) for i in range(N+1)]
    change=[upward(v)*F(232,100000) for v in var]
    count=0
    worst=0
    maxnom=0
    for b in range(2,N+1):
        for a in range(b%2,b,2):
            count+=1
            d=upward(coeff2(N,a,b))
            maxnom=max(maxnom,d)
            u=d+min(change[a],change[b])
            if u>worst:
                worst,case=u,(a,b)
    assert worst<F(9,16),(N,case,worst)
    return dict(N=N,checked=count,nominal=float(maxnom),calibrated=float(worst),
                row=case[1],column=case[0])


def direct(N,L,steps=None):
    # det^L times the symmetric rotation. Inputs indexed by their second order.
    b=np.arange(N+1)+L
    a=N+2*L-b
    k=np.arange(1,N+1)
    W=np.diag(np.sqrt(k*(N+1-k)),1)
    U=np.exp(1j*(a[:,None]-2)*pi/3)*expm((W-W.T)*pi/6)
    M=steps or (4*max(abs(b))+5)
    ph=np.exp(2j*pi*np.outer(np.arange(M)/M,b))
    rows=[]
    for label,G,mask in [
        ("same",ph.T@ph/M,b[:,None]+b==0),
        ("opposite",ph.conj().T@ph/M,b[:,None]==b),
        ("one",np.broadcast_to(ph.mean(axis=0),U.shape),np.broadcast_to(b==0,U.shape)),
        ("two",np.outer(ph.mean(axis=0),ph.mean(axis=0)),(b[:,None]==0)&(b==0))]:
        A=G*U
        err=np.max(abs(A-U*mask))
        if not steps:
            assert err<1e-9
        H=(A+A.conj().T)/2
        top=np.linalg.eigvalsh(H)[-1]
        keep=~((N==2)&(L==0)&(b==0))
        other=np.linalg.eigvalsh(H[np.ix_(keep,keep)])[-1]
        if not steps and label in ["same","two"]:
            assert other<=.5625+1e-9
            assert np.max(abs(H[np.ix_(keep,~keep)]),initial=0)<1e-9
        if not steps:
            for i,j in zip(*np.nonzero(np.triu(mask,2))):
                if (j-i)%2==0:
                    assert abs(abs(U[i,j])**2-float(coeff2(N,int(i),int(j))))<1e-9
        rows.append(dict(method=label,N=N,L=L,steps=int(M),error=float(err),
                         top=float(top),other=float(other),first=float(H[0,0].real)))
    return rows


def main():
    high()
    bounds=[small(N) for N in range(2,80)]
    print(max(bounds,key=lambda x:x["calibrated"]),sum(x["checked"] for x in bounds))
    save("blankscan-data",bounds)
    checks=[r for N in [*range(19),35,52] for L in sorted({0,1,6,-N,-N//2,-1,3-N})
            for r in direct(N,L)]
    save("blankscan-checks",checks)
    alias=[r for m in [3,6,12,24,48,96] for r in direct(2,6*m,m)]
    save("blankscan-alias",alias)
    M=150000
    null=(1+.9*.751+.1*.751**2)/2+.001
    alt=(1+.998*.749*np.cos(.006))/2-.001
    k=int(binom.isf(.025,M,null))+1
    design=dict(launches=M,threshold=k,null=null,size=binom.sf(k-1,M,null),
                alternative=alt,power=binom.sf(k-1,M,alt))
    save("blankscan-power",[design])
    print(design,max(r["error"] for r in checks))
    print([(r["method"],round(r["top"],4)) for r in checks if r["N"]==2 and r["L"]==0])


if __name__=="__main__":
    main()
