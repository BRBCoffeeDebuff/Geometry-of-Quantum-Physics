"""27V: the same interval, with the receiver transported or held fixed."""
from math import pi,sqrt,cosh,sinh,tanh,log,exp,atanh,ceil
import numpy as np
from scipy.special import roots_legendre,ndtr,ndtri
from scipy.optimize import minimize_scalar
from join import save

RS=np.arange(-6,7)/4.
SEED=272200
N=40_000
LOSS=.02


def mode(x,det=False):
    x=np.asarray(x)
    t=1-4*x*x
    valid=t>0
    d=np.where(valid,t,1.)
    w=np.where(valid,np.exp(-4*x*x/d),0.)
    dw=-8*x*w/d**2
    return (x*w,w+x*dw) if det else (w,dw)


def warp(x,r):
    b=tanh(r)
    return (x+b)/(1+x*b),1/(cosh(r)+x*sinh(r))**2


def support(r):
    return tuple(warp(np.array([-.5,.5]),r)[0])


def moved(y,r,det=False):
    lo,hi=support(r)
    # Evaluate only on the correct image, never across the exterior Möbius pole.
    z=np.where((y>lo)&(y<hi),y,lo)
    x,d=warp(z,-r)
    v,dv=mode(x,det)
    return v,dv*d


def nodes(n,r=0.):
    l,h=support(r)
    z,q=roots_legendre(n)
    return l+(h-l)*(1+z)/2,(h-l)*q/2


def variance(r,det,n):
    # Full real-line Gagliardo integral. Outside the support integrate the zero extension exactly.
    y,q=nodes(n,r)
    v,dv=moved(y,r,det)
    dist=y[:,None]-y
    diff=np.divide(v[:,None]-v,dist,out=np.zeros_like(dist),where=dist!=0.)
    np.fill_diagonal(diff,dv)
    lo,hi=support(r)
    inner=q@(diff**2)@q
    outer=2*q@(v**2*(1/(hi-y)+1/(y-lo)))
    return (inner+outer)/(2*pi)


