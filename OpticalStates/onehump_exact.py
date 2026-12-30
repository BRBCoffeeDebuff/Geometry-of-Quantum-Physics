"""53M. Check both sides with integer and fraction arithmetic only.

python3 -B onehump_exact.py checks the stored CSV without using scipy,
the floating point search, or any of its numerical diagnostics.
"""
from fractions import Fraction as F
from math import factorial, isqrt
import numpy as np
from common import read

S=10**9


def enclose_wave(h):
    """h contains the positive modes only. Enforce evenness and f(0)=0."""
    M=len(h)
    A=F(2*sum(map(abs,h))+abs(2*sum(h)),S)
    D=F(2*sum((i*v)**2 for i,v in enumerate(h,1)),S*S)
    assert D<=F(1,4) and A<=2
    J=16
    g=np.array(h[::-1]+[-2*sum(h)]+h,dtype=np.int64)
    b=np.array([S],dtype=np.int64)
    Y=np.zeros((2,2*M*J+1),dtype=np.int64)
    Y[0,M*J]=S
    err=total=F()
    for j in range(1,J+1):
        den=j*S
        # Bound all partial dot products before doing the convolution.
        assert max(map(abs,(int(b.min()),int(b.max()))))*A*S+den//2 < 2**63
        b=(np.convolve(b,g)+den//2)//den
        assert np.array_equal(b,b[::-1]) and max(abs(int(b.min())),abs(int(b.max())))<=5*S
        assert (5*J+1)*S < 2**63
        Y[j%2,M*(J-j):M*(J+j)+1]+=b if j%4<2 else -b
        err=A*err/j+F(1+isqrt(len(b)),2*S)
        total+=err
    u=total+A**(J+1)/factorial(J+1)
    a,b=Y.tolist()
    w=[r*r+i*i for r,i in zip(a,b)]
    Ey=F(sum(abs(k)*v for k,v in enumerate(w,-M*J)),S*S)
    Dy=F(sum(k*k*v for k,v in enumerate(w,-M*J)),S*S)
    Py=F(sum(i*i for i in b),S*S)
    assert Dy<=1 and Py-(2+u)*u>=F(1,2)
    return (Ey+F(3,2)*u,D,Py-(2+u)*u,u,Dy),b


def upper(h):
    return enclose_wave(h)[0]


def positive(A):
    """Check the positive leading minors of a symmetric integer matrix."""
    last=1
    for i,r in enumerate(A):
        p=r[i]
        if p<=0:
            return i
        for j in range(i+1,len(A)):
            s=A[j]
            for k in range(j,len(A)):
                v,rem=divmod(p*s[k]-s[i]*r[k],last)
                assert rem==0
                s[k]=A[k][j]=v
        last=p
    return len(A)


def lower(v,lam,nu,c,t,pin,zero_mean=False):
    assert lam>0 and nu>0 and v[0]==0
    assert (zero_mean and not pin) or c<0
    N=len(v)-1
    rad=2*sum(map(abs,v))
    def d(j):
        return abs(j)+lam*j*j-t*nu-rad-max(c,0)
    def coeff(j):
        return v[abs(j)] if abs(j)<=N else F()
    assert d(N+1)>0
    modes=[k for k in range(-N,N+1) if k or not zero_mean]
    m=len(modes)
    A=[[(abs(k)+lam*k*k-t*nu-c if k==l else -coeff(k-l))
        for l in modes] for k in modes]
    b=[F(1)]*m
    for j in range(-2*N,2*N+1):
        if abs(j)<=N:
            continue
        row=[(i,coeff(j-k)) for i,k in enumerate(modes) if abs(j-k)<=N]
        for i,x in row:
            b[i]+=x/d(j)
            for l,y in row:
                A[i][l]-=x*y/d(j)
    if pin:
        assert t==1
        L=10000
        assert L>max(N,t*nu+rad)
        G=10**14
        T=2*(F(sum(-(-G//d(j)) for j in range(N+1,L+1)),G)+1/(lam*L))
        for i in range(m):
            for j in range(m):
                A[i][j]+=b[i]*b[j]/T
    scale=10**12
    Q=[[int(a*scale//1)-m*(i==j) for j,a in enumerate(r)] for i,r in enumerate(A)]
    return positive(Q)


def certify():
    assert __debug__, "Run without -O"
    w=read("onehump-trial")
    def get(key):
        return [int(r["integer"]) for r in w if r["variable"]==key]
    lam,nu,c=[F(v,S) for v in get("dual")]
    v=[F(0)]+[F(q,S) for q in get("potential")]
    hi,D,p,u,Dy=upper(get("angle"))
    lo=c+nu/2-lam/4
    assert lo>0 and lo<hi and hi-lo<=F(1,4000)
    sizes=[]
    for n in (12,len(v)-1):
        for t,pin in ((0,False),(1,True),(1,False)):
            r=lower(v[:n+1],lam,nu,c,t,pin)
            sizes.append(dict(cutoff=n,path=t+1,pin=int(pin),minors_passed=r,dimension=2*n+1))
            if n==len(v)-1:
                assert (r==2*n+1)==(t==0 or pin)
    def down(f):
        return (f*10**10//1)/10**10
    return dict(lower=down(lo),upper=-down(-hi),width=-down(lo-hi),speed2=float(D),
                transfer_lower=down(p),error_upper=-down(-u),poly_speed2=float(Dy)),sizes


if __name__=="__main__":
    print(certify())
