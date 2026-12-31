"""39N. Retained scalar readings, noise and excess cost of an optical return."""
from math import log,pi,sqrt
import numpy as np
from scipy.linalg import helmert,eigh,solve,svd
from scipy.special import eval_legendre
from common import save


def parts(n):
    # Unit-norm cell basis, both axes measured away from the cut.
    d=np.arange(2*n+1,dtype=np.longdouble)/n
    f=d*d*(.5*np.log(np.where(d>0,d,1))-.75)/np.longdouble(pi)
    j=np.arange(n)
    a=j[:,None]-j[None,:]
    b=j[:,None]+j[None,:]
    self0=-n*(f[abs(a+1)]+f[abs(a-1)]-2*f[abs(a)])
    cross=n*(2*f[b+1]-f[b]-f[b+2])
    return np.asarray(self0,float),np.asarray(cross,float)


def modes(n,lam):
    U=helmert(n)
    K,C=parts(n)
    A=U@K@U.T+lam*np.eye(n-1)
    B=U@C@U.T
    d,V=eigh(A)
    L,s,R=svd((V.T@B)/np.sqrt(d[:,None]),full_matrices=False)
    inputs=R@U
    replies=-(L.T/np.sqrt(d))@V.T@U
    signs=np.where(inputs[:,0]>=0,1.,-1.)
    inputs*=signs[:,None]
    replies*=signs[:,None]*s[:,None]
    assert min(d)>lam and np.allclose(inputs[:4].sum(axis=1),0,atol=1e-12)
    return K,C,s,inputs,replies


def independent(n,lam,K,C):
    # Constrained stationarity on full samples with a multiplier for area.
    e=np.ones(n)/sqrt(n)
    saddle=np.block([[K+lam*np.eye(n),e[:,None]],[e[None,:],np.zeros((1,1))]])
    response=solve(saddle,np.vstack([-C,np.zeros(n)]),assume_a="sym")[:-1]
    P=np.eye(n)-np.outer(e,e)
    return response,eigh(-P@C.T@response@P,eigvals_only=True)[::-1]


def main():
    grid,checks,design,pulses,errors,rational=[],[],[],[],[],[]
    for lam in [.0625,.125,.25]:
        for n in [16,32,64,128,256,512]:
            K,C,s,inputs,replies=modes(n,lam)
            if n<=128:
                response,vals=independent(n,lam,K,C)
                err=max(abs(s**2-vals[:-1]))
                test=max(abs(replies[:4]-inputs[:4]@response.T).ravel())
                assert err<1e-8 and test<1e-8
                checks.append(dict(lam=lam,n=n,values=err,wave=test))
            rem=(2+1/(2*pi*pi*lam**2))/(pi*pi*lam*n*n)
            for k in [0,1,2,4]:
                grid.append(dict(lam=lam,n=n,k=k,lower=s[k]**2,remainder=rem,
                                 upper=s[k]**2+rem))
            if lam==.125 and n in (32,512):
                ints=np.rint(np.vstack([inputs[:2],replies[:2]])*10**9).astype(np.int64)
                ints[:,-1]=-ints[:,:-1].sum(axis=1)
                for j,row in enumerate(ints.T):
                    rational.append(dict(n=n,j=j,u1=row[0],u2=row[1],w1=row[2],w2=row[3]))
            if n==512:
                for m in range(8):
                    design.append(dict(lam=lam,mode=m+1,sigma=s[m],saving=s[m]**2,
                                       rms=np.linalg.norm(replies[m]),peak=sqrt(n)*max(abs(replies[m]))))
                if lam==.125:
                    for i in range(n):
                        pulses.append(dict(cell=i,start=i/n,end=(i+1)/n,
                                           f1=sqrt(n)*inputs[0,i],g1=sqrt(n)*replies[0,i],
                                           f2=sqrt(n)*inputs[1,i],g2=sqrt(n)*replies[1,i]))
                    for k in [1,2,4]:
                        for delta in [0.,.001,.01,.05,.1]:
                            # Triangle inequality permits correlated errors.
                            bound=(sqrt(s[k]**2+rem)+delta*np.linalg.norm(s[:k]))**2
                            errors.append(dict(k=k,per_reading=delta,upper=bound))
    for name,rows in [("data",design),("grid",grid),("check",checks),("pulse",pulses),("noise",errors)]:
        save("encode-"+name,rows)
    save("encode-rational",rational)
    from encode_cert import verify
    verify()
    hidden=[]
    lam=.125
    for m in [2,4,6,8,10,12]:
        # Integrate the continuum Legendre input against each return cell.
        # F(u) is the primitive of -log u/pi.
        for n in [32,128,512]:
            p,w=np.polynomial.legendre.leggauss(96)
            a=(p+3)/4
            wave=np.sqrt(2*(2*m+1))*eval_legendre(m,p)
            assert abs(w@wave)<1e-11 and abs(w@wave**2/4-1)<1e-10
            x=np.arange(n+1)[:,None]/n+a
            f=-x*(np.log(x)-1)/pi
            B=sqrt(n)*np.diff(f,axis=0)@(w*wave/4)
            K,_=parts(n)
            e=np.ones(n)/sqrt(n)
            M=np.block([[K+lam*np.eye(n),e[:,None]],[e[None,:],np.zeros((1,1))]])
            g=solve(M,np.r_[-B,0.],assume_a="sym")[:-1]
            upper=1.5*3.**(-m)/(sqrt(2)*pi*m*lam)
            assert np.linalg.norm(g)<upper
            hidden.append(dict(m=m,n=n,input_norm=1.,reply=np.linalg.norm(g),rigorous_upper=upper,
                               saving=-g@B))
    save("encode-hidden",hidden)


if __name__=="__main__":
    main()
