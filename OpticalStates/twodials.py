"""49E. Two common perpendicular measurements with untrusted source preparation."""
from itertools import product,combinations_with_replacement
from math import pi,sqrt,log,ceil,exp
import numpy as np
from scipy.optimize import linprog
from common import save
from phaseprice import maps,out,kron,m,I
from wholephase import mix

S=np.array(list(product([1,-1],repeat=3)))
Y=pi/2
AX={"common":[[0,0,0],[Y,Y,Y]],"separate":[[0,0,0],[0,Y,Y]]}
P=np.array([s[0]*s[1]+s[1]*s[2]+s[0]*s[2] for s in S])/3
M=S.mean(axis=1)
T=S.prod(axis=1)


def functions(kind,a=1/3):
    if kind=="common":return np.array([T+(2*a+a*a)*M-2*a*P,P]),1+a*a
    f=(1+S[:,0])*(S[:,1]*S[:,2]-.5)
    return np.stack([f,f]),0.


def quantum(state,basis):
    return np.array([np.trace(state@kron(*[(I+h*m(t))/2 for h,t in zip(s,basis)])).real
                     for s in S])


def arrow(z,axes):
    return np.prod((1+S*np.real(np.exp(-1j*np.array(axes))*z))/2,axis=1)


def mixture(a,w,axes):
    return sum(v*arrow(z,axes) for z,v in zip(a,w))


def raw(t,axes):
    a,b,c=axes
    signsum=S@np.cos(np.array(axes)-t)
    q=sum(S[:,i]*S[:,j]*np.cos(axes[i]-axes[j]) for i,j in [(0,1),(1,2),(0,2)])
    h=sum(np.cos(a+b+c-2*x-t) for x in axes)
    return (1+5/8*signsum+.5*q+3/16*T*h)/8


def design(kind):
    f,B=functions(kind)
    d=np.ptp(f,axis=1)/2
    c=np.max(f,axis=1)-d
    u=(B-sum(c))/sum(d)
    assert abs(u)<=1
    score=(f-c[:,None])/d[:,None]
    return d/sum(d),score,u


def event_data():
    rows=[];tests=[]
    for kind,settings in AX.items():
        q,score,b=design(kind)
        state=out(maps()["pair"],0.)
        table=np.array([quantum(state,s) for s in settings])
        mean=sum(q*np.sum(table*score,axis=1))
        for j,axes in enumerate(settings):
            assert abs(sum(table[j])-1)<1.e-9
            assert np.max(abs(table[j]-raw(0.,axes)))<1.e-9
            for s,p,k in zip(S,table[j],score[j]):
                rows.append(dict(design=kind,setting=j,choice=q[j],signs="".join("+" if v==1 else "-" for v in s),
                                 ideal=p,lossy=.9**3*p,score=k))
            rows.append(dict(design=kind,setting=j,choice=q[j],signs="incomplete",
                             ideal=0,lossy=1-.9**3,score=b))
        for eta in [.5,.6,.7,.8,.9,1.]:
            model=b+eta**3*(mean-b)
            r=(model-b)/2-.005
            n=ceil(2*log(200)/r**2) if r>0 else None
            tests.append(dict(design=kind,efficiency=eta,first=q[0],arrow=b,signal=model,
                              gap=model-b,cut=(model+b)/2,margin=r,launches=n if n else "insufficient",
                              risk=exp(-n*r*r/2) if n else "",minimum_eff=(.01/(mean-b))**(1/3)))
    save("twodials-data",rows)
    save("twodials-test",tests)


def controls():
    a,w=mix(3)
    # Equal shared directions fit the rotated +/-45 degree measurements.
    p=5/8/sqrt(.6)
    zs=[x+1j*h*sqrt(1-x*x) for x in [0,sqrt(.6)] for h in [1,-1]]
    ws=[(1-p)/2]*2+[p/2]*2
    rows=[]
    for kind,settings in AX.items():
        q,score,b=design(kind)
        f,B=functions(kind)
        state=out(maps()["pair"],0.)
        data={"pair":np.array([quantum(state,s) for s in settings]),
              "central":np.array([quantum(out(maps()["central"],0.),s) for s in settings]),
              "all":np.array([mixture(np.exp(1j*a),w,s) for s in settings]),
              "mirror":np.array([mixture(zs,ws,s) for s in settings]),
              "leak":np.array([arrow(np.exp(1j*np.array(s))*S[np.argmax(score[j])],s)
                               for j,s in enumerate(settings)])}
        for label,probs in data.items():
            gap=np.sum(f*probs)-B
            if label in ["all","mirror"]:assert gap<=1.e-9
            if label=="pair":assert abs(gap-(5/48 if kind=="common" else 1/8))<1.e-9
            if label=="leak":assert gap>.1
            simple,cap=functions(kind,0)
            rows.append(dict(design=kind,source=label,raw_gap=gap,
                             basic=np.sum(simple*probs)-cap,normalized=sum(q*np.sum(score*probs,axis=1))-b))
    save("twodials-controls",rows)
    scan=[]
    for t in np.linspace(-pi/2,pi/2,181):
        angles=[t]*3
        h=quantum(state,angles)
        err=max(abs(h-mixture(zs,ws,angles)))
        if abs(abs(t)-pi/4)<1.e-9:assert err<1.e-9
        rotations=[t,t+pi/2]
        f,B=functions("common")
        gap=np.sum(f*np.array([quantum(state,[x]*3) for x in rotations]))-B
        scan.append(dict(degrees=t*180/pi,imitator_error=err,raw_gap=gap))
    save("twodials-rotation",scan)
    rng=np.random.default_rng(4905)
    tests=[]
    for theta in [.011,.381,1.831,4.026]:
        worst=0.
        for angles in rng.uniform(0,2*pi,(10,3)):
            worst=max(worst,np.max(abs(quantum(out(maps()["pair"],theta),angles)-raw(theta,angles))))
        assert worst<1.e-9
        tests.append(dict(phase=theta,max_error=worst))
    save("twodials-full",tests)


def search():
    # Signed score separation averaged over permutations with bounded coefficients.
    rows=[]
    for n in (16,32,40,64):
        angle=np.array(list(combinations_with_replacement(range(n),3)))*2*pi/n
        def features(t):
            a=np.cos(angle-t)
            u=a.sum(1)
            return np.stack([u/3,(u*u-(a*a).sum(1))/6,np.prod(a,axis=1)],axis=1)
        for deg in ([0,15,30,45] if n!=40 else list(range(0,46,5))):
            x=deg*pi/180
            mat=np.hstack([features(x),features(x-Y)])
            target=np.array([.625*np.cos(x),.5,.5625*np.cos(x),.625*np.sin(x),.5,.5625*np.sin(x)])
            lp=linprog([0]*6+[-1],A_ub=np.column_stack([mat-target,np.ones(len(mat))]),
                       b_ub=np.zeros(len(mat)),bounds=(-1,1))
            assert lp.success
            rows.append(dict(directions=n,rotation=deg,surrogate=-lp.fun,
                             cert_max=np.max(mat[:,:3]@np.array([7/9,-2/3,1])+mat[:,4]-10/9)))
            assert rows[-1]["cert_max"]<1.e-8
    save("twodials-grid",rows)


if __name__=="__main__":
    event_data()
    controls()
    search()
