"""Variable-gain version of Note 13's integer certificate at e277bccc...
Only the two detunings and the interval test change. Run from repository root.
The construction and error bounds are in PhaseRouting/FollowUp/deposits.md.
"""
import io
from pathlib import Path
import argparse
from fractions import Fraction as F
from functools import lru_cache
import csv

S=10**22
L=18
# 3.1415926535897932384626 < pi < next decimal. Verify via Machin.
P=31415926535897932384626
def atan(z,n): return sum(F((-1)**j,(2*j+1)*z**(2*j+1)) for j in range(n))
assert P < S*(16*atan(5,20)-4*atan(239,7))
assert S*(16*atan(5,21)-4*atan(239,6)) < P+1

@lru_cache(None)
def mesh(T):
    m=4*T
    W=2*P//m
    C,D=S,0
    err=0
    steps=[]
    for i in range(m):
        co,si=[C],[D]
        for k in range(1,L+1):
            co.append(-W*si[-1]//(S*k))
            si.append(W*co[-2]//(S*k))
        C,D=sum(co),sum(si)
        assert sum(map(abs,co+si))<5*S
        err+=L*(L+1)+10+(W*(abs(co[-1])+abs(si[-1]))//S+1)
        # polynomial generator in local coordinate u in [0,1], h shifted by I/2
        a=[S*(-7*m**3+42*i*i*m-28*i**3)//(40*m**3),
           S*84*i*(m-i)//(40*m**3), S*42*(m-2*i)//(40*m**3), -28*S//(40*m**3)]
        b=[(S-co[0])//20]+[-v//20 for v in co[1:]]
        steps.append((a,b,err))
    return steps

def gap(x,p): return x/(x+p)-(1-x)/(2-p-x)
def certificate(T,x,p):
    d=x/(x+p)
    e=(1-x)/(2-p-x)
    u=int((d+e-1)*S//8)
    v=int((d-e)*S//8)
    # center, bright, dark as (real,imag), in units of 1/S.
    start=[S,0,0,0,0,0]
    error=0
    for a,b,trig in mesh(T):
        z=[[g] for g in start]
        for k in range(L):
            for j in (0,1):
                c,h,r=z[j],z[j+2],z[j+4]
                divisor=(1-2*j)*(k+1)*S
                z[1-j].append((sum(a[l]*c[k-l] for l in range(min(4,k+1)))+
                               sum(b[l]*h[k-l] for l in range(k+1)))//divisor)
                z[3-j].append((sum(b[l]*c[k-l] for l in range(k+1))+u*h[k]+v*r[k])//divisor)
                z[5-j].append((v*h[k]+u*r[k])//divisor)
        start=[sum(row) for row in z]
        assert sum(sum(map(abs,row)) for row in z)<6*S
        # Bound degrees >= L of H z via absolute coefficient sums.
        tail=0
        for j in (0,1):
            c,h,r=z[j],z[j+2],z[j+4]
            tail+=(abs(u)+abs(v))*(abs(h[L])+abs(r[L]))
            sc=sh=0
            for l in range(L+1):
                sc+=abs(c[L-l])
                sh+=abs(h[L-l])
                tail+=abs(b[l])*(sc+sh)
                if l<4: tail+=abs(a[l])*sc
        error+=3*L*(L+1)+tail//S+1+6*(L+8+trig)
    assert error*10**8<S
    a,b,c,d,e,f=start
    return (F(a*a+b*b,S*S),F((c+e)**2+(d+f)**2,2*S*S),
            F((c-e)**2+(d-f)**2,2*S*S)), F(error,S)


def cover(p, depth=12):
    # Enclose both the ideal event and the outcomes possible with .01 error.
    stack = [(F(0),F(1),0)]
    n = 0
    cut = F(1,5)
    margin = F(1,100)
    inside = outside = F(0)
    while stack:
        l,h,k = stack.pop()
        x = (l+h)/2
        (_,a,b),err = certificate(32,x,p)
        n += 1
        eps = 3*err+16*max(gap(h,p)-gap(x,p),gap(x,p)-gap(l,p))
        lower = min(a,b)-eps
        upper = min(a,b)+eps
        if lower >= cut+margin:
            inside += h-l
        elif upper < cut-margin:
            outside += h-l
        elif lower >= cut-margin and upper < cut+margin:
            continue  # Neither conclusion needed inside the guard band.
        elif k < depth:
            stack.extend([(l,x,k+1),(x,h,k+1)])
    return n,inside,1-outside


def main():
    assert __debug__
    ap = argparse.ArgumentParser()
    ap.add_argument('--write',action='store_true')
    args = ap.parse_args()
    data = io.StringIO()
    writer = csv.writer(data,lineterminator="\n")
    writer.writerow(['p','duration','margin','evaluations','guaranteed','possible',
                     'lower_decimal','upper_decimal'])
    for p in [F(7,10),F(1,50)]:
        n,lo,hi = cover(p)
        print(p,n,lo,hi,float(lo),float(hi),flush=True)
        writer.writerow([p,32,'1/100',n,lo,hi,float(lo),float(hi)])
    table = Path(__file__).with_name('gaincurve-bound.csv')
    if args.write:
        table.write_text(data.getvalue())
    else:
        assert data.getvalue()==table.read_text()
        print('Gain-curve intervals matched')


if __name__=='__main__':
    main()
