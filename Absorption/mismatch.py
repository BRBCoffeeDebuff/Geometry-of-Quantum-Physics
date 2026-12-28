"""Paired quadratures with different angular errors at the two recordings."""
from math import sqrt,pi,exp,log
import numpy as np
from scipy.stats import norm,binom
from scipy.integrate import quad
from bracket import pair
from grid import allowances,f,g,L,S,A,B,EPS
from common import save

N = 262144
M = 8192
D = 3e-6
R = 20.
SEED = 3002501


def design():
    d = .5/M+(EPS+D)/pi
    caught = 2/3-2*d
    blur_tail = 2*norm.sf(4/sqrt(B/2))
    beta = (.0001+.000001+blur_tail)/caught
    bad_alarm = binom.cdf(4,N,.0001)
    miss_alarm = binom.sf(4,N,.000002)
    save("mismatch-tail",[dict(gates=N,limit=4,angular_hit=caught,
                               auxiliary_tail=blur_tail,radius_mass=beta,
                               false_pass=bad_alarm,forecast_fail=miss_alarm)])
    p = .95
    leak = p*(D/2)**2
    low_pred = 2*L/(1+L)*(1-2*(p-leak)/(1+L))
    high_pred = (1-S*leak/(1+S))/sqrt(1+S)
    rows = []
    a,b = allowances(M)
    for name,menu,base,lip,big,pred,cut,width,sign in (
        ("low",a,0.,L*sqrt(pi)/(L-A)**1.5,4*L/(L-A),low_pred,-.044,4.,-1),
        ("high",b,1/sqrt(1+S*B),sqrt(2*S/np.e)/(1-S*B),1/sqrt(1-S*B),
         high_pred,.8,1.,1)):
        small = lip*R*D/sqrt(2)
        large = beta*big
        null = base+sign*(menu+small+large)
        u,v = sign*(cut-null)-.005,sign*(pred-cut)-.005
        assert min(u,v)>0
        rows.append(dict(score=name,ideal_bound=base,common=menu,
                         relative=small,tail=large,null=null,forecast=pred,cut=cut,bias=.005,
                         size=exp(-2*N*(u/width)**2),miss=exp(-2*N*(v/width)**2)))
    assert bad_alarm+sum(r["size"] for r in rows)<.005
    assert miss_alarm+sum(r["miss"] for r in rows)<.05
    save("mismatch-test",rows)


def bright(theta,delta):
    # Fixed coherent amplitudes at both surfaces. Only the phase calibration changes.
    b = .06
    x = 1.5*sqrt(L+A)
    amp = x*sqrt(2)/(2*delta*b)
    err = 2*delta*b*np.sin(theta)/(b*b+np.sin(theta)**2)
    assert np.max(abs(err))<=delta*(1+1e-12)
    e = amp*np.cos(theta)
    y = amp*np.cos(theta+err)
    stable = -sqrt(2)*amp*np.sin(theta+err/2)*np.sin(err/2)
    approx = -x*np.sin(theta)**2/(b*b+np.sin(theta)**2)
    assert np.max(abs(approx-stable))<=amp*delta**2/(2*sqrt(2))+1e-10
    return e,y,stable,amp


def controls():
    rows = []
    for delta in (D,1.7e-6,2e-7):
        for shift in (0.,.317):
            ref = quad(lambda x:f(bright(x,delta)[2],L+A)*L/(L+A),0,pi,
                       epsabs=1e-12,epsrel=1e-12)[0]/pi
            for m in (512,1024,2048,4096,8192,16384):
                theta = pi*(np.arange(m)+shift)/m
                e,y,u,amp = bright(theta,delta)
                direct = f((y-e)/sqrt(2),L+A).mean()*L/(L+A)
                coherent = f(u,L+A).mean()*L/(L+A)
                # At very large amplitude direct subtraction loses digits. Check the mean.
                assert abs(direct-coherent)<1e-8
                assert abs(coherent-ref)<1e-6
                alarm = np.mean(abs(y)>6)
                assert alarm>=2/3-2*(.5/m+delta/pi)
                rows.append(dict(error=delta,offset=shift,grid=m,amplitude=amp,
                                 matched=2*L/(L+A),shifted=coherent,refinement=abs(ref-coherent),
                                 direct_error=abs(direct-coherent),alarm_at_means=alarm,
                                 classical=f(u).mean(),tap_sign_error=f((y+e)/sqrt(2),L+A).mean()*L/(L+A),
                                 gain_error=f((1.01*y-e)/sqrt(2),L+A).mean()*L/(L+A)))
    save("mismatch-data",rows)


def samples():
    rng = np.random.default_rng(SEED)
    idx = rng.integers(M,size=N)
    theta = pi*(idx+.317)/M
    err = D*np.sin(7*theta)
    e,y = pair(rng,.95,.5,err,N)
    e0,y0,u,amp = bright(theta,D)
    eb = e0+rng.normal(size=N)*sqrt(A/2)
    yb = y0+rng.normal(size=N)*sqrt(A/2)
    rows = []
    for name,x,z,blind in (("forecast",e,y,False),("wrong_pairs",e,rng.permutation(y),False),
                           ("bright",eb,yb,False),("blind_alarm",eb,yb,True)):
        low,high = f((z-x)/sqrt(2)),g((z+x)/sqrt(2))
        count = 0 if blind else int(np.sum(abs(z)>6))
        rows.append(dict(source=name,n=N,alarm=count,low=low.mean(),high=high.mean(),
                         lower_excluded=int(count<=4 and low.mean()<-.044),
                         upper_excluded=int(count<=4 and high.mean()>.8)))
    rad = sqrt(log(6/.01)/(2*N))
    assert abs(rows[0]["low"]-2*L/(1+L)*(1-1.90/(1+L)))<4*rad+1e-9
    assert abs(rows[0]["high"]-1/sqrt(1+S))<rad+1e-9
    assert abs(rows[2]["low"]-L/(L+A)*np.mean(f(u,L+A)))<4*rad
    save("mismatch-sample",rows)
    # No energy maximum is implied by the tail bound.
    save("mismatch-rare",[dict(probability=1e-7,radius=r,added_action=1e-7*r*r/2,
                                max_low_shift=4e-7,max_high_shift=1e-7)
                          for r in (100.,1e6,1e10)])


if __name__=="__main__":
    design()
    controls()
    samples()
