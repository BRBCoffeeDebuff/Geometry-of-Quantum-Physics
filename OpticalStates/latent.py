"""Test latent positivity with finite amplifiers and a heralded auxiliary."""
from math import sqrt, exp, log, pi, ceil, acos
from itertools import product
import numpy as np
from scipy.special import roots_hermitenorm
from common import save

SIGNED=np.array([.7,-.1,.4])


def herald(lam,a):
    return a*lam/(1-(1-a)*lam)


def thermal_response(u,a,G):
    # A thermal auxiliary and a formal geometric signal.
    # Return the first 3 coefficients after removing the signal normalization.
    mean=(1+u)/(1-u)
    cross=(2-a)*a*(G**2+G**-2)/2
    dx=(2-a)**2+cross*mean
    dy=cross+a*a*mean
    return 4/(dx+dy)*((dx-dy)/(dx+dy))**np.arange(3)


def exact(lam,a,G,state=SIGNED):
    # Unconditional herald AND two quiet outputs. Subtract the entirely quiet pattern.
    h=herald(lam,a)
    return state@(thermal_response(lam,a,G)-(1-h)*thermal_response(lam*(1-a),a,G))


def fourier(n,lam,a,G,state=SIGNED):
    # Direct integral in four real variables. Do not evaluate the thermal response here.
    u,w=roots_hermitenorm(n)
    u1,u2,u3,u4=np.meshgrid(u,u,u,u,indexing="ij",sparse=True)
    w1,w2,w3,w4=np.meshgrid(w,w,w,w,indexing="ij",sparse=True)
    A,B=2-a+a*G**2,2-a+a/G**2
    gain,low=sqrt(a/2)*G/sqrt(A),sqrt(a/2)/G/sqrt(B)
    x=(gain*u1+low*u3)**2+(low*u2+gain*u4)**2
    y=(-gain*u1+low*u3)**2+(-low*u2+gain*u4)**2
    signal=state[0]+state[1]*(1-x)+state[2]*(1-2*x+x*x/2)
    def lag(t):
        return np.exp(-y*t/(1-t))
    aux=lag(lam)-(1-lam)/(1-lam*(1-a))*lag(lam*(1-a))
    return 4/(A*B)*np.sum(w1*w2*w3*w4*signal*aux)/(2*pi)**2


def scaled_limit(lam,a):
    n=np.arange(3)
    heralded=(1-lam)*lam**n*(1-(1-a)**n)
    return SIGNED@heralded/herald(lam,a)


def challenge():
    table,mesh,prior = [],[],[]
    for a in (.1,.25,.5,.75,1.):
        physical0=SIGNED@((1-a)**np.arange(3))
        physical1=a*(SIGNED[1]+2*(1-a)*SIGNED[2])
        physical2=SIGNED[2]*a*a
        prior.append(dict(a=a,p0=physical0,p1=physical1,p2=physical2))
        for lam in (1/16,1/64,1/256):
            h=herald(lam,a)
            lim=scaled_limit(lam,a)
            for G in (1.,2.,4.,8.,16.,32.,64.,128.,256.,1024.,4096.,65536.):
                baseline=thermal_response(0,a,G)[0]
                event=exact(lam,a,G)
                control=exact(lam,a,G,np.array([1.,0.,0.]))
                assert control>=-1e-14
                table.append(dict(a=a,lam=lam,gain=G,raw=event,
                                  herald=h,blank_pair=baseline,
                                  conditional_scaled=event/(h*baseline),limit=lim,
                                  vacuum_control=control,no_herald_probe=SIGNED@thermal_response(0,a,G)))
                if a==.5 and lam==1/16 and G<=64:
                    for n in (2,4,6,8,12,16,24):
                        direct=fourier(n,lam,a,G)
                        mesh.append(dict(gain=G,n=n,direct=direct,series=event,
                                         error=abs(direct-event)))
                    assert abs(event-direct)<1e-12
            assert abs(table[-1]["conditional_scaled"]-lim)<1e-8
    assert any(r["a"]==.5 and r["lam"]==1/16 and r["raw"]<-1e-8 for r in table)
    save("latent-data",table)
    save("latent-mesh",mesh)
    save("latent-prior",prior)


