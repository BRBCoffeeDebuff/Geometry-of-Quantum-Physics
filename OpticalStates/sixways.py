"""49A. Six preparations, two costs and a timing measurement."""
from itertools import combinations, product, permutations
from math import sqrt, pi, ceil, log, exp
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from common import save

angle=2*pi*np.arange(3)/3
A=np.column_stack((np.cos(angle),np.sin(angle)))
root=sqrt(3)
P=np.array([[0,0,1/root],[0,1/3,2/3],[1/4,0,3/4],[.5,0,root/2],[1,1,1.]])


def exact(m, v):
    # Gauss-Jordan over the rationals. Skip singular active sets.
    rows=[[F(int(x)) for x in r]+[F(y)] for r,y in zip(m,v)]
    for j in range(len(rows)):
        k=next((k for k in range(j,len(rows)) if rows[k][j]),None)
        if k is None:return
        rows[k],rows[j]=rows[j],rows[k]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(len(rows)):
            if i!=j:rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return tuple(row[-1] for row in rows)


def vertices():
    q,d=np.split(np.eye(6,dtype=int),2)
    C=np.vstack([q-d,q+d,q[0]-q[1],q[1]-q[2],d.sum(0)])
    seen=set()
    for ids in combinations(range(9),5):
        z=exact([q.sum(0),*C[list(ids)]],[3,0,0,0,0,0])
        if z is None or min(C@np.array(z,dtype=object))<0 or z in seen:continue
        seen.add(z)
        v=z[3:]
        r2=(3*sum(x*x for x in v)-sum(v)**2)/18
        yield z,(z[0]-z[2])/3,sum(v)/3,r2


def check_orbit(z):
    q,t=np.array(z[:3],float),np.array(z[3:],float)
    V=[]
    laws=[]
    for perm,h in product(permutations(range(3)),[1,-1]):
        v=t[list(perm)]*h
        w=v@A
        V.append(w/np.linalg.norm(w) if np.linalg.norm(w)>1.e-10 else np.zeros(2))
        laws.append(np.concatenate([q[list(perm)]+v,q[list(perm)]-v])/12)
    mu=np.array(laws).T
    assert min(mu.ravel())>=0 and max(abs(mu.sum(1)-1))<1.e-10
    m=(mu[:3]+mu[3:])/2
    a=sum(abs(m[i]-m[j]).sum() for i,j in combinations(range(3),2))/6
    b=abs((mu[:3]-mu[3:]).sum(0)).sum()/6
    r=np.linalg.norm(t@A)/3
    gap=np.max(abs(mu@V-r*np.vstack([A,-A])))
    assert gap<1.e-10
    return a,b,r,gap


def bound(a,b):
    # Five supporting planes of the monotone envelope.
    return min(1/root+(3-4/root)*a+(2-root)*b,
               (3-root)/2+(2*root-3)*a+(3*root-5)*b/2,
               2/3+(root-4/3)*a,root-1+(2-root)*a,
               root/2+(1-root/2)*b)


def independent(a,b,n):
    # Direct optimization over six normalized source probability laws on
    # a regular n-gon of arrows. No vertex or symmetry data enter this LP.
    e=2*pi*np.arange(n)/n
    V=np.column_stack([np.cos(e),np.sin(e)])
    T=np.vstack([A,-A])
    c=np.r_[-(T@V.T).ravel()/6,np.zeros(4*n)]
    eq=np.zeros((6,10*n))
    for i in range(6):eq[i,i*n:(i+1)*n]=1
    C=[];D=[]
    for k,(i,j) in enumerate([*combinations(range(3),2),(0,0)]):
        for l,g in product(range(n),[-1,1]):
            w=np.zeros(10*n)
            if k<3:
                w[np.array([i,3+i])*n+l]=g/2
                w[np.array([j,3+j])*n+l]=-g/2
            else:
                w[l:3*n:n]=g/3
                w[3*n+l:6*n:n]=-g/3
            w[(6+k)*n+l]=-1
            C.append(w);D.append(0)
    for l,r,t in [(6,9,6*a),(9,10,2*b)]:
        w=np.zeros(10*n)
        w[l*n:r*n]=1
        C.append(w);D.append(t)
    out=linprog(c,A_ub=np.array(C),b_ub=D,A_eq=eq,b_eq=np.ones(6),method='highs')
    assert out.success
    return -out.fun


