"""38K. Time-ordered boundary probes for overlapping wave histories."""
from math import sqrt,pi,log,ceil,exp
import numpy as np
from scipy.special import roots_hermite, spherical_jn, roots_legendre
from scipy.integrate import quad
from scipy.fft import fft
from common import save
from ticks import outer,taper,integrate,density


def skew(d):
    z=abs(d)
    return np.sign(d)*pi*z*(80-60*z+5*z**3)/120 if z<2 else 0.


def cov(d):
    # |D| autocorrelation via log integrated against the second derivative.
    def primitive(y,shift):
        if abs(y)<1e-14:
            return 0.
        coeff=(-80+120*shift-20*shift**3,120-60*shift**2,-60*shift,-20)
        return sum(c*y**j/j*(log(abs(y))-1/j) for j,c in enumerate(coeff,1))/120
    return sum(primitive(2-z,z)-primitive(-z,z) for z in [d,-d])


def frequency(d):
    def osc(c,sn,w):
        if w==0:
            return 0. if sn else quad(c,1,np.inf,epsabs=1e-12)[0]
        return quad(c,1,np.inf,weight='sin' if sn else 'cos',wvar=w,
                    epsabs=5e-13,limlst=240)[0]
    def smooth(w):
        return 4*spherical_jn(1,w)**2/w
    pair=[]
    for sn in (False,True):
        trig=np.sin if sn else np.cos
        val=quad(lambda w:smooth(w)*trig(w*d),0,1,epsabs=1e-13)[0]
        val+=osc(lambda w:2*(1+w*w)/w**5,sn,d)
        for k in [-1,1]:
            val+=osc(lambda w:(w*w-1)/w**5,sn,d+2*k)
            val+=(-1 if sn else 1)*k*osc(lambda w:-2/w**4,not sn,d+2*k)
        pair.append(val)
    return complex(*pair)


def finite(d,eps):
    if eps==0:
        return cov(d),skew(d),skew(d)
    # Retarded impulse of a triangular spatial profile on the doubled line.
    def C(x):
        z=abs(x)
        return (4-6*z*z+3*z**3)/6 if z<=1 else (2-z)**3/6
    def avg(fun,signed):
        return quad(lambda z:C(z)*fun(d+eps*z),-1 if signed else 0,1,
                    points=[0],epsabs=4e-13,epsrel=1e-12)[0]+sum(
           quad(lambda z:C(z)*fun(d+eps*z),a,b,epsabs=4e-13,epsrel=1e-12)[0]
           for a,b in ([(-2,-1),(1,2)] if signed else [(1,2)]))
    return avg(cov,True),avg(skew,True),2*avg(skew,False)


def matrices(d,eps=0.):
    a,_,s=finite(0.,eps)
    c,k,b=finite(d,eps)
    v=finite(-d,eps)[-1]
    R=np.array([[a,c],[c,a]])
    A=np.array([[0.,k],[-k,0.]])
    B=np.array([[s,b],[v,s]])
    assert np.max(abs(2*A+B.T-B))<1e-11
    return R,A,B


def blanks(R,B,m=(0.,0.)):
    m=np.array(m)
    def subset(ix):
        W=np.eye(len(ix))+R[np.ix_(ix,ix)]+B[ix]@B[ix].T/2
        block=B[np.ix_(ix,ix)]
        W-=block@block.T/4
        return exp(-.5*m[ix]@np.linalg.solve(W,m[ix]))/sqrt(np.linalg.det(W))
    a,b,j=[subset(ix) for ix in [[0],[1],[0,1]]]
    return np.array([j,a-j,b-j,1-a-b+j])


