"""Separate vacuum-state certification from amplifier identification."""
from math import pi,sqrt,hypot,atan2,sin,asin,exp,log,ceil
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from common import save


def interval(s,N,A,B):
    d=hypot(1,s)
    eps=abs(d*B-s*np.conj(A))**2
    eps+=(d*sqrt(max(0,N-abs(B)**2))+s*sqrt(max(0,N+1-abs(A)**2)))**2
    t=asin(sqrt(1-1/d))
    dt=asin(sqrt(min(1,eps)))
    return eps,sin(max(0,t-dt))**2,sin(min(pi/2,t+dt))**2


def check_states():
    controls,mesh=[],[]
    for s in [.24,.12,0]:
        d=hypot(1,s)
        r=np.arcsinh(s)
        for size in [4,8,12,20,36,64]:
            a=np.diag(np.sqrt(np.arange(1,size)),1)
            ad=a.T
            U=expm(.5*r*(ad@ad-a@a))
            v=U[:,0]
            gain=U.T@a@U
            mesh.append(dict(s=s,dim=size,number=np.linalg.norm(a@v)**2,
                             lit=1-v[0]**2,direct=gain[0,1],reverse=gain[1,0]))
        assert abs(v[0]**2-1/d)+abs(gain[0,1]-d)+abs(gain[1,0]-s)<1e-9
        diag=np.ones(size)
        diag[2:]=-1
        for name,tran in [('ideal',[U]),('hidden_phase',[U*diag]),
                          ('rotated',[np.exp(.18j*np.arange(size))[:,None]*U]),
                          ('real_noise',[expm(t*(ad-a))@U for t in [.02,-.02]]),
                          ('imag_noise',[expm(1j*t*(ad+a))@U for t in [.02,-.02]])]:
            def avg(f):
                return sum(f(W) for W in tran)/len(tran)
            A=avg(lambda W:np.vdot(W[:,0],a@W[:,1]))
            B=avg(lambda W:np.vdot(W[:,1],a@W[:,0]))
            N=avg(lambda W:np.linalg.norm(a@W[:,0])**2)
            lit=avg(lambda W:1-abs(W[0,0])**2)
            infid=avg(lambda W:1-abs(v@W[:,0])**2)
            null=avg(lambda W:np.linalg.norm(a@U.T@W[:,0])**2)
            x=(np.eye(size)[:,0]+np.eye(size)[:,2])/sqrt(2)
            fail=avg(lambda W:1-abs(np.vdot(U@x,W@x))**2)
            bound,lo,hi=interval(s,N,A,B)
            assert infid<=null+1e-9 and null<=bound+1e-9 and lo-1e-9<=lit<=hi+1e-9
            controls.append(dict(s=s,model=name,Areal=A.real,Aimag=A.imag,Breal=B.real,Bimag=B.imag,
                                 number=N,lit=lit,lo=lo,hi=hi,infidelity=infid,undone=null,
                                 bound=bound,superposition_fail=fail))
    save("minimum-data",controls)
    save("minimum-mesh",mesh)


def ladder(M,k):
    # Output is indexed by (photon level, environment flag). No dense high-energy matrices.
    delta=2/(M-1)
    col,row,vals=[],[],[]
    def add(j,m,flag,value):
        col.append(j)
        row.append(4*m+flag)
        vals.append(value)
    add(0,0,0,sqrt(1-delta))
    add(0,1,1,sqrt(delta))
    add(1,1,0,sqrt(1-delta)/(1+delta))
    add(1,2,1,sqrt(2*delta)/(1+delta))
    add(1,M,2,sqrt(delta/(1+delta)))
    angle=0.
    for n in range(2,k+1):
        if n>2:
            angle+=atan2(sqrt(M-1),sqrt(n))
        add(n,M+n-1,2,np.cos(angle))
        add(n,M+n-1,3,np.sin(angle))
    shape=(4*(M+k+1),k+1)
    V=coo_matrix((vals,(row,col)),shape=shape)
    def shift(up):
        level=V.row//4
        sel=(level>0) | up
        diff=4 if up else -4
        return coo_matrix((V.data[sel]*np.sqrt(level[sel]+int(up)),
                          (V.row[sel]+diff,V.col[sel])),shape=shape)
    # Form inner products using only occupied joint basis rows.
    L,R=shift(False),shift(True)
    idx=np.unique(np.concatenate([V.row,L.row,R.row]))
    def compress(x):
        return coo_matrix((x.data,(np.searchsorted(idx,x.row),x.col)),shape=(len(idx),k+1)).toarray()
    return compress(V),compress(L),compress(R),idx//4


def controls():
    s=.24
    d=hypot(1,s)
    data,field=[],[]
    for M in [9,33,129,513,2049,8193,32769,131073,524289,2097153]:
        k=36
        V,L,R,level=ladder(M,k)
        G=V.T@L
        gram_err=abs(V.T@V-np.eye(k+1)).max()
        field_err=abs(G-np.diag(np.sqrt(np.arange(1,k+1)),1)).max()
        assert max(gram_err,field_err)<1e-9
        mu=np.sum(L*L,axis=0)
        N=np.linalg.norm(d*L[:,0]+s*R[:,0])**2
        b,lo,hi=interval(s,N,d,s)
        assert abs(mu[0]-2/(M-1))<1e-10 and abs(N-s*s-(1+2*s*s)*mu[0])<1e-9
        data.append(dict(M=M,gram_error=gram_err,field_error=field_err,empty_mean=mu[0],
                         one_mean=mu[1],two_mean=mu[2],two_fail=1-np.sum(V[level==2,2]**2),
                         squeezed_mean=N,excess=N-s*s,infidelity=mu[0],
                         upper=b,lit=1-(1-mu[0])/d,lo=lo,hi=hi))
        for z in [.3j,1+.5j]:
            for cut in [4,8,16,24,36]:
                w=np.zeros(k+1,complex)
                w[0]=1.
                for j in range(1,cut+1):
                    w[j]=w[j-1]*z/sqrt(j)
                w/=np.linalg.norm(w)
                actual=np.vdot(V@w,(d*L+s*R)@w)
                target=d*z+s*z.conjugate()
                field.append(dict(M=M,re=z.real,im=z.imag,cut=cut,measured_re=actual.real,
                                  measured_im=actual.imag,error=abs(actual-target),
                                  undo_mean=np.linalg.norm(L@w)**2))
            assert abs(actual-target)<1e-9
    save("minimum-ladder",data)
    save("minimum-field",field)


def primary():
    s=.24
    p=1-1/hypot(1,s)
    q=s*s
    margin=(q-p)/2-.002
    n=ceil(log(100)/(2*margin*margin))
    save("minimum-test",[dict(s=s,ideal=p,single=q,threshold=(p+q)/2,launches=n,
                               bias=.002,risk=exp(-2*n*margin*margin))])


if __name__=="__main__":
    check_states()
    controls()
    primary()
