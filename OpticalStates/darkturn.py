"""49J. Hidden statistical-angle changes inferred from four unconditional rates."""
from math import pi,sin,cos,sqrt,asin,ceil,log,hypot
import numpy as np
from common import save
from phaseprice import out,maps
from twodials import S,quantum


def law(h,noise):
    k=noise/8
    H=(1-noise)*3/16+noise/2
    m=k+(1-noise)*10*sin(h/2)**2/128
    w=k+(1-noise)*(sqrt(3)*sin(h)+2*sin(h/2)**2)**2/128
    return np.array([[k,m],[m,w]]),H


def bound(K,H):
    a,b=np.sqrt([K[0,0],K[1,1]])
    # Rationalize a difference of nearby square roots, with K00 subtracted
    # first on the symmetric cases to reduce loss of relative accuracy.
    W=(K[0,1]-K[0,0])+(K[1,0]-K[1,1])
    return max(0.,W)/(sqrt(K[0,1]+K[1,0]+2*a*b)+a+b)/sqrt(H)


def attain(K,H):
    # Two equiprobable plans, second with the first two sites swapped.
    a,b=np.sqrt([K[0,0]/H,K[1,1]/H])
    g=bound(K,H)
    if g<=0:return None
    # c+d=a+b+g and cd=ab
    diff=sqrt((a-b)**2+2*g*(a+b)+g*g)
    c=(a+b+g+diff)/2
    d=a*b/c
    # Use product identities to suppress cancellation.
    x=(c-a)/sqrt(g)
    t=(c-b)/sqrt(g)
    z=b/t
    y=a/x
    if max(x,t)>1+1.e-12:return None
    X=np.array([x,z]);Y=np.array([y,t])
    sim=H*(np.outer(X**2,Y**2)+np.outer(Y**2,X**2))/2
    assert np.min([x,y,z,t])>=0 and abs((x-z)*(t-y)-g)<1.e-10
    speed=2*max(abs(asin(x)-asin(z)),abs(asin(t)-asin(y)))
    return X,Y,float(speed),np.max(abs(sim-K))


def main():
    R=out(maps()["pair"],0.)
    rows=[];fit=[]
    for noise in [0.,2.e-6,1.e-4,.01]:
        for h in sorted(set(np.logspace(-6,-.05,120).tolist()+[.043,.127,.51,.1,.01,.001,.0001])):
            K,H=law(h,noise)
            g=bound(K,H)
            L=2*sqrt(g)/h
            rows.append(dict(h=h,noise=noise,H=H,center=K[0,0],edge=K[1,0],
                             both=K[1,1],product=g,required=L,scaled=L*sqrt(h)))
            r=attain(K,H)
            if r is not None:
                X,Y,speed,err=r
                assert err<1.e-10 and speed/h>L-1.e-8
                fit.append(dict(h=h,noise=noise,x=X[0],z=X[1],y=Y[0],t=Y[1],
                                lower=L,attained=speed/h,err=err))
    save("darkturn-data",rows);save("darkturn-local",fit)
    rows=[]
    for h in [.1,.043,.127,.51,.001]:
        for noise in [0.,2.e-6,1.e-4,.01]:
            state=R*(1-noise)+np.eye(8)*noise/8
            K,H=law(h,noise)
            err=0
            for a,b in np.ndindex(2,2):
                p=quantum(state,[pi/3+h*a,-pi/3-h*b,0.])
                err=max(err,abs(p[-1]-K[a,b]),abs(p[S[:,2]<0].sum()-H))
            assert err<1.e-10
            rows.append(dict(h=h,noise=noise,err=err))
    save("darkturn-check",rows)
    rng=np.random.default_rng(4910)
    control=[]
    for n in [1,2,4,8,32]:
        worst=-1
        for _ in range(1000):
            Z=rng.dirichlet(np.ones(n))*rng.uniform(0,1,n)
            X,Y=np.sqrt(rng.uniform(0,1,(2,n,2)))
            K=(X**2).T@(Z[:,None]*Y**2)
            rhs=sqrt(Z@(((X[:,0]-X[:,1])*(Y[:,0]-Y[:,1]))**2)/sum(Z))
            worst=max(worst,bound(K,sum(Z))-rhs)
        assert worst<1.e-10
        control.append(dict(plans=n,worst=worst))
    save("darkturn-random",control)


def precision():
    h=.1;cap=1.
    K,H=law(h,0.)
    eta=.9
    p=np.sqrt(K*eta**3)
    m=sqrt(H*eta)
    d2=(cap*h/2)**2
    delta=hypot(p[0,1],p[1,0])-p[0,0]-p[1,1]-d2*m
    bias=.0001
    lip=sqrt(2)+2+d2
    r=delta/(2*lip)-bias
    assert r>0
    n=ceil(log(10/.01)/r**2)
    save("darkturn-test",[dict(h=h,cap=cap,eff=eta,center=p[0,0]**2,edge=p[0,1]**2,
          both=p[1,1]**2,third=m*m,prediction=delta,bias=bias,cut=delta/2,
          sqrt_radius=r,per_setting=n,total=4*n)])


if __name__=="__main__":
    main()
    precision()
