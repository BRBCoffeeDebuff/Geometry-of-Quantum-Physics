"""51H. One binary reading of the monitor and a separate late sign score."""
from math import pi,sqrt,log,exp
import numpy as np
from scipy.stats import binom
from scipy.optimize import linprog
from common import save

S,L=100000,150000
eps=.001+pi/(4*4096)
a=sqrt(2)/pi
g1=a+eps
g2=min(.5,sqrt(22)/(3*pi)+2*eps)
forecast=.5+.96*a-eps-.002


def weights(eta):
    c=max(g2/(1-(1-eta)**2),.5/(1-(1-eta)**3))
    return c,g1-c*eta


def design(eta,q,p):
    c,d=weights(eta)
    H=.5+.8*d
    D=1/S+c*c/L
    penalty=sqrt(.5*log(1/.04)*D)
    threshold=H+penalty
    gap=p-c*q-threshold
    lower=1-exp(-2*max(gap,0.)**2/D)
    return dict(eta=eta,c=c,d=d,click=q,success=p,ceiling=H,penalty=penalty,
                threshold=threshold,margin=gap,power_lower=lower)


def verify(row):
    q=row["click"]
    p=row["success"]
    # Marginalize the exact independent monitor count. No simulated observations.
    j=np.arange(L+1)
    ks=np.floor(S*(row["threshold"]+row["c"]*j/L)).astype(int)
    return binom.pmf(j,L,q)@binom.sf(ks,S,p)


def main():
    base=design(.2,.201,forecast)
    out=[]
    for setting,q,p in [("design",.201,forecast),("dark_monitor",.215,forecast),
                        ("lower_score_eff",.201,.5+.93*a-eps-.002),
                        ("no_contrast",.201,.5)]:
        row=design(.2,q,p)
        P=verify(row)
        assert P>=row["power_lower"]-1.e-8
        out.append(dict(case=setting,**row,binomial=P))
    print(out[0])
    save("oneblink-data",out)
    orders=np.arange(61)
    clicks=1-.8**orders
    gains=np.array([0.,g1,g2]+[.5]*58)
    assert np.all(gains<=base["c"]*clicks+base["d"]*(orders==1)+1.e-10)
    rows=[]
    for w in np.linspace(0.,1.,21):
        v=linprog(base["c"]*clicks-gains,A_eq=[np.ones(len(orders)),orders==1],
                  b_eq=[1,w],method="highs")
        assert v.success and abs(-v.fun-base["d"]*w)<1.e-8
        rows.append(dict(single=w,score_less_penalty=.5-v.fun,
                         score_if_click_0201=.5-v.fun+.201*base["c"]))
    save("oneblink-front",rows)
    scan=[]
    for e in np.linspace(.02,.99,195):
        c,d=weights(e)
        scan.append(dict(eta=e,price=c,single_coefficient=d,usable=int(d>0)))
    assert weights(.95)[1]<0
    save("oneblink-response",scan)
    # Equal monitor statistics of a single and a vacuum/double mixture.
    mix=.2/(1-.8**2)
    save("oneblink-pairs",[dict(single=1.,vacuum=0.,two=0.,click=.2,ideal_score=.5+a),
                           dict(single=0.,vacuum=1-mix,two=mix,click=mix*(1-.8**2),
                                ideal_score=.5+mix*sqrt(22)/(3*pi))])


if __name__=="__main__":
    main()
