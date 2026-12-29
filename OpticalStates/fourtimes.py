"""42G. Entire repeated-row images, invisible rank-three pairs and a split readout."""
from math import pi,log,ceil,exp,sqrt
import numpy as np
from itertools import combinations
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from spread import gl
from twopoles import detector
from common import save

H=.4
K=np.arange(1.,5.)
S=np.sqrt(K**2+H**2/3)
PAIRS=list(combinations(range(4),2))
SIGNS=np.array([1.,-1.,1.])
NORM=np.array([np.hypot(S[i],S[j])/sqrt(2) for i,j in PAIRS])
W=NORM[:3]*NORM[::-1][:3]
W/=W.sum()
# Six symmetric coefficient matrices in the orthonormal basis f_i, f_i'/s_i.
M=np.zeros((6,8,8))
for h,(i,j) in enumerate(PAIRS):
    M[h,4+i,j]=M[h,j,4+i]=S[i]/(2*NORM[h])
    M[h,4+j,i]=M[h,i,4+j]=-S[j]/(2*NORM[h])


def matrices(signs=SIGNS):
    L=np.eye(6)[:,:3]
    R=np.eye(6)[:,::-1][:,:3]*signs
    return np.stack([((L+q*R)*W)@(L+q*R).T/2 for q in (1.,-1.)])


RHO=matrices()
MARG=np.einsum("tij,iab,jcb->tac",RHO,M,M,optimize=True)


def spectral(p,n):
    # Normalized top hats, in a frame rotating at carrier frequency 10.
    p=np.atleast_2d(p)
    x,w=gl(n)
    u=(K[:,None,None]*np.array([[[1.],[-1.]]])+H*x).reshape(4,-1)
    v=np.tile(w,2)*sqrt(H)/2
    t,a,b=p.T[:,:,None,None]
    z=1j*np.sqrt(b/pi)*np.exp(-1j*t*u)*v/(u-a+1j*b)
    return np.concatenate((z.sum(axis=2),(z*(-1j*u)).sum(axis=2)/S),axis=1)


def incoming(t):
    v=H*t
    sinc=np.sinc(v/pi)
    ds=H*((v*np.cos(v)-np.sin(v))/v**2 if abs(v)>1.e-4 else -v/3+v**3/30)
    c=np.cos(K*t)
    return sqrt(2*H/pi)*np.r_[c*sinc,(c*ds-K*np.sin(K*t)*sinc)/S]


def causal(p,tol):
    t,a,b=p
    def rhs(u,Y):
        return -(b+1j*a)*Y+sqrt(2*b)*incoming(u)
    sol=solve_ivp(rhs,(t-27/b,t),np.zeros(8,complex),method="DOP853",rtol=tol,atol=.01*tol)
    assert sol.success
    return sol.y[:,-1]


def columns(r,s):
    return np.einsum("...a,iab,...b->...i",r,M,s,optimize=True)


def joint(r,s,rho=RHO):
    z=columns(r,s)
    return np.einsum("...i,tij,...j->...t",z,rho,z.conj(),optimize=True).real


def occ(r):
    mean=2*np.einsum("...a,tab,...b->...t",r,MARG,r.conj(),optimize=True).real
    two=joint(r,r)
    return np.stack((1-mean+two,mean-2*two,two),axis=-1)


def design(r,s):
    z=columns(r,s)
    m=z[:,:,None]*z[:,None,:].conj()
    C=np.column_stack([m[:,i,i].real for i in range(6)]+[
        f(m[:,i,j])*sqrt(2) for i,j in combinations(range(6),2) for f in (np.real,np.imag)])
    return np.linalg.svd(C,compute_uv=False)


def checks(rng):
    I=np.eye(6)
    assert np.max(abs(M.reshape(6,-1)@M.reshape(6,-1).T-I))<1.e-12
    assert np.linalg.norm(RHO[0]@RHO[1])<1.e-12
    assert np.max(abs(MARG[0]-MARG[1]))<1.e-12
    rec=[]
    for label,m in [("plus",RHO[0]),("minus",RHO[1]),("difference",RHO[0]-RHO[1])]:
        d=np.linalg.eigvalsh(m)
        rec.append(dict(matrix=label,trace=np.trace(m),**{"e"+str(i+1):x for i,x in enumerate(d)}))
    save("fourtimes-states",rec)
    rows=[]
    for n in [48,256,2048]:
        P=rng.uniform([-5,-5,.25],[6,5,2.5],size=(2*n,3))
        r,s=np.split(spectral(P,32),2)
        p=occ(r)
        assert np.min(p)>-1.e-10 and np.max(abs(p.sum(axis=2)-1))<1.e-10
        err=np.max(abs(p[:,0]-p[:,1]))
        altered=joint(r,r,matrices(np.ones(3)))
        assert err<1.e-10 and np.max(abs(altered[:,0]-altered[:,1]))>1.e-6
        for label,z in [("same",r),("independent",s)]:
            a=design(r,z)
            D=joint(r,z)
            rows.append(dict(n=n,setting=label,gap=np.max(abs(D[:,0]-D[:,1])),
                     occ_error=err,wrong_sign=np.max(abs(altered[:,0]-altered[:,1])),
                     first=a[0],penultimate=a[-2],last=a[-1],rank=sum(a>1.e-10*a[0])))
    save("fourtimes-rank",rows)
    assert rows[-1]["rank"]==36 and rows[-2]["rank"]==35


