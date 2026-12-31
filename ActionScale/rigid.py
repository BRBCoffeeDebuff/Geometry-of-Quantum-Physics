"""Gaussian transition data, oriented clock, and tests of the phase ambiguity."""
from math import sqrt,exp,pi,log,sin,ceil
import numpy as np
from common import save

twists=(-1.,0.,.5,1.,.9,1.1)
intensities=(1.,.25,2.)


def kernel(z,w,c):
    return np.exp(-.5*np.abs(z-w)**2+1j*c*np.imag(z.conjugate()*w))


def ket(z,N):
    v=np.zeros(N+1,complex)
    v[0]=exp(-abs(z)**2/2)
    for i in range(1,N+1):
        v[i]=v[i-1]*z/sqrt(i)
    return v


def pair(z,c,N):
    return np.outer(ket(z*sqrt((1+c)/2),N),ket(z.conjugate()*sqrt((1-c)/2),N))


def truncated(c,I,N):
    F=pair(sqrt(I),c,N)
    v=np.abs(F)**2
    k=np.arange(N+1)
    levels=(k[:,None]-k[None,:]).ravel()
    freq=np.bincount(levels+N,weights=v.ravel(),minlength=2*N+1)
    return F,np.arange(-N,N+1),freq


def clock(c,I,M):
    # Advancing the waveform multiplies z by exp(-it).
    time=2*pi*np.arange(M)/M
    A=kernel(sqrt(I)+0j,sqrt(I)*np.exp(-1j*time),c)
    return np.fft.ifft(A).real


def compare():
    cuts=[]
    angles=[]
    data=[]
    for I in intensities:
        for c in twists:
            for M in (2,3,4,5,8,16,32,64,128):
                y=clock(c,I,M)
                z=sqrt(I)*np.exp(-2j*pi*np.arange(M)/M)
                G=kernel(z[:,None],z[None,:],c)
                e=np.linalg.eigvalsh(G)/M
                err=max(abs(np.sort(y)-e))
                assert err<1e-10
                angles.append(dict(I=I,c=c,samples=M,least=min(y),minus_one=y[-1],
                              normalization=y.sum(),eig_error=err))
            if abs(c)>1:
                assert min(y)<-1e-6
                continue
            for N in (2,4,8,12,20,32):
                F,k,p=truncated(c,I,N)
                Z=pair(1j*sqrt(I),c,N)
                delta=abs(np.vdot(F,Z)-kernel(sqrt(I)+0j,1j*sqrt(I),c))
                cuts.append(dict(I=I,c=c,cutoff=N,lost=max(0.,1-p.sum()),
                                 pair_error=delta,negative=p[k<0].sum()))
            folded=np.bincount(k%M,weights=p,minlength=M)
            err=max(abs(folded-y))
            assert delta<1e-8 and err<1e-8 and abs(p.sum()-1)<1e-8
            # Direct three-ket permutation expectation, using only the occupied
            # span of the three states for a compact permutation calculation.
            O=pair(0j,c,N)
            V=np.column_stack([u.ravel() for u in (O,F,Z)])
            R=np.linalg.qr(V)[1]
            joint=np.einsum("i,j,k->ijk",R[:,0],R[:,1],R[:,2])
            moment=np.vdot(joint,joint.transpose(1,2,0))
            reference=exp(-2*I)*np.exp(1j*c*I)
            assert abs(moment-reference)<1e-8
            data.append(dict(I=I,c=c,vacuum=abs(np.vdot(O,F))**2,
                      pair=abs(np.vdot(F,Z))**2,triangle_real=moment.real,
                      triangle_imag=moment.imag,phase=c*I,negative=p[k<0].sum(),
                      spectrum_error=err,triangle_error=abs(moment-reference)))
    save("rigid-data",data)
    save("rigid-cutoff",cuts)
    save("rigid-grid",angles)


def failures():
    phase=[]
    for width in (.25,.5,1.,2.,4.):
        for n in (3,4,5,7,9,13,17):
            x=np.linspace(-width,width,n)[:,None]
            K=np.exp(-.5*(x-x.T)**2+.2j*x*x.T*(x-x.T))
            e,V=np.linalg.eigh(K)
            phase.append(dict(width=width,n=n,least=e[0],significant=e[0]<-1e-8))
            if width==2. and n==7:
                save("rigid-vector",[dict(x=u,real=r.real,imag=r.imag)
                     for u,r in zip(x.ravel(),V[:,0])])
                assert e[0]<-1e-4
    save("rigid-phase",phase)
    alias=[]
    for M in (4,8,16,32,64):
        c=.5
        # Negative energy -1 and positive M-1 are indistinguishable at sampled times.
        def discrepancy(t):
            a=exp(-1)*np.exp((1+c)/2*np.exp(-1j*t)+(1-c)/2*np.exp(1j*t))
            b=exp(-1)*np.exp((1+c)/2*np.exp(-1j*t)+(1-c)/2*np.exp(-1j*(M-1)*t))
            return abs(a-b)
        trained=max(discrepancy(np.arange(M)*2*pi/M))
        held=discrepancy(pi/M)
        assert trained<1e-10 and held>.2
        alias.append(dict(samples=M,clock_cost=(1+c)/2+(M-1)*(1-c)/2,grid_error=trained,
                          half_step=held))
    save("rigid-alias",alias)


def experiment():
    rows=[]
    for I in intensities:
        for c in (0.,.5,.9,-1.):
            Q=exp(-2*I)*sin(I)
            alt=exp(-2*I)*sin(c*I)
            margin=abs(Q-alt)/2-.005
            N=ceil(2*log(100)/margin**2) if margin>0 else 0
            rows.append(dict(I=I,c=c,positive_prediction=Q,alternative=alt,
                    cutoff=.5*(Q+alt),margin=margin,triples=N,identifiable=margin>0))
    save("rigid-test",rows)


if __name__=="__main__":
    compare()
    failures()
    experiment()
