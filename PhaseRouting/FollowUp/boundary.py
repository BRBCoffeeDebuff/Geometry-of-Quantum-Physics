"""Enclose all roots for the two limiting pulses. Standard-library integer arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt
import csv

S=10**23
L=22
LIMIT=8
@lru_cache(None)
def mesh(n,R):
    # Local variable t runs from 0 to 1, y=(j-t)/d.
    steps=[]
    for a in range(R,0,-1):
        d=1<<((a**n+LIMIT-1).bit_length())
        den=d**(n+1)
        for j in range(a*d,(a-1)*d,-1):
            coeff=[(-1)**l*comb(n,l)*j**(n-l) for l in range(n+1)]
            steps.append((den,coeff,d**n))
    return steps

@lru_cache(None)
def compute(n,R,k):
    # k rational. Initial direction is exactly proportional to (-k,0,R^n).
    p,q=k.numerator,k.denominator
    w=q*R**n
    norm=isqrt((p*p+w*w)*S*S)
    start=[(-p*S*S)//norm,0,w*S*S//norm]
    err=4
    for den,coeff,dk in mesh(n,R):
        h=den*q
        K=p*dk
        X,Y,Z=([a] for a in start)
        for j in range(L):
            a=b=0
            for l in range(min(n,j)+1):
                a+=coeff[l]*Y[j-l]
                b+=coeff[l]*X[j-l]
            div=(j+1)*h
            X.append(a*q//div)
            Y.append((-b*q-K*Z[j])//div)
            Z.append(K*Y[j]//div)
        tail=abs(K)*(abs(Y[-1])+abs(Z[-1]))
        acc=0
        for l,u in enumerate(coeff):
            acc+=abs(X[L-l])+abs(Y[L-l])
            tail+=q*abs(u)*acc
        err+=3*L*(L+1)//2+tail//h+1
        start=[sum(X),sum(Y),sum(Z)]
    assert err*10**10<S
    return F(-start[0],S),F(err,S)

def tail(n,R,k):
    assert R**n>=k>=0
    return 2*n*k/R**(2*n+1)

def cover(n,R,mid):
    # The extreme positive tail begins beyond LIMIT.
    assert (2*n)**n < LIMIT**(n+1)
    second=(R+F(2,R**n))**2
    half=F(1,4000)
    a,b=mid-half,mid+half
    fa,ea=compute(n,R,a)
    fb,eb=compute(n,R,b)
    assert fa+ea+tail(n,R,a)<F(1,2)<fb-eb-tail(n,R,b)
    deriv_tail=F(1,R**n)+(2*n+F(3,2))*b/R**(2*n)
    slope=(fb-fa-ea-eb)/(b-a)-second*half-deriv_tail
    assert slope>0 and fa>0
    regions=[]
    def visit(l,h,inside):
        fl,el=compute(n,R,l)
        fh,eh=compute(n,R,h)
        budget=max(el,eh)+second*(h-l)**2/8+tail(n,R,h)
        slack=(F(1,2)-max(abs(fl),abs(fh)) if inside else min(fl,fh)-F(1,2))-budget
        if slack>0:
            regions.append([n,R,str(l),str(h),int(inside),float(slack)])
            return
        assert h-l>F(1,10**7),(l,h,fl,fh)
        visit(l,(l+h)/2,inside)
        visit((l+h)/2,h,inside)
    visit(F(0),a,True)
    visit(b,F(LIMIT),False)
    return [n,R,str(a),str(b),float(slope),len(regions),float(tail(n,R,b)),float(max(ea,eb))],regions

if __name__=='__main__':
    assert __debug__
    with open('root-bounds.csv','w') as summary,open('root-cells.csv','w') as data:
        sw,cw=csv.writer(summary,lineterminator='\n'),csv.writer(data,lineterminator='\n')
        sw.writerow('n R lower upper derivative_lower cells cutoff_error_at_upper endpoint_solver_error'.split())
        cw.writerow('n R left right capped strict_margin'.split())
        for args in [(4,4,F(13715,10000)),(2,10,F(83335,100000))]:
            info,rows=cover(*args)
            print(info,flush=True)
            sw.writerow(info)
            cw.writerows(rows)
            summary.flush()
