"""Loading a permanently connected shunt LC with two lossless lines. C=L=1."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from regions import save, grid

TOL=1.e-9
CASES=[(.4,1.),(.4,.2),(.4,2.),(.4,5.),(.4,np.pi/np.sqrt(.84)),(1.,1.),(1.5,1.)]


def system(y):
    return np.array([[0.,1.],[-1.,-2*y]]),np.array([0.,2*np.sqrt(y)])


def h(y,t):
    """Response column e^(At) B at a positive lag, including critical damping."""
    t=np.asarray(t)
    d=np.sqrt(1-y*y+0j)
    C=np.cos(t*d).real
    S=t*np.sinc(t*d/np.pi).real
    return 2*np.sqrt(y)*np.exp(-y*t)*np.array([S,C-y*S])


def design(y,T,S):
    """S=None is unrestricted. Return fractions, top unit state and waveform parameters."""
    A,B=system(y)
    E=expm(T*A)
    b=np.linalg.solve(A,(E-np.eye(2))@B)
    shift=np.zeros(2) if S is None else b/(T+S)
    W=np.eye(2)-E@E.T-np.outer(b,shift)
    eig,V=np.linalg.eigh(W)
    direction=V[:,-1]
    if direction@b<0:
        direction=-direction
    z=direction/np.sqrt(eig[-1])
    return eig,z,z@shift,z@b


def pulse(y,T,z,shift,t):
    return z@h(y,T-t)-shift


def bins(y,T,S,n):
    """Exact step input response by propagation of unit-voltage steps, then an SVD."""
    dt=T/n
    # Raw flux, voltage, constant common incident voltage, no assumed Gramian.
    H=np.array([[0.,1.,0.],[-1.,-2*y,4*y],[0.,0.,0.]])
    step=expm(H*dt)
    col=step[:2,2]/np.sqrt(4*y*dt)
    transfer=np.zeros((2,n+(n if S else 0)))
    for j in range(n-1,-1,-1):
        transfer[:,j]=col
        col=step[:2,:2]@col
    if S is not None:
        transfer-=transfer.mean(axis=1,keepdims=True)
    return np.linalg.svd(transfer,compute_uv=False)**2


def voltage_run(y,T,z,shift,S,ports="both",scale=1.,steps=32):
    """Flux and voltage from Kirchhoff's law, incoming and outgoing energy meters."""
    symmetry={"both":np.array([1.,1.])/np.sqrt(2),
              "left":np.array([1.,0.]),"opposed":np.array([1.,-1.])/np.sqrt(2)}[ports]
    def segment(t,x,after=False):
        q,V=x[:2]
        u=scale*(-shift if after else pulse(y,T,z,shift,t))
        v=symmetry*u/np.sqrt(y)
        outgoing=V-v
        return np.r_[V,-q+y*np.sum(v-outgoing),y*v@v,y*outgoing**2,u]
    def run(a,b,init,tail):
        sol=solve_ivp(segment,(a,b),init,args=(tail,),rtol=2e-12,atol=1e-14,
                      max_step=(b-a)/steps,method="DOP853")
        assert sol.success
        return sol.y[:,-1]
    x=run(0.,T,np.zeros(6),False)
    end=run(T,T+S,x,True) if S else x
    E=x[:2]@x[:2]/2
    final=end[:2]@end[:2]/2
    balance=max(abs(E+x[3:5].sum()-x[2]),abs(final+end[3:5].sum()-end[2]))
    assert balance<TOL
    return dict(stored=E,voltage=x[1],flux=x[0],input_by_T=x[2],
                out_left=x[3],out_right=x[4],total=end[2],area=end[5],
                fraction=E/end[2],later=final,balance=balance)


