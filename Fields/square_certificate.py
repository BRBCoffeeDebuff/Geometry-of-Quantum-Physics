"""Rational certificate for the optimal rotated-square comparison. No numerical optimizer."""
from fractions import Fraction as Q
from math import comb, sqrt
from regions import save


def add(*terms):
    return [sum((p[j] for p in terms if j < len(p)), Q(0))
            for j in range(max(map(len, terms)))]


def scale(p, a):
    return [a*x for x in p]


def legendre(a, b, degree):
    """Power coefficients of P_l(a*t+b)."""
    out = [[Q(1)], [Q(b), Q(a)]]
    for l in range(1, degree):
        xpl = add(scale(out[l], b), [Q(0)] + scale(out[l], a))
        out.append(add(scale(xpl, Q(2*l+1, l+1)), scale(out[l-1], Q(-l, l+1))))
    return out


G = [add([Q(1)], p, scale(q, -2)) for p, q in zip(legendre(2, -1, 15), legendre(1, 0, 15))]


def bernstein(p, a, b):
    """Substitute t=a+(b-a)u, then change monomials u^j to Bernstein basis."""
    n = len(p)-1
    power = [sum(p[k]*comb(k, j)*a**(k-j) for k in range(j, n+1))*(b-a)**j
             for j in range(n+1)]
    return [sum(power[j]*Q(comb(i, j), comb(n, j)) for j in range(i+1))
            for i in range(n+1)]


def upper_certificate(a, b, rows, depth=0):
    assert depth < 18
    for l in (2, 3, 4, 5, 6, 7, 8, 9, 12):
        upper = max(bernstein(G[l], a, b))
        if upper < Q(309, 1000):
            rows.append(dict(left=str(a), right=str(b), degree=l,
                             max_coefficient=str(upper), upper=float(upper)))
            return
    mid = (a+b)/2
    upper_certificate(a, mid, rows, depth+1)
    upper_certificate(mid, b, rows, depth+1)


def candidate():
    a,b = Q(1,5),Q(27,100)
    def cubic(t):
        return ((189*t-175)*t+35)*t-1
    assert cubic(a)>0>cubic(b)
    for l,sgn in [(4,1),(5,-1)]:
        derivative = [i*c*sgn for i,c in enumerate(G[l]) if i]
        assert min(bernstein(derivative, a,b))>0
    for _ in range(65):
        t = (a+b)/2
        if cubic(t)>0:
            a=t
        else:
            b=t
    assert Q(2358,10000)<a<b<Q(2359,10000)
    return a,b


def certify():
    rows=[]
    upper_certificate(Q(0),Q(1,5),rows)
    upper_certificate(Q(27,100),Q(1),rows)
    assert rows[0]['left']=='0' and rows[-1]['right']=='1'
    gaps=[(a['right'],b['left']) for a,b in zip(rows,rows[1:]) if a['right']!=b['left']]
    assert gaps==[("1/5","27/100")]
    save("square-cover",rows)
    a,b=candidate()
    spec=[]
    partial=Q(0)
    for l in range(2,16):
        coeff=bernstein(G[l],a,b)
        lo,hi=min(coeff),max(coeff)
        if l in (4,5):
            assert Q(30923888316,10**11)<lo<=hi<Q(30923888317,10**11)
        else:
            assert lo>Q(35,100)
        # Outward rounding for an easily readable CSV interval.
        unit=10**12
        spec.append(dict(degree=l,lower=float((lo*unit)//1)/unit,
                         upper=float(-((-hi*unit)//1))/unit))
        partial+=(2*l+1)*max(abs(1-lo),abs(1-hi))**6
    save("square-spectrum",spec)
    # sin(theta) > 0.84 and 0.97 respectively. Use pi > 3.14.
    assert 1-(2*a-1)**2>Q(84,100)**2 and 1-b*b>Q(97,100)**2
    assert Q(2,1)/(Q(314,100)*Q(84,100))<Q(88,100)**2
    assert Q(2,1)/(Q(314,100)*Q(97,100))<Q(82,100)**2
    c=Q(26,10)
    assert Q(88,100)+2*Q(82,100)<c
    assert 1-c/4>=Q(35,100)
    tail=c**6*Q(33,16)/15
    assert partial<17 and partial+tail<60 and 60<14**2*Q(309,1000)
    t=float((a+b)/2)
    save("square-optimum",[dict(left=str(a),right=str(b),height_squared=t,
           height=sqrt(t),intervals=len(rows),low_sum_upper=17,tail_upper=43,
           pointwise_factor=40)])
    print("certified",len(rows),"intervals",t,sqrt(t),float(partial+tail))


if __name__=="__main__":
    certify()
