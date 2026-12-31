"""41D. Count one selected diagonal current mode by two fermionic calculations."""
from math import factorial,comb,sqrt,pi,log,ceil,exp
import numpy as np
from common import save


def lower(state,depth,coeff,harmonic):
    result={}
    step=2*harmonic
    for word,amp in state.items():
        for j in range(step,4*depth):
            if (word>>j)&1 and not (word>>(j-step))&1:
                bits=(word>>(j-step+1))&((1<<(step-1))-1)
                sign=(-1)**bits.bit_count()
                new=word^(1<<j)^(1<<(j-step))
                value=sign*amp*coeff[j%2]/sqrt(harmonic)
                result[new]=result.get(new,0.)+value
    return {k:v for k,v in result.items() if abs(v)>1.e-14}


def rotate(d,depth,theta,phi):
    # Occupied in both arms below -d, exactly one spinor at every level
    # -d through d-1. Basis order is by energy, then by channel.
    assert depth>=d
    base=(1<<(2*(depth-d)))-1
    state={base:1.}
    vec=[np.cos(theta),np.sin(theta)*np.exp(1j*phi)]
    for j in range(depth-d,depth+d):
        state={s|(1<<(2*j+a)):z*v for s,z in state.items() for a,v in enumerate(vec)}
    return state


def moments(d,depth,theta,phi,h=1,mode=(1/sqrt(2),-1/sqrt(2))):
    state=rotate(d,depth,theta,phi)
    values=[]
    for j in range(d*d//h+2):
        values.append(sum(abs(v)**2 for v in state.values()))
        state=lower(state,depth,mode,h)
    assert values[-1]<1.e-10
    return np.array(values[:-1])


def determinant(d,theta,phi,h,radius):
    # Extract two independent polynomial coefficients by discrete Fourier sums.
    # The spinors are occupied columns.
    n=4*d
    V=np.kron(np.eye(2*d),np.array([[np.cos(theta)],[np.exp(1j*phi)*np.sin(theta)]]))
    B=np.kron(np.eye(2*d,k=h),np.diag([1,-1])/sqrt(2*h))
    powers=[np.eye(n)]
    for k in range(1,2*d//h+1):
        powers.append(B@powers[-1]/k)
    degree=d*d//h
    roots=radius*np.exp(2j*pi*np.arange(2*degree+3)/(2*degree+3))
    # On the complex two-torus use independent variables for the bra
    # and ket, avoiding high derivatives of the real-phase polynomial.
    a=np.array([sum(t**j*P for j,P in enumerate(powers))@V for t in roots])
    val=np.linalg.det(a.conj().transpose(0,2,1)[:,None,:,:]@a[None,:,:,:])
    coeff=np.fft.ifft(np.fft.fft(val,axis=1),axis=0)/len(roots)
    return np.diag(coeff)[:degree+1].real/radius**(2*np.arange(degree+1))


def law(factnorm):
    return np.array([sum((-1)**(l-k)*comb(l,k)*v for l,v in enumerate(factnorm) if l>=k)
                     for k in range(len(factnorm))])


def compare():
    rows=[]
    probs=[]
    curve=[]
    for d in [1,2,3]:
        for h in [1,2,3]:
            for deg,phi in [(0,0.),(22.5,0.),(45,0.),(45,1.2),(31,.74),(90,0.)]:
                angle=deg*pi/180
                M=moments(d,d+1,angle,phi,h)
                scaled=M/np.array([factorial(i) for i in range(len(M))])
                other=determinant(d,angle,phi,h,1.8)
                initial=determinant(d,angle,phi,h,1.)
                p=law(scaled)
                alt=law(other*np.array([factorial(i) for i in range(len(M))]))
                err=max(abs(p-alt))
                first=max(abs(p-law(initial*np.array([factorial(i) for i in range(len(M))]))))
                expected=max(0,2*d-h)*np.sin(2*angle)**2/(2*h)
                direct=M[1] if len(M)>1 else 0.
                assert max(err,-min(p),abs(p.sum()-1),abs(direct-expected))<1.e-9
                rows.append(dict(shift=d,h=h,deg=deg,phase=phi,blank=p[0],
                    one=p[1] if len(p)>1 else 0.,many=sum(p[2:]),mean=direct,
                    pairs=M[2] if len(M)>2 else 0.,det_error=err,unit_error=first))
                if h==1 and phi==0.:
                    probs.extend(dict(shift=d,deg=deg,k=i,prob=x,second=alt[i]) for i,x in enumerate(p))
        for angle in np.linspace(0,pi/2,91):
            M=moments(d,d,angle,0.)
            p=law(M/np.array([factorial(i) for i in range(len(M))]))
            curve.append(dict(shift=d,deg=angle*180/pi,blank=p[0],one=p[1],many=sum(p[2:])))
    save("resolved-data",rows)
    save("resolved-probs",probs)
    save("resolved-curve",curve)


def sample():
    rows=[]
    for d in [1,2,3]:
        for N in [4,8,16,32,64]:
            z=np.exp(-2j*pi*np.arange(N)/N)
            R=np.array([[1,-1],[1,1]])/sqrt(2)
            f=np.diag([1.,-1.])/sqrt(2)
            U=R[None,:,:]*np.stack([z**d,z**(-d)],axis=-1)[:,None,:]
            symbol=U.conj().transpose(0,2,1)@(f[None,:,:]/z[:,None,None])@U
            coeff=np.fft.ifft(symbol,axis=0)
            for depth in [1,2,3,5,8]:
                j=1+np.add.outer(np.arange(depth),np.arange(depth))
                C=coeff[j%N].transpose(0,2,1,3).reshape(2*depth,-1)
                sv=np.linalg.svd(C,compute_uv=False)
                value=sv@sv
                rows.append(dict(shift=d,n=N,depth=depth,mean=value,second_sv=sv[1],
                                 error=abs(value-(2*d-1)/2)))
    assert max(r['error'] for r in rows if r['n']==64 and r['depth']==8)<1.e-9
    save("resolved-grid",rows)


def decision():
    p=law(moments(2,3,pi/4,0.)/np.array([1,1,2,6,24]))[1]
    t=(1+p)/2
    gap=(1-p)/2-.02
    n=ceil(log(100)/(2*gap**2))
    save("resolved-test",[dict(one=p,threshold=t,n=n,count=int(t*n)+1,bias=.02,
                 risk=exp(-2*n*gap**2),previous=exp(-2*(n-1)*gap**2))])


if __name__=='__main__':
    compare()
    sample()
    decision()
