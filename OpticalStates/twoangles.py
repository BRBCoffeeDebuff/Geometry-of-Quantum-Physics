"""48Z. Explicit two-arrow construction for time-resolved two-particle laws."""
from itertools import product
from math import pi,sqrt
import numpy as np
from common import save

Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
# U sends the measured path axes X,-Y to Z,X.
H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
U=np.diag([1.,-1j])@H


def rotate(Q):
    return np.array([[np.trace(A@Q@B@Q.T)/2 for B in [Z,X]] for A in [Z,X]])


def arrows(R,r):
    if np.max(abs(R-np.diag(R.diagonal())))<1.e-14:
        # A mixture of definite paths has no equatorial correlations.
        yield R.trace().real,np.zeros(2),np.zeros(2)
        return
    V=np.kron(U,U)
    D=(V@R@V.conj().T).real
    val,vec=np.linalg.eigh(D)
    assert min(val)>-1.e-9
    for p,z in zip(val,vec.T):
        if p<=1.e-13:continue
        O,s,P=np.linalg.svd(z.reshape(2,2))
        for a,b in product(range(2),[1,-1]):
            v=r*np.array([(-1)**a,b*sqrt(2*s[0]*s[1])])
            yield p*s[a]**2/2,rotate(O)@v,rotate(P.T)@v


def state(m,l,rng):
    a=rng.normal(size=(m*l,m*l))+1j*rng.normal(size=(m*l,m*l))
    a=a+a.T
    return (a/np.linalg.norm(a)).reshape(m,l,m,l)


def conditional(psi,t,u,d):
    m,l=psi.shape[:2]
    A=np.zeros((2,2,l,l),complex)
    for i,j in product(range(2),repeat=2):
        s,b=t-i*d,u-j*d
        if 0<=s<m and 0<=b<m:A[i,j]=psi[s,:,b,:]/2
    a=A.reshape((4,-1))
    return a@a.conj().T


def row(m,t,d,phase,s,r):
    a=np.zeros((2,m),complex)
    if t<m:a[0,t]=.5
    if 0<=t-d<m:a[:,t-d]+=s*np.exp(1j*phase)*np.array([r,sqrt(1-r*r)])/2
    return a


def check(psi,d,r,phi,chi,wrong=False):
    m,l=psi.shape[:2]
    err=peak=total=0.
    for t,u in product(range(m+d),repeat=2):
        R=conditional(psi,t,u,d)
        tags=list(arrows(R,r))
        mass=R.trace().real
        assert abs(sum(p for p,_,_ in tags)-mass)<1.e-9
        for p,x,y in tags:
            if p>1.e-12:peak=max(peak,np.linalg.norm(x),np.linalg.norm(y))
        orient=-1 if wrong else 1
        e=np.array([np.cos(phi),orient*np.sin(phi)])
        f=np.array([np.cos(chi),orient*np.sin(chi)])
        for a,b in product([1,-1],repeat=2):
            geom=sum(p*(1+a*e@x)*(1+b*f@y)/4 for p,x,y in tags)
            A=row(m,t,d,phi,a,r)
            B=row(m,u,d,chi,b,r)
            full=np.einsum('ij,jklm,nl->iknm',A,psi,B)
            pr=np.vdot(full,full).real
            err=max(err,abs(geom-pr))
            total+=pr
    return err,peak,total


def main():
    rng=np.random.default_rng(4826)
    answers=[]
    for i in range(6):
        if i<3:
            m,l,d=[(2,1,1),(3,2,1),(5,3,2)][i]
            z=state(m,l,rng)
        else:
            m,l,d=2,2,1
            z=np.zeros((m,l,m,l),complex)
            z[0,0,0,0]=1/sqrt(2)
            z[1,int(i==4),1,int(i==4)]=np.exp(1j*.41*(i==5))/sqrt(2)
        for r in [.50,.65,1/sqrt(2),.75,.9]:
            for common in [True,False]:
                p,q=rng.uniform(0,2*pi,2)
                e,k,s=check(z,d,r,p,p if common else q)
                if i==0 and common and r==.5:
                    wrong,_,_=check(z,d,r,p,p,True)
                    assert wrong>.01
                    save('twoangles-sign',[dict(phase=p,reflected_error=wrong,corrected_error=e)])
                assert max(e,abs(s-1))<1.e-8
                if r<=1/sqrt(2):assert k<=1+1.e-8
                if i==4:assert k<1.e-10
                if i==3:assert abs(k-sqrt(2)*r)<1.e-8
                answers.append(dict(case=i,labels=l,d=d,overlap=r,common=int(common),
                                    error=e,total=s,max_length=k))
    save("twoangles-data",answers)
    rows=[]
    for r in np.linspace(.0,1,101):
        rows.append(dict(overlap=r,bell_length=sqrt(2)*r,affine_required=2*r,
                         incoherent=0.,score=.9**2/4*(r**2-.5)))
    save("twoangles-bounds",rows)
    rows=[]
    for r in [.5,.65,1/sqrt(2)]:
        for phi in [0,pi/2]:
            # Pure preparations on opposite sides, mixed equally.
            v=r*np.array([np.cos(phi),np.sin(phi)])
            rows.append(dict(r=r,angle=phi,mean_x=0.,mean_y=0.,second_x=v[0]**2,
                             second_y=v[1]**2))
    save("twoangles-mix",rows)


if __name__=="__main__":main()
