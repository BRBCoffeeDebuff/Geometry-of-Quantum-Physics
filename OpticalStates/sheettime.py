"""40Q. A bounded delay record, its harmonic extension and the tails it misses."""
from math import atan,log,log1p,pi,exp,ceil,sqrt
import numpy as np
from scipy.special import roots_legendre, ai_zeros
from pairtime import solve,kernel,mesh
from common import save

W=.1
LOW=13.986
HIGH=14.014
GAMMA=W*HIGH/2
CASES={"whole":1+0j,"tagged":0j,"reversed":-1+0j,"held":np.exp(1j*pi/3)}


def points(n,a,b):
    x,w=roots_legendre(n)
    return a+(x+1)*((b-a)/2),w*((b-a)/2)


def power(a,b,c):
    return abs(a)**2+abs(b)**2+2*np.real(c*np.conj(a)*b)


def rectangle(width,h):
    x=width/h
    return 2/pi*(atan(x)-log1p(x*x)/(2*x))


def law(h,c):
    half=rectangle(.5,h)
    return half+c.real*(rectangle(1,h)-half)


def clocks(h,c,n=96,m=80,clip=48):
    # Propagate two separate top hats and retain both signs of the delay.
    q,v=points(n,0,clip/h)
    q=np.r_[-q,q]
    r,w=points(m,0,.5)
    a=np.exp(-1j*np.outer(q,r))@w
    b=np.exp(-1j*np.outer(q,r+.5))@w
    return np.r_[v,v]@(np.exp(-h*abs(q))*power(a,b,c))/(2*pi)


def extend(x,depth,c):
    u=np.arctan((x-.5)/depth)
    a=(np.arctan(x/depth)-u)/pi
    b=(u-np.arctan((x-1)/depth))/pi
    return power(a,b,c)


def sheet(h,c,n=96,restrict=False):
    if restrict:
        x,w=points(n,0,1)
    else:
        t,v=points(n,-pi/2,pi/2)
        x,w=.5+np.tan(t)/2,v/(2*np.cos(t)**2)
    return w@extend(x,h/2,c)


def profiles():
    rows=[]
    grid=[]
    for label,c in CASES.items():
        for h in [.5,1.3,.25]:
            exact=law(h,c)
            d=clocks(h,c,192,128)
            a=sheet(h,c,256)
            assert max(abs(d-exact),abs(a-exact))<1.e-7
            rows.append(dict(case=label,h=h,analytic=exact,propagate=d,sheet=a,
                         observed=clocks(h,c,clip=10),interior=sheet(h,c,160,True)))
            for k,m,n in [(6,128,256),(24,128,256),(96,128,256),(192,4,256),
                          (192,12,256),(192,32,256),(192,128,6),(192,128,24),
                          (192,128,96),(192,128,256)]:
                grid.append(dict(case=label,h=h,times=k,spectral=m,space=n,
                     time_error=abs(clocks(h,c,k,m)-exact),sheet_error=abs(sheet(h,c,n)-exact)))
    save("sheettime-data",rows)
    save("sheettime-grid",grid)
    rows=[]
    for h in [.08,.5,1.3]:
        for x in np.linspace(-.75,1.75,401):
            rows.append(dict(x=x,h=h,**{label:extend(x,h/2,c) for label,c in CASES.items()}))
    save("sheettime-profile",rows)


def gate(h,c):
    return clocks(h,c,64,48,10)


def study():
    u=2/pi*atan(.5)
    eps=.0004
    budget=.005
    # Round outwards to whole millionths for the statistical design.
    upper=ceil(1.e6*(u+sqrt(eps)))/1.e6
    lower=-ceil(-1.e6*(rectangle(1,GAMMA/(LOW*W))-exp(-10)))/1.e6
    threshold=(lower+upper)/2
    slack=(lower-upper)/2-budget
    assert slack>0
    n=ceil(log(100)/(2*slack**2))
    save("sheettime-test",[dict(tagged=u,leakage=eps,upper=upper,lower=lower,bias=budget,
         threshold=threshold,n=n,each_bound=exp(-2*n*slack**2),previous=exp(-2*(n-1)*slack**2))])
    rows=[]
    for k in [1,2,8,16]:
        E,w=points(k,LOW,HIGH)
        for label,c in CASES.items():
            h=GAMMA/(W*E)
            score=w@np.array([gate(x,c) for x in h])/(HIGH-LOW)
            full=w@np.array([law(x,c) for x in h])/(HIGH-LOW)
            assert 0<=full-score<=exp(-10)
            rows.append(dict(nodes=k,case=label,full=full,gate=score,lost=full-score,
                             loss10=.9*score,loss30=.7*score))
    save("sheettime-launch",rows)


def coefficients():
    # Use the smooth numerator of the common eigen-equation on each piece.
    lam,g,_=solve((2,14),48)
    r,w=mesh(48)
    d=np.array([0,.35,.45,1])
    num=(kernel(d,r,2)+kernel(d,r,14))@(w*g(r))/2
    J=num*np.diff([0,1/lam,1/(lam-1),1/lam,0])
    slope=(J@J)/pi
    bound=14.014**3/(3*pi)*(.1**3/12)/(.337**2)
    assert bound<.337
    rows=[dict(edge=x,jump=y,coefficient=y*y/pi) for x,y in zip(d,J)]
    save("sheettime-jumps",rows)
    return slope,g


def delay():
    slope,g=coefficients()
    c=abs(ai_zeros(1)[1][0])
    exact=12*log(2)/pi
    rows=[]
    for m in [480,820]:
        r,w=mesh(m)
        val=w*g(r)
        x,y=points(12,0,2*pi)
        accum=np.zeros(3)
        for start in range(0,512,8):
            k=(2*pi*np.arange(start,start+8)[:,None]+x).ravel()
            t=np.tile(y,8)*k/pi
            wave=np.exp(-1j*np.outer(k,r))@val
            accum+=np.array([t@(abs(wave)**2),t@(np.sinc(k/(2*pi))**2),
                        t@(.75*np.sinc(k/(4*pi))**4)])
            if start+8 in (8,16,32,64,128,256,512):
                B=(start+8)*2*pi
                rows.append(dict(nodes=m,cut=B,common=accum[0],flat=accum[1],tent=accum[2],
                    tent_limit=exact,tent_missing_bound=96/(pi*B**2),
                    slope=slope,flat_slope=2/pi,Airy=2*(c/3)**1.5))
        assert 0<exact-accum[2]<96/(pi*B**2)
    assert max(abs(rows[-1][k]-rows[6][k]) for k in ["common","flat","tent"])<1.e-7
    save("sheettime-tails",rows)
    tri=[]
    for n in [4,8,16]:
        x,y=points(n,0,2*pi)
        k=(2*pi*np.arange(4096)[:,None]+x).ravel()
        B=4096*2*pi
        value=np.tile(y,4096)@(k/pi*.75*np.sinc(k/(4*pi))**4)
        tri.append(dict(nodes=n,cut=B,value=value,limit=exact,missing_bound=96/(pi*B**2)))
    assert 0<exact-value<96/(pi*B**2)<1.e-7
    save("sheettime-tent",tri)


if __name__=="__main__":
    profiles()
    study()
    delay()
