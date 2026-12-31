"""39W. Two compact real components and phase-sensitive pointer detection."""
import numpy as np
from math import pi,sqrt
from scipy.special import roots_hermitenorm
from scipy.stats import binom
from common import read,save
from twoaxis_cert import verify

A=35/(48*pi)
V=35/(2*pi)
D=42
r0=1/sqrt(A*V)
Hv=1/A
Hu=D/V


def spec(global_mode):
    r=1. if global_mode else r0
    c=sqrt(1-r*r)
    x,y=(0,Hv) if global_mode else ((r*V-r*Hv)/c,(Hu-2*r*r*V+r*r*Hv)/c**2)
    return r,c,np.array([[Hv,x],[x,y]])


def analytic(k,sign,global_mode=False):
    # Wick moment in bra momenta p,q and ket momenta P,Q.
    r,c,H=spec(global_mode)
    T=k*np.array([[-1j,r],[0,c]])
    B=T.conj().T@T
    a=np.eye(2)*(1+k*k)
    det=1+2*k*k+r*r*k**4
    C=np.block([[a,B],[B.T,a]])/det
    l=np.array([1,sign*1j])/sqrt(2)
    zero=np.zeros(2)
    bra=np.c_[T.conj(),np.zeros((2,2))]
    ket=np.c_[np.zeros((2,2)),T]
    delta=np.r_[-T[0],T[0]]
    def pair(*forms):
        if not forms:
            return 1.
        return sum((forms[0]@C@forms[i])*pair(*forms[1:i],*forms[i+1:])
                   for i in range(1,len(forms)))
    def moment(*forms):
        return pair(np.r_[l.conj(),zero],np.r_[zero,l],*forms)/det
    def real(x):
        assert abs(x.imag)<1e-10
        return float(x.real)
    d=real(moment())
    p=real(moment()-moment(delta,delta.conj()))
    assert abs(d-k*k*(1-sign*r)/det**2)<1e-12
    nb=np.zeros((2,2))
    nh=np.zeros_like(nb)
    for i in range(2):
        for j in range(2):
            nb[i,j]=real(moment(bra[i],ket[j]))
            nh[i,j]=real(nb[i,j]-moment(bra[i],ket[j],delta,delta.conj())
                    +(j==0)*moment(bra[i],delta)-(i==0)*moment(ket[j],delta.conj())
                    +(i==j==0)*moment())
    vac=k*k*(1+sign*r)**2/(2*(1+k*k)**4)
    null=global_mode and sign==-1 and k==1.
    if null:
        assert abs(p)<1e-14 and abs(nh).max()<1.e-12
        p=0.
    assert (p>0 or null) and p<1 and d>=-1e-14
    assert vac<=p+1.e-13
    cost=np.trace(H@np.real(T@T.conj().T))
    assert abs(cost-k*k*(Hv+(Hv if global_mode else Hu)))<1e-12
    if global_mode and sign==-1:
        assert abs(p-4*k*k*(1-k*k)**2/(1+k*k)**6)<1e-12
    def cond(z):
        return "" if null else max(0,z/p)
    if global_mode and sign==1:
        assert abs(p-vac)<1e-12 and abs(nh).max()<1.e-12 and abs(d)<1e-12
    return dict(setting="whole" if global_mode else "gate",k=k,sign=sign,
        dark=max(0,d),hit=p,vacuum=min(1,vac/p) if p else "",original=cond(nh[0,0]),
        other=cond(nh[1,1]),number=cond(np.trace(nh)),energy=cond(np.sum(H*nh)),
        blank_yes_number=np.trace(nb)/d if d>1e-13 else "",
        blank_yes_energy=np.sum(H*nb)/d if d>1e-13 else "",
        miss_number=(1+2*k*k-np.trace(nh))/(1-p),miss_energy=(Hv+cost-np.sum(H*nh))/(1-p),
        blank_cost=cost,all_number=1+2*k*k,all_energy=Hv+cost)


