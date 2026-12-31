"""39S. All scalar decoders of a noisy normal reading, with a finite output budget."""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from common import save

half=[513,0,21,1003,0,417,1065,128,805,898]
prior=half+[301]+half[::-1]
Z=10**18


def evidence(strength,k):
    # Linear interpolation of endpoint densities minus a curvature allowance.
    with localcontext() as ctx:
        ctx.prec=50
        pi=D("3.141592653589793238462643383279502884197169399375")
        s=D(str(strength))
        scale=(2*s/pi).sqrt()
        assert s<=11 and scale<3 and k%10==0
        # |normal density''| <= 4s sqrt(2s/pi) < 132.
        def density(i):
            val=scale*(-2*s*(D(i)/k)**2).exp()
            return max(0,int((val-D(132)/(8*k*k))*Z)-2)
        h=[density(i) for i in range(3*k+1)]
        # If either original endpoint was clipped, discard both endpoints
        # of that interval. All entries depend only on absolute distance.
        assert all(x>=y for x,y in zip(h,h[1:]))
        h=[x if y else 0 for x,y in zip(h,h[1:]+[0])]
    masses=[]
    for j in range(-2*k,2*k+1):
        f=1 if abs(j)==2*k else 2
        v=[prior[i+10]*f*h[abs(j-i*(k//10))] for i in range(-10,11)]
        a=sum(v)
        if a:
            b=sum(i*w for i,w in zip(range(-10,11),v))
            c=sum(i*i*w for i,w in zip(range(-10,11),v))
            masses.append((a,b,c))
    masses.sort(key=lambda v:F(v[1],v[0]))
    return masses,2*k*100*Z*sum(prior)


def dp(masses,words=32,fast=True):
    # Keep costs in integer likelihood units, truncate only after each minimum.
    n=len(masses)
    A=[0]
    B=[0]
    C=[0]
    for a,b,c in masses:
        A.append(A[-1]+a)
        B.append(B[-1]+b)
        C.append(C[-1]+c)
    prev=[C[j]-(B[j]**2+A[j]-1)//A[j] if j else 0 for j in range(n+1)]
    path=[prev[n]]
    for m in range(2,words+1):
        this=[0]*(n+1)
        def optimize(l,r,u,v):
            if l>r:
                return
            j=(l+r)//2
            best=None
            for i in range(u,min(j-1,v)+1):
                den=A[j]-A[i]
                num=(prev[i]+C[j]-C[i])*den-(B[j]-B[i])**2
                if best is None or num*bd<best*den:
                    best,bd,w=num,den,i
            this[j]=best//bd
            optimize(l,j-1,u,w if fast else v)
            optimize(j+1,r,w if fast else u,v)
        optimize(m,n,m-1,n-1)
        path.append(this[n])
        prev=this
    full=sum((a*c-b*b)//a for a,b,c in masses)
    return path,full


def examine():
    small,_=evidence(10.6,60)
    assert dp(small)==dp(small,fast=False)
    rows=[]
    for s,k in [(10.43,1000),(10.55,1000),(10.58,1000),(10.60,1000),(10.60,2000),
                (10.61,1000),(10.62,1000)]:
        a,den=evidence(s,k)
        b,c=dp(a)
        if s==10.62:
            assert F(b[-1],den)*F(46638,10**7)>F(1,10000)
        if s==10.43:
            assert F(c,den)*F(46638,10**7)>F(1,10000)
        rows.append(dict(strength=s,subdivisions=k,retained=len(a),arbitrary=c/den,
                         risk16=b[15]/den,risk32=b[-1]/den,
                         excess32=.0046638*b[-1]/den))
        print(rows[-1],flush=True)
    save("replycost-dp",rows)


if __name__=="__main__":
    examine()
