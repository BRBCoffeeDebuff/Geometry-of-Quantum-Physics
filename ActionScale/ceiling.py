"""Finite-action comparison chains. No fitted data, no stochastic trials."""
from math import pi,sqrt,exp
import numpy as np
from scipy.optimize import minimize
from blind import spectral_cost
from common import save


def modes(k,step=.025,limit=9):
    # Pair the two halves of the real field's spectrum in logarithmic time.
    w=(np.arange(round(limit/step))+.5)*step
    amp=np.exp(-2*(w-k)**2)+np.exp(-2*(w+k)**2)
    z=amp*sqrt(step/(sqrt(pi)*(1+exp(-4*k*k))))
    return w,z,np.tanh(pi*w),1/np.cosh(pi*w)


def quadratic(lam,z,a,m,feasible=False):
    # Penalty for exceeding the action budget at each comparison.
    p=np.ones_like(z)
    coeff=[]
    for L in lam[::-1]:
        d=L+p*m*m
        coeff.append(a*m*p/d)
        p=L+a*a*p*L/d
    lower=(z*z)@p-sum(lam)
    loads=[]
    states=[z]
    controls=[]
    for f in coeff[::-1]:
        u=f*z
        if feasible:
            scale=sqrt(max(0.,1-z@z))
            mag=np.linalg.norm(u)
            if mag>scale:
                u=u*(scale/mag)
        controls.append(u)
        loads.append(z@z+u@u)
        z=a*z-m*u
        states.append(z)
    return lower,np.asarray(loads),states,controls


def solution(n,z,a,m,guess=None):
    if n==0:
        return z@z,z@z,np.empty(0),[z],[],np.empty(0)
    def obj(lam):
        low,loads,*_=quadratic(lam,z,a,m)
        return -low,1-loads
    ini=.01*np.ones(n) if guess is None else np.r_[guess,guess[-1]]
    res=minimize(obj,ini,method="L-BFGS-B",jac=True,bounds=[(1e-15,1.)]*n,
            options=dict(ftol=2.e-15,gtol=2.e-10,maxiter=500,maxls=60,maxcor=15))
    low,loads,x,u=quadratic(res.x,z,a,m,True)
    high=x[-1]@x[-1]
    assert max(loads)<1+1.e-12 and low<=high+1.e-12
    return max(0.,low),high,loads,x,u,res.x


def scan(k,step=.025,limit=9):
    w,z,a,m=modes(k,step,limit)
    guess=None
    paths=[]
    tables=[]
    best=z@z
    for n in range(51):
        if n>=2 and .01*n>=best-1.e-11:
            break
        item=solution(n,z,a,m,guess)
        low,high,loads,x,u,prices=item
        if n>0:
            guess=prices
        paths.append(item)
        best=min(best,.01*n+high)
        tables.append(dict(k=k,n=n,terminal_low=low,terminal_high=high,gap=high-low,
                maximum_load=max(loads,default=z@z),min_price=min(prices,default=0.)))
    # Restriction to two test projections from 33I.
    delta2=((z*m)@(z*m))/(z@z)
    defect=.5*(delta2+sqrt(delta2*(4-3*delta2)))
    data=[]
    for eps in (.1,.05,.02,.01):
        lower=min(n*eps+path[0] for n,path in enumerate(paths))
        upper,n=min((n*eps+path[1],n) for n,path in enumerate(paths))
        direct=min(z@z,eps+paths[1][1])
        feasible=(z@z)*min(1.,eps/defect)
        data.append(dict(k=k,epsilon=eps,past=z@z,steps=n,terminal=paths[n][1],
                    lower=lower,upper=upper,envelope_gap=upper-lower,one_step=direct,
                    test_pair=feasible,test_defect=defect,
                    full_cancel_load=.5*spectral_cost(k),mesh=step,limit=limit))
        assert feasible<=upper+1e-7
    return data,tables,paths



def direct(n,z,a,m):
    # Solve for all intermediate pasts. No backward recursion or prices.
    # The unique future needed between each pair is inferred by division.
    def decode(X):
        past=np.vstack([z,X.reshape(n,-1)])
        future=(a*past[:-1]-past[1:])/m
        return 1-np.sum(past[:-1]**2+future**2,axis=1)
    initial=np.array([z*a**i for i in range(1,n+1)]).ravel()
    res=minimize(lambda X:X[-len(z):]@X[-len(z):],initial,method="SLSQP",
                 constraints=[dict(type="ineq",fun=decode)],options=dict(maxiter=800,ftol=1e-12))
    assert res.success and min(decode(res.x))>-1e-7
    return res.fun


