"""38S. Momentum transfer by a rotating potential with bare kinetic term."""
from math import pi, log, ceil, exp
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import jv, gammaln
from common import save


def evolve(g,n,m=24,v=1.,scale=1.,live=True,steps=1):
    # Rotating frame. Cutoff invariant under reflection about k=1/2.
    k=np.arange(-m,m+2)
    d=(k*k if live else 0)-v*k
    lam=n*g*scale
    T=pi/(2*g)
    energies,U=eigh_tridiagonal(d,-lam*np.ones(len(k)-1))
    t=T*(np.arange(1,steps+1)/steps)
    u=(np.exp(-1j*np.outer(t,energies))*U[m])@U.T
    p=abs(u)**2
    shift=(u[:,1:].conj()*u[:,:-1]).sum(axis=1)
    P=p@k
    K=p@(k*k)
    drive=-2*lam*shift.real
    h=(K if live else 0)-v*P+drive
    assert np.max(abs(h))<1e-9 and max(abs(p.sum(axis=1)-1))<1e-10
    data=[dict(time=x,zero=r[m],plus=r[m+1],minus=r[m-1],
             outside=np.sum(r[:m])+np.sum(r[m+2:]),mean=y,kinetic=z,
             torque=-2*lam*q.imag,sweep_work=v*y,switch_work=-l,invariant=a)
          for x,r,y,z,q,l,a in zip(t,p,P,K,shift,drive,h)]
    return data,u[-1]*np.exp(-1j*k*v*T)


def lab(g,n,m,count):
    # Fixed-step RK4 in the interaction picture of the free laboratory rotor.
    # Integrate torque independently along all trajectories.
    k=np.arange(-m,m+2)
    T=pi/(2*g)
    h=T/count
    u=np.zeros(len(k)+1,dtype=complex)
    u[m]=1
    freq=np.diff(k*k)
    def rhs(t,u):
        rising=np.exp(1j*freq*t)*(np.cos(t)-1j*np.sin(t))
        a=u[:-1]
        b=np.zeros_like(u)
        b[1:-1]=1j*g*n*rising*a[:-1]
        b[:-2]+=1j*g*n*rising.conj()*a[1:]
        b[-1]=-2*g*n*np.imag(np.sum(np.conj(a[1:])*rising*a[:-1]))
        return b
    for i in range(count):
        t=i*h
        a=rhs(t,u)
        b=rhs(t+h/2,u+h*a/2)
        c=rhs(t+h/2,u+h*b/2)
        d=rhs(t+h,u+h*c)
        u+=h*(a+2*b+2*c+d)/6
    return u[:-1]*np.exp(-1j*T*k*k),u[-1].real


def check():
    r=[]
    for n in [1,2]:
        for m in [1,3,8]:
            ref,z=evolve(.125,n,m)
            P=ref[0]['mean']
            for count in [128,512,2048,8192]:
                u,t=lab(.125,n,m,count)
                err=max(abs(abs(z)**2-abs(u)**2))
                r.append(dict(number=n,edge=m,steps=count,
                    probability_error=err,state_error=max(abs(z-u)),
                    impulse_error=abs(P-t),norm_error=abs(1.-np.vdot(u,u))))
            assert max(err,abs(P-t),max(abs(z-u)))<1e-9
    save('moving-rk',r)
    r=[]
    for n in [1,2,3,8,16]:
        big=evolve(.125,n,224)[0][0]
        for m in [0,1,2,4,8,16,32,64,128,192]:
            row=evolve(.125,n,m)[0][0]
            j=m+1
            # First excluded hop. For an uninformative bound retain the trivial 1.
            a=pi*n
            dyson=1. if a>=j+1 else min(1.,4*exp(j*log(a)-gammaln(j+1))/(1-a/(j+1)))
            err=max(abs(big[key]-row[key]) for key in ('zero','plus'))
            r.append(dict(number=n,edge=m,plus=row['plus'],blank=row['zero'],
                max_error=err,energy_error=abs(row['kinetic']-big['kinetic']),
                prob_bound=dyson))
        assert err<1e-9
    save('moving-grid',r)


def run():
    result=[]
    for g in [.125,.0625,.03125,.015625,.0078125,.07,.11]:
        for n in [0,1,2,3,4,8,16]:
            d=evolve(g,n,72)[0][0]
            result.append(dict(g=g,n=n,**d,ideal_plus=n%2,
                mismatch=abs(d['plus']-n%2),area_bound=n*(pi+4*g)))
    save('moving-data',result)
    traces=[]
    for n in [1,2]:
        for live in [True,False]:
            for row in evolve(.125,n,48,live=live,steps=300)[0]:
                traces.append(dict(n=n,kinetic_active=int(live),**row))
    save('moving-trace',traces)
    r=[]
    for name,v,gain,live in [('live',1.,1.,True),('suspended',1.,1.,False),
                ('backward',-1.,1.,True),('off',1.,0.,True),('static',0.,1.,True),
                ('detuned',1.1,1.,True),('gain',1.,1.05,True),('gain_small',1.,1.01,True)]:
        d=evolve(.125,1,64,v=v,scale=gain,live=live)[0][0]
        r.append(dict(control=name,**d))
    save('moving-controls',r)
    p=r[0]['plus']
    q=r[1]['plus']
    g=.125
    frozen=abs(jv(1,4*g*np.sin(pi/(4*g))))**2
    assert abs(frozen-q)<1e-10 and abs(r[2]['minus']-p)<1e-10
    gap=p-q
    t=gap/2-.02
    assert t>0
    N=ceil(log(100)/(2*t*t))
    save('moving-test',[dict(live=p,frozen=q,threshold=(p+q)/2,
                            trials=N,bias=.02,risk=exp(-2*N*t*t))])


if __name__=='__main__':
    run()
    check()
