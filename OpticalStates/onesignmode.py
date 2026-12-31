"""Continuous phase and one output bit for a trusted source and analyzer."""
from math import pi, sqrt
import numpy as np
from scipy.special import roots_laguerre
from scipy.integrate import quad
from common import save

w=sqrt(2/pi)
r=sqrt(.75)
rng=np.random.default_rng(55606)
rows=[]


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def weights(d):
    k=np.arange((d+1)//2)
    c=np.cumprod(np.r_[1.,(2*k[1:]-1)/(2*k[1:])])
    return np.column_stack([np.sqrt(2*k+1)*c,(2*k+1)*c/np.sqrt(2*k+2)]).ravel()[:d]


def poly(x,d):
    h=np.empty((d,len(x)))
    h[0]=pi**(-.25)
    h[1]=np.sqrt(2)*x*h[0]
    for k in range(1,d-1):
        h[k+1]=np.sqrt(2/(k+1))*x*h[k]-np.sqrt(k/(k+1))*h[k-1]
    return h


def matrix(d,order):
    # Integrate on x>0 after y=x^2. For opposite parity the integrand is polynomial.
    y,g=roots_laguerre(order)
    x=np.sqrt(y)
    h=poly(x,d)
    P=h@(h*(g/x)).T
    return P*(np.add.outer(np.arange(d),np.arange(d))%2)


def scan(a,b,S,count,weighted=False):
    theta=2*pi*np.arange(count)/count
    z=np.exp(1j*theta)
    rot=np.exp(-1j*np.outer(theta,np.arange(len(a))))
    J=rot[:,:,None]
    def score(phase):
        v=J*(a[None]+phase[:,None,None]*b[None])/sqrt(2)
        return np.real(np.sum(v.conj()*(S@v),axis=(1,2)))
    if weighted:
        return np.mean([2*np.real(z.conj()*q)*score(z*0+q) for q in [1,-1,1j,-1j]])/w
    return score(z).mean()/w


def bounds(g):
    return max(0.,(max(g,0)**2-r*r)/(1-r*r)),max(0.,(g-r)/(1-r))


def record(case,n,g,p0,p1,F,second="",sigma="",valid=True):
    x,f=bounds(second if case=="trials" else g)
    if valid:
        assert min(p0,p1)>=x-1e-8 and F>=f-1e-8 and abs(g)<=1+1e-8
    rows.append(dict(case=case,index=n,score=g,positive=(1+w*g)/2,blank_zero=p0,
                     deliver_one=p1,bell=F,one_floor=x,bell_floor=f,other=second,se=sigma))


def audit(case,a,b,S,i):
    near([np.vdot(a,b),np.vdot(a,a),np.vdot(b,b)],[0,1,1])
    d=len(a)
    g=scan(a,b,S,2*d+1)
    g2=scan(a,b,S,4*d+3,True)
    near(g,g2)
    near(g,weights(d-1)@np.real((a[:-1].conj()*b[1:]).sum(axis=1)))
    p,q=np.linalg.norm(a[0])**2,np.linalg.norm(b[1])**2
    F=np.linalg.norm(a[0]+b[1])**2/4
    record(case,i,g,p,q,F,g2)
    if case=="delivery":
        near(q,bounds(g)[0])
    if case=="bell":
        near(F,bounds(g)[1])
    return g


def main():
    S=matrix(65,90)
    near(S,matrix(65,110))
    near(np.diag(S,1)/w,weights(64))
    for j,g in enumerate(np.diag(S,1)/w):
        record("pair",j,g,float(j==0),float(j==0),float(j==0),weights(64)[j])
    for j in [0,1,2,3,8,21]:
        def integrand(x):
            h=poly(np.array([x]),j+2)
            return 2*h[j,0]*h[j+1,0]*np.exp(-x*x)
        near(quad(integrand,0,14,epsabs=1e-11,epsrel=1e-11)[0],S[j,j+1])
    for j in range(50):
        d=10
        v=rng.normal(size=(2*d,2))+1j*rng.normal(size=(2*d,2))
        a,b=np.linalg.qr(v)[0].T.reshape(2,d,2)
        audit("random",a,b,S[:d,:d],j)
    for y in np.linspace(0,1,41):
        for case,x in [("bell",y),("delivery",y/np.hypot(y,r*sqrt(1-y*y)))]:
            a,b=np.zeros((2,4,2))
            a[0,0],a[2,1]=x,sqrt(max(0,1-x*x))
            b[1,0],b[3,1]=y,sqrt(1-y*y)
            audit(case,a,b,S[:4,:4],y)
    for t in [.5,.9,.99,.999]:
        for case,row in [("loss",0),("dephase",1)]:
            a,b=np.zeros((2,4,2))
            a[0,0]=1
            b[1,0],b[row,1]=t,np.sqrt(1-t*t)
            near(audit(case,a,b,S[:4,:4],t),t)
    for k in [4,8,16,32,60]:
        d=k+2
        a,b=np.zeros((2,d,2))
        a[0,0]=1
        c=S[0,k+1]/w
        b[1,0],b[k+1,0]=(1-c*c)/(1+c*c),2*c/(1+c*c)
        g=audit("resolved",a,b,S[:d,:d],k)
        wrong=scan(a,b,S[:d,:d],k)
        near(wrong,1.)
        assert g<.999
        record("aliased",k,wrong,1,b[1,0]**2,(1+b[1,0])**2/4,g,valid=False)
        a*=0
        b*=0
        a[0,0],a[k,1],b[k+1,1]=sqrt(k/(k+1)),1/sqrt(k+1),1
        near(audit("bright",a,b,S[:d,:d],k),weights(k+1)[k]/sqrt(k+1))
    # Independent binary trials on an ideal channel from the wavefunction integral.
    prob=quad(lambda x:np.exp(-x*x)*(1+sqrt(2)*x)**2/(2*sqrt(pi)),0,14)[0]
    near(prob,(1+w)/2)
    for n in [10000,100000,1000000]:
        p=rng.binomial(n,prob)/n
        g=(2*p-1)/w
        se=2*sqrt(prob*(1-prob)/n)/w
        assert abs(g-1)<6*se
        record("trials",n,g,1.,1.,1.,g-sqrt(2*np.log(100)/n)/w,se,False)
    save("onesignmode-data",rows)
    print(len(rows),rows[-3:])


if __name__=="__main__":
    main()