def checks():
    rows=[]
    for n in (1,2,3):
        for angle in (.04,.24,.6):
            z=np.array([sqrt(.5)])
            low,high,*_=solution(n,z,np.cos([angle]),np.sin([angle]))
            exact=max(0.,np.cos(min(pi/2,pi/4+n*angle)))**2
            rows.append(dict(method="single_angle",parameter=angle,n=n,
                             independent=exact,solver=high,error=abs(high-exact)))
        for k in (.5,1.25):
            w,z,a,m=modes(k,.3,1.8)
            low,high,*_=solution(n,z,a,m)
            ans=direct(n,z,a,m)
            rows.append(dict(method="direct_slsqp",parameter=k,n=n,
                             independent=ans,solver=high,error=abs(high-ans)))
    assert max(d["error"] for d in rows)<1.e-5
    save("ceiling-check",rows)


def bracket(paths):
    # Monotone symbol bounds for the primary comparison, using exact bin masses.
    from scipy.special import erfc
    out=[]
    k=.5
    for step in (.01,.001,.0001,.00001,.000002):
        w=np.arange(round(4/step)+1)*step
        r=exp(-4*k*k)
        tail=(erfc(2*(w-k))+erfc(2*(w+k))+2*r*erfc(2*w))/(4*(1+r))
        z=np.sqrt(np.maximum(0.,tail[:-1]-tail[1:]))
        a=np.tanh(pi*w)
        m=1/np.cosh(pi*w)
        for n in (1,2):
            lam=paths[n][-1]
            low=quadratic(lam,z,a[:-1],m[:-1])[0]
            # Treat the unrepresented tail as uncancellable. Reserve its action.
            reserve=tail[-1]
            sub=z/sqrt(1-reserve)
            hi=quadratic(lam,sub,a[1:],m[1:],True)[2][-1]
            upper=(1-reserve)*(hi@hi)+reserve
            out.append(dict(step=step,n=n,terminal_lower=low,terminal_upper=upper,
                            tail=reserve,gap=upper-low))
    assert all(0.<=d["gap"]<1e-5 for d in out[-2:])
    save("ceiling-bracket",out)


def design(paths):
    w,z,a,m=modes(.5)
    _,_,_,x,u,prices=paths[2]
    # Leave action margin by scaling the future coordinates. Recompute the
    # actual output after each turn. No postselection.
    rows=[]
    bins=[]
    for factor in (1.,.96):
        current=z
        for j,future in enumerate(u):
            h=factor*future
            y=a*current-m*h
            past=current@current
            rest=y@y
            for i in range(len(w)):
                bins.append(dict(scale=factor,j=j,w=w[i],past=current[i],future=h[i],next=y[i]))
            rows.append(dict(scale=factor,j=j,price=prices[j],past=past,future=h@h,
                        total=past+h@h,after=rest,drop=past-rest,
                        measured_threshold=.054,worst_observed=past-rest-.004))
            current=y
    assert max(r["total"] for r in rows if r["scale"]<1)<.99
    save("ceiling-design",rows)
    save("ceiling-path",bins)


def main():
    checks()
    all_data=[]
    log=[]
    grid=[]
    for k in (0.,.5,1.,1.25,2.,3.):
        data,tables,paths=scan(k)
        all_data.extend(data)
        log.extend(tables)
        if k==.5:
            bracket(paths)
            design(paths)
        for step,limit in ((.1,9),(.05,9),(.025,5),(.0125,9)):
            other,_,_=scan(k,step,limit)
            for ref,r in zip(data,other):
                error=abs(ref["upper"]-r["upper"])
                grid.append(dict(k=k,epsilon=r["epsilon"],mesh=step,limit=limit,
                        upper=r["upper"],lower=r["lower"],diff=error,steps=r["steps"]))
                if step==.0125:
                    assert error<1e-5
    assert max(d["envelope_gap"] for d in all_data)<1e-5
    save("ceiling-data",all_data)
    save("ceiling-scan",log)
    save("ceiling-grid",grid)


if __name__=="__main__":
    main()
