"""39S. Exact checks for the phase-shift converse and a 32-word controller."""
from fractions import Fraction as F
from math import comb
from common import read,save
from pilot_cert import normal
from effort_cert import verify_trial,PI,LN

A0lo=F(LN-1,PI+2)
A0hi=F(LN+2,PI-1)
Klo=F(46638,10**7)


def phase(U,R):
    # Real skew matrix and integer square roots of prior weights.
    B=[[F(r[f"b{j}"])/100000 for j in range(11)] for r in read("replycost-skew")]
    v=[48,63,80,91,98,100,98,91,80,63,48]
    p=sum(j*j for j in v)
    d=range(11)
    assert all(B[i][j]==-B[j][i] for i in d for j in d)
    c=[F(0)]*11
    for i in d:
        for j in d:
            c[abs(i-j)]+=F(v[i]*v[j],p)*(2*B[i][j]*F(j-5,5)-sum(B[i][k]*B[j][k] for k in d))
    # Rational polynomial in x=sin^2(Z/10); bound exponential truncation
    # separately before taking expectations. |T_k|<=1.
    t0=[1]+[0]*10
    t1=[1,-2]+[0]*9
    coeff=[0]*11
    error=0
    for i in d:
        z=U*i*i/50
        exp=term=1
        for j in range(1,120):
            term*=-z/j
            exp+=term
        error+=abs(c[i]*term*z/120)
        coeff=[a+b*exp*c[i] for a,b in zip(coeff,t0)]
        t0,t1=t1,[2*t1[k]-t0[k]-(4*t1[k-1] if k else 0) for k in d]
    slope=-coeff[1]/100
    assert slope>0
    for k,r in enumerate([1,F(1,3),F(8,45),F(4,35)],1):
        coeff[k]+=100*slope*r
    # Convert nonconstant part to degree 10 Bernstein coefficients.
    pts=[sum(coeff[k]*F(comb(i,k),comb(10,k)) for k in range(1,i+1)) for i in d]
    assert min(pts)>=0 and error<F(1,10**20)
    return coeff[0]-error-slope*R,slope,min(pts[2:])


def certify_probes():
    src=read("replycost-trial")
    out=[]
    for code in sorted({r["id"] for r in src}):
        rows=[r for r in src if r["id"]==code]
        m=int(rows[0]["copies"])
        E=F(rows[0]["energy"])
        use=rows[0]["use"]
        lo,hi,D,M,V,rem=verify_trial(rows,E,int(rows[0]["sub"]))
        row=dict(id=code,energy=float(E),S_lower=float(lo*m/A0hi),S_upper="",
                 substitute="",variance="",slope="",bernstein="",risk="",excess="")
        if use=="upper":
            assert lo*m/A0hi>F(1065,100)
            assert m*M**2/(V+F(1,10**9)+D/(4*E))/A0hi>F(1065,100)
        else:
            row["S_upper"]=float(hi*m/A0lo)
            if use=="normal":
                assert hi*m/A0lo<F(1062,100)
            else:
                # Upper strength for the field, upper variance for a generator.
                w=m*(V+F(1,10**9))/A0lo
                U=F(int(w*10000)+1,10000)
                R=m*(2*M-2*(V-F(1,10**9))-D/(4*E)+rem)/A0lo
                assert R>0
                risk,s,b=phase(U,R)
                row.update(substitute=float(U),variance=float(R),slope=float(s),
                           bernstein=float(b),risk=float(risk),excess=float(risk*Klo))
                assert risk*Klo>F(1,10000),row
        print(row,flush=True)
        out.append(row)
    save("replycost-bounds",out)


def controller():
    # Same Gaussian integral checker as 39P, now using a finer grid.
    w=read("replycost-book")
    cdf=normal("21.30",4)
    cuts=[int(v["lower"]) for v in w[1:]]
    levels=[int(v["level"]) for v in w]
    assert len(levels)==32 and all(abs(y)<=100000 for y in levels)
    assert cuts==sorted(cuts)==[-x for x in cuts[::-1]]
    assert levels==[-x for x in levels[::-1]]
    rows=[]
    best=0
    for j in range(4001):
        t=F(j,4000)
        c=[0]+[cdf[k-j] for k in cuts]+[10**12]
        assert all(a<=b for a,b in zip(c,c[1:]))
        risk=F(sum((r-25*j)**2*(b-a) for a,b,r in zip(c,c[1:],levels)),10**22)
        cost=risk*F(4664,10**6)+F(15,10**8)*t*t+F(4,10**9)
        best=max(best,cost)
        rows.append(dict(t=float(t),risk=float(risk),cost=float(cost)))
    bound=best+F(4664,10**6)*F(256,10**10)+(F(4664,10**6)*412+F(30,10**8))/(8*4000**2)
    print("uniform",float(bound))
    assert bound<F(1,10000)
    save("replycost-risk",rows)
    return float(bound)


if __name__=="__main__":
    certify_probes()
    controller()
