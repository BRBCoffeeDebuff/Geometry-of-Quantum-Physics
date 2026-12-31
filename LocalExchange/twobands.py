"""Two flat positive bands. Angular frequency in band widths, time in inverse widths."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import beta,comb,factorial
from scipy.integrate import quad
from scipy.signal import fftconvolve
from scipy.stats import irwinhall
pi=np.pi
def weights(n):
    return comb(n,np.arange(n+1))/2**n
def limit(n,r):
    if n<=r:return 0.
    assert n-1<=r
    p=weights(n)
    return (2*np.sqrt(p[1:]*p[:-1]).sum()*beta((n+1)/2,(n+1)/2)*
            (n-r)**n/factorial(n-1))
def quadrature(n,r):
    # Trace distance via numerical eigenvalues at each total frequency.
    hull=irwinhall(n)
    p=weights(n)
    sign=(-1.)**np.arange(n+1)
    def density(f):
        d=np.sqrt(p*np.maximum(hull.pdf(f-r*np.arange(n+1)),0))
        # Only populated slices enter the two hypothesis vectors.
        vec=d*sign
        return .5*sum(abs(np.linalg.eigvalsh(np.outer(d,d)-np.outer(vec,vec))))
    if n<=r:return 0.
    return sum(quad(density,(j+1)*r,j*r+n,epsabs=5.e-13,epsrel=1.e-11)[0] for j in range(n))
def cells(n,r,m):
    # Keep individual populated tones on a finite frequency lattice.
    gap=round(r*m)
    assert abs(gap-r*m)<1.e-10
    P=np.zeros(gap+m)
    P[:m]=P[-m:]=1/(2*m)
    S=P.copy()
    S[-m:]*=-1
    p=P.copy()
    cross=S.copy()
    for _ in range(n-1):
        p=fftconvolve(p,P)
        cross=fftconvolve(cross,S)
    # Rounding small negatives to zero only after cancellation.
    return np.sqrt(np.maximum(p*p-cross*cross,0)).sum()
def exact(n,r,s):
    def tri(q):return max(0.,1-abs(q))
    def phi(q):return tri(q)+s*(tri(q-r)+tri(q+r))/2
    return phi((n-1)*r/n)*phi(r/n)**(n-1)
def timed(n,r,s,L,dt,origin=0.):
    x=(np.arange(-round(L/dt),round(L/dt))+.5)*dt
    amp=np.sinc(x/(2*pi))/np.sqrt(2*pi)
    p=abs((1+s*np.exp(1j*r*x))*amp/np.sqrt(2))**2*dt
    # Factor the n-dimensional integral by independence, including the offset.
    z=np.exp(1j*(x+origin)*(r/n))
    val=((p@z)**(n-1))*(p@z.conj()**(n-1))
    return val.real,1-p.sum()**n
data=[]
for r in (1.5,2.,2.5,3.,4.5):
    first=int(r)+1
    for n in (first-1,first):
        v=limit(n,r)
        q=quadrature(n,r)
        a=cells(n,r,2048)
        assert abs(q-v)<1.e-8 and abs(a-v)<1.e-3
        for s in (1,-1):
            b=exact(n,r,s)
            y,loss=timed(n,r,s,4096.,.125)
            y2,_=timed(n,r,s,4096.,.125,23.1)
            assert max(abs(y-b),abs(y-y2))<1.e-3
            data.append(dict(r=r,n=n,sign=s,score=b,finite=y,shift=y2,miss=loss,
                             TV=v,integrated=q,cells=a,best=.5+.5*v))
save('twobands-data',data)
steps=[]
for m in (8,16,32,64,128,256,512,1024,2048):
    for n,r in ((2,1.5),(2,2.),(3,2.),(4,3.)):
        for L,dt in [(2.*m,.125),(4096.,8./m)]:
            val,miss=timed(n,r,1,L,dt)
            steps.append(dict(n=n,r=r,m=m,TV_error=abs(cells(n,r,m)-limit(n,r)),L=L,dt=dt,
                              timing_error=abs(val-exact(n,r,1)),miss=miss))
save('twobands-steps',steps)
seq=[]
for n in range(2,10):
    for f in (.01,.25,.5,.75,.95):
        r=n-1+f
        seq.append(dict(n=n,r=r,overlap=n-r,TV=limit(n,r),difference=exact(n,r,1)-exact(n,r,-1)))
save("twobands-series",seq)
fig,(A,B)=figure("twobands","When do different routes to the same total frequency meet?",size=(10.4,3.85))
for j,n in enumerate((2,3)):
    for k in range(n+1):
        row=6-(j*3+k)
        A.plot([2*k,2*k+n],[row,row],lw=6,color=[blue,orange][k%2],solid_capstyle='butt')
        A.text(2*k+n+.15,row,str(k),ha='left',va='center',fontsize=8)
A.axhline(3.5,ls=':',color=gray,lw=.8)
A.fill_between([2,3],2,3,color=green,alpha=.13,zorder=0)
A.set(yticks=[1.5,5],yticklabels=['3 copies','2 copies'],xlabel='Total frequency above minimum / band width',
      xlim=(-.2,10),ylim=(-.6,6.7))
A.set_title('Each bar counts upper-band choices',fontsize=10)
for f,col,style in [(.25,blue,'-'),(.75,orange,'--')]:
    z=[a for a in seq if a['overlap']==f]
    B.semilogy([a['n'] for a in z],[a['TV'] for a in z],'o'+style,color=col,label=f'Overlap {f:g} widths')
B.legend(fontsize=8)
B.set(xlabel='First useful number of copies',ylabel='Best difference in probabilities')
finish(fig,'twobands')
print(data[6:8],steps[-4:])
