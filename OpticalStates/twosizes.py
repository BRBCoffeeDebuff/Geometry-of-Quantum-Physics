"""45C. Equal-radius mergers and collinear doubling in a bounded interferometer."""
from fractions import Fraction as F
from math import comb,pi,exp
import numpy as np
from common import save

R=.25
ref=1/3


def exact():
    # Chebyshev polynomial of x/2. Average its square on the arcsine law.
    prev,p=[0],[1]
    rows=[]
    for k in range(33):
        M=sum((F(a*b*comb(i+j,(i+j)//2),2**(i+j)) for i,a in enumerate(p)
               for j,b in enumerate(p) if (i+j)%2==0),F(0))
        g=2+16*M-F(8,2**k) if k else F(4)
        if k>=2:
            assert g>=F(211,32)
        rows.append(dict(k=k,second_moment=str(M),gain2=str(g),gain=float(g)**.5))
        if k:
            prev,p=p,[a-b for a,b in zip([0]+p,prev+[0,0])]
        else:
            prev,p=p,[0,F(1,2)]
    save("twosizes-exact",rows)
    data=[]
    for n in (4,8,16,32,64,128):
        a=pi*(np.arange(n)+.5)/n
        for k in range(33):
            gain2=np.mean((2*np.cos(k*a)-4*np.cos(k*np.arccos(np.cos(a)/2)))**2)
            if n>k:
                assert abs(gain2-float(F(rows[k]["gain2"])))<1e-8
            data.append(dict(n=n,k=k,gain2=gain2))
    save("twosizes-grid",data)


def transfer(x,t,tag):
    if tag=="fifth":
        return R*(16*(x/2)**5-20*(x/2)**3+5*(x/2))*np.exp(5j*t)
    if tag=="third":
        return R*x*np.exp(3j*t)
    return R*x*np.exp(1j*t)


def prob(z):
    return .002+.7984*abs(z)**2


def measured(z):
    return prob(ref+z)-prob(z)-prob(ref)+prob(0.)


def physical(settings):
    # Passive input and output mode vectors have disjoint spare coordinates.
    r=np.abs(settings)
    spare=np.sqrt(np.maximum(0.,1-r.sum(axis=1)))
    assert r.sum(axis=1).max()<1+1e-12
    first=np.column_stack((np.sqrt(r),spare,np.zeros(len(r))))
    last=np.column_stack((np.sqrt(r),np.zeros(len(r)),spare))
    mod=np.column_stack((np.exp(1j*np.angle(settings)),np.ones((len(r),2))))
    return abs(np.sum(first*last*mod,axis=1))**2


def inspect():
    table=[]
    page=[]
    for tag in ("plain","fifth","third","imbalance","attenuated"):
        for n in (8,32,128,256):
            ax,phase=np.meshgrid(pi*(np.arange(n)+.5)/n,2*pi*np.arange(n)/n)
            x=np.cos(ax.ravel())
            t=phase.ravel()
            def Fz(y,s):
                return transfer(y,s,tag)*(.8 if tag=="attenuated" else 1.)
            def pair(y):
                a=np.arccos(y)
                one,two=Fz(1,t+a),Fz(1,t-a)
                if tag=="imbalance":
                    one*=1.02
                if tag in ("plain","attenuated","imbalance"):
                    full=physical(np.column_stack((ref+0*one,one,two)))
                    assert max(abs(full-abs(ref+one+two)**2))<1e-8
                return measured(one+two)
            s=pair(x)
            sh=pair(x/2)
            full,half=measured(Fz(2*x,t)),measured(Fz(x,t))
            g=measured(Fz(1,t))
            fit=2*np.mean(g*np.exp(-1j*t))
            linear=(fit*np.exp(1j*t)).real
            def rms(y):
                return np.mean(y*y)**.5
            a,b,c,d=map(rms,[full-s,half-sh,full-2*half,s-2*sh])
            if tag!="imbalance":
                assert rms(g-linear)<=d/2+1e-8
                assert rms(full-2*x*linear)<=a+d+1e-8
            if tag=="fifth":
                assert max(a,b)<1e-8
            if tag=="third":
                assert c<1e-8
            table.append(dict(case=tag,n=n,merge=a,middle=b,double=c,closure=d,
                              rim_error=rms(g-linear),disk_error=rms(full-2*x*linear)))
        for r in np.linspace(0,2,401):
            z=Fz(r,0)
            w=Fz(r/2,0)
            page.append(dict(case=tag,ratio=r,one=measured(z),two=measured(w+w),
                             one_rate=prob(ref+z),two_rate=prob(ref+2*w)))
    save("twosizes-check",table)
    save("twosizes-data",page)
    p,q=[prob(ref+2*transfer(.5,0.,tag)) for tag in ("plain","fifth")]
    gap=(q-p)/2-.005
    save("twosizes-test",[dict(n=n,ordinary=p,alternative=q,decision=(p+q)/2,gap=gap,
                                tail=exp(-2*n*gap**2)) for n in (100,200,300,400)])


if __name__=="__main__":
    exact()
    inspect()
