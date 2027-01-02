"""One occupied input versus ordinary two-counter data, including saturated meters."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
from math import comb
name='checktherate'
def mixer(n,T,index=0):
    j=np.arange(1,n+1)
    k=np.diag(np.sqrt(j*(n+1-j)),-1)
    v=expm(np.arccos(np.sqrt(T))*(k-k.T))[:,index]
    return abs(v)**2
def classify(n,T,eA,eB,K,spare=False):
    # Fock amplitudes, then two independent loss channels
    dist=mixer(n,T,int(spare))
    A=quiet=0.
    pat=np.zeros((2,2))
    for j,p in enumerate(dist):
        a=n-j
        q=(1-eB)**j
        v=binom.pmf(np.arange(a+1),a,eA)
        y=v@np.minimum(np.arange(a+1),K)
        A+=p*y;quiet+=p*y*q
        pat+=p*np.outer([v[0],1-v[0]],[q,1-q])
    return A,quiet,pat
def direct(n,a,b,k):
    tot=quiet=0.
    for i in range(n+1):
        z=min(i,k)*comb(n,i)*a**i
        tot+=z*(1-a)**(n-i)
        quiet+=z*(1-a-b)**(n-i)
    return tot,quiet
def run():
    rows=[]
    for T,eA,eB in [(.5,1.,1.),(.5,.8,.8),(.43,.9,.57),(.86,.85,.69)]:
        a,b=T*eA,(1-T)*eB
        for K in [1,2,5,50]:
            c=1-2*b/(2-a) if K==1 else 1-b
            for n in [0,1,2,3,5,9,22]:
                A,Q,P=classify(n,T,eA,eB,K)
                X,Y=direct(n,a,b,K)
                err=max(abs(X-A),abs(Y-Q))
                assert err<1.e-8
                assert Q-c*A<=(1-c)*a*(n==1)+1.e-8
                if n==2:assert abs(Q-c*A)<1.e-8
                if K>=n and n>0:assert abs(Y/X-(1-b)**(n-1))<1.e-8
                rows.append(dict(T=T,etaA=eA,etaB=eB,clip=K,n=n,mean=A,quiet=Q,score=Q-c*A,
                    p00=P[0,0],p10=P[1,0],p01=P[0,1],p11=P[1,1],error=err))
    save(name+'-data',rows)
    A,Q,P=classify(2,.5,1.,1.,1,True)
    assert P[1,1]<1.e-12 and Q-A/3>.3
    trials=[]
    for n in [1,2,3,8,17]:
        for t in [.21,.71828151648,np.pi/4,1.19]:
            j=np.arange(1,n+1)
            E=np.diag(np.sqrt(j*(n+1-j)),-1)
            z=expm(t*(E-E.T))[:,0]
            C=np.array([[z@np.diag(np.arange(n,-1,-1))@z,z@E@z],
                        [z@E.T@z,z@np.diag(np.arange(n+1))@z]])/n
            u=np.array([np.cos(t),np.sin(t)])
            err=np.max(abs(C-np.outer(u,u)))
            assert err<1.e-8
            trials.append(dict(n=n,prob=1/n,mean=1.,width=n,time=t,source=C[0,0],coherence=C[1,0],
                          pad=C[1,1],error=err))
    save(name+'-trials',trials)
    rng=np.random.default_rng(8613)
    prior=np.array([.2,.7,.1])
    main=[]
    c=1-2*.39/(2-.39)
    for title,pr,s in [('mixture',prior,False),('pairs',np.array([.5,0,.5]),False),
                       ('spare',np.array([0.,0.,1.]),True)]:
        p=sum(pr[n]*classify(n,.5,.8,.8,1,s and n==2)[2] for n in [0,1,2])
        counts=rng.multinomial(10000,p.ravel())
        z=(counts[2]*(1-c)-counts[3]*c)/1.e4
        lower=(z-.005-np.sqrt(np.log(100)/2.e4))/(.41*(1-c))
        main.append(dict(case=title,n00=counts[0],n10=counts[2],n01=counts[1],n11=counts[3],
                     empirical=z,p1_lower=max(0.,lower),p1_actual=pr[1],valid=int(not s)))
    save(name+'-records',main)
    fig,(a,b)=figure(name,'What a complete mean intensity trace misses',(10.6,4))
    t=np.linspace(0,np.pi/2,161)
    a.plot(2*t/np.pi,np.sin(t)**2,color=blue,label='Single input')
    for n,col,mark in [(2,orange,'o'),(17,green,'x')]:
        d=[x for x in trials if x['n']==n]
        a.scatter([2*x['time']/np.pi for x in d],[x['pad'] for x in d],color=col,
                  label='Vacuum or '+str(n),marker=mark,s=45,facecolors='none' if mark=='o' else col)
    a.set(title='Same mean, any collective width',xlabel='Fraction of an optical transfer',ylabel='Mean at the pad')
    a.legend(fontsize=8)
    n=np.arange(1,10)
    for k,l,col in [(1,'Click only',orange),(2,'Clip at two',green),(50,'Linear',blue)]:
        vals=[direct(i,.4,.4,k) for i in n]
        b.plot(n,[Q/A for A,Q in vals],'o-',label=l,color=col)
    b.set(title='Tap the source before the unknown dynamics',xlabel='Occupation on a nonempty launch',ylabel='Quiet-weighted / total meter reading')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
