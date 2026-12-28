"""28F. Direct small-area calculation with high precision and an equal-rate control."""
from itertools import product
import mpmath as mp
from support import save


def case(k,m,power,digits,model):
    with mp.workdps(digits):
        a = mp.mpf(2)**(-power)
        slopes = [mp.mpf(k+m+i)/m for i in range(3)]
        vals = [a*mp.sqrt(q) for q in slopes]
        if model=="resonant":
            step = [(mp.cos(v),mp.sin(v)) for v in vals]
        else:
            step = [(mp.exp(-v*v/2),mp.sqrt(-mp.expm1(-v*v))) for v in vals]
        # A common (-i)^s drops out of each fixed-weight block.
        amp = {}
        for x in product((0,1),repeat=3):
            amp[x] = mp.fprod(step[sum(x[:j])][y] for j,y in enumerate(x))
        tiny = mp.mpf(10)**(-digits+10)
        assert abs(sum(t*t for t in amp.values())-1)<tiny
        key = [(0,0,0),(1,1,0),(1,0,1)]
        def compressed(i,j):
            x,y = key[i], key[j]
            s,t = (y[0],*x[1:]),(x[0],*y[1:])
            div = mp.sqrt(m)**((i!=0)+(j!=0))
            return amp[s]*amp[t]/div if sum(s)==sum(t) else mp.mpf(0)
        matrix = [[compressed(i,j) for j in range(3)] for i in range(3)]
        # Do not use the factored determinant formula.
        def cycle(j,inc):
            return mp.fprod(matrix[i][(j+i*inc)%3] for i in range(3))
        det = mp.fsum(cycle(j,1)-cycle(j,-1) for j in range(3))
        ratio = -det/a**16
        asymptotic = slopes[0]**3*slopes[1]/(36*m**6)
        if model=="resonant":
            assert det<0
            if power>=10:
                assert abs(ratio/asymptotic-1)<1.e-4
        else:
            assert abs(det)<tiny
        return dict(K=k,m=m,power=power,model=model,A=mp.nstr(a,16),
                    initial_transfer=mp.nstr(step[0][1]**2,18),
                    next_transfer=mp.nstr(step[1][1]**2,18),
                    direct_det="0_exact" if model!="resonant" else mp.nstr(det,18),
                    minus_det_over_A16="0" if model!="resonant" else mp.nstr(ratio,18),
                    resonant_limit=mp.nstr(asymptotic,18))


def run():
    rows = []
    for k,m in ((0,2),(1,3),(4,2)):
        for power in range(1,14):
            for mode in ("resonant","exponential"):
                r = case(k,m,power,100,mode)
                assert r==case(k,m,power,150,mode)
                rows.append(r)
    save("support-weak",rows)
    print(len(rows),"high-precision checks")


if __name__=="__main__":
    run()