def spectral(r,det,spacing,length):
    y=np.arange(-length//2,length//2,spacing)
    v=moved(y,r,det)[0]
    omega=np.fft.rfftfreq(y.size,spacing)*2*pi
    power=abs(np.fft.rfft(v)*spacing)**2
    return tuple(2/length*((omega**j)@power) for j in (1,2))


def setup():
    x,q=nodes(300)
    w,dw=mode(x)
    v=variance(0.,True,300)
    a=ndtri(.9)*sqrt(v)/(q@(w*w))
    moments=np.array([q@(x**j*dw**2)*a**2 for j in range(3)])
    return a,v,a*a*variance(0.,False,300),moments


AMP,VAR,NUM,MOM=setup()


def predict(r,m=MOM):
    return m[0]*cosh(r)**2+m[1]*sinh(2*r)+m[2]*sinh(r)**2


def evaluate(r,n,amp=AMP):
    y,q=nodes(n,r)
    f,df=moved(y,r)
    m=np.array([q@(df**2*y**j)*amp**2 for j in range(3)])
    h,dh=moved(y,r,True)
    matched=2*amp*(q@(f*dh))
    # Integrate on the actual intersection of the two compact supports.
    lo,hi=support(r)
    lo,hi=max(-.5,lo),min(.5,hi)
    fixed=0.
    if lo<hi:
        u,p=roots_legendre(n)
        z=lo+(hi-lo)*(1+u)/2
        fixed=amp*(hi-lo)*(p@(moved(z,r)[0]*mode(z,True)[1]))
    return m,matched,fixed


def laws():
    rows,mesh,fft,minimum=[],[],[],[]
    for r in RS:
        for n in [32,64,128,256,512]:
            m,b,c=evaluate(r,n)
            num=AMP**2*variance(r,False,n)
            var=variance(r,True,n)
            modular=pi*(m[0]-m[2])
            mesh.append(dict(r=r,n=n,number=num,variance=var,occup_error=abs(num/NUM-1),
               var_error=abs(var/VAR-1),E_error=abs(m[0]/predict(r)-1),D_error=abs(modular/(pi*(MOM[0]-MOM[2]))-1),
               matched_error=ndtr(-b/sqrt(var)),fixed_error=ndtr(-c/sqrt(VAR))))
        lo,hi=support(r)
        assert abs(num/NUM-1)<1.e-5 and abs(var/VAR-1)<1.e-5
        assert abs(m[0]/predict(r)-1)<1.e-7
        assert abs(modular/(pi*(MOM[0]-MOM[2]))-1)<1.e-7
        assert abs(ndtr(-b/sqrt(var))-.1)<1.e-6
        assert abs(mesh[-2]['fixed_error']-mesh[-1]['fixed_error'])<1.e-6
        if r>=0:
            for factor in [0.,.5,1.,2.]:
                p=ndtr(-factor*b/sqrt(var))
                info=log(2)+p*log(p)+(1-p)*log(1-p)
                f=ndtr(-factor*c/sqrt(VAR))
                rows.append(dict(r=r,amplitude=AMP*factor,factor=factor,left=lo,right=hi,
                    duration_fraction=(hi-lo)/2,mean_number=num*factor**2,EL_hbar=2*m[0]*factor**2,
                    modular=modular*factor**2,sign_info_nats=info,matched=p,fixed=f,
                    matched_including_loss=p*(1-LOSS)+LOSS/2,fixed_including_loss=f*(1-LOSS)+LOSS/2))
                assert info<modular*factor**2+1.e-10
        if r in [0.,.75,1.25,1.5]:
            # Vary spacing at fixed padding, then padding at fixed spacing.
            for step,pad in [(128,64),(512,64),(2048,64),(2048,8),(2048,32),(2048,256)]:
                nf,erg=spectral(r,False,1/step,pad)
                vg,_=spectral(r,True,1/step,pad)
                fft.append(dict(r=r,points_per_unit=step,pad=pad,number_rel=abs(AMP**2*nf/NUM-1),
                         var_rel=abs(vg/VAR-1),energy_rel=abs(AMP**2*erg/m[0]-1)))
            assert fft[-1]['number_rel']<1.e-5 and fft[-1]['var_rel']<1.e-5
            assert fft[-1]['energy_rel']<1.e-7
    for offset in [0.,-.5,.75]:
        a,b,c=evaluate(offset,400)[0]
        optimum=.5*atanh(-2*b/(a+c))
        exact=.5*(a-c+sqrt((a+c)**2-4*b*b))
        ans=minimize_scalar(lambda z:evaluate(z+offset,192)[0][0],bounds=(-1.5,1.5),
                            method="bounded",options={"xatol":1.e-11})
        assert abs(ans.x-optimum)<1.e-6 and abs(ans.fun/exact-1)<1.e-7
        minimum.append(dict(offset=offset,analytic=optimum,numeric=ans.x,EL_min=2*exact,numeric_EL=2*ans.fun))
    save("window-pulses",rows)
    save("window-mesh",mesh)
    save("window-fourier",fft)
    save("window-minimum",minimum)


def simulate():
    rng=np.random.default_rng(SEED)
    rows=[]
    for r in [1.25,0.,.5,1.]:
        _,matched,fixed=evaluate(r,400)
        for rule,shift in [("transport",matched),("fixed",fixed)]:
            truth=rng.choice([-1.,1.],size=N)
            y=truth*shift+sqrt(VAR)*rng.normal(size=N)
            wrong=y*truth<0
            hidden=rng.random(N)<LOSS
            guessed=np.where(hidden,rng.random(N)<.5,wrong)
            for t in [N//2,N]:
                rows.append(dict(seed=SEED,r=r,rule=rule,n=t,plus=int(sum(truth[:t]>0)),
                    missed=hidden[:t].sum(),raw_errors=wrong[:t].sum(),total_errors=guessed[:t].sum(),
                    fraction=guessed[:t].mean(),standard_error=guessed[:t].std(ddof=1)/sqrt(t)))
    gap=.4*(1-LOSS)
    need=ceil(((sqrt(log(100))+sqrt(log(20)))/(gap-.04))**2)
    save("window-trials",rows)
    save("window-power",[dict(gap=gap,net=gap-.04,n=need,threshold=.02+sqrt(log(100)/N))])


if __name__=="__main__":
    laws()
    simulate()
