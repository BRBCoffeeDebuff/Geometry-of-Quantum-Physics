"""Joint tap/label records, filter order witnesses and a finite precision loophole."""
from math import sqrt,log,pi,exp,ceil
import numpy as np
from scipy.special import expit
from common import save


def dilation(x,i,T,reverse):
    d=len(x)
    # Source, two-dimensional flag, d-level path memory.
    v=np.zeros((d,2,d),dtype=complex)
    v[:,0,0]=np.array(x)
    r=sqrt(1-T)
    R=np.array([[sqrt(T),-r],[r,sqrt(T)]])
    for tap in ((True,False) if reverse else (False,True)):
        if tap:
            v[i]=R@v[i]
        else:
            for j in range(d):
                v[j]=np.roll(v[j],j,axis=1)
    assert abs(np.linalg.norm(v)-1)<1e-13
    return np.sum(abs(v)**2,axis=0)


def law(x,i,T,power,choose="flag"):
    a=abs(np.array(x))**(2*power)
    a/=np.sum(a)
    ref=np.zeros((2,len(x)))
    ref[0]=a
    ref[1,i]=(1-T)*a[i]
    ref[0,i]*=T
    posterior=a.copy()
    posterior[i]*=T**power
    posterior/=sum(posterior)
    if choose=="flag":
        S=sum(ref[0])
    else:
        S=(1-a[i])/(1-posterior[i])
    alt=np.zeros_like(ref)
    alt[0]=S*posterior
    alt[1,i]=1-S
    return ref,alt


def orders():
    rows=[]
    for q,phase in (([.5,.5],0.),([.7,.3],0.),([.7,.3],.91),([.6,.3,.1],.5)):
        x=np.sqrt(q)*np.exp(1j*phase*np.arange(len(q)))
        for i in range(len(q)):
            for T in (.5,1/3,.73):
                v=dilation(x,i,T,False)
                w=dilation(x,i,T,True)
                for power,policy in ((1,"flag"),(2,"flag"),(2,"sharp")):
                    r,s=law(x,i,T,power,policy)
                    if power==1:
                        assert max(np.max(abs(v-w)),np.max(abs(r-v)),np.max(abs(s-w)))<1e-10
                    for k in range(len(q)):
                        for f in range(2):
                            rows.append(dict(input="/".join(map(str,q)),phase=phase,tapped=i+1,
                                T=T,power=power,keep=policy,flag=("pass","divert")[f],label=k+1,
                                path_first=r[f,k],tap_first=s[f,k],unitary_path=v[f,k],
                                unitary_tap=w[f,k],difference=r[f,k]-s[f,k]))
    save("order-data",rows)
    x=np.sqrt([.5,.5])
    r,s=law(x,0,.5,2)
    gap=r[0,0]-s[0,0]
    margin=gap/2-.01
    n=ceil(log(100)/margin**2)
    save("order-test",[dict(ordinary=0.,alternative=gap,bias=.01,cut=gap/2,n_per_order=n,
                      risk=exp(-n*margin**2))])


def prob(t,k=1,amp=.08):
    # t is the log of the intensity odds, using log base two.
    return expit(log(2.)*t+amp*np.sin(2*pi*k*t))


def repeated():
    rows=[]
    for j in range(801):
        t=-2+4*j/800
        p=prob(t)
        b=expit(t*log(2.))
        r=dict(x=t,ordinary=b,periodic=p)
        for label,T in (("half",.5),("third",1/3)):
            S=1-(1-T)*p
            r[label]=T*p-S*prob(t+np.log2(T))
        rows.append(r)
    assert max(abs(r["half"]) for r in rows)<1e-12
    assert max(abs(r["third"]) for r in rows)>.01
    save("order-periodic",rows)
    grid=[]
    for k in (1,2,5,12,41,53,306,665,15601):
        rho=k*log(3.)/log(2.)
        miss=abs(rho-round(rho))
        t=1/(4*k)
        gap=prob(t,k)-expit(t*log(2.))
        cap=2*pi*.08*miss/4
        peak=0.
        for j in (32,128,512,2048):
            # Separate a slow variable from the fast period.
            z=np.arange(-j,j+1)*4/j
            t=(np.rint(z*k)+(np.arange(65)[:,None]/64))/k
            p=prob(t,k)
            S=1-(2/3)*p
            peak=np.max(abs(p/3-S*prob(t-np.log2(3.),k)))
            grid.append(dict(k=k,subdivisions=j,nearest=round(rho),miss=miss,
                             uniform_cap=cap,witness=gap,observed=peak))
        assert peak<=cap+1e-10 and gap>.018
    save("order-near",grid)
    rows=[]
    for n in (1,2,4,8,12,20):
        for a in (0.,.25,.75):
            t=a-n
            r=2.**t
            rows.append(dict(depth=n,shift=a,ratio=r,p=prob(t),p_over_r=prob(t)/r,
                         born_over_r=1/(1+r)))
    save("order-end",rows)


if __name__=="__main__":
    orders()
    repeated()
