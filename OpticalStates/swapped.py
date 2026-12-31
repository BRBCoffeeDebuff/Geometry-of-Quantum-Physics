"""45J. Unconditional silence after a rotation and physical swap of two detectors."""
from math import comb,pi,cos,sin,ceil,log,sqrt
import numpy as np
from scipy.linalg import expm,eigvalsh
from scipy.stats import binom
from common import save


def op(n,theta):
    # Exponentiate the number-preserving rotation in the fixed-n Fock sector.
    k=np.arange(1,n+1)
    A=np.diag(np.sqrt(k*(n+1-k)),1)
    R=expm(theta*(A-A.T))
    assert np.max(abs(R.T@R-np.eye(n+1)))<1.e-9
    return R


def run():
    rows=[]
    for a,h in ((.2,.05),(.2,.01),(.2,.1),(.5,.1),(.9,.04)):
        b=a+h
        # Analytic safe upper bound on omitted blocks is b**(stop+1).
        stop=ceil(log(1.e-12)/log(b))
        maxima=np.zeros(3)
        for n in range(stop+1):
            i=np.arange(n+1)
            w=(a-h)**i*b**(n-i)
            sym=(w+w[::-1])/2
            diff=sym[0]-sym[n//2]
            assert abs(diff-np.ptp(sym))<1e-10
            single=sym[0]-a**n
            maxima=np.maximum(maxima,[np.ptp(w),diff,single])
            if b<=1/3:
                assert max(np.ptp(w)-2*h,diff-2*h*h,single-h*h)<1e-10
            rows.append(dict(a=a,h=h,n=n,direct=np.ptp(w),swap=diff,one_input=single,
                             max_direct=maxima[0],max_swap=maxima[1],max_one=maxima[2],
                             tail=b**(n+1)))
        if b<=1/3:
            assert np.max(abs(maxima-[2*h,2*h*h,h*h]))<1e-10
    save("swapped-blocks",rows)


def circuits():
    rows=[]
    for a,h in ((.2,.05),(.2,.01),(.2,.1),(.5,.1),(.9,.04)):
        for n in range(1,19):
            i=np.arange(n+1)
            d=(a-h)**i*(a+h)**(n-i)
            s=(d+d[::-1])/2
            for frac in (0.,.125,.25,.375,.5,.75,1.):
                theta=pi/2*frac
                U=op(n,theta)
                Q=U.T@(s[:,None]*U)-np.diag(s)
                e=np.max(abs(eigvalsh(Q)))
                assert e<=np.ptp(s)+1.e-8
                v=(d@U[:,0]**2+d@U[::-1,0]**2)/2
                z=cos(2*theta)
                goal=((a+h*z)**n+(a-h*z)**n)/2
                assert abs(v-goal)<1.e-8
                if n==2 and frac==.5:
                    assert abs(e-2*h*h)<1.e-8 and abs(Q[1,1]-e)<1.e-8
                rows.append(dict(a=a,h=h,n=n,turn=frac,worst=e,bound=np.ptp(s),
                                 single=s[0]-v,nominal=s[0]-goal,unswapped=d[0]-d@U[:,0]**2))
    save("swapped-circuit",rows)


def records():
    rows=[]
    eta=.8
    d=.002
    for kind in ("one","independent","two","coherent","both_inputs"):
        for x in (0,.25,.5,.7,1.):
            if kind=="both_inputs":
                # Each input contains one indistinguishable photon.
                p=np.array([2*x*(1-x),(1-2*x)**2,2*x*(1-x)])
                L=R=p@np.array([1,1-eta,(1-eta)**2])
                B=(1-eta)**2
            else:
                def blank(t):
                    if kind=="coherent":
                        return np.exp(-eta*t)
                    return (1-eta*t)**(2 if kind=="two" else 1)
                L,R=blank(x),blank(1-x)
                B=L*R if kind=="independent" else blank(1)
            L,R,B=L*(1-d),R*(1-d),B*(1-d)**2
            record=[B,R-B,L-B,1-L-R+B]
            assert min(record)>-1.e-10 and abs(sum(record)-1)<1.e-10
            rows.append(dict(case=kind,x=x,blank=B,left=R-B,right=L-B,both=1-L-R+B))
    save("swapped-record",rows)
    b0,b1=[next(r['blank'] for r in rows if r['case']==k and r['x']==.5)
           for k in ('one','independent')]
    out=[]
    for n in (100,200,300,400,500,1000):
        cut=int(n*(b1-b0)/2)+1
        # Reject if balanced minus reference blank counts reaches cut.
        k=np.arange(n+1)
        pfalse=binom.pmf(k,n,b0-.005)@binom.sf(k+cut-1,n,b0+.005)
        pmiss=binom.pmf(k,n,b0+.005)@binom.cdf(k+cut-1,n,b1-.005)
        out.append(dict(n=n,cut=cut,false=pfalse,miss=pmiss))
    save("swapped-test",out)


def main():
    run()
    circuits()
    records()


if __name__=="__main__":
    main()