def production():
    tab=[]
    for a,lam in product((.1,.25,.5,.75,1.),(1/4,1/16,1/64,1/256)):
        g=2.
        theta=acos(2*sqrt(lam/(1-lam))/(g*g-g**-2))
        s=np.diag([g,1/g])
        o=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
        r=log(np.linalg.svd(s@o@s,compute_uv=False)[0])
        assert abs(np.tanh(r)**2-lam)<1e-13
        # Measured Gaussian scan and two-mode inclusion-exclusion, independent of thinning.
        bs=np.kron(np.array([[1,-1],[1,1]])/sqrt(2),np.eye(2))
        V=bs@np.diag(np.exp([2*r,-2*r,-2*r,2*r]))@bs.T
        A=(2-a)*np.eye(4)+a*V
        Q0=2/sqrt(np.linalg.det(A[:2,:2]))
        Q00=4/sqrt(np.linalg.det(A))
        coincidence=1-2*Q0+Q00
        n=np.arange(128)
        weights=(1-lam)*lam**n
        tap=1-(1-a)**n
        singles=weights@tap
        from_pairs=weights@(tap**2)
        assert abs(coincidence-from_pairs)<1e-12 and abs(singles-(1-Q0))<1e-12
        assert abs(singles-herald(lam,a))<1e-12
        tab.append(dict(a=a,lam=lam,r=r,angle=theta,single=singles,
                        pair_scan=coincidence,pair_sum=from_pairs,
                        independent=singles**2,latent_one=weights[1]*a/singles,
                        measured_partner_click=coincidence/singles))
    save("latent-pairs",tab)
    primary=next(r for r in tab if r["a"]==.5 and r["lam"]==1/16)
    x,y=primary["pair_scan"],primary["independent"]
    save("latent-test",[dict(paired=x,independent=y,midpoint=(x+y)/2,gap=x-y,
                             bias=.001,risk=.01,launches=ceil(log(100)/(2*((x-y)/2-.001)**2)))])
    loss=[]
    for eta in (.45,.49,.5,.51,.55):
        for d in (0.,.001,.01):
            lam=1/16
            n=np.arange(128)
            weights=(1-lam)*lam**n
            quiet=(1-d)*(1-eta)**n
            rate=weights@(1-quiet)
            loss.append(dict(a=eta,dark=d,single=rate,paired=weights@((1-quiet)**2),
                             independent=rate**2,latent_one=weights[1]*(1-quiet[1])/rate))
    save("latent-loss",loss)


def zero():
    test=[]
    for G in (1.,2.,4.,8.,32.,128.,1024.,65536.):
        # Mixture of two opposite labels; measured simultaneous characteristic at k.
        k=np.array([.73,-.38])
        x=np.array([.78,-.24])
        target=np.cos(k@x)
        # Direct joint propagation of labels, including the blank splitter input.
        A=np.array([[1.,0.,-1.,0.],[0.,1.,0.,-1.],[1.,0.,1.,0.],[0.,1.,0.,1.]])/sqrt(2)
        out=np.diag([G,1/G,1/G,G])@A@np.r_[x,0.,0.]
        arg=sqrt(2)/G*np.array([k[0],0.,0.,k[1]])
        direct=exp(-(arg@arg)/4)*np.cos(arg@out)
        expected=target*exp(-(k@k)/(2*G*G))
        assert abs(direct-expected)<1e-12
        test.append(dict(gain=G,direct=direct,theory=expected,label=target,
                         loss_of_contrast=target-direct))
    save("latent-zero",test)


if __name__=="__main__":
    challenge()
    production()
    zero()