def independent_integral(R,A,B,m,n):
    # Integrate bra and ket pointer momenta. No covariance determinant here.
    x,w=roots_hermite(n)
    w=w/sqrt(pi)
    S=B-A
    p=np.array(np.meshgrid(x,x)).reshape(2,-1).T
    weights=np.outer(w,w).reshape(-1)
    # Tracing the second oscillator identifies its bra and ket momenta.
    def contribution(i,l,r):
        diff=l-r
        damp=-.5*np.sum((diff@R)*diff,axis=-1)
        phase=(diff@m+np.sum((l@A)*r,axis=-1)
                         +.5*np.sum((diff@S)*(l+r),axis=-1))
        return np.sum(i*np.exp(damp)*np.cos(phase))
    joint=contribution(weights[:,None]*weights[None,:],p[:,None,:],p[None,:,:])
    a=b=0.
    for u,v in zip(x,w):
        base=np.stack([x,x*0+u],axis=1)
        for j,L in enumerate([base,base[:,::-1]]):
            z=v*contribution(w[:,None]*w[None,:],L[:,None,:],L[None,:,:])
            if j==0:
                a+=z
            else:
                b+=z
    return np.array([joint,a-joint,b-joint,1-a-b+joint])


def pulses(n,d,eps=0.):
    dt=1/n
    t=np.arange(-2*n,4*n+1)*dt
    f=sqrt(pi)/2*np.maximum(0,1-(t[None,:]-np.array([[0],[d]]))**2)
    return t,f


def retarded_wave(n,eps):
    # Wave equation at Courant number one on a doubled line. No reflection
    # returns from a numerical edge before the last local sample.
    dt=1/n
    t,f=pulses(n,1.)
    k=round(eps*n)
    assert abs(k/n-eps)<1e-12
    profile=np.maximum(0.,1-abs(np.arange(-k,k+1))/k)/eps
    half=4*n
    sl=slice(half-k,half+k+1)
    old,now=np.zeros((2,2*half+1)),np.zeros((2,2*half+1))
    result=np.zeros((2,2))
    for j in range(1,4*n+2):
        nxt=-old
        nxt[:,1:-1]+=now[:,:-2]+now[:,2:]
        nxt[:,sl]+=dt*(f[:,j+1]-f[:,j-1])[:,None]*profile
        force=(nxt[:,sl]-old[:,sl])@profile/2
        result+=dt*np.outer(f[:,j],force)
        old,now=now,nxt
    return result


def line(n):
    # March two probes, field input and the output power separately in time.
    t,f=pulses(n,1.)
    dt=1/n
    F=.7*(1-2*t*t)*np.exp(-t*t)
    P=np.array([.65,-.28])
    fd=np.diff(f,axis=1)/dt
    fm=(f[:,1:]+f[:,:-1])/2
    inc=(F[1:]+F[:-1])/2
    drive=P@fd
    reflected=inc+drive
    sample=inc+reflected
    q=dt*fm@sample
    motion=dt*fm@fd.T
    work=dt*drive@sample
    delta=dt*np.sum(reflected**2-inc**2)
    target=matrices(1)[1]
    assert abs(delta-work)<1e-12
    assert np.max(abs(q-2*dt*fm@inc-motion@P))<1e-12
    return np.max(abs(target-motion)),work,delta,np.max(abs(2*target+motion.T-motion))

def tests():
    rows=[]
    for d,eps,mode,m in [
        (1.,0.,'primary',[0.,0.]),(1.,0.,'coherent',[1.,-.5]),
        (-1.,0.,'reversed',[0.,0.]),(0.,0.,'coincident',[0.,0.]),
        (2.1,0.,'later_only',[0.,0.]),(1.,.25,'finite',[.3,.6]),
        (1.,0.,'self_shear',[0.,0.])]:
        R,A,B=matrices(d,eps)
        if eps==0:
            assert abs(frequency(d)-complex(R[0,1],A[0,1]))<1e-10
        if mode=='self_shear':
            B+=np.diag([.7,0.])
        p=blanks(R,B,m)
        errors=[]
        for n in (6,12,24):
            check=independent_integral(R,A,B,np.array(m),n)
            errors.append(np.max(abs(p-check)))
        assert errors[-1]<1e-8 and min(p)>-1e-12
        rows.append(dict(case=mode,d=d,eps=eps,m1=m[0],m2=m[1],real=R[0,1],
                         imag=A[0,1],B11=B[0,0],B12=B[0,1],B21=B[1,0],
                         first=p[0]+p[1],second=p[0]+p[2],BB=p[0],BS=p[1],
                         SB=p[2],SS=p[3],err6=errors[0],err12=errors[1],err24=errors[2]))
    save('meter-data',rows)
    off=1/sqrt(2)
    gap=off-rows[0]['first']
    assert gap>.006 and abs(rows[4]['first']-off)<1e-12
    n=ceil(log(100)/(gap/2-.003)**2)
    save('meter-test',[dict(off=off,on=off-gap,drop=gap,midpoint=gap/2,
                            bias=.003,n_each=n,risk=exp(-n*(gap/2-.003)**2))])


