"""39R. Integer log enclosures and an all-weights residual bound."""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from common import save,read

P=28
X=2**P
Y=10**9
Z=10**21
PI=3141592653589793238462
with localcontext() as ctx:
    ctx.prec=55
    LN=int(Z*D(2).ln())
    LG=[int(Z*(D(i)/256).ln()) for i in range(256,512)]


def logarithm(k):
    # Return a fixed-point approximation to Z log(k/X), using only integers.
    if not k:
        return 0
    j=k.bit_length()-1
    b=(k<<8)>>j
    v=b<<j
    y=(k<<8)-v
    out=LG[b-256]+(j-P)*LN
    term=Z
    for i in range(1,9):
        term=-(term*y//v)
        out-=term//i
    return out


def load_at(j):
    return max(0,min(j,X-j))


def verify_trial(rows,E,sub):
    t=[8*int(r["node"]) for r in rows]
    y=[int(r["slope"]) for r in rows[:-1]]
    offset=F(int(rows[0]["offset"]),Y)
    n=len(y)
    dx=[b-a for a,b in zip(t,t[1:])]
    assert min(dx)>0 and 0 in t and X//2 in t and t[-1]==X
    assert t[0]==-X*F(rows[0]["early"]) and min(t)>=-4*X
    assert all(u%sub==0 for u in dx)
    # Subtract the mean exactly.
    bias=sum(u*v for u,v in zip(dx,y))
    L=sum(dx)
    G=Y*L
    g=[v*L-bias for v in y]
    assert not sum(u*v for u,v in zip(dx,g))
    diff=[a-b for a,b in zip(g+[0],[0]+g)]
    assert sum(map(abs,diff))<1000*G
    moment=F(sum(u*v*(load_at(a)+load_at(b)) for u,v,a,b in zip(dx,g,t,t[1:])),2*X*X*G)
    energy=F(sum(u*v*v for u,v in zip(dx,g)),X*G*G)
    raw=0
    for i,x in enumerate(t):
        for j in range(i):
            k=x-t[j]
            raw+=diff[i]*diff[j]*k*k*(2*logarithm(k)-3*Z)
    # Account for the off-diagonal multiplicity, diagonal primitive is zero.
    vacuum=F(raw,2*X*X*G*G*PI)
    assert 0<vacuum<1 and moment>0
    lam=1/(4*E)
    gain=2*moment-vacuum-lam*energy
    cost_err=F(1,10**9)
    if sub==1 and rows[0]["side"]=="sufficient":
        return gain-cost_err,gain+cost_err,energy,moment,vacuum,F(0)
    # Upper bound on the continuous residual within subcells.
    assert sub in (2,4,8)
    def boundary(x):
        p=sum(d*(x-y)*(logarithm(abs(x-y))-Z) for d,y in zip(diff,t))
        return F(load_at(x),X)+F(p,G*X*PI)-offset
    r2=0
    left=boundary(t[0])
    for j,(x,h) in enumerate(zip(t,dx)):
        w=h//sub
        c=lam*g[j]/G
        for i in range(sub):
            a=x+i*w
            b=a+w
            right=boundary(b)
            # Chord error of z(log|z|-1). Endpoints allowed to touch zero.
            err=0
            for y,d in zip(t,diff):
                v=min(abs(y-a),abs(y-b))
                val=(37*w*Y+99)//100 if v==0 else (Y*w*w+8*v-1)//(8*v)
                err+=val*abs(d)
            bound=max(abs(left-c),abs(right-c))+F(err,3*X*Y*G)+F(1,10**10)
            # Round each subcell upper bound upward to limit denominator sizes.
            bound=F(bound.numerator*10**14//bound.denominator+1,10**14)
            r2+=bound*bound*F(w,X)
            left=right
    return gain-cost_err,gain+cost_err+r2/lam,energy,moment,vacuum,r2/lam


def verify():
    rows=read("effort-trial")
    results=[]
    for key in sorted(set(r["id"] for r in rows)):
        a=[r for r in rows if r["id"]==key]
        z=a[0]
        E=F(z["energy"])
        m=int(z["copies"])
        lo,hi,d,s,v,err=verify_trial(a,E,int(z["sub"]))
        A0lo=F(LN-1,PI+2)
        A0hi=F(LN+2,PI-1)
        if z["side"]=="sufficient":
            assert lo*m>F(54,5)*A0hi,(key,float(lo*m/A0hi))
            assert s*s*m/(v+F(1,10**9)+d/(4*E))>F(54,5)*A0hi
        else:
            assert hi*m<F(54,5)*A0lo,(key,float(hi*m/A0lo))
        results.append(dict(id=key,copies=m,early=z["early"],cost=float(E),side=z["side"],
             cells=len(a)-1,lower=float(lo*m/A0hi),upper=float(hi*m/A0lo) if z["side"]=="necessary" else "",
             allowance=float(err),load=float(s),vacuum=float(v),slope_norm2=float(d)))
        print(key,z["side"],E,float(lo*m/A0hi),float(err),flush=True)
    save("effort-bounds",results)


if __name__=="__main__":
    verify()
