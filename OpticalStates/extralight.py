"""Dark probability for a reader of an entire Gaussian sheet."""
import numpy as np
from scipy.stats import beta,norm
from scipy.special import roots_hermitenorm
from scipy.optimize import brentq
from common import save

rng=np.random.default_rng(55618)
rows=[]


def put(case,m,x,y,c,z="",ref="",se="",trials=""):
    rows.append(dict(case=case,m=m,parameter=x,setting=y,value=c,
                     second=z,reference=ref,se=se,trials=trials))


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def sheet(k,size,L,h):
    # y=0,...,L, fixed terminal tail with the decaying mean. a=1, q=1/2.
    y=np.linspace(0,L,size+1)
    C=np.exp(-k*abs(np.subtract.outer(y,y)))/(4*k)
    edge=np.exp(-k*y)/np.sqrt(k)
    z=np.sqrt(2/L)*np.sin(np.pi*y/L)
    u=np.sqrt(2*(h-1)/((np.pi/L)**2+k*k))*z
    v=edge+u
    x=np.linalg.solve(C,v)
    total=v@x
    direct=(v[0]**2+np.sum((v[1:]-np.exp(-k*L/size)*v[:-1])**2/
                            (-np.expm1(-2*k*L/size))))*4*k
    close(total,direct)
    close(edge@np.linalg.solve(C,edge),4.)
    close(edge@np.linalg.solve(C,u),0.)
    put("sheet",1,size,h,total/4,((total-4)/2),h)
    return total/4


def quiet_bound(m,h,eta):
    return (1-eta/(2*h))**m


def numerical(h,c,eta,s,N):
    # Integrate a bounded off-response against displaced standard normals.
    x,w=roots_hermitenorm(N)
    w=w/np.sqrt(2*np.pi)
    r=1-eta/(2*h)
    d=eta/(4*h*r)
    weights=w[:,None]*np.exp(-d*(x[:,None]+2*np.sqrt(h)*s)**2)
    return c*np.prod(weights.sum(axis=0)/np.sqrt(r))


def tail(delta,dist):
    t=norm.isf(delta/2)
    return norm.sf(t-dist)+norm.sf(t+dist)


def sample(h,s,c,eta,M):
    z=rng.normal(size=(M,2))
    z[:,0]+=2*np.sqrt(h*s)*rng.choice([-1.,1.],size=M)
    p=c/quiet_bound(1,h,eta)*np.exp(-eta*(z*z).sum(axis=1)/(4*h-2*eta))
    assert np.max(p)<1+1e-9
    q=(rng.random(M)<p).mean()
    se=np.sqrt(q*(1-q)/M)
    true=c*np.exp(-eta*s)
    assert abs(q-true)<6*se
    put("reader",1,h,s,q,c,true,se,M)


def main():
    for k in [.5,1.7]:
        for h in [1.,2.,40.]:
            est=np.array([sheet(k,size,3.,h) for size in [8,16,32,64,128,256]])
            assert abs(est[-1]-h)<.005
            for j in range(1,4):
                est=(4**j*est[1:]-est[:-1])/(4**j-1)
            close(est[-1],h)
    eta=.8
    c=.99
    for m in [1,2,4,10,24]:
        for d in [.001,.01,.1,.4,.8]:
            h=max(1,eta/(2*(1-(1-d)**(1/m))))
            assert quiet_bound(m,h,eta)>=1-d-1e-10
            put("required",m,d,eta,h,2*(h-1),quiet_bound(m,1,eta))
            s=rng.normal(size=2*m)
            s/=np.linalg.norm(s)
            for p in [0,.005,.25,1.,2.]:
                for N in [12,32,80]:
                    z=numerical(h,1-d,eta,np.sqrt(p)*s,N)
                    goal=(1-d)*np.exp(-eta*p)
                    if N==80:
                        close(z,goal)
                    put("convolution",m,p,N,z,h,goal)
    for m in [1,2,7]:
        for j in range(15):
            h=1+rng.exponential(3,size=2*m)
            A=rng.normal(size=(2*m,2*m))
            U=np.linalg.qr(A)[0]
            H=(U*h)@U.T
            v=np.sqrt(np.linalg.det(np.eye(2*m)-eta*np.linalg.inv(H)/2))
            close(v,np.prod(1-eta/(2*h))**.5)
            b=quiet_bound(m,h.mean(),eta)
            assert v<=b+1e-8
            put("unequal",m,j,h.mean(),v,b)
    for p in np.linspace(0,1.,101):
        b=tail(1-c,2*np.sqrt(p))
        q=1-c*np.exp(-eta*p)
        put("finite",1,p,eta,b,q)
    for M in [12000,250000]:
        for p in [0.,.25,1.]:
            sample(40.,p,c,eta,M)
            sample(1.,p,.6,eta,M)
            x=rng.normal(size=M)+rng.choice([-1.,1.],size=M)*2*np.sqrt(p)
            q=np.mean(abs(x)>norm.isf(.005))
            se=np.sqrt(q*(1-q)/M)
            t=tail(.01,2*np.sqrt(p))
            assert abs(q-t)<se*6
            put("sign_pair",1,p,.01,q,"",t,se,M)
    m=20000
    delta=beta.ppf(1-.003,201,m-200)+.002
    click=beta.ppf(.003,3789,m-3789+1)-.002
    d=2*np.sqrt(.26)
    upper=tail(delta,d)
    need=brentq(lambda x:tail(delta,d*np.sqrt(x))-click,1.,100.)
    put("design",1,delta,.26,upper,click,need,"",m)
    save("extralight-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
