"""45T. Random source schedules. Check analytic bounds against finite mixture programs."""
import numpy as np
from scipy.stats import poisson
from scipy.optimize import linprog,root
from scipy.spatial import ConvexHull
from math import exp
from common import save
from pulsebudget_exact import run as proof


def pt(t,i):
    j=np.array([i,3])
    f,h=(poisson.sf(j-1,u) for u in (t,t/2))
    fp,hp=(poisson.pmf(j-1,u) for u in (t,t/2))
    return f.mean(),np.prod(h),fp.mean(),.5*(hp@h[::-1])


def fit(i):
    def system(v):
        x,y,B,A=v
        r,c,dr,dc=pt(x,i)
        s,h,ds,dh=pt(y,3)
        return [A*dr-dc-B,A*ds-dh-B,A*(r-s)-c+h-B*(x-y),
                (r*(y-3.8)+s*(3.8-x))/(y-x)-.8 if i else A-1]
    sol=root(system,[3.7,4.35,.047,1.22] if i else [2.1,4.2,.0388,1.],tol=1.e-12)
    assert max(abs(z) for z in system(sol.x))<1.e-10
    x,y,B,A=sol.x
    r,c,*_=pt(x,i)
    s,h,*_=pt(y,3)
    w=(3.8-x)/(y-x)
    return dict(low=i,x=x,y=y,weight=w,a=A,b=B,base=A*r-c-B*x,
                r=(1-w)*r+w*s,both=(1-w)*c+w*h)


def grid(step,means):
    # For fixed intensity only hull vertices can improve a linear mixture optimum.
    # No supporting slope or candidate pair is used to build the grid.
    x=np.arange(0,16+step*.5,step)
    i,j=np.triu_indices(16)
    f,h=[poisson.sf(np.arange(-1,15),u[:,None]) for u in (x,x/2)]
    R=(f[:,i]+f[:,j])*.5
    C=h[:,i]*h[:,j]
    pts=[]
    for n,m in enumerate(x):
        z=np.column_stack((R[n],C[n]))
        ind=ConvexHull(z).vertices if n else np.arange(len(z))
        pts.extend((m,*z[k]) for k in ind)
    mu,r,c=np.asarray(pts).T
    rows=[]
    for m in means:
        def lp(cost,Z,y):
            result=linprog(cost,A_ub=mu[None,:],b_ub=[m],A_eq=Z,b_eq=y,method="highs",
                           options={"dual_feasibility_tolerance":1.e-10,
                                    "primal_feasibility_tolerance":1.e-10})
            assert result.success
            return result.fun
        z=np.ones(len(r))
        light=lp(c,[z,r],[1.,.8])
        score=-lp(c-r,[z],[1.])
        if m==3.8:
            assert light>=.152342194-1.e-9 and score<=.651477213
        rows.append(dict(step=step,m=m,minimum=light,score=score))
    return rows


def records(v):
    ans=[]
    for x in (1.,.5,0.):
        z=np.zeros(4)
        for m,i,weight in [(v["x"],v["low"],1-v["weight"]),(v["y"],3,v["weight"])]:
            for j,k in ((i,3),(3,i)):
                l,r=poisson.sf(j-1,m*x),poisson.sf(k-1,m*(1-x))
                z+=weight*.5*np.array([(1-l)*(1-r),l*(1-r),(1-l)*r,l*r])
        assert abs(sum(z)-1)<1.e-10
        ans.append(dict(low=v["low"],x=x,blank=z[0],left=z[1],right=z[2],both=z[3]))
    return ans


def run():
    save("pulsebudget-proofcells",proof())
    fitted=[fit(i) for i in (0,2)]
    save("pulsebudget-data",fitted)
    save("pulsebudget-record",sum([records(v) for v in fitted],[]))
    rows=[]
    for step in (.2,.1,.05,.025,.01,.005,.002):
        rows+=grid(step,[1.,3.,3.8,10.] if step==.05 else [3.8])
    save("pulsebudget-grid",rows)
    risks=[]
    for n in (700,750,800,850):
        size=exp(-2*n*(.7255-.653-.004)**2/1.5)
        miss=exp(-2*n*(.79827-.004-.7255)**2/1.5)
        risks.append(dict(n=n,total=3*n,cut=.7255,size=size,miss=miss))
    save("pulsebudget-test",risks)
    rows=[]
    for m in (3.8,5.,10.,20.,50.,100.,200.):
        k=int(np.ceil(.75*m))
        r,c=poisson.sf(k-1,m),poisson.sf(k-1,m/2)**2
        w=3.8/m
        rows.append(dict(high=m,probability=w,threshold=k,r=.5*(1-w)+w*r,both=w*c,
                         no_budget_r=r,no_budget_both=c))
    save("pulsebudget-flash",rows)


if __name__=="__main__":
    run()
