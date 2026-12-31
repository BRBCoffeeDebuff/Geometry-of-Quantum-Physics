"""Check asymmetric penalties against both mixer propagation and compression."""
import numpy as np
from scipy.linalg import eigvalsh
from splitbit import sector,output,read
from common import save

rng=np.random.default_rng(55608)
rows=[]
r=1/np.sqrt(2)


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def price(eta):
    z=np.sqrt((1-eta/2)/(2-eta/2))
    return (1+z)/(1-z)


def put(case,index,eta,A,B,C,F,other=""):
    # Here A and B are marginal click rates. C is the coincidence probability.
    p=price(eta)
    score=(A-p*B)/eta
    full=(A-B-r*(A+B-C))/(eta*(1-r))
    if case not in ("bypass","trials"):
        assert max(score,full)<=F+1e-8
    rows.append(dict(case=case,index=index,efficiency=eta,bright=A,dark=B,both=C,
                     fidelity=F,marginal=score,whole=full,lambda_dark=p,extra=other))
    return score,full


def block(S,k,eta):
    # Use the number-space matrix exponential from 56G rather than the certificate.
    V=S[:,:2]
    j=np.arange(k+1)
    p=1-(1-eta)**j
    H=V.T@(p[::-1,None]*V)
    D=V.T@(p[:,None]*V)
    C=V.T@((p*p[::-1])[:,None]*V)
    h=1-(1-eta)**k
    near(H+D-C,h*np.eye(2))
    near(H-D,eta*np.sqrt(k)*(1-eta/2)**(k-1)*np.array([[0,1],[1,0]]))
    ratio=eigvalsh(H,D)[-1]
    full=np.linalg.eigvalsh(H-D)[-1]/h
    assert ratio<=price(eta)+1e-8 and full<=r+1e-8
    if k==2:
        near([ratio,full],[price(eta),r])
    z=np.sqrt(eta)*np.array([1.,1.])/np.sqrt(2*eta)
    put("block",k,eta,z@H@z,z@D@z,z@C@z,0.,ratio)


def test_channel(tag,i,eta,a,b):
    p,z=read(output(a,b),eta)
    F=np.linalg.norm(a[0]+b[1])**2/4
    return put(tag,i,eta,p[1]+p[3],p[2]+p[3],p[3],F,p[1]-p[2])


def main():
    grid=[.0001,.01,.05,.2,.5,2-np.sqrt(2),.8,.95,1.]
    for k in [*range(2,26),35,51,89,120]:
        S=sector(k)
        for eta in grid:
            block(S,k,eta)
    for eta in grid:
        for i in range(16):
            v=rng.normal(size=(24,2))+1j*rng.normal(size=(24,2))
            a,b=np.linalg.qr(v)[0].T.reshape(2,8,3)
            test_channel("random",i,eta,a,b)
        for f in [0.,.5,.92,1.]:
            for tag,y in [("tight_marginal",np.sqrt((1-eta/2)/(1-eta/4))),
                          ("tight_whole",1.)]:
                a,b=np.zeros((2,3,3))
                a[0,0]=b[1,0]=np.sqrt(f)
                a[1,1]=np.sqrt(1-f)
                b[2,1]=np.sqrt(1-f)*y
                b[0,2]=np.sqrt(1-f)*np.sqrt(max(0,1-y*y))
                x,z=test_channel(tag,f,eta,a,b)
                near(x if tag=="tight_marginal" else z,f)
        if eta<=.5:
            a,b=np.zeros((2,3,2))
            a[1,0]=1
            b[2,0]=1/(np.sqrt(2)*(1-eta/2))
            b[2,1]=np.sqrt(1-b[2,0]**2)
            test_channel("false",0,eta,a,b)
        # Input to the final mixer is unrestricted if the reference fails.
        # Two photons in the bright output then give a score above one.
        S=sector(2)
        x=S@(S[0].copy())
        near(abs(x)**2,[1,0,0])
        put("bypass",2,eta,1-(1-eta)**2,0.,0.,0.)
        N=1000000
        f=rng.binomial(N,eta)/N
        rad=(1+price(eta))*np.sqrt(np.log(200)/(2*N))/eta
        put("trials",N,eta,f,0.,0.,1.,rad)
    save("darkweight-data",rows)
    print(len(rows),price(.5),[a for a in rows if a["case"]=="false" and a["efficiency"]==.5])


if __name__=="__main__":
    main()
