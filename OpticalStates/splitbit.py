"""Single-photon bypass and two threshold detectors."""
import numpy as np
from scipy.special import gammaln
from scipy.linalg import expm
from common import save

rng=np.random.default_rng(55607)
rows=[]


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def sector(k):
    # The k-fold symmetric rotation. Column j contains j photons in the bypass.
    a=np.sqrt(np.arange(1,k+1)*np.arange(k,0,-1))
    t=np.diag(a,-1)
    S=expm((t-t.T)*np.pi/4)
    S[:,1::2]*=-1
    near(S.T@S,np.eye(k+1))
    return S


def output(a,b):
    # Joint sector k is a sum of two input alternatives with the same total.
    near([np.vdot(a,b),np.vdot(a,a),np.vdot(b,b)],[0,1,1])
    d=len(a)
    out=[]
    for k in range(d+1):
        v=np.zeros((k+1,a.shape[1]),complex)
        if k<d:
            v[0]=b[k]
        if k>0:
            v[1]=a[k-1]
        out.append((abs(sector(k)@v)**2).sum(axis=1)/2)
    near(sum(map(sum,out)),1.)
    return out


def read(out,eta,dc=0.):
    p=np.zeros(4)
    z=0.
    for k,f in enumerate(out):
        j=np.arange(k+1)
        d=(1-dc)*(1-eta)**j
        b=d[::-1]
        p+=np.array([d*b,d*(1-b),b*(1-d),(1-b)*(1-d)])@f
        z+=np.sign(k-2*j)@f
    near(p.sum(),1.)
    return p,z


def put(tag,n,eta,p,z,F,ref):
    empty,bright,dark,both=p
    rows.append(dict(case=tag,index=n,eta=eta,neither=empty,bright_only=bright,
                     dark_only=dark,both=both,score=bright-dark,
                     number_sign=z,bell=F,comparison=ref))


def audit(a,b,tag,n,etas):
    out=output(a,b)
    h=np.real((a[:-1].conj()*b[1:]).sum(axis=1))
    j=np.arange(len(h))
    c=np.exp(gammaln(2*(j//2)+1)-2*gammaln(j//2+1)-(j//2)*np.log(4))
    r=np.where(j%2==0,np.sqrt(j+1),(j)/np.sqrt(j+1))*c
    F=np.linalg.norm(a[0]+b[1])**2/4
    for eta in etas:
        p,z=read(out,eta)
        pred=eta*h@(np.sqrt(j+1)*(1-eta/2)**j)
        near(p[1]-p[2],pred)
        near(z,h@r)
        R=np.sqrt(2)*(1-eta/2)
        if R<1:
            assert pred/eta<=R+(1-R)*F+1e-8
        put(tag,n,eta,p,z,F,pred)
    return out


def main():
    etas=[.2,.5,2-np.sqrt(2),.65,.8,.95,1.]
    for n in [*range(15),24,40,56]:
        a,b=np.zeros((2,n+2,1))
        a[n]=b[n+1]=1.
        out=audit(a,b,"pair",n,etas)
        if n==0:
            for eta in etas:
                p,z=read(out,eta,.002)
                near(p[1]-p[2],eta*(1-.002))
                put("dark_events",0,eta,p,z,1.,eta*(1-.002))
                f=np.exp(-eta)
                put("coherent",0,eta,[f,1-f,0.,0.],"","",1-f)
    for i in range(24):
        V=rng.normal(size=(27,2))+1j*rng.normal(size=(27,2))
        a,b=np.linalg.qr(V)[0].T.reshape(2,9,3)
        audit(a,b,"hidden",i,[.31,.74,1.])
    for x in np.linspace(0,1,21):
        a,b=np.zeros((2,3,2))
        a[0,0]=b[1,0]=np.sqrt(x)
        a[1,1]=b[2,1]=np.sqrt(1-x)
        audit(a,b,"mixture",x,[.5,.8,1.])
    for eta in [.25,.5,2-np.sqrt(2)]:
        s=min(1,1/(np.sqrt(2)*(1-eta/2)))
        a,b=np.zeros((2,3,2))
        a[1,0]=1
        b[2,0],b[2,1]=s,np.sqrt(1-s*s)
        out=audit(a,b,"false",0,[eta])
        p,z=read(out,eta)
        near(p[1]-p[2],eta)
    # The average of the two product-state inputs has only a half-weight
    # coherent one-photon sector. Calculate the count distribution directly.
    for m in [3,4,7]:
        out=[np.zeros(j+1) for j in range(3)]
        for phase in 2*np.pi*np.arange(m)/m:
            z=np.exp(1j*phase)
            for j,v in enumerate([[1],[z,z],[0,z*z,0]]):
                out[j]+=abs(sector(j)@v)**2/(4*m)
        p,z=read(out,1.)
        near([p[1]-p[2],z],[.5,.5])
        put("product",m,1.,p,z,1.,.5)
    # Bypass abuse. Both branches replaced by the correct bright superposition.
    # In this control a vanishing signal in an isolated test is discarded.
    put("replacement",1,1.,[0.,1.,0.,0.],1.,"",1.)
    save("splitbit-data",rows)
    print(len(rows),[v for v in rows if v["case"]=="false"])


if __name__=="__main__":
    main()
