"""Prospective design numbers, idealized clock and counts, and phase scans."""
from model import np,evolve,direct
from binary import write
from scipy.stats import binom
from math import log,ceil,acos,pi

def phases():
    rows=[]
    for x in [.7,.697]:
        for a in np.linspace(0,2*pi,17):
            q,g,c=direct(x,32,offset=(0,a))
            qref=evolve(x,32)[0]
            pred=abs(qref[0]+qref[1]+np.exp(1j*a)*qref[2])**2
            assert max(abs(g-qref[1:]))<1e-8 and abs(c-pred)<1e-8
            rows.append(dict(X=x,T=32,angle=a,gain1=g[0],gain2=g[1],C=c,pred=pred))
    write('phase',rows)
    # Test the two isolated zeros by directly resetting on a small circle.
    c=evolve(.7,32)[0,0]
    alpha=acos(-c/(1-c))
    circles=[]
    for sign in [-1,1]:
        z=[]
        for theta in np.linspace(0,2*pi,129):
            a,b=sign*alpha+.002*np.cos(theta),-sign*alpha+.002*np.sin(theta)
            z.append(c+(1-c)/2*(np.exp(1j*a)+np.exp(1j*b)))
        winding=np.diff(np.unwrap(np.angle(z))).sum()/(2*pi)
        _,_,C=direct(.7,32,offset=(sign*alpha,-sign*alpha))
        assert C<1e-16 and abs(winding-sign)<1e-10
        circles.append(dict(alpha=sign*alpha,return_at_zero=C,radius=.002,
                            min_amplitude=min(abs(np.array(z))),winding=winding))
    write('zeros',circles)

def clocks():
    rows=[]
    for m in [2,3,4,8]:
        for r in [.1,.25,.5,.75,1.,2.]:
            rows.append(dict(m=m,cut=r,fixed_mean=1/m,fixed_CDF=1-max(0,1-r)**(m-1),
                        exp_CDF=1-np.exp(-r),exp_mean=1.,prob1=.25))
    write('delay',rows)

def clicks():
    rows=[]
    for P in [[0,1,0],[.03,.96,.01]]:
        for q in [[0,.5,.5],evolve(.7,32)[0]]:
            for eta,dark in [(1.,0.),(.8,1e-5)]:
                a,b=eta*np.array(q[1:])
                def generating(s): return sum(p*s**j for j,p in enumerate(P))
                A=(1-dark)*generating(1-a)
                B=(1-dark)*generating(1-b)
                Z=(1-dark)**2*generating(1-a-b)
                rows.append(dict(P0=P[0],P1=P[1],P2=P[2],q0=q[0],q1=q[1],q2=q[2],
                    eta=eta,dark=dark,none=Z,only1=B-Z,only2=A-Z,both=1-A-B+Z))
    write('clicks',rows)
    # Distinct illustrative planning calculations, no measured data.
    floor=3853/8192-.01
    k=int(binom.ppf(.01,400,floor))-1
    print('A',floor,k,binom.cdf(k,400,floor),binom.cdf(k,400,.35))
    print('A no-event n at original 2048 floor',ceil(log(.01)/np.log1p(-.21/2048)))
    print('B simultaneous contrast radius',2*(log(6/.01)/(2*10000))**.5)
    print('C four empirical CDF radii',(log(8/.01)/(2*1000))**.5)
    print('D coincidence at 32',rows[-1]['both'])
    n=20000
    # conservative size for probability envelope [+/- 0.0005]
    high=rows[-1]['both']+.0005
    k=int(binom.ppf(.99,n,high))+1
    print('D excess threshold',high,k,binom.sf(k-1,n,high),binom.sf(k-1,n,.006))
if __name__=='__main__':
    phases()
    clocks()
    clicks()
