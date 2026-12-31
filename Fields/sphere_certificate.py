"""Rational lower polynomial and moment certificate. Coefficients in increasing powers."""
from math import comb
from fractions import Fraction as Q
from regions import save
from square_certificate import add,scale,bernstein

NODES=(32,61,84,97)


def mul(p,q):
    result=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            result[i+j]+=a*b
    return result


def value(p,x):
    return sum(c*x**i for i,c in enumerate(p))


def derivative(p):
    return [i*c for i,c in enumerate(p) if i]


def minorant(nodes=NODES):
    # Hermite interpolation. At 0 and at the negative nodes take zero,
    # at positive nodes take 1, with zero derivative at every nonzero node.
    pos=[Q(k,100) for k in nodes]
    signed=pos+[-x for x in pos]
    poly=[Q(0)]
    for z in pos:
        base=[Q(0),Q(1)]
        for x in signed:
            if x!=z:
                base=mul(base,[x*x,-2*x,Q(1)])
        base=scale(base,1/value(base,z))
        slope=value(derivative(base),z)
        poly=add(poly,mul(base,[1+z*slope,-slope]))
    assert poly[0]==0 and len(poly)==4*len(pos)+1
    assert all(value(poly,z)==int(z>0) and value(derivative(poly),z)==0 for z in signed)
    # Sign check on every interval also certifies the polynomial inequality.
    cut=sorted(signed+[Q(-1),Q(0),Q(1)])
    for a,b in zip(cut,cut[1:]):
        coeff=bernstein(poly,a,b)
        assert max(coeff)<=int(b>0) and min(coeff)>=-1
    return poly


def moments(order):
    """Exact averages of x**r on the 2k point grid x=-1+1/k,...,1 as polynomials in u=1/k."""
    # 1-(-1)^n = sum[x^n-(x-u)^n] and there are 2/u terms.
    rows=[]
    for n in range(1,order+2):
        c=[Q(1-(-1)**n,2*n)]
        for j in range(2,n+1):
            c=add(c,[Q(0)]*(j-1)+scale(rows[n-j],Q((-1)**j*comb(n,j),n)))
        rows.append(c)
    for k in (2,9,18):
        grid=[Q(i,k) for i in range(1-k,k+1)]
        for r,c in enumerate(rows):
            assert value(c,Q(1,k))==sum(x**r for x in grid)/(2*k)
    return rows


def bounds(poly):
    matrix=moments(len(poly))
    data=[]
    results=[]
    for sign in (-1,1):
        integrand=mul(poly,[1,sign])
        avg=add(*(scale(row,x) for row,x in zip(matrix,integrand)))
        diff=add(avg,[Q(-1,6),Q(-sign,12)])
        bern=bernstein(diff,Q(0),Q(1,9))
        for i,x in enumerate(bern):
            data.append(dict(mode=sign,order=i,power=str(diff[i]),bernstein=str(x),decimal=float(x)))
        results.append((float(avg[0]),float(min(bern))))
    return data,results


def certify():
    out=[]
    for nodes in [(54,91),(41,74,95),NODES]:
        p=minorant(nodes)
        data,result=bounds(p)
        print("degree",len(p)-1,result)
        out.append(dict(degree=len(p)-1,nodes_hundredths=" ".join(map(str,nodes)),
               limiting_low=result[0][0],limiting_high=result[1][0],
               min_difference=min(r[1] for r in result)))
    assert min(Q(row['bernstein']) for row in data)>0
    save("sphere-polynomial",[dict(power=i,coefficient=str(c)) for i,c in enumerate(p)])
    save("sphere-certificate",data)
    save("sphere-attempts",out)


if __name__=="__main__":
    certify()
