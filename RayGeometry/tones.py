"""Test clock covariance and the recovery of a two-mode ground family."""
from math import exp,sqrt,factorial,log,ceil,pi
import numpy as np
from scipy.linalg import eigh
from common import save


def system(k,omega,case):
    # Order basis by pairs of occupation labels, each 0 to k.
    a=np.diag(np.sqrt(np.arange(1.,k+1)),-1)
    b1,b2=np.kron(a,np.eye(k+1)),np.kron(np.eye(k+1),a)
    N=(np.arange(k+1)[:,None]+omega*np.arange(k+1)[None,:]).flatten()
    ket=lambda j,l: np.eye(len(N))[j*(k+1)+l]
    if case=="resonant":
        def unit(x):
            return x/np.linalg.norm(x)
        v=unit(.5*ket(2,0)-.25/sqrt(2.)*ket(0,1))
        w=unit(.25*ket(3,0)-.125/sqrt(6.)*ket(1,1))
        b1+=.4*np.outer(w,v)
    if case=="escape":
        h1,h2=ket(0,1),ket(1,0)
        N=np.r_[N,1+omega]
        b1=np.pad(b1,((0,1),(0,1)))
        b2=np.pad(b2,((0,1),(0,1)))
        b1[-1,:-1]=.4*h1
        b2[-1,:-1]=-.4*h2/omega
    diff=N[:,None]-N[None,:]
    err=max(np.linalg.norm((diff-1)*b1),np.linalg.norm((diff-omega)*b2))
    comm=np.linalg.norm((b1@b2-b2@b1)[:,0])
    return N,b1,b2,err,comm


def exact(k,x,y,extra):
    def term(z):
        return np.array([z**j/sqrt(factorial(j)) for j in range(k+1)])
    v=np.kron(term(x),term(y))*exp(-.5*(abs(x)**2+abs(y)**2))
    return np.r_[v,0.] if extra else v


def ground(s,x,y,omega):
    N,b1,b2,_,_=s
    A=x*b1+omega*y*b2
    energies,U=eigh(np.diag(N)-A-A.conj().T,subset_by_index=(0,1),driver="evr")
    v=U[:,0].copy()
    v*=v[0].conjugate()/abs(v[0])
    def signal(B):
        a=B.T@v
        return np.linalg.norm(a-np.vdot(v,a)*v)**2
    return energies[0],energies[1]-energies[0],v,signal(b1),signal(b2)


def results():
    rows=[]
    refine=[]
    phase=[]
    for omega,case in ((sqrt(2),"ordinary"),(sqrt(2),"escape"),(2.,"ordinary"),
                       (2.,"resonant"),(2.001,"resonant")):
        for k in (3,4,6,8,10,12,14):
            s=system(k,omega,case)
            if case!="resonant" or omega==2.:
                assert s[3]<1e-12
            else:
                assert s[3]>1e-6
            x=.5
            initial=ground(s,x,.5,omega)[2]
            for name,y in (("start",.5),("reverse",-.5),("turn",.5j)):
                e,g,v,d1,d2=ground(s,x,y,omega)
                overlap=np.vdot(initial,v)
                K=np.exp(-.5*(.25+abs(y)**2)+.5*y)
                err=np.linalg.norm(v-exact(k,x,y,case=="escape"))
                row=dict(case=case,omega=omega,k=k,setting=name,energy=e,gap=g,vac=abs(v[0])**2,
                   D1=d1,D2=d2,link_comm=s[4],clock_error=s[3],vector_error=err,
                   overlap_error=abs(overlap-K),phase=np.angle(overlap),vac_error=abs(v[0])**2-exp(-.5))
                refine.append(row)
                if k==14:
                    if case!="resonant" or name=="start":
                        assert max(err,d1,d2,abs(e+.25*(1+omega)))<1e-8
                    else:
                        assert abs(row["vac_error"])>1e-5
                    rows.append(row)
                if k==14:
                    lower=next(d for d in refine if d["setting"]==name and d["k"]==12
                                         and d["case"]==case and d["omega"]==omega)
                    for lab in ("energy","gap","vac","D1","D2","phase"):
                        assert abs(row[lab]-lower[lab])<1e-8
        if case=="resonant" and omega==2.:
            for t in np.linspace(0,2*pi,81):
                e,g,v,d1,d2=ground(s,x,.5*np.exp(1j*t),omega)
                phase.append(dict(t=t,vac=abs(v[0])**2,energy=e,D1=d1,D2=d2,gap=g))
    save("tones-data",rows)
    save("tones-cutoff",refine)
    save("tones-phase",phase)
    primary=next(row for row in rows if row["case"]=="resonant" and row["omega"]==2
                 and row["setting"]=="reverse")
    p,q=exp(-.5),primary["vac"]
    bias=abs(p-q)/4
    m=ceil(log(100)/(2*bias*bias))
    save("tones-test",[dict(p=p,q=q,bias=bias,cut=(p+q)/2,n=m,
                          risk=exp(-2*m*bias*bias))])


def separation():
    rows=[]
    for omega in (1.,2.,2.001,sqrt(2)):
        for k in (2,4,8,16,32,64):
            E=sorted((i+omega*j,i,j) for i in range(k+1) for j in range(k+1))
            d,a,b=min((b[0]-a[0],a,b) for a,b in zip(E,E[1:]))
            rows.append(dict(omega=omega,k=k,gap=d,i=a[1],j=a[2],m=b[1],n=b[2],
                      first_zero=2*pi/d if d else "never"))
    save("tones-resolution",rows)
    rows=[]
    for r in (0.,.3,.5,.75,1.):
        # Two equal-frequency drives in the bright and orthogonal directions.
        x=sqrt(2)*r
        a=np.diag([0.,1.])-x*np.array([[0.,1.],[1.,0.]])
        v=eigh(a)[1][:,0]
        p=.5*(1+1/sqrt(1+4*x*x))
        assert abs(abs(v[0])**2-p)<1e-12
        rows.append(dict(r=r,ordinary=exp(-x*x),orthogonal_two_level=p))
    save("tones-equal",rows)


if __name__=="__main__":
    results()
    separation()
