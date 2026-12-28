"""Independent constrained optimization and phase-sensitive voltage replay."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.special import roots_legendre, roots_hermitenorm, j0
from regions import save
from photon import optimum, g

Y=.4


def circuit(w):
    # Input v1=v2=1/sqrt(2Y), solving the port equations on every Fourier bin.
    line=[]
    for a in w:
        matrix=[[1j*a,1.,0.,0.],[1.,-1j*a,-1.,-1.],
                [0.,Y,1.,0.],[0.,Y,0.,1.]]
        q,v,_,_=np.linalg.solve(matrix,[0.,0.,np.sqrt(2*Y),np.sqrt(2*Y)])
        line.append([q,v])
    return np.array(line).T/np.sqrt(4*np.pi)


def trial(width,n):
    # Log bins, optimize a real magnitude for each after aligning both response rows.
    t=(np.arange(n)+.5)*(2*width/n)-width
    w=np.exp(t)
    dt=2*width/n
    B=circuit(w)*np.sqrt(w*dt)
    # Column phases all alignable after rotating row two. Triangle inequality.
    r=w/(1+w)
    M=abs(B)*np.sqrt(r)
    # x's carry the sum of photon weight and energy in each bin.
    # Unit norm constraints on each, mean energy one.
    def score(x):
        a=M@x
        return -(a@a),-2*(a@M)
    def constraint(x):
        return [x@x-2,(r*x)@x-1]
    def jac(x):
        return 2*np.stack([x,r*x])
    v=np.exp(-t*t/2)
    v*=np.sqrt(2)/np.linalg.norm(v)
    out=minimize(score,v,jac=True,method="SLSQP",
                 constraints={"type":"eq","fun":constraint,"jac":jac},
                 options={"ftol":2e-13,"maxiter":400})
    assert out.success,out.message
    x=out.x
    phase=np.exp(-1j*np.angle(B[0]))
    actual=np.linalg.norm(B@(x*np.sqrt(r)*phase))**2
    err=max(abs(v) for v in constraint(x))
    assert abs(actual+out.fun)<1e-10 and err<1e-10
    return dict(log_range=width,bins=n,step=dt,fraction=actual,iterations=out.nit,residual=err)


def replay(n,span,write=False):
    # Restrict the continuum-optimal target to [.1,10], normalizing the energy again.
    f,s,v,scale=optimum(Y,1.)
    x,dw=roots_legendre(n)
    w=5.05+4.95*x
    dw*=4.95
    amp=g(Y,w,s,v,scale)
    amp/=np.sqrt(dw@abs(amp)**2)
    energy=1/(dw@(abs(amp)**2/w))
    expected=np.linalg.norm(circuit(w)@(dw*amp))**2
    def derivative(t,x):
        u=(amp*dw)@np.exp(-1j*w*t)/np.sqrt(np.pi)
        q,V,p,W=x
        # Two unit-energy classical pulses 90 degrees apart.
        return (V,-q-2*Y*V+2*np.sqrt(2*Y)*u.real,
                W,-p-2*Y*W+2*np.sqrt(2*Y)*u.imag)
    def record(sol):
        q,V,p,W=sol
        return .5*(q*q+V*V),.5*(p*p+W*W)
    solution=solve_ivp(derivative,(-span,10.),np.zeros(4),rtol=1.e-11,atol=1.e-13,
                       method="DOP853",max_step=.05,dense_output=True)
    assert solution.success
    a,b=record(solution.sol(0.))
    if write:
        data=[]
        for t in np.linspace(-10.,10.,401):
            v1,v2=record(solution.sol(t))
            flux=((amp*dw)@np.exp(-1j*w*t))/np.sqrt(2*np.pi)
            data.append(dict(t=t,phase0=v1,phase90=v2,single=(v1+v2)/2,
                             incident=abs(flux)**2))
        save("photon-trace",data)
    return dict(nodes=n,past=span,mean_energy=energy,phase0=a,phase90=b,
                average=(a+b)/2,fraction=expected,error=abs((a+b)/2-expected))


def readout():
    records=[]
    for eta in (0.,.8,1.):
        for name,p in [("one",(0.,1.,0.)),("poisson",None),("contaminated",(.02,.96,.02))]:
            k=2.
            u=eta*k*k
            chi=np.exp(-k*k/2)*(j0(2*np.sqrt(u)) if p is None else
                  p[0]+p[1]*(1-u)+p[2]*(1-2*u+u*u/2))
            # Independent direct integration over vacuum noise and the actual quadrature.
            x,w=roots_hermitenorm(72)
            w=w/np.sqrt(2*np.pi)
            if p is None:
                shift=2*np.sqrt(eta)*np.cos(np.arange(96)*2*np.pi/96)
                a=x[:,None]+shift
                obs=w@np.cos(k*a).mean(axis=1)
                variance=w@(a*a).mean(axis=1)
            else:
                pdf=w*(p[0]+p[1]*x*x+p[2]*(x*x-1)**2/2)
                a=np.sqrt(eta)*x[:,None]+np.sqrt(1-eta)*x
                obs=pdf@np.cos(k*a)@w
                variance=pdf@(a*a)@w
            assert abs(obs-chi)<1e-12 and abs(variance-(1+2*eta))<1e-12
            records.append(dict(eta=eta,input=name,score=chi,integrated=obs,variance=variance))
    save("photon-meter",records)


def run():
    data=[]
    best=optimum(.4,1.)[0]
    for width,n in [(3,60),(6,120),(9,180),(12,240),(14,140),(14,224),(14,280)]:
        res=trial(width,n)
        res["absolute_error"]=abs(res["fraction"]-best)
        data.append(res)
    assert data[-1]["absolute_error"]<1e-5
    save("photon-independent",data)
    checks=[replay(n,span,n==512 and span==60.) for n,span in
            ((96,25.),(192,25.),(384,25.),(384,12.),(384,45.),(512,60.))]
    assert checks[-1]["error"]<1.e-8 and abs(checks[-1]["phase0"]-checks[-1]["phase90"])>.01
    save("photon-replay",checks)
    readout()
    print(data[-1],checks[-1])


if __name__=="__main__":
    run()