def optics():
    # Times 0,1. Plus and minus exit fields, fresh path marker on the delayed arm.
    # The delayed wave from time 0 meets the undelayed wave from time 1.
    r=.65;eff=.90
    rows=[]
    for j,h in product(range(3),[1,-1]):
        psi=np.array([1,h*np.exp(1j*angle[j])])/sqrt(2)
        for l,ph in enumerate([*angle,.124,1.795,4.003]):
            e=np.array([np.cos(ph),np.sin(ph)])
            pr=[]
            for t,s in product(range(3),[1,-1]):
                amp=np.zeros(2,complex)
                if t<2:amp[0]=psi[t]/2
                if t>0:amp+=s*np.exp(1j*ph)*np.array([r,sqrt(1-r*r)])*psi[t-1]/2
                val=eff*np.vdot(amp,amp).real
                formula=eff/8 if t!=1 else eff*(1+s*h*r*(e@A[j]))/4
                assert abs(val-formula)<1.e-8
                pr.append(val)
            assert abs(sum(pr)-eff)<1.e-8
            score=np.sign(h*(e@A[j]))*(pr[2]-pr[3])
            rows.append(dict(j=j,h=h,setting=l,phase=ph,early_plus=pr[0],early_minus=pr[1],
                             mid_plus=pr[2],mid_minus=pr[3],late_plus=pr[4],late_minus=pr[5],
                             empty=1-eff,score=score))
    save("sixways-optics",rows)
    f=np.mean([x["score"] for x in rows if x["setting"]<3])
    assert abs(f-eff*r/3)<1.e-10
    g=eff*bound(0,.10)/3
    margin=(f-g)/2-.001
    n=ceil(2*log(100)/margin**2)
    save("sixways-test",[dict(contrast=r,opposite=0,trine=.10,eff=eff,arrow=g,optical=f,
                             cut=(f+g)/2,margin=margin,N=n,risk=exp(-n*margin**2/2),
                             trine_required=(r-1/root)/(2-root))])


def main():
    rows=[]
    for z,a,b,r2 in sorted(vertices()):
        x,y,r,g=check_orbit(z)
        assert max(abs(x-float(a)),abs(y-float(b)),abs(r*r-float(r2)))<1.e-9
        rows.append(dict(q=" ".join(map(str,z[:3])),d=" ".join(map(str,z[3:])),
                         costA=str(a),costB=str(b),R2=str(r2),error=g))
    save("sixways-vertices",rows)
    checks=[]
    for a,b in [(0,0),(0,.10),(0,1/3),(0,1),(.25,0),(.5,0),(1,1),
                (.07,.11),(.31,.04),(.40,.60),(.8,.2),(.13,.35)]:
        res=linprog(-P[:,2],A_ub=P[:,:2].T,b_ub=[a,b],A_eq=np.ones((1,5)),b_eq=[1])
        assert res.success and abs(res.fun+bound(a,b))<1.e-8
        for n in [6,12,24,48]:
            r=independent(a,b,n)
            if n>=12:assert abs(r-bound(a,b))<1.e-8
            checks.append(dict(A=a,B=b,directions=n,bound=bound(a,b),direct=r,
                               difference=r-bound(a,b)))
    save("sixways-data",checks)
    rows=[]
    for x,y in product(np.linspace(0,1,51),repeat=2):
        rows.append(dict(A=x,B=y,limit=bound(x,y)))
    save("sixways-surface",rows)
    optics()


if __name__=="__main__":main()
