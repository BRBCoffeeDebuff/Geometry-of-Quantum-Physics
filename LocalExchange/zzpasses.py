"""One photon in a register of paths. Count both the forward and inverse devices in each step."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import adaptive
from zzcopies import column,alpha,answers,tangent,joint
from zerotrace import effects
from scipy.special import roots_legendre,sici
name='zzpasses'

def taper(M,flat=False):
    k=np.arange(1,M+1)
    a=np.ones(M) if flat else np.sin(k*np.pi/(M+1))
    return a/np.linalg.norm(a)
def second(q,c):
    k=np.arange(1,len(c));phase=np.arccos(np.clip(1-2*q,-1,1))
    correl=np.correlate(c,c,mode='full')[len(c):]
    return .5-2*np.cos(np.outer(phase,k))@(np.sin(np.pi*k/2)*correl/(np.pi*k))

def direct(p,T,x,M):
    # Dilate the two effects and iterate the actual two reflections.
    v=adaptive(np.array([p,1-p]),np.array([x,1-x]),T,np.zeros(2))
    def root(e):
        d,U=np.linalg.eigh(e)
        return (U*np.sqrt(np.maximum(d,0)))@U.conj().T
    V=np.vstack([root(e) for e in effects(2,T*alpha)])
    a=V@v;a/=np.linalg.norm(a)
    W=(2*np.outer(a,a.conj())-np.eye(6))@np.diag([1,1,1,-1,-1,-1])
    assert np.max(abs(W@W.conj().T-np.eye(6)))<1.e-10
    B=[a]
    for _ in range(M-1):B.append(W@B[-1])
    u,w=roots_legendre(max(128,2*M))
    def part(t):
        out=np.exp(-1j*np.outer(t+u*np.pi/2,np.arange(M)))@(np.array(B)*taper(M)[:,None])
        return w@(abs(out)**2).sum(1)/4
    true=part(np.pi)
    theory=second(answers(v[None,:],T*alpha)[0][:,1],taper(M))[0]
    assert abs(true-theory)<1.e-7 and abs(true+part(0)-1)<1.e-7
    return dict(p=p,T=T,x=x,modes=M,formula=theory,integrated=true,change=abs(true-theory))
def compute(p,T,N):
    u,w=roots_legendre(N);u=(u+1)/2;w/=2
    x=np.r_[p-p*u,p+(1-p)*u];wt=np.r_[p*w,(1-p)*w]
    v=column(p,x,T)
    q=answers(v,T*alpha)[0][:,1];slope=tangent(p,T)[3]
    # First absolute moment of the limiting sine-window density.
    moment=2*sici(np.pi)[0]-4/np.pi
    out=[]
    for M in [2,4,8,16,32,64,128,256,512]:
        def err(flat):
            z=second(q,taper(M,flat))
            assert min(z)>=-1.e-10 and max(z)<=1+1.e-10
            return wt@np.where(x<p,z,1-z)
        n=2*M-1;r=err(False);eta=.995**n
        copies=None if N>256 else joint(v,wt,n)
        out.append(dict(p=p,T=T,modes=M,passes=n,error=r,flat=err(True),scaled=n*r,
                      predicted=moment/slope,slope=slope,erased=.5,missing=1-eta,
                      loss_guess=eta*r+.5*(1-eta),loss_prior=eta*r+min(p,1-p)*(1-eta),copies=copies))
    return out
def study():
    data=[];trials=[]
    for p,T in [(.7,4),(.5,4),(.25,2)]:
        A=compute(p,T,256);B=compute(p,T,512)
        for a,b in zip(A,B):
            b['copies']=a['copies'];b['refinement']=max(abs(a[k]-b[k]) for k in ['error','flat'])
            data.append(b)
        for M in [4,16,128]:
            for x in [.01,.5*p,p,p+.00001,(p+1)/2,.99]:
                trials.append(direct(p,T,x,M))
    save(name+'-data',data);save(name+'-trials',trials)
    return data[:len(A)]
def chart(A):
    fig,(a,b)=figure(name,'Reusing the interaction changes the cost of a decision',(10.9,4.15))
    n=np.array([r['passes'] for r in A])
    for k,c,l in [('error',blue,'coherent passes'),('copies',gray,'independent copies'),('loss_prior',orange,'0.5% loss per pass')]:
        a.loglog(n,[100*r[k] for r in A],'-o',ms=4,color=c,label=l)
    for k,c,l in [('error',blue,'sine weights'),('flat',orange,'equal weights')]:
        b.semilogx(n,n*np.array([r[k] for r in A]),'-o',ms=4,color=c,label=l)
    b.axhline(A[-1]['predicted'],color=green,ls=':',label='sine limit')
    for ax in [a,b]:
        ax.set_xlabel('Scheduled uses of the device');ax.grid(alpha=.18);ax.legend(fontsize=8)
    a.set(title='70/30, duration 4',ylabel='Mean error (%)')
    b.set(title='How the paths are weighted matters',ylabel='Error × scheduled uses')
    finish(fig,name)
if __name__=='__main__':chart(study())
