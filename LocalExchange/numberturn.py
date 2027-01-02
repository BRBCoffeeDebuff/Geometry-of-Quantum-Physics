"""Compile a periodic occupation response, propagate a two-state probe, test aliases."""
from common import np,save,figure,finish,blue,orange,green,gray
name="numberturn"
tau=2*np.pi
def harmonic(p):
    n=len(p)
    k=np.arange(n)
    return np.fft.fft(p)*(n-k)/n**2

def factor(p):
    # Fejer-Riesz via reciprocal roots. Each zero sample fixes a unit-circle root.
    n=len(p)
    c=harmonic(p)
    poly=np.r_[c[:0:-1].conj(),c]
    assert abs(c[-1])>1.e-10
    roots=list(np.roots(poly[::-1]))
    selected=[]
    for k in np.where(p==0)[0]:
        u=np.exp(1j*tau*k/n)
        selected.append(u)
        for _ in range(2):
            z=min(roots,key=lambda z:abs(z-u))
            assert abs(z-u)<1.e-4
            roots.remove(z)
    selected+=sorted(roots,key=abs)[:len(roots)//2]
    a=np.poly(selected)[::-1]
    return a*np.sqrt(c[0].real)/np.linalg.norm(a)

def compile_probe(p):
    # Strip a factor I-P+zP from the left, then evolve in reverse order.
    A=np.stack([factor(1-p),factor(p)],axis=1)
    ps=[]
    while len(A)>1:
        v=A[-1]/np.linalg.norm(A[-1])
        P=np.outer(v,v.conj())
        ps.append(P)
        A=A[:-1]@(np.eye(2)-P).T+A[1:]@P.T
    return A[0]/np.linalg.norm(A[0]),ps[::-1]

def evolve(ctrl,u,bad=False):
    v,ps=ctrl
    a=np.tile(v,(len(u),1))
    for i,P in enumerate(ps):
        angle=tau*u/(len(ps)+1)*(1.01 if bad and i==0 else 1.)
        a+=np.expm1(1j*angle)[:,None]*(a@P.T)
    assert np.max(abs(np.sum(abs(a)**2,axis=1)-1))<2.e-12
    return a

def direct(p,u):
    # Uniform pointer and an inverse Fourier transform followed by weighted bins.
    n=len(p)
    a=np.exp(1j*tau/n*np.outer(u,np.arange(n)))
    return abs(np.fft.fft(a,axis=1)/n)**2@p

def score(amps,K):
    j=np.arange(K+1)
    early=.192*((4*j-1)*.2**j)@abs(amps[:K+1,1])**2
    late=0.
    for m in range(1,K+1):
        k=np.arange(1,m+1)
        x=np.sqrt(k*(m+1-k))
        for branch in amps[:m+1].T:
            link=x*branch[1:]*branch[:-1].conj()
            X=np.diag(link,-1)+np.diag(link.conj(),1)
            late+=1.2288*.2**m*np.maximum(0,np.linalg.eigvalsh(X)).sum()
    return early,late

def run():
    rows=[];trials=[];controls=[]
    for label,target in [('half',[.16775,.44625]),('quarter',[.3396,.45,.76,.85])]:
        for n in [3,4,5,6,8,10,12,16,24]:
            if n<=len(target):continue
            p=np.ones(n);p[:len(target)]=target
            v,ps=ctrl=compile_probe(p)
            for i,P in enumerate([np.outer(v,v.conj())]+ps):
                controls.append(dict(case=label,period=n,step=i,p00=P[0,0].real,
                              p01re=P[0,1].real,p01im=P[0,1].imag,p11=P[1,1].real))
            u=np.linspace(-.5,n+.5,2049)
            grid=abs(evolve(ctrl,u)[:,1])**2
            err=np.max(abs(grid-direct(p,u)))
            j=np.arange(max(32,2*n+1))
            amps=evolve(ctrl,j)
            broken=evolve(ctrl,j,True)
            b=abs(amps[:,1])**2
            integer=np.max(abs(b-p[j%n]))
            assert integer<1.e-7 and err<1.e-7 and 1-b[n]>.65
            early,late=score(amps,28)
            coarse=score(amps,20)
            assert np.max(abs(np.array(coarse)-[early,late]))<2.e-11
            bad=abs(broken[:,1])**2
            for k in range(n+2):
                trials.append(dict(case=label,period=n,j=k,wanted=target[k] if k<len(target) else 1.,
                                   actual=b[k],wrong_angle=bad[k]))
            rows.append(dict(case=label,period=n,width_turns=(n-1)/n,
                             integer_error=integer,grid_error=err,wrap=b[n],early=early,
                             late=late,wrong_max=np.max(abs(bad[:n]-p))))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-controls',controls)
    fig,(a,b)=figure(name,'A finite sequence repeats its early answer',(10.9,3.85))
    u=np.linspace(-.25,13.25,1451)
    for n,c in [(6,orange),(12,blue)]:
        p=np.ones(n);p[:2]=[.16775,.44625]
        ctrl=compile_probe(p)
        j=np.arange(14)
        a.plot(u,abs(evolve(ctrl,u)[:,1])**2,color=c,lw=1.5,label=f'{n-1} pushes')
        a.scatter(j,abs(evolve(ctrl,j)[:,1])**2,color=c,s=17)
    a.set(xlabel='Early occupation (integer dots)',ylabel='Probability of yes',
          title='A false return to the vacuum response',ylim=(.07,1.06))
    a.legend(loc='lower center',ncol=2,fontsize=8)
    for label,c,l in [('half',blue,'Half target'),('quarter',green,'Quarter example')]:
        d=[r for r in rows if r['case']==label and r['period']<20]
        b.semilogy([r['width_turns'] for r in d],
            [abs(r['early']-(.096 if label=='half' else .048)) for r in d],'o-',ms=4,color=c,label=l)
    b.axvline(1,ls=':',color=gray)
    b.set(xlabel='Integrated phase spread in turns',ylabel='Early contrast error',
          title='Thermal weighting hides the repeats')
    b.legend(fontsize=8)
    finish(fig,name)

if __name__=='__main__':run()
