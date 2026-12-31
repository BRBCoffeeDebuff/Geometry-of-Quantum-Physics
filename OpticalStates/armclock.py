"""44J. A real splitter, an azimuth pointer and the actual reciprocal phase."""
from math import asin,ceil,cos,log,pi,sin,sqrt
import numpy as np
from scipy.integrate import solve_ivp
from common import save


def rhs(t,y,kind,angle,c):
    x,v,r,w,a,b,j = y
    if kind=="mix":
        return angle*np.array([-r,-w,x,v,0.,0.,0.])
    rate = c*(r*r+w*w)
    back = 1+c*j
    return angle*np.array([0.,0.,-back*w,back*r,-rate*b,rate*a,0.])


def move(y,kind,angle,c,steps):
    if steps==0:
        return solve_ivp(rhs,(0,1),y,args=(kind,angle,c),method="DOP853",
                         rtol=2e-13,atol=2e-14).y[:,-1]
    h = 1/steps
    def f(z):
        return h*rhs(0,z,kind,angle,c)
    for _ in range(steps):
        a = f(y)
        b = f(y+.5*a)
        d = f(y+.5*b)
        e = f(y+d)
        y = y+(a+2*b+2*d+e)/6
    return y


def run(s,p,phi,j,c,steps):
    u = asin(sqrt(p))
    y0 = np.array([sqrt(s),0.,0.,0.,sqrt(1-j*j),0.,j])
    mid = move(y0,"mix",u,c,steps)
    x = mid[2:4]@mid[2:4]
    tagged = move(mid,"turn",phi,c,steps)
    out = move(tagged,"mix",-u,c,steps)
    inv = move(out,"mix",u,c,steps)
    inv = move(inv,"turn",-phi,c,steps)
    inv = move(inv,"mix",-u,c,steps)
    vis = complex(*out[4:6])/sqrt(1-j*j)
    paid = out[2:4]@out[2:4]/s
    reference = 4*p*(1-p)*sin(.5*phi*(1+c*j))**2
    err = max(abs(inv-y0).max(),abs(vis-np.exp(1j*c*phi*s*p)),
              abs(reference-paid),abs(x-p*s),abs(out[:4]@out[:4]-s),
              abs(out[4:]@out[4:]-1))
    return dict(s=s,p=p,phi=phi,j=j,c=c,steps=steps,reading=x,clock_x=vis.real,
        clock_y=vis.imag,squared=abs(vis)**2,displaced=paid,reference=reference,
        returned=out[:2]@out[:2]/s,reset=max(abs(inv-y0)),error=err)


def main():
    data = [run(s,p,phi,j,c,0) for s in [1.,2.,3.7] for p in [0.,.5,.7,1.]
            for phi in [0.,pi/3,pi,2*pi] for j,c in [(0.,1.),(.2,1.),(0.,0.)]]
    grid = [run(2.,.7,pi,j,1.,n) for j in [0.,.2] for n in [4,8,16,32,64,128,256,512]]
    assert max(d["error"] for d in data+grid if d["steps"] in [0,512])<1.e-8
    save("armclock-data",data)
    save("armclock-grid",grid)
    scan = []
    for phi in np.linspace(0,2*pi,361):
        z = run(2.,.7,phi,0.,1.,128)
        scan.append(dict(phi=phi,clock=z["squared"],fraction=z["returned"],
                         blank=int(z["displaced"]<=.01),two=(1-z["reference"])**2))
    save("armclock-scan",scan)
    # Replicated trials, independent errors in the phase and the pointer preparation.
    rng = np.random.default_rng(4410)
    trials = []
    for n in [1000,10000,100000]:
        for sigma in [0.,.03,.3]:
            phi = pi+rng.normal(size=n)*sigma
            j = rng.uniform(-.04,.04,n)
            visible = np.exp(1j*1.4*phi)
            bright = .84*np.sin(phi*(1+j)/2)**2
            blank = (bright<=.01)
            score = 2*np.real(visible*np.exp(-1.4j*pi))-1-blank
            trials.append(dict(n=n,sigma=sigma,visibility=abs(visible.mean())**2,
                      expected=np.exp(-(1.4*sigma)**2),blank=blank.mean(),
                      score=score.mean(),se=score.std(ddof=1)/sqrt(n)))
    save("armclock-noise",trials)
    n = ceil(25*log(100)/(2*.44**2))
    save("armclock-test",[dict(n=n,threshold=.5,bound=np.exp(-2*n*.44**2/25))])
    print(max(d["error"] for d in data),grid[-1]["error"],n)


if __name__=="__main__":
    main()
