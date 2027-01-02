"""One hidden setting per block. Compute exact outcome laws and integrated mixture decisions."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import propagate,adaptive
from zerotrace import answers
from scipy.special import betainc,roots_legendre
from scipy.integrate import solve_ivp,quad
name='zzcopies'
alpha=-.18624169564223672

def column(p,x,T,k=128):
    X=np.c_[x,1-x];v=propagate(np.tile([p,1-p],(len(x),1)),X,T,int(k*T))
    return v/np.linalg.norm(v,axis=1)[:,None]

def tangent(p,T):
    def diff(s,y):
        H=np.diag([-.2+1.4*s*s*(3-2*s),.5,.5]);H[0,1:]=H[1:,0]=.4*np.sin(np.pi*s)**2/np.sqrt(2)
        A=np.diag([0.,.25/p,-.25/(1-p)])
        return -1j*T*np.r_[H@y[:3],H@y[3:]+A@y[:3]]
    r=solve_ivp(diff,(0,1),np.array([1.,0,0,0,0,0],complex),method='DOP853',atol=1.e-14,rtol=1.e-12)
    y=r.y[:,-1];a=y[:3];b=y[3:]-a*np.vdot(a,y[3:]);s=np.linalg.norm(b)
    eps=1.e-5
    v=column(p,p+np.array([-eps,0.,eps]),T,256)
    diff=(v[2]-v[0])/(2*eps)
    slope=(answers(v,T*alpha)[0][2,1]-answers(v,T*alpha)[0][0,1])/(2*eps)
    # derivative of the centered output analytically using the known tie symmetry
    bprime=(np.exp(1j*T*alpha)*a[0].conj()*(y[5]-y[4])/np.sqrt(2)).real
    check=max(abs(diff-y[3:]).max(),abs(bprime-slope))
    assert check<1.e-6 and 0<bprime<=s+1.e-9
    return a,b/s,s,bprime,check

def joint(v,wt,n):
    J=np.r_[np.ones(len(wt)//2),-np.ones(len(wt)//2)]
    G=(v.conj()@v.T)**n*np.sqrt(np.outer(wt,wt))
    d,U=np.linalg.eigh(G)
    B=np.sqrt(np.maximum(d,0))[:,None]*U.conj().T
    return (1-abs(np.linalg.eigvalsh((B*J)@B.conj().T)).sum())/2

def small(v,wt,n):
    # Full density matrices, with an intentionally wrong independent redraw in each half.
    def power(A):
        z=1.
        for _ in range(n):z=np.kron(z,A)
        return z
    a=b=0.
    for V,W,sign in zip(np.split(v,2),np.split(wt,2),[1,-1]):
        h=sum(w*np.outer(z,z.conj()) for w,z in zip(W,V))/W.sum()
        a+=sign*W.sum()*power(h)
        b+=sign*sum(w*power(np.outer(z,z.conj())) for w,z in zip(W,V))
    err=lambda z:(1-abs(np.linalg.eigvalsh(z)).sum())/2
    return err(a),err(b)

def test(p,T,N,sizes):
    a,b,lam,slope,check=tangent(p,T)
    u,w=roots_legendre(N);u=(1+u)/2;w=w/2
    x=np.r_[p-p*u,p+(1-p)*u];wt=np.r_[p*w,(1-p)*w]
    v=column(p,x,T);q=answers(v,T*alpha)[0][:,1]
    g=(v@a.conj()*(v@b.conj()).conj()).real+.5
    right=np.where(x>p,q,1-q);ref=np.where(x>p,g,1-g)
    assert min(right)>.5
    h=min(p,1-p);v1=column(p,p-h*u,T);v2=column(p,p+h*u,T)
    F=np.minimum(1,abs((v1.conj()*v2).sum(1))**2)
    idx=[0,N//2,N,2*N-1]
    step=abs(v[idx]-column(p,x[idx],T,64)).max()
    ad=max(abs(v[i]-adaptive(np.array([p,1-p]),np.array([x[i],1-x[i]]),T,np.zeros(2))).max() for i in idx)
    assert max(step,ad)<1.e-7
    d=.5*h;pair=column(p,p+np.array([-d,d]),T);F0=abs(np.vdot(*pair))**2
    integ=quad(lambda r:np.exp(-4*r*r)/(1+np.sqrt(-np.expm1(-4*r*r))),0,8)[0]
    R=[]
    for n in sizes:
        def err(prob):return wt@betainc((n+1)//2,(n+1)//2,1-prob)
        fn=F**n;lo=h*(w@(fn/(1+np.sqrt(1-fn))))
        jt=joint(v,wt,n) if n<=63 else None
        wrong=exact=None
        if n<=3:
            wrong,exact=small(v,wt,n)
            assert abs(jt-exact)<1.e-7
        if jt is not None:assert lo<=jt+1.e-7 and jt<=min(err(right),err(ref),h)+1.e-7
        R.append(dict(p=p,T=T,n=n,order=N,array=err(right),tangent=err(ref),joint=jt,
               informed_lower=lo,pair=.5*F0**n/(1+np.sqrt(1-F0**n)),wrong_redraw=wrong,tensor=exact,
               ray_speed=lam,slope=slope,min_tangent_prob=ref.min(),step=step,dop=ad,deriv=check,
               lower_limit=integ/lam,efficient_limit=1/np.sqrt(2*np.pi)/lam,
               array_limit=1/np.sqrt(2*np.pi)/slope))
    return R

def study():
    R=[];C=[];K=[1,3,7,15,31,63,255,1023,4095,16383]
    for p,t in [(.7,4),(.5,4),(.25,2)]:
        A=test(p,t,96,K);B=test(p,t,192,K)
        for a,b in zip(A,B):
            keys=['array','informed_lower','tangent']+(['joint'] if b['joint'] is not None else [])
            bias=max(abs(a[k]-b[k]) for k in keys)
            if b['n']<=63:assert bias<1.e-6
            C.append(dict(p=p,T=t,n=b['n'],max_quadrature_change=bias,
                          array_relative=abs(b['array']*np.sqrt(b['n'])/b['array_limit']-1),
                          lower_relative=abs(b['informed_lower']*np.sqrt(b['n'])/b['lower_limit']-1)))
        R.extend(B)
    save(name+'-data',R);save(name+'-trials',C)
    return R[:len(K)]
def chart(A):
    fig,(a,b)=figure(name,'Near a tie, more identical photons buy accuracy slowly',(10.8,4.15))
    n=np.array([r['n'] for r in A])
    for k,c,l in [('array',orange,'fixed array'),('tangent',green,'tangent'),('joint',blue,'joint optimum'),
                  ('informed_lower',gray,'informed bound')]:
        y=np.array([r[k] for r in A if r[k] is not None]);t=n[:len(y)]
        a.loglog(t,y,'o-',ms=4,color=c,label=l)
        b.semilogx(t,np.sqrt(t)*y,'o-',ms=4,color=c,label=l)
    a.loglog(n[:5],[r['pair'] for r in A[:5]],'--',color=gray,label='one separated pair')
    for k,c in [('array_limit',orange),('efficient_limit',green),('lower_limit',gray)]:
        b.axhline(A[0][k],ls=':',color=c,lw=1.3)
    a.set(title='70/30, duration 4',ylabel='Mean error probability',ylim=(.001,1))
    b.set(title='Horizontal guides are local predictions',ylabel='Mean error × √n')
    for ax in [a,b]:ax.grid(alpha=.18);ax.set_xlabel('Copies of one launch, n')
    a.legend(ncol=2,fontsize=8,loc='lower left')
    finish(fig,name)
if __name__=='__main__':chart(study())
