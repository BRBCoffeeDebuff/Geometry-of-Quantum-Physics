"""39S. Compare the actual reply with a sufficient precision proxy."""
import numpy as np
from scipy.special import ndtr
from scipy.linalg import solve_sylvester
from common import save,read
from effort import Fit,X,Y,A0
from pilot_cert import table,normal
from fractions import Fraction as F
from replycost_cert import A0lo,A0hi
from replycost_cert import certify_probes,controller
from replycost_dp import examine


def probes():
    data=[]
    for m,low,normal,upper in [(15,57.,159.,195.),(16,20.9,29.2,30.6),
                              (17,12.3,15.35,15.8),(18,8.7,10.25,10.5),
                              (19,6.68,7.65,7.81),(20,5.42,6.09,6.19)]:
        f=Fit(256,0)
        for name,E in [("quantum",low),("normal",normal),("upper",upper)]:
            g,c=f.trial(E)
            for s,v in zip(f.t,np.r_[g,0.]):
                data.append(dict(id=f"{m}-{name}",copies=m,early=0,energy=E,use=name,
                      side="sufficient" if name=="upper" else "necessary",sub=1 if name=="upper" else 4,
                      node=round(s*X),slope=round(v*Y),offset=round(c*Y)))
    save("replycost-trial",data)
    t=np.arange(-5,6)/5
    v=np.array([48,63,80,91,98,100,98,91,80,63,48])
    G=v[:,None]*v[None,:]*np.exp(-10.32*(t[:,None]-t[None,:])**2/2)
    B=solve_sylvester(G,G,G*t-t[:,None]*G)
    save("replycost-skew",[{f"b{j}":round(100000*x) for j,x in enumerate(row)} for row in B])
    certify_probes()


def design(S):
    t=np.linspace(-1,1,401)
    q=np.ones_like(t)/len(t)
    b=np.linspace(-1.05,1.05,31)
    for i in range(5000):
        if i%5==0:
            p=np.diff(ndtr(2*np.sqrt(S)*(np.r_[-np.inf,b,np.inf][None,:]-t[:,None])),axis=1)
        m=(q*t)@p/(q@p)
        risk=(((t[:,None]-m)**2)*p).sum(axis=1)
        q*=np.exp(45*(risk-risk.max()))
        q=(q+q[::-1])/2
        q/=q.sum()
        if i%5==4:
            l=-2*S*(t[:,None]-b)**2
            z=q[:,None]*np.exp(l-l.max(axis=0))
            z/=z.sum(axis=0)
            u=t@z
            v=t**2@z-u**2
            b=b+.95*((m[:-1]+m[1:])/2-u)/(4*S*v)
            b=(b-b[::-1])/2
    return np.rint(b*4000)/4000,np.rint(m*1.e5)/1.e5


def make_book():
    b,m=design(10.65)
    save("replycost-book",[dict(code=i,lower=round(b[i-1]*4000) if i else "-inf",
                                level=round(x*1.e5)) for i,x in enumerate(m)])
    return controller()


def accounting():
    bank={r["id"]:F(r["energy"]) for r in read("replycost-bounds")}
    rows=[]
    for m in range(15,21):
        a,b,c=[bank[f"{m}-{j}"] for j in ["quantum","normal","upper"]]
        rows.append(dict(signals=m,bank_min=float(a),normal_min=float(b),sufficient=float(c),
                         signal=m/A0,total_bank_min=float(a+m/A0hi),
                         total_normal_min=float(b+m/A0hi),total_sufficient=float(c+m/A0lo)))
        if m!=18:
            assert b+m/A0hi>bank["18-upper"]+18/A0lo
        if m not in (17,18):
            assert a+m/A0hi>bank["18-upper"]+18/A0lo
        if m!=16:
            assert b+20*m>bank["16-upper"]+320
    assert 21/A0hi>bank["18-upper"]+18/A0lo
    assert 21*20>bank["16-upper"]+320
    save("replycost-data",rows)


def validation(bound):
    # Telescoping sum over upper tails, including all held-out midpoints.
    t=np.arange(8001)/8000
    w=read("replycost-book")
    b=np.array([int(r["lower"]) for r in w[1:]])/4000
    c=np.array([int(r["level"]) for r in w])/100000
    old=.07*np.arange(-15,16)
    ref=np.array([float(z["risk"]) for z in read("replycost-risk")])
    checks=[]
    for S in [10.6,10.63,10.64,10.65,10.655,10.66,10.68,10.8]:
        for name,edges,output in [("old",old,np.array(table)/1000),("new",b,c)]:
            risk=(output[0]-t)**2
            for x,l,h in zip(edges,output,output[1:]):
                risk+=((h-t)**2-(l-t)**2)*ndtr(2*np.sqrt(S)*(t-x))
            match=""
            if name=="new" and S==10.65:
                match=max(abs(risk[::2]-ref))
                assert match<1.e-8
                assert max(.004664*risk+1.5e-7*t*t+4e-9)<bound
            checks.append(dict(S=S,choice=name,peak=t[risk.argmax()],max_risk=max(risk),
                               raw_risk=.25/S,disagreement=match))
    save("replycost-check",checks)
    # Certify failure of the old staircase at one amplitude.
    j=993
    cdf=normal("21.30",4)
    p=[0]+[cdf[i*280-j] for i in range(-15,16)]+[10**12]
    risk=sum((4*r-j)**2*(h-l) for r,l,h in zip(table,p,p[1:]))
    lower=(F(risk,4000**2*10**12)-F(256,10**10))*F(466379,10**8)-F(4,10**9)
    assert lower>F(1,10**4)
    new_rate,old_rate=[2*ndtr(2*np.sqrt(10.65)*x)-1 for x in [b[16],.07]]
    err=.003
    radius=(old_rate-new_rate)/2-err
    n=int(np.ceil(np.log(200)/(2*radius**2)))
    row=dict(upper=bound,old_lower=float(lower),old_label=j/4000,
             new_rate=new_rate,old_rate=old_rate,systematic=err,
             radius=radius,trials=n)
    print(row)
    save("replycost-test",[row])


if __name__=="__main__":
    bound=make_book()
    validation(bound)
    probes()
    accounting()
    examine()
