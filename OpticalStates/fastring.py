"""44V. One-input multiport delay design. Compare spectral factor and clock circuit."""
from math import pi, sqrt, exp
import numpy as np
from scipy.optimize import minimize
from common import save

def offdiag(s):
    n=len(s)
    A=np.eye(n,dtype=bool)
    out=np.zeros((n,n),complex)
    out[~A]=1/(1-np.outer(s.conj(),s))[~A]
    return out


def spectral_design(s,prices,m):
    # Recover the causal, zero-free spectral factor from log power.
    n=len(s)
    num=np.array([np.poly(np.delete(s,i))[::-1]*sqrt(prices[i]) for i in range(n)])
    poly=np.polynomial.polynomial
    z=np.exp(2j*pi*np.arange(m)/m)
    total=np.sum(abs(poly.polyval(z,num.T))**2,axis=0)
    logspec=np.fft.fft(np.log(total))/m
    q=np.zeros(n,complex)
    q[0]=np.exp(logspec[0]/2)
    for k in range(1,n):
        j=np.arange(1,k+1)
        q[k]=np.sum(j*logspec[j]*q[k-j])/k
    # Phases make each calibrated output the corresponding unit vector.
    a=poly.polyval(s,q)/np.diag(poly.polyval(s,num.T))*np.sqrt(prices)
    num*=a[:,None]/np.sqrt(prices[:,None])
    def response(z):
        return poly.polyval(z,num.T)/poly.polyval(z,q)
    d=s*(np.diag(poly.polyval(s,poly.polyder(num.T)))-poly.polyval(s,poly.polyder(q)))/poly.polyval(s,q)
    return response,d.real,a,max(abs(d.imag))


def dual_search(s,prices):
    # Optimize only dual node phases. No spectral-factor coefficients as input.
    off=offdiag(s)
    def target(theta):
        a=np.exp(1j*theta)*np.sqrt(prices)
        y=a.conj()*(off@a)
        return y.real.sum(),2*y.imag
    opt=min((minimize(target,theta,method="BFGS",jac=True,options={"gtol":1e-11})
           for theta in (np.angle(s),np.zeros(len(s)),np.linspace(0,pi,len(s)))),key=lambda p:p.fun)
    return -opt.fun


def realize(s,K):
    # Solve one isometric mixing problem at the endpoints, then close delay loops.
    w,v=np.linalg.eigh(K)
    n=len(s)
    W=np.sqrt(w[1:])[:,None]*v[:,1:].conj().T
    x=np.vstack((np.ones(n),W*s))
    y=np.vstack((np.eye(n),W))
    U=np.linalg.solve(x.T,y.T).T
    def response(z):
        w=np.linalg.solve(np.eye(n-1)-z*U[n:,1:],U[n:,0])
        return U[:n,0]+z*U[:n,1:]@w
    return response,np.linalg.norm(U.conj().T@U-np.eye(n)),max(abs(np.linalg.eigvals(U[n:,1:])))


def study(tag,theta,prices,grid,details):
    n=len(theta)
    s=np.exp(1j*theta)
    off=offdiag(s)
    target=dual_search(s,prices)
    for m in (64,256,2048,32768):
        f,d,a,imag=spectral_design(s,prices,m)
        K=off+np.diag(d)
        z=np.exp(1j*(.153+2*pi*np.arange(257)/257))
        norm=np.sum(abs(f(z))**2,axis=0)
        kmin=np.linalg.eigvalsh(K)[0]
        grid.append(dict(case=tag,N=n,mesh=m,delay=d.sum(),price=prices@d,dual=target,
                         difference=prices@d-target,power_error=max(abs(norm-1)),
                         imag=imag,lowest=kmin,null=np.linalg.norm(K@a)))
    # Check the last design against a physical realization and a separate derivative.
    arm,iso,radius=realize(s,K)
    measured=np.array([arm(x) for x in z]).T
    direct=np.linalg.norm(measured-f(z),axis=0).max()
    dt=min(1e-4,.0005*min(np.diff(np.r_[theta,theta[0]+2*pi])))
    def shifted(r):
        return np.array([arm(x*np.exp(1j*dt*r))[i] for i,x in enumerate(s)])
    derivative=(shifted(-2)-8*shifted(-1)+8*shifted(1)-shifted(2))/(12*dt)
    slope=max(abs(derivative.imag-d))
    for i,t in enumerate(theta):
        details.append(dict(case=tag,i=i,phase=t,price=prices[i],delay=d[i],
                            measured=derivative[i].imag,coefficient_abs=abs(a[i])))
    assert max(iso,direct,slope,grid[-1]["power_error"],abs(kmin),grid[-1]["null"])<1e-7
    assert abs(target-prices@d)<1e-7
    residual=d.sum()-n*(n-1)/2
    deviations=theta-2*pi*np.arange(n)/n
    rms=np.std(deviations)
    bound=4*sqrt(max(0.,d.sum()*residual))/n**1.5
    assert rms<=bound+1e-7
    return dict(case=tag,N=n,price=prices@d,sum_delay=d.sum(),baseline=n*(n-1)/2,excess=residual,
                rms=rms,angle_bound=bound,iso=iso,loop=radius,transfer_error=direct,slope_error=slope),arm


