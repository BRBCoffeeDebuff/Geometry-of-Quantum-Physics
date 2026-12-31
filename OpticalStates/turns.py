"""39I. Integral, power and two independent boundary fillings."""
from itertools import product
from math import log, pi, ceil, sqrt, tanh
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.optimize import linprog
from common import save

B=np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def cost(mu):
    k=np.floor(mu)
    return float(np.sum(mu**2+(mu-k)*(1+k-mu)))


def minimum(mu,R):
    choices=np.array(list(product(range(-R,R+1),repeat=2)))
    cons=np.vstack((np.ones(len(choices)),choices.T))
    opt=linprog((choices**2).sum(axis=1),A_eq=cons,b_eq=np.r_[1.,mu],
                bounds=(0,1),method="highs")
    assert opt.success
    return opt.fun


def twist_energy(m,n,Y,w,beta,plane):
    """Direct grid minimization. Top circle clamped, inner circle free."""
    dx,dy=2*pi/n,Y/m
    angle=dx*np.arange(n)
    phase=w*angle+beta*np.sin(3*angle)
    top=np.exp(1j*phase) if plane else phase
    cells=np.arange((m+1)*n).reshape(m+1,n)
    # Discrete differential. The last angle edge in a row crosses the cut.
    start=np.r_[cells.ravel(),cells[:-1].ravel()]
    end=np.r_[np.roll(cells,-1,axis=1).ravel(),cells[1:].ravel()]
    jump=np.zeros(len(start))
    if not plane:
        jump[n-1:cells.size:n]=w*2*pi
    weights=np.full((m+1,n),dy/dx)
    weights[[0,-1]]*=.5
    weight=np.r_[weights.ravel(),np.full(n*m,dx/dy)]
    e=np.arange(len(start))
    incidence=sparse.coo_matrix((np.r_[-np.ones(e.size),np.ones(e.size)],
                                  (np.r_[e,e],np.r_[start,end])),shape=(e.size,cells.size)).tocsr()
    A=incidence[:,n:]
    ATW=A.T@sparse.diags(weight)
    rhs=incidence[:,:n]@top+jump
    sol=spsolve((ATW@A).tocsc(),-ATW@rhs)
    grad=A@sol+rhs
    return float(weight@abs(grad)**2),max(abs(ATW@grad))


def main():
    rows=[]
    for a,b in [(1,0),(-1,0),(1,1),(2,-1),(3,4),(5,0),(12,0)]:
        for label,M in [("balanced",B),("three_four",np.array([[3.,4.],[4.,-3.]])/5)]:
            mu=M@np.array([a,b])
            value=cost(mu)
            R=ceil(max(abs(mu)))+1
            lp=minimum(mu,R)
            lp2=minimum(mu,2*R)
            assert max(abs(lp-value),abs(lp2-value))<1e-9
            rows.append(dict(mixer=label,a=a,b=b,x=mu[0],y=mu[1],energy=a*a+b*b,
                             minimum=value,extra=value-a*a-b*b,radius=R,lp=lp,expanded=lp2))
    save("turns-data",rows)
    # Integrate signed currents in L/tau units, time in periods.
    inputs=[("unit",1,0,0.,0.),("negative",-1,0,0.,0.),("pair",1,1,0.,0.),
            ("wave",0,0,1.,.6),("twisted",1,0,.8,.25)]
    wave=[]
    for name,a,b,c,d in inputs:
        for n in [16,64,256,1024]:
            t=(np.arange(n)+.5)/n
            f=np.array([a+c*np.cos(6*pi*t),b+d*np.sin(10*pi*t)])
            for label,g in [("linear",B@f),("ac_only",B@(f-f.mean(axis=1)[:,None])+f.mean(axis=1)[:,None])]:
                w=g.mean(axis=1)
                energy=(g**2).sum(axis=0).mean()
                assert abs(energy-(a*a+b*b+.5*(c*c+d*d)))<1e-11
                wave.append(dict(case=name,model=label,n=n,x=w[0],y=w[1],energy=energy,
                                 closure=max(abs(w-w.round())),score=w.sum()-energy,
                                 rms=np.sqrt(((g-B@f)**2).sum(axis=0).mean())))
    save("turns-wave",wave)
    # Grid minimization and the cylinder formulas. L=2*pi for these angular units.
    mesh=[]
    for mode,w,beta in [("circle",1,0.),("plane",1,0.),("wave",0,.4),("ripple",-1,.4)]:
        for Y in [.5,1.,2.,4.]:
            exact=(2*pi*abs(w)*tanh(abs(w)*Y) if mode=="plane" else
                   2*pi*w*w*Y+3*pi*beta**2*tanh(3*Y))
            for n in [32,64,128]:
                m=int(n*Y/4)
                e,err=twist_energy(m,n,Y,w,beta,mode=="plane")
                assert err<1e-10
                mesh.append(dict(mode=mode,w=w,beta=beta,Y=Y,core=np.exp(-Y),angles=n,layers=m,
                                 exact=exact,grid=e,abs_error=abs(e-exact),residual=err))
    save("turns-grid",mesh)
    designs=[]
    for name,weights in [
        ("linear",[(1,1/sqrt(2),1/sqrt(2))]),
        ("one_winner",[(.5,1,0),(.5,0,1)]),
        ("unbiased",[(sqrt(2)-1,1,1),(1-1/sqrt(2),1,0),(1-1/sqrt(2),0,1)]),
        ("frozen",[(1,1,0)]),
        ("attenuate_25pct",[(1,.75/sqrt(2),.75/sqrt(2))])]:
        q,x,y=np.array(weights).T
        area=q@(x+y)
        energy=q@(x*x+y*y)
        z=q@np.clip(x+y-x*x-y*y,0.,.5)
        designs.append(dict(case=name,mean1=q@x,mean2=q@y,total_area=area,power=energy,
                            raw=area-energy,clipped=z))
    # Both compact outputs finish a turn by accelerating in the final tenth.
    for stop in [.9,1.]:
        u=1/sqrt(2)
        v=(1-.9*u)/.1
        x=.9*u+(stop-.9)*v
        energy=2*(.9*u*u+(stop-.9)*v*v)
        designs.append(dict(case="truncated" if stop<1 else "complete",mean1=x,mean2=x,
                             total_area=2*x,power=energy,raw=2*x-energy,
                             clipped=np.clip(2*x-energy,0.,.5)))
    save("turns-controls",designs)
    target=sqrt(2)-1
    margin=target/2-.03
    N=ceil(.5**2*log(200)/(2*margin**2))
    save("turns-test",[dict(bound=0,linear=target,bias=.03,cut=target/2,margin=margin,N=N,
                           risk=2*np.exp(-2*N*margin**2/.5**2))])


if __name__=="__main__":
    main()