def endpoint_check():
    # Reconstruct the six endpoint integrals directly from the time waves.
    # The formula for the hidden matrix does not drive the integration.
    times=np.array([-.78,-.24,.43,1.3])
    rec=[]
    for n in (4,12,32,64):
        x,w=gl(n)
        rows=[]
        for i,j in PAIRS:
            t,u=times[i],times[j]
            points=.5*(t+u+(t-u)*x)
            v=np.stack([incoming(v) for v in points])
            rows.append(.5*(t-u)*w@columns(v,v[::-1]))
        B=np.stack(rows)
        Q=B@(RHO[0]-RHO[1])@B.T
        eig=np.linalg.eigvalsh(Q)
        mask=np.fliplr(np.eye(6,dtype=bool))
        rec.append(dict(nodes=n,common=np.max(abs(Q[~mask])),
                        complementary_min=np.min(abs(Q[mask])),complementary_max=np.max(abs(Q[mask])),
                        negative=sum(eig<-1.e-10),positive=sum(eig>1.e-10)))
    assert rec[-1]["common"]<1.e-12 and min(rec[-1]["negative"],rec[-1]["positive"])==3
    save("fourtimes-endpoints",rec)


def search(rng):
    ranges=[(-5,6),(-5,5),(.25,2.5)]*2
    starts=[]
    logs=[]
    for n in (256,2048,8192):
        p=rng.uniform([-5,-5,.25],[6,5,2.5],size=(n,2,3))
        r,s=np.split(spectral(p.transpose(1,0,2).reshape(-1,3),32),2)
        u=joint(r,s)
        delta=.5*abs(u[:,0]-u[:,1])
        for i in np.argsort(delta)[-3:]:
            starts.append(p[i].ravel())
        logs.append(dict(stage="random",n=n,gap=max(delta)))
    def gap(x):
        a,b=spectral(x.reshape(2,3),24)
        d=joint(a,b)
        return .5*(d[0]-d[1])
    best=0.
    for x in starts:
        sign=np.sign(gap(x))
        sol=minimize(lambda v:-sign*gap(v),x,method="L-BFGS-B",bounds=ranges,
                     options=dict(ftol=1.e-13,gtol=1.e-10))
        logs.append(dict(stage="refined",n=sol.nfev,gap=abs(gap(sol.x))))
        if abs(gap(sol.x))>best:
            best=abs(gap(sol.x))
            picked=sol.x
    save("fourtimes-search",logs)
    return np.round(picked.reshape(2,3),3)


def compare(p):
    z=spectral(p,96)
    save("fourtimes-settings",[dict(arm=i+1,time=t,offset=a,decay=b) for i,(t,a,b) in enumerate(p)])
    rec=[]
    for n,tol in [(4,1.e-6),(12,1.e-8),(48,1.e-11)]:
        g=spectral(p,n)
        v=np.stack([causal(q,tol) for q in p])
        rec.append(dict(nodes=n,tolerance=tol,spectral=np.max(abs(z-g)),time=np.max(abs(z-v)),
                   residual=np.max(abs(joint(*z)-joint(*v)))))
    assert max(rec[-1][key] for key in ("spectral","time","residual"))<1.e-7
    save("fourtimes-grid",rec)
    t=np.linspace(-5,6,221)
    q=np.repeat(p[1:2],len(t),axis=0)
    q[:,0]=t
    y=spectral(q,48)
    common=joint(y,y)
    diff=.5*joint(z[0],y)
    save("fourtimes-data",[dict(time=u,same_plus=a,same_minus=b,split_plus=c,split_minus=d)
                           for u,(a,b),(c,d) in zip(t,common,diff)])
    return z


def decisions(z):
    # Local coherent filters. Two derivative modes at left and two
    # ordinary modes at right, with conjugate relative phases.
    a,b=np.zeros((2,8),complex)
    a[6:]=np.array([1,1j])/sqrt(2)
    b[:2]=np.array([1,-1j])/sqrt(2)
    rows=[]
    tests=[]
    d=.001
    for label,r,s in [("independent",*z),("same",z[0],z[0]),("coherent",a,b),("real",abs(a),abs(b))]:
        means=[]
        for i,name in enumerate(["plus","minus"]):
            def one(v,eta):
                m=np.vdot(v,MARG[i]@v).real
                return eta*m-eta**2*.25*joint(v,v)[i]
            l=one(r,.70)
            h=one(s,.60)
            split=.5*joint(r,s)[i]
            x=detector(l,h,.70*.60*split)
            expected=(1-d)**2*.70*.60*split
            assert min(x)>-1.e-12 and abs(sum(x)-1)<1.e-12
            assert abs(x[3]-d*(x[1]+x[2]+2*x[3])+d*d-expected)<1.e-12
            rows.append(dict(case=label,state=name,stored=split,p00=x[0],p10=x[1],p01=x[2],
                             p11=x[3],score=expected))
            means.append(expected)
        low,high=sorted(means)
        mid=(low+high)/2
        def kl(u,v):
            x=d+u/(1-d)
            y=d+v/(1-d)
            return x*log(x/y)+(1-x)*log((1-x)/(1-y))
        exponent=min(kl(mid,low+1.e-5),kl(mid,high-1.e-5)) if high-low>2.e-5 else 0.
        n=ceil(log(100)/exponent) if exponent else 0
        tests.append(dict(case=label,midpoint=mid,gap=high-low,n=n if n else "",
                          risk=exp(-n*exponent) if n else ""))
    save("fourtimes-clicks",rows)
    save("fourtimes-test",tests)


if __name__=="__main__":
    rng=np.random.default_rng(4206)
    checks(rng)
    endpoint_check()
    selected=search(rng)
    decisions(compare(selected))
