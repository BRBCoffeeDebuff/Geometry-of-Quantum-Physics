"""45Z. Gaussian histories versus the three returns of a reciprocal binary filter."""
from math import exp,log,sqrt,pi,cos
import numpy as np
from scipy.optimize import differential_evolution
from scipy.stats import poisson
from common import save

weight=27/16
s0=8/(27+sqrt(665))
pairs=((0,1),(0,2),(1,2))


def cap(c):
    return 1+weight*c if c<=16/81 else 2*c**.25


def check():
    rows=[]
    for p in (0.,.02,.25,.5,.7,.99,1.):
        for s in (0.,.04,s0,.2,2-sqrt(3),1/3,.61,.999,1.):
            if s==0 and p in (0.,1.):
                continue
            q=1-p
            d=p+s*s*q
            e=q+s*s*p
            pred=np.array([(p+s*q)**2/d,(q+s*p)**2/e,s*s/d/e])
            x=np.sqrt([p,q])
            a=np.diag([1.,sqrt(s)])
            b=np.diag([sqrt(s),1.])
            prim=[x,a@a@x,b@b@x]
            direct=np.array([(prim[i]@prim[j])**2/(prim[i]@prim[i])/(prim[j]@prim[j])
                             for i,j in pairs])
            v=np.outer(x,x).flatten()
            w=[v]
            for H in (a,b):
                T=np.kron(H,H)
                z=T@T@v
                w.append(z/(z[0]+z[3]))
            K=np.array([w[i]@w[j] for i,j in pairs])
            err=max(abs(direct-pred).max(),abs(K-pred).max())
            assert err<1.e-10
            A,B,C=pred
            if p==.5 and 0<s<1:
                assert A+B>cap(C)
            rows.append(dict(p=p,s=s,right_mass=d,left_mass=e,A=A,B=B,C=C,
                     excess=A+B-cap(C),weighted=A+B-weight*C,ordinary=A+B-C,error=err))
    save("threewaves-data",rows)


def opt():
    out=[]
    for i,lam in enumerate((.5,.7,1.,1.45,weight,1.8,2.4)):
        def gaussian(u):
            a,b=u
            return exp(-a*a)+exp(-b*b)-lam*exp(-(a+b)**2)
        def quantum(u):
            a,b=u
            return cos(a)**2+cos(b)**2-lam*cos(a+b)**2
        for name,fun,domain,target in [
                ("wave",gaussian,6.,max(1.,1.5*(2*lam)**(-1/3))),
                ("path",quantum,pi/2,1+1/(4*lam))]:
            for resolution in (12,32):
                rng=np.random.default_rng(45260+i+resolution)
                sol=differential_evolution(lambda u:-fun(u),[(0,domain)]*2,
                         tol=1.e-12,atol=1.e-14,popsize=resolution,rng=rng)
                val=-sol.fun
                out.append(dict(kind=name,weight=lam,resolution=resolution,
                        first=sol.x[0],second=sol.x[1],value=val,target=target,error=val-target))
                assert val<target+1.e-9
    save("threewaves-opt",out)


def coherent():
    z=sqrt(log(1.5))
    rows=[]
    for label,w in [("tangent",(0.,z,-z)),("asymmetric",(1.2,.9,2.8)),
                    ("distant",(0.,0.,6.)),("two_axes",(0j,.8+.4j,-.3+1.7j))]:
        for n in (8,32,64,128):
            def series(alpha):
                v=[exp(-abs(alpha)**2/2)]
                for k in range(1,n+1):
                    v.append(v[-1]*alpha/sqrt(k))
                return np.array(v)
            states=[series(a) for a in w]
            A,B,C=[abs(np.vdot(states[i],states[j]))**2 for i,j in pairs]
            exact=np.array([exp(-abs(w[i]-w[j])**2) for i,j in pairs])
            err=max(abs(exact-[A,B,C]))
            tail=max(poisson.sf(n,abs(a)**2) for a in w)
            rows.append(dict(case=label,cut=n,A=A,B=B,C=C,weighted=A+B-weight*C,
                             error=err,tail=tail))
            if n==128:
                assert err<1.e-10 and A+B<=cap(C)+1.e-10
    save("threewaves-number",rows)
    rng=np.random.default_rng(4526)
    rows=[]
    for n in (1,2,5,17):
        best=-np.inf
        for _ in range(500):
            x=rng.normal(size=(n,3,4))*rng.uniform(.01,1.5,size=(n,1,1))
            probs=rng.dirichlet(np.ones(n))
            A,B,C=[probs@np.exp(-np.sum((x[:,i]-x[:,j])**2,axis=1)) for i,j in pairs]
            best=max(best,A+B-cap(C))
        assert best<=1.e-10
        rows.append(dict(labels=n,draws=500,max_excess=best))
    save("threewaves-mix",rows)


def published():
    # Giordani et al., Phys. Rev. Research 3, 023031, preprint Table I (rounded).
    rows=[]
    for name,A,B,C,u,v,w in [("S1",.648,.630,.140,.014,.010,.020),
                    ("S2",.830,.624,.381,.008,.012,.012),
                    ("S3",.828,.409,.167,.009,.021,.019),
                    ("S4",.827,.701,.527,.011,.014,.013)]:
        rows.append(dict(case=name,A=A,B=B,C=C,errA=u,errB=v,errC=w,
                         weighted=A+B-weight*C,excess=A+B-cap(C),
                         adverse_box=A-u+B-v-weight*(C+w)))
    save("threewaves-prior",rows)


def decision():
    # Common efficiency interval. Raw return per herald. Bias is per pair.
    null=.91+.002*(2+weight)
    ref=.89*(1+4/27)-.002*(2+weight)
    cut=.965
    out=[]
    for n in (3200,4000,4500,5000,5500,6000):
        out.append(dict(n=n,total=3*n,null=null,reference=ref,cut=cut,
             risk=exp(-2*n*(cut-null)**2/(2+weight**2)),
             miss=exp(-2*n*(ref-cut)**2/(2+weight**2))))
    save("threewaves-test",out)


if __name__=="__main__":
    check()
    opt()
    coherent()
    published()
    decision()