def resolution():
    rows=[]
    for n in [32,64,128,256,512,1024,8192,16384]:
        err,w,de,ccr=line(n)
        rows.append(dict(steps=n,response_error=err,work=w,field_gain=de,
              balance_error=abs(de-w),commutator_error=ccr))
    save('meter-line',rows)
    assert ccr<1e-8
    profiles=[]
    for eps in [.5,.25,.125,.0625,.03125,.01,.001,0.]:
        R,A,B=matrices(1.,eps)
        p=blanks(R,B)
        lone=1/sqrt(1+R[0,0]+B[0,0]**2/4)
        profiles.append(dict(width=eps,variance=R[0,0],real=R[0,1],imag=A[0,1],
           self=B[0,0],B12=B[0,1],B21=B[1,0],off=lone,on=p[0]+p[1],
           drop=lone-p[0]-p[1],symmetry_error=np.max(abs(2*A+B.T-B))))
    save('meter-width',profiles)
    rows=[]
    for eps in [.25,.125]:
        B=matrices(1.,eps)[2]
        for n in [32,64,128,256,512]:
            m=retarded_wave(n,eps)
            rows.append(dict(width=eps,steps=n,self=m[0,0],
               B12=m[0,1],B21=m[1,0],max_error=np.max(abs(m-B))))
    save('meter-wave',rows)
    assert rows[-1]['max_error']<3e-5


def clock():
    rows=[]
    def record(tag,band,period,L,d,K,w):
        R=np.array([[1.,K.real],[K.real,1.]])
        A=np.array([[0.,K.imag],[-K.imag,0.]])
        p=blanks(R,A)
        rows.append(dict(tag=tag,band=band,period=period,L=L,d=d,
              R=K.real,A=K.imag,BB=p[0],BS=p[1],SB=p[2],SS=p[3],
              first=p[0]+p[1],added_line_energy_per_probe=w/2,
              probe_excitation=(1+K.imag**2/2)/2))
    for d in [1,2,1.05]:
        K=integrate(lambda v:density(v),d)
        record('infinite',0,0,0,d,K,5*pi/3)
    for b,n in [(64,128),(128,128),(256,128),(256,256),(256,512)]:
        t,w,f,_=outer(b,n)
        for L in [1.,2.,4.,8.,16.,32.]:
            g=fft(w*taper(t,L))/(2*b)
            v=f[1:len(f)//2]
            p=(4*pi/n)*v*abs(g[1:len(f)//2])**2
            p/=p.sum()
            mean=2*pi*(v@p)
            for d in [1,2,1.05]:
                K=p@np.exp(2j*pi*d*v)
                record('cut',b,n,L,d,K,mean)
    save('meter-clock',rows)
    assert abs(rows[0]['BB']-.5)<1e-12 and abs(rows[1]['BB']-.5)<1e-12


def curves():
    rows=[]
    for d in np.linspace(0.,3.,241):
        R,A,B=matrices(d)
        p=blanks(R,B)
        rows.append(dict(d=d,real=R[0,1],skew=A[0,1],single=p[0]+p[1],
                      both=p[0],disconnected=(p[0]+p[1])**2,
                      omission_commutator=2*A[0,1]))
    save('meter-curve',rows)


if __name__=='__main__':
    tests()
    resolution()
    clock()
    curves()
