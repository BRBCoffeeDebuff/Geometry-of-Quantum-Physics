"""48X. Approximate one incoming photon without an intensity ceiling."""
from math import comb,ceil,log
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from darkmode import delay,count
from common import save

DEN=10**7


def pairs(N):
    return [(a,n-a) for n in range(N+1) for a in range(n//2+1)]


def target(N):
    return np.array([float(a+b==1) for a,b in pairs(N)])


def generating(hi,step,N):
    grid=[(t,j) for t in range(10,hi+1,step) for j in range(5,16,step)]
    u,v=np.array(grid).T
    x=1-u*(20+v)/800
    y=1-u*(20-v)/800
    a,b=np.array(pairs(N)).T[:,:,None]
    A=(x**a*y**b+x**b*y**a)/2.
    B=np.c_[A,-A]
    c=target(N)
    opt=linprog(np.ones(B.shape[1]),A_ub=np.r_[B,-B],b_ub=np.r_[.02+c,.02-c],
                options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
    row=dict(tmax=hi/40,step=step,n=N,status=opt.status,norm='',error='',tail='')
    weights=[]
    if opt.success:
        v=np.rint(DEN*(opt.x[:len(grid)]-opt.x[len(grid):])).astype(int)
        w=[(t,j,int(g)) for (t,j),g in zip(grid,v) if g]
        weights=[dict(t=t/40,rho=j/20,coef=g/DEN) for t,j,g in w]
        if hi==36 and N==24:
            H=[(800-t*(20+j),800-t*(20-j),g) for t,j,g in w]
            R=max(max(abs(x),abs(y)) for x,y,g in H)
            size=sum(abs(g) for x,y,g in H)
            K=24
            while size*R**(K+1)*100>DEN*800**(K+1):K+=1
            err=F(0)
            for a,b in pairs(K):
                val=sum(g*(x**a*y**b+x**b*y**a) for x,y,g in H)
                err=max(err,abs(F(val,2*DEN*800**(a+b))-int(a+b==1)))
            row.update(error=float(err),tail=float(F(size*R**(K+1),DEN*800**(K+1))))
            assert err<F(21,1000)
        row.update(norm=opt.fun)
    return row,weights


@lru_cache(None)
def bern(n,h,J):
    return [comb(n,i)*h**i*(400-h)**(n-i) for i in range(min(n,J)+1)]


def counts(a,b,j,J):
    left=bern(a,9*(20+j),J)
    right=bern(b,9*(20-j),J)
    return [sum(left[i]*right[k-i] for i in range(max(0,k-b),min(k,a)+1))
            for k in range(J+1)]


def design(settings,J,N):
    A=[]
    for a,b in pairs(N):
        row=[]
        for j in settings:
            row.extend([(u+v)/(2*400**(a+b)) for u,v in
                        zip(counts(a,b,j,J),counts(b,a,j,J))])
        A.append(row)
    d=len(settings)
    n=d*(J+1)
    B=np.c_[A,np.zeros((len(A),d))]
    I=np.eye(n)
    U=np.repeat(np.eye(d),J+1,axis=0)
    opt=linprog(np.r_[np.zeros(n),np.ones(d)],A_ub=np.vstack([B,-B,np.c_[I,-U],np.c_[-I,-U]]),
                b_ub=np.r_[.02+target(N),.02-target(N),np.zeros(2*n)],
                bounds=[(None,None)]*n+[(0,None)]*d,
                options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
    row=dict(settings=len(settings),last=J,N=N,status=opt.status,norm='',error='',peak='',tail='')
    if not opt.success:return row,None,[]
    scores={j:[round(float(x)*DEN) for x in coeff] for j,coeff in
            zip(settings,opt.x[:n].reshape(d,-1)) if max(abs(coeff))>1.e-7}
    S=sum(max(map(abs,v)) for v in scores.values())
    # Exact tail above K from stochastic dominance by a binomial with the least detection rate.
    K=N
    h=9*(20-max(scores))
    while True:
        tail=F(S*sum(bern(K+1,h,J)),DEN*400**(K+1))
        if tail<F(1,100):break
        K+=1
    # Recompute all probabilities by integer multiplication one photon at a time.
    profile=[]
    level={j:[[1]+[0]*J] for j in scores}
    for n in range(K+1):
        val=[0]*(n+1)
        for j,w in scores.items():
            last=level[j]
            if n>0:
                line=[]
                for a in range(n+1):
                    h=9*(20+j) if a else 9*(20-j)
                    vec=last[max(0,a-1)]
                    line.append([(400-h)*r+h*t for r,t in zip(vec,[0]+vec)])
                level[j]=line
            for a,vec in enumerate(level[j]):
                val[a]+=sum(v*t for v,t in zip(w,vec))
        den=2*DEN*400**n
        top=max(abs(x+y-den*int(n==1)) for x,y in zip(val,reversed(val)))
        err=F(top,den)
        profile.append(dict(n=n,error=float(err)))
    peak=max(profile,key=lambda r:r['error'])
    row.update(norm=S/DEN,error=peak['error'],peak=peak['n'],tail=float(tail))
    return row,scores,profile


def verify(score):
    rng=np.random.default_rng(4824)
    rows=[]
    for j in score:
        rho=j/20
        p=(1+np.sqrt(1-rho*rho))/2
        H=delay(np.zeros(3))
        E=np.eye(4,3)/2
        q=count(np.sqrt(.9)*(np.sqrt(2*p)*E+np.sqrt(2*(1-p))*(H-E)))
        marker=count(np.sqrt(.9)*np.vstack((E+rho*(H-E),np.sqrt(1-rho*rho)*(H-E))))
        assert np.max(abs(marker-q))<1.e-8
        for m in [3,7,12]:
            R=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            z=R+R.T
            z/=np.linalg.norm(z)
            A0=delay(np.zeros(m))
            e=np.eye(m+1,m)/2
            U=np.sqrt(.9)*(np.sqrt(2*p)*e+np.sqrt(2*(1-p))*(A0-e))
            direct=np.linalg.norm(U@z@U.T)**2
            f=np.sqrt(2/(m+1))*np.sin(np.pi*np.outer(np.arange(1,m+1),np.arange(1,m+1))/(m+1))
            t=.45*(1+rho*np.cos(np.pi*np.arange(1,m+1)/(m+1)))
            pred=np.sum(abs(f.T@z@f)**2*np.outer(t,t))
            assert abs(direct-pred)<1.e-8
            rows.append(dict(m=m,rho=rho,direct=direct,predicted=pred))
    save("nocap-check",rows)


def main():
    g=[]
    for h,s,N in [(18,2,8),(18,2,24),(18,2,50),(18,1,24),(36,2,8),(36,2,24),(36,2,50),(36,1,24)]:
        row,w=generating(h,s,N)
        if (h,s,N)==(36,2,24):save("nocap-generator",w)
        g.append(row)
    save("nocap-rates",g)
    rows=[];best=None
    for d,settings in [(1,[5]),(2,[5,15]),(3,[5,10,15]),(6,list(range(5,16,2)))]:
        for J in [4,8,12]:
            row,z,profile=design(settings,J,42)
            rows.append(row)
            if d==6 and J==12:
                assert row["error"]>.021
                save('nocap-failed',profile)
                failed=[]
                for m in [8,32,128]:
                    v=np.cos(np.pi/(m+1))
                    value=sum(coeff/DEN*comb(68,k)*p**k*(1-p)**(68-k)/2
                              for r,w in z.items() for k,coeff in enumerate(w)
                              for p in [.45*(1+r*v/20),.45*(1-r*v/20)])
                    assert abs(value)>.021
                    failed.append(dict(M=m,n=68,bias=value))
                save('nocap-bright',failed)
            if z and row["error"]<.021 and (not best or row["norm"]<best[0]["norm"]):
                best=row,z,profile
    save("nocap-data",rows)
    assert best is not None
    row,z,profile=best
    assert row["error"]<.0201 and row["tail"]<.0201
    save('nocap-profile',profile)
    save("nocap-score",[dict(rho=j/20,k=k,numerator=v,denominator=DEN,
                           weight=max(map(abs,w))/DEN) for j,w in z.items() for k,v in enumerate(w)])
    verify(z)
    S=row['norm']
    margin=.05-.021-.0001*S
    N=ceil(2*S**2*log(200)/margin**2) if margin>0 else ''
    save("nocap-test",[dict(norm=S,margin=margin,trials=N,overflow_zero=0,
                            clipped_bright=sum(w[-1] for w in z.values())/DEN)])


if __name__=="__main__":main()
