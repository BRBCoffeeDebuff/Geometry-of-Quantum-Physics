"""39T. Joint waveform and reading design in two unrelated bases."""
import numpy as np
from math import pi,log,sqrt
from scipy.linalg import eigh,toeplitz
from scipy.special import sici,eval_legendre
from scipy.stats import nct
from matched_cert import basis,prod,logform,diff,verify
from common import save,read


def trials():
    fs=[basis(j) for j in range(12)]
    gs=[diff(h) for h in fs]
    def matrix(f,fun):
        return np.array([[float(fun(a,b)) for b in f] for a in f])
    N=matrix(fs,prod)
    D=matrix(gs,prod)
    V=matrix(gs,logform)/pi
    assert np.max(abs(V-V.T))<1e-13
    rows=[]
    for E in [1,9,10.5,12,20,40,100]:
        for k in [2,4,8,12]:
            Q=V+D/(4*E)
            v=eigh(Q[:k,:k],N[:k,:k])[1][:,0]
            cs=np.zeros(len(fs))
            cs[:k]=v/v[0]
            rows.append(dict(energy=E,terms=k,**{f"c{i}":round(x*1e10) for i,x in enumerate(cs)}))
    save("matched-trial",rows)
    verify()


def mesh(n):
    # Orthonormal coordinates for constant slopes on a real time grid.
    x=np.arange(n+1)/n
    p=x*x*(np.log(np.where(x==0,1,x))/2-.75)/pi
    H=toeplitz(-n*np.diff(np.r_[p[1],p],n=2))
    # C_ij is the integrated product of the two piecewise linear primitives.
    j=np.arange(n)
    C=(n-.5-np.maximum(j[:,None],j))/n**2-np.eye(n)/(6*n**2)
    A=np.eye(n)
    J=np.fliplr(A)
    even=(A+J)[:,:n//2]/sqrt(2)
    odd=(A-J)[:,:n//2]/sqrt(2)
    # Remove the constant from the even slope basis by a Householder reflection.
    e=np.ones(n//2)/sqrt(n//2)
    e[0]+=1
    even=(even-2*np.outer(even@e,e)/(e@e))[:,1:]
    m=(x[:-1]+x[1:])/2
    u=(1-m)/sqrt(n)
    triangle=np.minimum(m,1-m)/sqrt(n)
    out=[]
    for name,R in [("odd",even),("even",odd)]:
        L=R.T@H@R
        F=R.T@(C-np.outer(u,u))@R
        # Free field acts directly on amplitudes (opposite parity from slopes).
        free=eigh(L,subset_by_index=[len(L)-1]*2)[0][0]
        for E in [1,10.5,100]:
            G=L+np.eye(len(L))/(4*E)
            val,vec=eigh(F,G,subset_by_index=[len(F)-1]*2)
            g=R@vec[:,0]
            if g[0]>0:
                g=-g
            step=""
            if name=="odd":
                c=R.T@triangle
                step=c@np.linalg.solve(G,c)
            out.append(dict(cells=n,source=name,energy=E,information=val[0],
                            free_opposite=free,step=step,slope_mean=sum(g)/sqrt(n)))
    return out


def curves():
    t=np.linspace(0,1,501)
    sig={}
    for row in read("matched-trial"):
        if int(row["terms"])!=12 or float(row["energy"]) not in (1,10.5,100):
            continue
        f=sum(float(row[f"c{i}"])/1e10*(eval_legendre(2*i+1,2*t-1)-eval_legendre(2*i+3,2*t-1))
              for i in range(12))
        sig[row["energy"]]=f/np.sqrt(np.trapezoid(f*f,t))
    cubic=sqrt(210)*t*(1-t)*(2*t-1)
    save("matched-shape",[dict(s=x,cubic=cubic[i],linear=sqrt(3)*(2*x-1),
                    **{"E"+k:v[i] for k,v in sig.items()}) for i,x in enumerate(t)])


def records():
    grid=[]
    for n in [64,128,256,512,1024]:
        grid.extend(mesh(n))
    save("matched-grid",grid)
    data=[]
    for z in read("matched-bounds"):
        if int(z["terms"])!=12 or float(z["energy"]) not in (1,10.5,100):
            continue
        E=float(z["energy"])
        a=next(r for r in grid if r["source"]=="odd" and r["cells"]==1024 and r["energy"]==E)
        lower=float(z["lower"])
        upper=float(z["upper"])
        assert lower-1.e-4<a["information"]<upper+1.e-11
        data.append(dict(energy=E,opt_lower=lower,opt_upper=upper,uniform=a["information"],
                         step=a["step"],sine=1/(4*sici(2*pi)[0]+pi*pi/E),
                         cubic=1/(17.5/pi+10.5/E),ramp_ideal=3*pi/64,
                         ramp_free=.75/pi,cubic_free=35/(48*pi)))
    print(data)
    save("matched-data",data)
    d=2*sqrt(70*data[1]["cubic"])
    alt=2*sqrt(70*3*pi/64)
    cut=(d+alt)/2
    bias=.01
    rows=[]
    for n in [10000,50000,100000,200000]:
        x=cut*sqrt(2*n)
        rows.append(dict(launches_per_group=n,cubic=d,ceiling=alt,bias=bias,cut=cut,
                         miss=nct.cdf(x,n-1,(d-bias)*sqrt(2*n)),
                         false_alarm=nct.sf(x,n-1,(alt+bias)*sqrt(2*n))))
    print(rows)
    save("matched-test",rows)


if __name__=="__main__":
    trials()
    records()
    curves()
