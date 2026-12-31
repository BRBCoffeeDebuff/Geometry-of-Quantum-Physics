"""Calibrate early reports and silent energy instead of a pointwise hazard."""
import numpy as np
from common import save

nu=.75
J=-np.expm1(-1.)


def certificate(eta,B,Q,level):
    early=Q(2.**(-level))
    answer=early
    for j in range(1,level+1):
        t=2.**(-j)
        P=Q(2*t)
        answer+=min(P-Q(t),6*np.sqrt(2)*(B*P)**(1/3)*(eta/t)**(1/6))
    return answer,early


def simulate(n,kind,res):
    u=2*np.pi*n
    a=.5 if kind=="hot" else 1/np.sqrt(n)
    c=np.sqrt(1-a*a)
    k=n**4
    eps={"fast":1.,"weak":1./n}.get(kind,0.)
    T=np.linspace(0,1,res*n+1)
    if eps:
        T=np.unique(np.r_[T,np.linspace(0,40/k,40*res+1)])
    e=np.exp(-1j*u*T)
    x=(1-e)/(1j*u)
    states=[]
    dens=[]
    stored=[]
    finals=[]
    for s in (1,-1):
        h=k if s==1 else 2*k
        psi=np.sqrt((1-eps)*np.exp(-T))*np.array([c-s*nu*a*x,a*e])
        z=np.sqrt(eps)*np.exp(-h*T/2)
        states.append(np.vstack((psi,z)))
        H=np.array([[nu/2,-.5j*s*nu],[.5j*s*nu,nu/2+u]])
        D=np.array([[1,s*nu],[s*nu,1]])
        stored.append(np.sum(psi.conj()*(H@psi),axis=0).real)
        dens.append(np.sum(psi.conj()*(D@psi),axis=0).real+h*z*z)
        finals.append(np.linalg.norm(states[-1][:,-1])**2)
    energy=np.trapezoid(np.mean(stored,axis=0),T)
    eta=np.trapezoid(np.sum(abs(states[0]-states[1])**2,axis=0),T)/4
    tv=np.trapezoid(abs(dens[0]-dens[1]),T)/4
    def Q(t):
        survival=np.exp(-t)*(1+2*(nu*a/u)**2*(1-np.cos(u*t)))
        fast=.5*(np.exp(-k*t)+np.exp(-2*k*t))
        return 1-(1-eps)*survival-eps*fast
    E=(1-eps)*J*(nu/2+u*a*a+nu**2*a*a*(nu+u)/(1+u*u))
    miss=(1-eps)*2*nu**2*a*a*J/(1+u*u)
    miss+=eps*(-np.expm1(-k)-.5*np.expm1(-2*k)+(4/3)*np.expm1(-1.5*k))/(4*k)
    B=1+E+Q(1)/2
    bound,early=certificate(miss,B,Q,8)
    fine,_=certificate(miss,B,Q,24)
    closure=max(abs(np.trapezoid(f,T)+surv-1) for f,surv in zip(dens,finals))
    identity=max(abs(np.mean(finals)+Q(1)-1),abs(dens[0][0]/2+dens[1][0]/2
                 -((1-eps)+1.5*eps*k))/max(1.,eps*k))
    assert identity<1.e-8 and min(bound,fine)+.002>=tv
    return dict(n=n,kind=kind,res=res,rate0=(1-eps)+1.5*eps*k,
                eta=miss,eta_grid=eta,energy=E,energy_grid=energy,
                TV=tv,early=early,bound8=bound,bound24=fine,
                announced=Q(1),identity=identity,closure=closure)


R=[simulate(n,k,res) for n in (4,8,16,32,64,128,256) for k in ("base","weak","fast","hot")
   for res in (32,128,512)]
save("silentbudget-data",R)
print(len(R),max(r["identity"] for r in R))
for res in (32,128,512):
    d=[r for r in R if r["res"]==res]
    print(res,max(abs(r["energy"]-r["energy_grid"]) for r in d),
          max(abs(r["eta_grid"]/r["eta"]-1) for r in d),max(r["closure"] for r in d))
# Evaluate certificates from exact integrals only, without a fine grid.
extra=[]
for j in (4,8,12,16,20,24,28,32,36,40):
    n=2**j
    u=2*np.pi*n
    a=1/np.sqrt(n)
    E=J*(nu/2+u*a*a+nu**2*a*a*(nu+u)/(1+u*u))
    eta=2*nu**2*a*a*J/(1+u*u)
    def counts(t):
        return -np.expm1(-t)-np.exp(-t)*2*(nu*a/u)**2*(1-np.cos(u*t))
    row=dict(n=n,energy=E,eta=eta,TV_leading=2*nu*J*a*np.sqrt(1-a*a)/np.pi)
    for level in (4,8,16,32):
        row["bound"+str(level)]=certificate(eta,1+E+J/2,counts,level)[0]
    extra.append(row)
save("silentbudget-scale",extra)
print(extra[5])
