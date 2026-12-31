"""Two exponential action scores over translations of a warped fundamental."""
from math import log,ceil
import numpy as np
from scipy.stats import poisson
from common import save

def power(b,d):
    n=np.arange(1,d+1,dtype=float)
    return n*(1-b**2)**2*b**(2*n-2)


def pulse(p,angles):
    return np.sqrt(p)[None,:]*np.exp(1j*np.outer(angles,np.arange(1,len(p)+1)))


def law(p,case):
    n=len(p)
    z=np.eye(n,dtype=complex)
    a=.5*np.ones(n)
    b=a**2
    if case=='second twice':
        a[1],b[1]=.25,1/16
    if case=='sixth twice':
        a[-1],b[-1]=.25,1/16
    if case=='random':
        a[1],b[1]=.625,.53125
    if case=='loss':
        a[1],b[1]=.6,.4
    if case=='tilt' or case=='missing direction':
        j,k=(0,1) if case=='tilt' else (0,3)
        # First rotated component is exactly dark for the original real pulse.
        r,t=np.sqrt(p[[j,k]]/np.sum(p[[j,k]]))
        z[np.ix_([j,k],[j,k])]=[[t,-r],[r,t]]
        a[j],b[j]=.25,1/16
    return z,a,b


def moments(p,case,m,mu,L):
    theta=np.arange(m)*2*np.pi/m
    x=pulse(p,theta)
    z,a,b=law(p,case)
    A=z.conj().T@np.diag(a)@z
    B=z.conj().T@np.diag(b)@z
    D=B-A+.25*np.eye(len(p))
    R=x.T@x.conj()/m
    expected=np.trace(R@D).real
    e=lambda M:np.einsum("ij,jk,ik->i",x.conj(),M,x).real
    c=np.exp(-mu/4)
    F=np.exp(mu*(e(B)-1))-c*np.exp(mu*(e(A)-1))
    # Sum occupation probabilities separately in the rotated output basis.
    U=abs(x@z.T)**2*mu
    n=np.arange(L)
    mass=poisson.pmf(n[None,None,:],U[:,:,None])
    def mean(values):
        return np.prod(np.sum(mass*values[None,:,None]**n,axis=-1),axis=1)
    F2=mean(b)-c*mean(a)
    gap=np.linalg.eigvalsh(R)[0]
    bound=mu*np.exp(-1.25*mu)*expected
    assert np.min(F)>-1e-12 and np.mean(F)>=bound-1e-12
    err=np.max(abs(F-F2))
    if L>=24:
        assert err<1e-9
    return dict(mean=F.mean(),first=F[0],largest=F.max(),bound=bound,
                gram_min=max(0.,gap),single_error=np.linalg.norm(D,ord=2),
                occupation_error=err,omitted_bound=2*np.max(np.sum(poisson.sf(L-1,U),axis=1)))


def experiments():
    base=[]
    grid=[]
    for name,h in [('clock',.6),('second clock',.8),('flat',0)]:
        p=power(h,6) if h else np.ones(6)
        p=p/p.sum()
        for mu in [1.,.5]:
            for case in ['correct','second twice','sixth twice','random','loss','tilt','missing direction']:
                base.append(dict(source=name,mu=mu,case=case,**moments(p,case,64,mu,24)))
                if name=='clock' and mu==1. and case=='second twice':
                    v=base[-1]['mean']
                    c=np.exp(-.25)
                    width=1-c+c*c/4
                    N=ceil(log(100)*width**2/(2*(v/2-.001)**2)) if v/2>.001 else ''
                    save('harmonics-test',[dict(correct=0,alternate=v,cut=v/2,
                                               bias=.001,risk=.01,score_range=width,trials=N)])
        for case in ['second twice','tilt','missing direction']:
            for m in [1,2,3,4,6,8,16,32,64,128,256]:
                for L in [3,6,12,24]:
                    grid.append(dict(source=name,case=case,times=m,L=L,
                                     **moments(p,case,m,1.,L)))
    save("harmonics-data",base)
    save("harmonics-grid",grid)


def shape():
    rows=[]
    for b in [.6,.8]:
        for d in [2,4,6,10,20,40,80]:
            n=np.arange(1,d+1)
            q=power(b,d)
            total=(1+b*b)/(1-b*b)
            for L in [128,256,1024]:
                w=np.exp(2j*np.pi*np.arange(L)/L)
                t=(w-b)/(1-b*w)
                fft=np.fft.fft(t)/L
                error=max(abs(n*abs(fft[n])**2-q))
                if L>=256:
                    assert error<1e-9
                rows.append(dict(b=b,modes=d,points=L,omitted_action=max(0.,1-q.sum()),
                                 omitted_energy_fraction=max(0.,1-q@n/total),
                                 second_fraction=q[1]/q.sum(),last_fraction=q[-1]/q.sum(),
                                 condition=q.max()/q.min(),power_error=error))
    save('harmonics-shape',rows)


def dark():
    # Two-occupation states |101> and |020> have the same angular harmonic 4.
    p=power(.6,6)
    p=p/p.sum()
    h=np.array([np.sqrt(2*p[0]*p[2]),p[1]])
    d=np.array([h[1],-h[0]])/np.linalg.norm(h)
    noise=(.125-.25)**2*(2/3)+(.5-.25)**2/3
    rows=[]
    for source in ['time','independent','single pair']:
        for mu in [1.,.5]:
            t=2*np.pi*np.arange(128)/128
            x=pulse(p,t)
            if source=='independent':
                # An additional independent phase on harmonic two suffices for this pair.
                x[:,1]*=np.exp(1j*t)
            if source=='single pair':
                x[:,1]=0
                x/=np.linalg.norm(x,axis=1)[:,None]
            amp=np.stack([x[:,0]*x[:,2],x[:,1]**2/np.sqrt(2)],axis=1)
            mean=np.mean(abs(amp@d)**2)
            W=noise*np.exp(-mu)*mu**2*mean
            F2=np.exp(mu*(.25-1))+W
            Fhalf=np.exp(.5*mu*(.25-1))+noise*np.exp(-mu/2)*(.5*mu)**2*mean
            rows.append(dict(probe=source,mu=mu,excess=W,
                             direct_second=F2,square_mean_half=Fhalf**2,
                             hidden_score_variance=noise))
    save('harmonics-dark',rows)
    save('harmonics-coverage',[dict(probe='one time',span=1),
                                dict(probe='six times',span=np.linalg.matrix_rank(
                                    pulse(p,np.arange(6)*2*np.pi/6))),
                                dict(probe='same frequency twice',span=np.linalg.matrix_rank(
                                    np.exp(2j*np.pi*np.outer(np.arange(6)/6,[1,1])))),
                                dict(probe='one omitted',span=np.linalg.matrix_rank(
                                    pulse(np.r_[p[:-1],0],np.arange(6)*2*np.pi/6)))])


if __name__=='__main__':
    experiments()
    shape()
    dark()