def direct(k,sign,global_mode,n,m,monitor=False):
    # Actual joint action separated on a grid of conserved momenta.
    r,c,H=spec(global_mode)
    z,g=roots_hermitenorm(n)
    x,y=np.meshgrid(z,z)
    x=x.ravel()
    y=y.ravel()
    t=np.outer(g,g).ravel()/(2*pi)*(x+sign*1j*y)/sqrt(2)
    v=k*(r*y-1j*x)
    s=k*c*y
    def coherent(alpha):
        a=np.empty((m,len(x)),complex)
        a[0]=np.exp(-abs(alpha)**2/2)
        for i in range(1,m):
            a[i]=a[i-1]*alpha/sqrt(i)
        return a
    f=coherent(v)
    h=coherent(s)
    blank=(f*t)@h.T
    one=-v.conj()*f
    j=np.sqrt(np.arange(1,m))[:,None]
    one[1:]+=j*f[:-1]
    out=(one*t)@h.T
    if monitor:
        return blank,out
    p=np.vdot(out,out).real
    d=np.vdot(blank,blank).real
    if global_mode and sign==-1 and k==1.:
        return dict(dark=d,hit=p)
    u=np.zeros_like(out)
    a=np.zeros_like(out)
    u[:-1,:]=j*out[1:,:]
    a[:,:-1]=j.T*out[:,1:]
    N=np.array([[np.vdot(x,y).real for x in (u,a)] for y in (u,a)])/p
    return dict(dark=d,hit=p,vacuum=abs(out[0,0])**2/p,number=np.trace(N),
                original=N[0,0],other=N[1,1],energy=np.sum(N*H))


def run():
    data=[]
    grid=[]
    for whole in [False,True]:
        for k in [.05,.1,.2,.5,.8,1.]:
            for sign in [1,-1]:
                ref=analytic(k,sign,whole)
                data.append(ref)
                for n,m in [(12,14),(24,14),(24,32),(48,56)]:
                    y=direct(k,sign,whole,n,m)
                    diff=max(abs(y[key]-ref[key]) for key in y)
                    grid.append(dict(setting=ref["setting"],k=k,sign=sign,nodes=n,levels=m,
                                     error=diff,**y))
                assert diff<1e-7,(ref,diff)
                if k==.2:
                    print(ref)
    save("twoaxis-data",data)
    save("twoaxis-grid",grid)


def experiment():
    k=.2
    r=r0
    eff=.8
    noise=.001
    factors=1+2*eff*k*k*np.array([1.,r*r])
    a=(1-noise)/np.sqrt(np.prod(factors))
    totals=[a,a*(1-eff+eff**2*k*k*np.sum(np.array([1.,r*r])/factors))]
    rows=[]
    for sign in [1,-1]:
        g=direct(k,sign,False,48,56,True)
        for one,X in enumerate(g):
            levels=np.sum(abs(X)**2,axis=1)
            p=sum(levels)
            yes_off=(1-noise)*levels@(1-eff)**np.arange(len(levels))
            both=p-yes_off
            neither=totals[one]-yes_off
            rows.append(dict(sign=sign,photon=one,neither=neither,monitor=1-p-neither,
                        meter=yes_off,both=both,conditional_monitor=both/p,
                        wrong_parity=0.))
            n=np.arange(len(X))
            mask=(n[:,None]+n[None,:])%2==one
            rows[-1]["wrong_parity"]=np.sum(abs(X[mask])**2)
            assert rows[-1]["wrong_parity"]<1e-20
    save("twoaxis-counter",rows)
    low=rows[1]["both"]
    high=rows[3]["both"]
    bias=.003
    n=500
    cut=int(n*(low+high)/2)
    result=dict(n=n,cut=cut,bias=bias,low=low,high=high,
        upper=binom.sf(cut,n,low+bias),lower=binom.cdf(cut,n,high-bias))
    print(result)
    save("twoaxis-test",[result])


if __name__=="__main__":
    run()
    experiment()
    verify()
    for z in read("twoaxis-bounds"):
        v=analytic(float(z["k"]),int(z["sign"]))
        for key,name in [("p","hit"),("number","number"),("vacuum","vacuum")]:
            assert float(z[key+"_lo"])-1e-10<v[name]<float(z[key+"_hi"])+1e-10
    save("twoaxis-curve",[analytic(k,s) for k in np.linspace(.01,1,100) for s in (1,-1)])
