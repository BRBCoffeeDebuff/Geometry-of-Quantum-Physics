"""Peak of the trace of a positive transverse matrix quartic on the sphere."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi
from scipy.stats import binom
rng=np.random.default_rng(70018)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
I=np.eye(3)
f=(1+sqrt(5))/2
six=unit(np.array([np.roll([0.,1.,s*f],j) for j in range(3) for s in (-1,1)]))
four=unit(np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1.]]))
def extreme(k,n):
    x=(k@n)**2
    l=np.cross(n,k)
    return x*((k@k)*I-np.outer(k,k))+(k@k-25*x)*np.outer(l,l)/16
def profile(x):
    return (1+6*x+25*x*x)/16
def average(U,n):
    return np.mean(profile((U@n)**2))
def quad(m):
    z,g=np.polynomial.legendre.leggauss(m)
    phi=2*pi*np.arange(2*m)/(2*m)
    V=np.stack([np.sqrt(1-z*z)[:,None]*np.cos(phi),np.sqrt(1-z*z)[:,None]*np.sin(phi),
                z[:,None]*np.ones_like(phi)],axis=2)
    return V.reshape(-1,3),np.repeat(g/(4*m),2*m)
def crossweight(U,M):
    return np.sum(np.cross(U,U@M.T)**2,axis=1)
gram=(six@six.T)**2
assert abs(gram-.8*np.eye(6)-.2).max()<1e-9
n=I[2]
data=[]
for name,U in [('icosahedral',six),('tetrahedral',four),('axes',I),('missing one',six[:-1])]:
    m=average(U,n)
    data.append(dict(case=name,points=len(U),peak=2.,mean=m,ratio=2/m,
                     slow_fraction=m/2,bright=.5+.25*m*np.cos(pi/4)))
save('skybound-data',data)
V,h=quad(8)
hold=unit(rng.normal(size=(400,3)))
history=[]
for j in range(500):
    pole=unit(rng.normal(size=3))
    k=unit(rng.normal(size=3))
    P=extreme(k,pole)
    a=np.linalg.eigvalsh(P)
    x=(pole@k)**2
    assert max(abs(a-np.sort([0,x,(5*x-1)**2/16])))<1e-9
    assert np.linalg.norm(P@k)<1e-9 and max(a)<=1+1e-9
    assert abs(average(six,pole)-.5)<1e-9
    assert abs(profile((V@pole)**2)@h-.5)<1e-9
    M=rng.normal(size=(3,3))
    M/=np.linalg.norm(M,2)
    def trace(U):
        return crossweight(U,M)+profile((U@pole)**2)
    exact=trace(V)@h
    tet=trace(four).mean()
    ico=trace(six).mean()
    peak=trace(hold).max()
    assert peak<=4*exact+1e-9 and exact<=1.8*tet+1e-9 and abs(ico-exact)<1e-9
    history.append(dict(index=j,quadrature=exact,tetra=tet,icosa=ico,peak=peak,
                        worst_ratio=peak/ico,rotated_tetra=2/average(four,pole)))
save('skybound-random',history)
# The tetrahedral average bound is attained by a sum of cross-product squares.
M=np.zeros((3,3))
M[1,2]=M[2,1]=1
def sharp(U):
    return sum(crossweight(np.roll(U,i,axis=1),M) for i in range(3))
assert abs((sharp(V)@h)/sharp(four).mean()-1.8)<1e-9
# Losing an angular setting permits a worse maximum factor. Group weights not renormalized until after omission.
grid=[]
for n in (3,6,12,24,48):
    U,g=quad(n)
    Q=U@I[2]
    ratio=2/np.mean(profile((U@six[:-1].T)**2),axis=1)
    grid.append(dict(order=n,nodes=len(U),mean=profile(Q**2)@g,estimated_peak=max(profile(Q**2)),
                     omitted_worst=max(ratio),omitted_exact=10.))
assert abs(2/average(six[:-1],six[-1])-10)<1e-9
save('skybound-grid',grid)
# A single orientation error spoils exact angular averaging.
angles=[]
for a in np.linspace(0,pi/8,41):
    U=six.copy()
    U[0]=np.cos(a)*U[0]+np.sin(a)*unit(np.cross(U[0],I[0]))
    missing=average(U,six[0])
    angles.append(dict(degrees=a*180/pi,mean=missing,ratio=2/missing))
assert angles[-1]['ratio']>4
save('skybound-tilt',angles)
trials=[]
p=unit(np.array([1.,2.,-3.]))
for case,strength,err in [('free',0.,.005),('slow',1.,-.005)]:
    # Trace computed by projecting onto two independent transverse unit vectors.
    entries=[]
    for k in six:
        a=unit(np.cross(k,p))
        for q in (a,np.cross(k,a)):
            weight=strength*q@extreme(k,p)@q
            entries.append(.4*(1+np.cos(pi/4)*weight)+err)
    z=np.mean(entries)
    assert abs(z-.4*(1+.25*strength*np.cos(pi/4))-err)<1e-9
    risk=binom.sf(2609,6000,z) if not strength else binom.cdf(2609,6000,z)
    assert risk<.001
    for n in (50000,500000):
        b=rng.random(n)<rng.choice(entries,n)
        se=sqrt(z*(1-z)/n)
        assert abs(b.mean()-z)<5*se
        trials.append(dict(case=case,N=6000,cut=2610,rate=z,risk=risk,n=n,observed=b.mean(),se=se))
save('skybound-trials',trials)
fig,(a,b)=figure('skybound','Six directions give the best possible peak-to-average guarantee',(11.4,4.1))
s=np.linspace(-90,90,300)
x=np.sin(s*pi/180)**2
a.plot(s,profile(x),color=blue,label='sum of both components')
a.plot(s,x,color=green,ls='--',label='meridional')
a.plot(s,(5*x-1)**2/16,color=orange,ls=':',label='azimuthal')
a.axhline(.5,color=gray,alpha=.7,lw=1)
a.set(xlabel='latitude relative to hidden axis (degrees)',ylabel='transverse curvature profile',ylim=(-.05,2.24))
a.legend(loc='upper center',fontsize=9)
t=np.linspace(0,pi/2,301)
U=np.column_stack([np.cos(t),np.sin(t),0*t])
for D,color,name in [(four,orange,'four lines'),(six,blue,'six lines')]:
    b.plot(t*180/pi,[2/average(D,v) for v in U],label=name,color=color)
b.set(xlabel='orientation of hidden axis in a plane (degrees)',ylabel='peak divided by sampled mean',ylim=(2.3,6.7))
b.legend(ncol=2)
finish(fig,'skybound')
