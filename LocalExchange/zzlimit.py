"""Compare local sign experiments with repeated pulses. All mixture weights integrated before decisions."""
from common import np,save,figure,finish,blue,orange,green,gray
from zzcopies import column,joint,tangent
from scipy.special import ndtr,roots_legendre,gammainc,gammaln,gammaincc
from scipy.integrate import quad
name='zzlimit'

def gram(R,n):
    u,w=roots_legendre(n);u=(u+1)*R/2;w*=R/2
    a=np.sqrt(w[:,None]*w[None,:])
    D=a*np.exp(-.5*(u[:,None]-u[None,:])**2)
    S=a*np.exp(-.5*(u[:,None]+u[None,:])**2)
    # Even and odd sectors of the reflected Gram matrix. The sign interchanges them.
    def root(M):
        v,U=np.linalg.eigh(M)
        return U*np.sqrt(np.maximum(v,0))
    return R-np.linalg.svd(root(D+S).T@root(D-S),compute_uv=False).sum()

def number(R,n):
    j=np.arange(0,n,2)[:,None];k=np.arange(1,n,2)[None,:];s=(j+k+1)/2
    B=np.exp(gammaln(s)-.5*(gammaln(j+1)+gammaln(k+1)))*gammainc(s,R*R)
    return R-np.linalg.svd(B,compute_uv=False).sum()
def H(a):
    return np.exp(-a*a/2)/np.sqrt(2*np.pi)-a*ndtr(-a)
def window():
    J=quad(lambda u:np.exp(-4*u*u)/(1+np.sqrt(-np.expm1(-4*u*u))),0,9)[0]
    Q=1/np.sqrt(2*np.pi)
    Rlist=[.25,.5,1,2,4,8,12,16,32,64]
    data=[]
    for R in Rlist:
        n=max(48,int(3*R+20));c=gram(R,n);d=gram(R,2*n)
        a=b=tail=None
        if R<=16:
            N=int(R**2+12*R+52)
            a=number(R,N);b=number(R,N+32)
            tail=2*R*np.sqrt(gammainc(N,R**2))
            assert abs(d-b)<1.e-6 and abs(d-a)<1.e-6
        pair=quad(lambda u:np.exp(-4*u*u)/(1+np.sqrt(-np.expm1(-4*u*u))),0,R)[0]
        assert abs(c-d)<1.e-6 and pair<=d+1.e-9 and d<=Q-H(2*R)+1.e-9
        delta=min(.25,(4.5/R)**2);t=np.sqrt(delta)*R
        bound=d/np.sqrt(1-delta)+2*H(t)/np.sqrt(delta)
        data.append(dict(R=R,risk=d,normalized=d/(2*R),nodes=2*n,change=abs(c-d),number=a,
                        number_refined=b,tail_bound=tail,pair=pair,homodyne=Q-H(2*R),dephased=R,
                        split=delta,upper_formula=min(Q,bound),infinite_pair=J,infinite_homodyne=Q))
    save(name+'-data',data)
    return data

def repeats():
    data=[]
    for p,T in [(.7,4),(.5,4),(.25,2)]:
        speed=tangent(p,T)[2]
        old={}
        for N in [128,256]:
            q,w=roots_legendre(N);q=(q+1)/2;w/=2
            v=column(p,np.r_[p-p*q,p+(1-p)*q],T)
            for n in [3,15,63,255,1023,4095]:
                r=joint(v,np.r_[p*w,(1-p)*w],n)
                if N==128:old[n]=r
                else:data.append(dict(p=p,T=T,speed=speed,n=n,error=r,scaled=r*np.sqrt(n)*speed,
                              refinement=abs(r-old[n])))
    save(name+'-trials',data);return data

def charts(D,A):
    fig,(a,b)=figure(name,'The same decision near three different crossings',(10.9,4.15))
    L=D[-1];t=[r['R'] for r in D]
    a.semilogx(t,[r['risk'] for r in D],'o-',ms=4,color=blue,label='joint optimum')
    a.semilogx(t,[r['pair'] for r in D],'--',color=gray,label='given magnitude')
    a.semilogx(t,[r['homodyne'] for r in D],'-',color=orange,label='quadrature sign')
    a.set(xlabel='Half-width R of the possible displacements',ylabel='Integrated error (unnormalized)',
          title='One displaced coherent state')
    a.legend(fontsize=8,loc='lower right')
    for (p,T),c in zip([(.7,4),(.5,4),(.25,2)],[blue,orange,green]):
        B=[r for r in A if r['p']==p]
        b.semilogx([r['n'] for r in B],[r['scaled'] for r in B],'o-',color=c,ms=4,label=f'p = {p:g}, T = {T}')
    b.axhline(L['risk'],color=gray,ls='--',label='wide-window estimate')
    b.legend(fontsize=8,loc='lower right')
    b.set(xlabel='Copies n',title='Identical photons from the programmed star',ylabel='Error × √n × ray speed')
    for ax in (a,b):ax.grid(alpha=.18)
    finish(fig,name)
if __name__=='__main__':charts(window(),repeats())
