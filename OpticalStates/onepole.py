"""41A. Matrix pulses on a compactified time line, using physical time t/tau."""
from math import pi,sqrt,sin,cos,log,exp,ceil
import numpy as np
from scipy.integrate import quad
from common import save


def shape(z,eta):
    return (z-eta)/(1-eta.conjugate()*z)


def pulse(N,m,p,name):
    angle=np.arange(N)*2*pi/N
    z=np.exp(-1j*angle)
    L=shape(z,.46-.12j)
    R=shape(z,-.22+.27j)
    M=np.broadcast_to(np.eye(m,dtype=complex),(N,m,m)).copy()
    if name=='one':
        M[:,0,0]=M[:,2,2]=sqrt(1-p)
        M[:,0,2]=sqrt(p)*L
        M[:,2,0]=-sqrt(p)*L.conj()
    elif name=='different':
        M[:,0,0]=L
        M[:,2,2]=R.conj()
    elif name=='two':
        M[:,0,0]=L
        M[:,2,2]=L.conj()
        M[:,1,1]=R
        M[:,3,3]=R.conj()
    elif name=='fixed_det':
        M[:,0,0]=L
        M[:,1,1]=L.conj()*R
        M[:,2,2]=R.conj()
    elif name=='extra_turn':
        M[:,0,0]=L*R
        M[:,2,2]=L.conj()*R.conj()
    else:raise ValueError(name)
    # Mix all observed channels by a static real frame with determinant one.
    v=np.arange(1,m+1,dtype=float)
    H=np.eye(m)-2*np.outer(v,v)/(v@v)
    H[:,0]*=-1
    return H@M@H.T


def crossing(c,d,sign):
    i=np.arange(d)
    m=c.shape[1]
    A=c[sign*(1+i[:,None]+i[None,:])].transpose(0,2,1,3).reshape(m*d,-1)
    return np.linalg.svd(A,compute_uv=False)**2


def matrix_cases():
    rows=[]
    for name,p,m in [('one',1.,3),('one',.6,3),('different',1.,3),
                     ('fixed_det',1.,3),('two',1.,4),('extra_turn',1.,3)]:
        for N,d in [(128,4),(128,12),(128,28),(256,28),(1024,48)]:
            M=pulse(N,m,p,name)
            c=np.fft.ifft(M,axis=0)
            k=np.fft.fftfreq(N,1/N)
            S=.5*np.sum(abs(k)*np.sum(abs(c)**2,axis=(1,2)))
            e=crossing(c,d,1)
            h=crossing(c,d,-1)
            change=1-np.prod(1-e.clip(0,1))
            row=dict(case=name,target=p,m=m,N=N,d=d,cost=S,particles=e.sum(),
                holes=h.sum(),first=e[0],second=e[1],departure=change,
                determinant=np.max(abs(np.linalg.det(M)-1)))
            rows.append(row)
            if d==48:
                assert max(abs(S-e.sum()),abs(S-h.sum()),abs(change-p))<1.e-8
    save("onepole-data",rows)


def spectrum(b,n):
    if b==1.:return np.zeros_like(n,dtype=float)
    return -np.sin(pi*b*n)/(pi*n*(1+b*n))


def trunc(N,b):
    theta=(np.arange(N)+N//2)%N*2*pi/N-pi
    return np.exp(-1j*(pi+np.clip(theta/b,-pi,pi)))


def sum_tail(b,M):
    j=np.arange(1,M+1)
    val=j@(spectrum(b,j)**2)
    tail=1/(2*(pi*b*M)**2)
    return val,tail


def time_checks():
    rows=[]
    for b in [1.,.5,.75,.875,.9375,.25,.125]:
        M=262144
        r,tail=sum_tail(b,M)
        analytic=(pi*b+sin(pi*b))/(pi*b*b)
        end=np.inf if b==1. else np.tan(pi*b/2)
        # Time-domain drive energy with tau=hbar=1.
        E=quad(lambda t: (2/(1+t*t)/b)**2/pi,0,end,epsabs=1.e-12)[0]
        assert abs(E-analytic)<1.e-9
        if b==.5:assert r<=3/pi**2-.25<=r+tail
        for N in [256,1024,4096,16384,65536,262144]:
            c=np.fft.ifft(trunc(N,b))
            k=np.fft.fftfreq(N,1/N)
            signed=k@(abs(c)**2)
            stretch=abs(k)@(abs(c)**2)
            rows.append(dict(b=b,N=N,r=r,tail=tail,angle_cost=stretch,
                       error=abs(stretch-1-2*r),degree=signed,
                       time_energy=E,formula=analytic,window=end))
    save('onepole-grid',rows)


def count():
    rows=[]
    for b in [1.,.5,.75,.875,.9375,.25,.125]:
        for d in [4,16,32,64,128,256,512]:
            j=np.arange(d)
            H=spectrum(b,1+j[:,None]+j[None,:])
            eig=np.linalg.eigvalsh(H@H.T)
            probability=1-np.prod(1-eig)**2
            r,tail=sum_tail(b,131072)
            # Only the full operator and the first d output rows, with all
            # incident modes, give a monotone event comparison by inclusion.
            cost_tail=0. if b==1 else 1/(2*(pi*b*d)**2)
            rows.append(dict(b=b,depth=d,block_mean=eig.sum(),both_wrong_mean=2*r,
                       block_probability=probability,full_lower=1-exp(-2*r),
                       full_upper=min(1.,2*(r+tail)),output_lower=1-exp(-2*max(0,r-cost_tail)),
                       output_omission=2*cost_tail))
    save('onepole-count',rows)


def short():
    rows=[]
    for j in range(1,16):
        delta=2.**(-j)
        b=1-delta
        r,tail=sum_tail(b,524288)
        rows.append(dict(delta=delta,b=b,excess=2*r,upper_error=2*tail,
                  ratio=r/(delta**2*log(1/delta)),L_over_tau=np.tan(pi*b/2),
                  energy_tau=(pi*b+sin(pi*b))/(pi*b*b)))
    save('onepole-short',rows)


def curve():
    rows=[]
    for b in np.linspace(.25,1,181):
        r,tail=sum_tail(b,32768)
        rows.append(dict(b=b,cost=1+2*r,tolerance=2*tail,energy=(pi*b+sin(pi*b))/(pi*b*b),
            lower=1-exp(-2*r),upper=min(1.,2*(r+tail))))
    save('onepole-curve',rows)


def decision():
    # pi < 355/113, pi > 3.14. Lower bound for the first 64 outgoing modes.
    r=3/(355/113)**2-.25
    x=2*r-1/(3.14*.5*64)**2
    assert x-x*x/2+x**3/6-x**4/24>.102
    gap=.102
    mid=gap/2
    bias=.01
    n=ceil(log(100)/(mid-bias)**2)
    save('onepole-test',[dict(gap=gap,threshold=mid,bias=bias,n=n,
       count_gap=int(n*mid)+1,risk=exp(-n*(mid-bias)**2),previous=exp(-(n-1)*(mid-bias)**2))])


if __name__=="__main__":
    matrix_cases()
    time_checks()
    count()
    short()
    curve()
    decision()