def deficit_checks():
    # At fixed nodes, insert a common causal delay or an extra tap and hide its output.
    rows=[]
    for label,t,w in [("regular",2*pi*np.arange(3)/3,np.ones(3)),
                      ("priced",np.radians([0,80,236]),np.array([1.,4.,1.]))]:
        s=np.exp(1j*t)
        f,_,a,_=spectral_design(s,w,32768)
        for mode in (["shift","tripleharmonic","dump","hidden"] if label=="regular" else ["shift"]):
            def g(z):
                if mode=="shift":
                    return s.conj()[:,None]*f(z)*z  # restore the complex endpoint vectors
                if mode=="tripleharmonic":
                    return f(z**4)
                remaining=f(z)*(1+z**3)/2
                return np.vstack((remaining,(1-z**3)/2)) if mode=="dump" else remaining
            def diag(u):
                return np.diag(g(s*np.exp(1j*u)))
            h=1e-4
            derivative=(diag(-2*h)-8*diag(-h)+8*diag(h)-diag(2*h))/(12*h)
            gap=w@derivative.imag+np.vdot(a,offdiag(s)@a).real
            z=np.exp(2j*pi*(np.arange(8192)+.5)/8192)
            coeff=abs(np.sum(a[:,None]/(z-s[:,None]),axis=0))**2
            col=g(z)
            diff=col.copy()
            diff[:len(t)]-=f(z)
            signal=np.mean(coeff*np.sum(abs(diff)**2,axis=0))
            loss=np.mean(coeff*(1-np.sum(abs(col)**2,axis=0)))
            score=np.mean(abs(col[0])**2*z.real)
            assert abs(gap-signal-loss)<1e-7,(label,mode,gap,signal,loss,a)
            rows.append(dict(nodes=label,mode=mode,slack=gap,signal=signal,loss=loss,score=score))
    save("fastring-residual",rows)


def main():
    deficit_checks()
    records=[]
    grid=[]
    details=[]
    data=[]
    cases=[]
    for n in (2,3,4,5,8):
        cases.append((f"regular{n}",2*pi*np.arange(n)/n,np.ones(n)))
    triangle=2*pi*np.arange(3)/3
    irregular=np.radians([0,80,236])
    cases.extend([("irregular",irregular,np.ones(3)),("priced",irregular,np.array([1.,4.,1.])),
                  ("priced_regular",triangle,np.array([1.,4.,1.])),
                  ("uneven5",np.radians([0,41,146,206,329]),np.ones(5)),
                  ("near",np.radians([0,.25,250]),np.ones(3))])
    for tag,theta,w in cases:
        row,arm=study(tag,theta,w,grid,details)
        records.append(row)
        if len(theta)!=3 or tag=="near":
            continue
        for deg in np.arange(0.,360.,.5):
            z=np.exp(1j*pi*deg/180)
            p=abs(arm(z))**2
            dist=abs(z-np.exp(1j*theta))**2
            if min(dist)<1e-24:
                pred=(dist<1e-24).astype(float)
            else:
                weight=w/dist
                pred=weight/weight.sum()
            err=max(abs(p-pred))
            assert err<1e-7
            data.append(dict(case=tag,deg=deg,p0=p[0],p1=p[1],p2=p[2],error=err))
    save("fastring-data",data)
    save("fastring-grid",grid)
    save("fastring-summary",records)
    save("fastring-ports",details)
    stress=[]
    for magnitude in [1e-4,.001,.01,.1,.25,.5,.8]:
        theta=triangle+np.array([0.,magnitude,0.])
        row,arm=study("distort",theta,np.ones(3),[],[])
        stress.append(dict(shift=magnitude,excess=row["excess"],rms=row["rms"],
                           bound=row["angle_bound"],ratio=row["excess"]/magnitude**2))
    save("fastring-spacing",stress)
    e=1.e-5
    gap=.01+2*sqrt(3)*(2*sqrt(e)+e)
    lower=2/9-sqrt(gap)/3-sqrt(1-sqrt(1-e))-.005
    assert lower>.155
    save("fastring-test",[dict(n=n,leak=e,lower=lower,threshold=.08,margin=.075,
                         tail=exp(-n*.075**2/2)) for n in [500,1000,2500]])


if __name__=="__main__":
    main()