def study():
    outcomes,checks,shapes,drives=[],[],[],[]
    for y,T in CASES:
        for S,name in [(None,"free"),(0.,"by_T"),(T,"by_2T")]:
            eig,z,b,area=design(y,T,S)
            assert eig[0]>0 and eig[1]<1
            if S is None:
                free=eig[-1]
                # Choose a zero-area member of the tied optimal space explicitly.
                if eig[-1]-eig[0]<1e-12:
                    E=expm(T*system(y)[0])
                    assert np.max(abs(E-E[0,0]*np.eye(2)))<TOL
            info=dict(Y=y,T=T,rule=name)
            for n in [8,32,128,512,2048]:
                sol=bins(y,T,S,n)
                err=max(abs(sol[::-1]-eig))
                checks.append(dict(**info,method="step_svd",resolution=n,max_error=err))
                if n==2048:
                    assert err<1e-5
            for order in [4,8,16,32]:
                x,w=grid(order)
                K=h(y,T*x)
                mass=T*K@w
                W=T*(K*w)@K.T
                if S is not None:
                    W-=np.outer(mass,mass)/(T+S)
                err=max(abs(eig-np.linalg.eigvalsh(W)))
                checks.append(dict(**info,method="direct_integral",resolution=order,max_error=err))
                if order==32:
                    assert err<TOL
            for steps in [4,16,64]:
                obs=voltage_run(y,T,z,b,S,steps=steps)
                err=max(abs(obs["fraction"]-eig[-1]),obs["balance"],abs(obs["total"]-1))
                checks.append(dict(**info,method="circuit",resolution=steps,max_error=err))
                assert err<TOL
            if S is not None:
                assert abs(obs["area"])<TOL
            outcomes.append(dict(**info,min_axis=eig[0],maximum=eig[1],free_gap=free-eig[1],
                                 phase_x=z[0]*np.sqrt(eig[1]),phase_v=z[1]*np.sqrt(eig[1]),**obs))
            if (y,T)==(.4,1.):
                for port,scale in [("both",1.),("left",1.),("opposed",1.),("both",2.)]:
                    a=voltage_run(y,T,z,b,S,port,scale)
                    assert abs(a["stored"]-scale**2*eig[1]*{"both":1.,"left":.5,"opposed":0.}[port])<TOL
                    drives.append(dict(**info,port=port,scale=scale,**a))
                for time in np.linspace(0.,2.,401):
                    val=pulse(y,T,z,b,time) if time<=T else -b if S else 0.
                    shapes.append(dict(rule=name,t=time,u=val))
    save("source-loading",outcomes)
    save("source-checks",checks)
    save("source-port",drives)
    save("source-pulses",shapes)
    limits=[]
    y=.4
    for t in [.3,.1,.03,.01,.003,.001,.0003,.0001]:
        u,w=grid(32)
        K=h(y,t*u)*np.sqrt(w*t)
        for rule in ("free","by_T","by_2T"):
            B=K.copy()
            if rule!="free":
                if rule=="by_2T":
                    B=np.hstack((B,np.zeros_like(K)))
                v=np.sqrt(np.tile(w,B.shape[1]//len(w)))
                B-=np.outer(B@v,v)/(v@v)
            a,b=np.linalg.svd(B,compute_uv=False)**2
            target={"free":4*y*t,"by_T":y*(1+4*y*y)*t**3/3,"by_2T":2*y*t}[rule]
            limits.append(dict(T=t,rule=rule,maximum=a,second=b,leading_ratio=a/target))
    assert max(abs(r["leading_ratio"]-1) for r in limits[-3:])<.001
    save("source-short",limits)
    print("max fine errors",[(method,max(r["max_error"] for r in checks if r["method"]==method
                                             and r["resolution"]==n))
                                  for method,n in (("circuit",64),("step_svd",2048),("direct_integral",32))])


def spectrum():
    y=.4
    data=[]
    for w in np.unique(np.r_[np.geomspace(.01,100,241),1.]):
        den=1-w*w-2j*y*w
        a=-4j*y*w/den-1
        direct=-np.eye(2,dtype=complex)
        for j in (0,1):
            vin=np.eye(2)[j]
            # Independent boundary calculation by solving for flux, voltage and currents.
            M=np.array([[1j*w,1.,0.,0.],[1.,-1j*w,-1.,-1.],
                        [0.,y,1.,0.],[0.,y,0.,1.]])
            x=np.linalg.solve(M,np.r_[0.,0.,2*y*vin])
            direct[:,j]+=x[1]
        eig=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
        err=np.max(abs(eig@direct@eig-np.diag([a,-1])))
        assert err<TOL and np.max(abs(direct.conj().T@direct-np.eye(2)))<TOL
        broken=direct-np.eye(2)
        data.append(dict(omega=w,reflection=abs(direct[0,0])**2,transmission=abs(direct[0,1])**2,
                         even_real=a.real,even_imag=a.imag,max_error=err,
                         broken_power=np.linalg.norm(broken[:,0])**2))
    assert max(row["broken_power"] for row in data)>3
    save("source-scatter",data)



def precision_loss(y,t):
    import mpmath as mp
    with mp.workdps(60):
        y,t=mp.mpf(float(y)),mp.mpf(float(t))
        A=mp.matrix([[0,1],[-1,-2*y]])
        M=mp.expm(t*A)
        b=A**-1*(M-mp.eye(2))*mp.matrix([0,2*mp.sqrt(y)])
        G=mp.eye(2)-M*M.T
        return float(mp.eigsy(G,eigvals_only=True)[1]-mp.eigsy(G-b*b.T/t,eigvals_only=True)[1])


def exception_check():
    rows=[]
    for y in (.1,.4,.65,1.,1.5):
        times=[.2,.8,1.8,3.]
        if y<1:
            half=np.pi/np.sqrt(1-y*y)
            times.extend(half*ratio for ratio in [.999,1.,1.001,2.])
        for t in times:
            x,w=grid(64)
            K=h(y,t*x)
            G=t*(K*w)@K.T
            b=t*K@w
            eig=np.linalg.eigvalsh(G)
            constrained=np.linalg.eigvalsh(G-np.outer(b,b)/t)
            d=np.sqrt(1-y*y+0j)
            lag=np.exp(-y*t)*t*np.sinc(t*d/np.pi).real
            a=y*lag
            actual=np.linalg.det(np.column_stack([b,G@b]))
            predicted=4*y*2*a*lag*(1-2*a-np.exp(-2*y*t))
            tied=abs(lag)<1e-12
            assert abs(actual-predicted)<1e-10
            loss=eig[1]-constrained[1]
            high=precision_loss(y,t)
            assert abs(loss-high)<1e-10 and (abs(high)<1e-10 if tied else high>0)

            rows.append(dict(Y=y,T=t,tied=int(tied),gap=eig[1]-eig[0],
                             loss=loss,loss_60digits=high,determinant=actual,comparison=predicted))
    save("source-exceptions",rows)


if __name__=="__main__":
    spectrum()
    study()
    exception_check()
