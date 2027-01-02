"""All final sign tests. Analytic disk cut, vector trials and independent matchings."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq
from scipy.special import betaincinv
from scipy.stats import qmc
from scipy.integrate import quad
from scipy.optimize import linear_sum_assignment
from scipy.spatial.transform import Rotation
name='freeaxis'
rng=np.random.default_rng(80017)
pi=np.pi
def H(l):
    return 1-(2*l+np.sin(2*l))/pi
def Q(l,c):
    return np.where(l<np.arccos(c),(pi/2-l-np.arcsin(c)
                     -c*np.sqrt(1-c*c)+c*c*np.tan(l))/pi,0.)
def peak(c):
    return np.arccos(np.sqrt((1+np.sqrt(1-16*c*c))/8))
c=brentq(lambda c:Q(peak(c),c)-H(peak(c)),0,.25,xtol=1e-14)
lstar=peak(c)
cap=np.arccos(-c)
rows=[]
for b in [0.,.05,.10,.15,c,.23,.25]:
    l=peak(b)
    rows.append(dict(b=b,degrees=np.degrees(np.arccos(-b)),latitude=np.degrees(l),
                     need=Q(l,b),supply=H(l),difference=Q(l,b)-H(l)))
# Independent area integration by vertical slices of the unrotated disk.
cuts=[]
for b in [0.,.10,c,.24]:
    for l in [0.,.42,lstar,1.25,1.53]:
        def span(v):
            root=np.sqrt(1-v*v)
            return max(0.,root-(b+v*np.sin(l))/np.cos(l))
        z=0.
        if np.cos(l)>b:
            stop=brentq(lambda v:np.sqrt(1-v*v)*np.cos(l)-v*np.sin(l)-b,0,1)
            z=2*quad(span,0,stop,epsabs=1e-12,epsrel=1e-12)[0]/pi
        p=quad(lambda a:4*np.cos(a)**2/pi,l,pi/2)[0]
        assert abs(p-H(l))<1e-12 and abs(z-Q(l,b))<1e-10
        cuts.append(dict(c=b,l=l,disk_vertical=z,disk_formula=Q(l,b),
                         old_integral=p,old_formula=H(l)))
# Finite bottleneck assignment, without the disk cut, ordering or optimal value.
def old(h):
    return 2*betaincinv(1.5,1.5,h)-1
def disk(z):
    r=np.sqrt(z[:,0])
    t=2*pi*z[:,1]
    return np.column_stack((r*np.cos(t),r*np.sin(t),np.sqrt(1-r*r)))
def match(N):
    y=old((np.arange(N)+.5)/N)
    x=np.column_stack([np.sqrt(1-y*y),y,np.zeros_like(y)])
    pts=qmc.Sobol(2,scramble=True,seed=80017).random_base2(int(np.log2(N)))
    dst=disk(pts)
    D=x@dst.T
    lo,hi=-1.,1.
    for _ in range(17):
        v=(lo+hi)*.5
        i,j=linear_sum_assignment(D<v)
        if (D[i,j]<v).any():
            hi=v
        else:
            lo=v
    return dict(n=N,min_deg=np.degrees(np.arccos(hi)),max_deg=np.degrees(np.arccos(lo)),
                limit_deg=np.degrees(cap),error_deg=np.degrees(np.arccos(lo)-cap))
grids=[match(n) for n in [64,128,256,512,1024]]
assert abs(grids[-1]['error_deg'])<2
# Actual coupling on each branch. The signed k-component has semicircle density.
def transport(y,theta):
    n=len(y)
    rank=H(np.arcsin(abs(y)))
    selected=rank<Q(0.,c)
    z=rank[selected]
    lo=np.zeros_like(z)
    hi=np.full_like(z,np.arccos(c))
    for _ in range(48):
        mid=(lo+hi)/2
        left=Q(mid,c)>z
        lo[left]=mid[left]
        hi[~left]=mid[~left]
    r=(lo+hi)/2
    wmin=c*np.tan(r)
    w=np.sqrt(wmin**2+rng.random(len(z))*(1-c*c-wmin**2))
    u,v=np.empty(n),np.empty(n)
    u[selected]=-c*np.cos(r)-w*np.sin(r)
    v[selected]=-c*np.sin(r)+w*np.cos(r)
    # Fill the zero-threshold atom by rejection in the upper disk.
    idx=np.flatnonzero(~selected)
    while len(idx):
        pts=disk(rng.random((len(idx),2)))
        ok=pts[:,0]>=-c
        u[idx[ok]]=pts[ok,0]
        v[idx[ok]]=abs(pts[ok,1])
        idx=idx[~ok]
    assert np.min(v)>-1e-12
    return np.column_stack((np.where(theta<0,-u,u),np.sign(y)*v,
                            np.sqrt(np.maximum(0,1-u*u-v*v))))
def vec(y,t):
    r=np.sqrt(1-y*y)
    return np.column_stack((r*np.sin(t),y,r*np.cos(t)))
n=210000
y=old(rng.random(n))
p=rng.random(n)
z=np.array([[0.,0.,1.],[1,0,0],[0.,1.,0.],[.3,.4,np.sqrt(.75)],
            [-.6,.6,-np.sqrt(.28)],[.8,-.6,0.]])
expected=(1+z[:,2])/2
trials=[]
for deg in [0,30,90,137,160,179,180]:
    a=np.radians(deg)
    # Stable inversion of the truncated conditional CDF of sin(theta-a).
    theta=a-pi/2+2*np.arcsin(np.cos(a/2)*np.sqrt(p))
    check=np.sin(theta-a)
    assert abs(check.mean()-(np.cos(a)-1)/2)<.005
    assert np.max(abs(check-(-1+(1+np.cos(a))*p)))<1e-12
    mass=np.cos(a/2)**2
    if deg==180:
        theta[:]=pi/2
        mass=0.
    x=vec(y,theta)
    R=Rotation.from_rotvec([.47,-.31,.6]).as_matrix() if deg==137 else np.eye(3)
    axes=z@R.T
    for model,out in [('coupled',transport(y,theta)),('redraw',disk(rng.random((n,2)))),
                      ('keep_y',vec(y,np.arcsin(2*p-1))),('broken',x)]:
        diff=np.mean(((out@R.T)@axes.T)>0,axis=0)-expected
        angle=np.arctan2(np.linalg.norm(np.cross(x,out),axis=1),np.sum(x*out,axis=1))
        if model!='broken':
            assert abs(diff).max()<.006
        if model=='coupled':
            assert angle.max()<cap+1e-7
        if model=='broken' and deg==137:
            assert abs(diff).max()>.25
        trials.append(dict(deg=deg,branch_mass=mass,mean_sine=check.mean(),n=n,model=model,
                           mean_deg=np.degrees(angle.mean()),peak_deg=np.degrees(angle.max()),
                           over_cap=np.mean(angle>cap+1e-7),max_sign_error=abs(diff).max(),
                           joint_error=mass*abs(diff).max(),plus_east=diff[1]+.5))
for key,vals in [('data',rows),('grid',grids),('trials',trials),('cuts',cuts)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'A freely chosen second axis can require more than a right angle',(11.3,4.3))
ll=np.linspace(0,pi/2,600)
a.plot(np.degrees(ll),H(ll),color=blue,label='incoming supply')
for val,col,label in [(0,orange,'demand at 90°'),(c,green,'demand at the limit')]:
    a.plot(np.degrees(ll),Q(ll,val),color=col,label=label)
a.scatter([np.degrees(lstar)],[H(lstar)],color=green,zorder=5)
a.set(xlabel='Latitude threshold (degrees)',ylabel='Fraction of the limiting branch',xlim=(25,90),ylim=(0,.52))
a.legend(fontsize=8)
for model,col,lab in [('keep_y',orange,'keep one coordinate'),('coupled',blue,'bounded construction'),
                      ('redraw',gray,'independent redraw')]:
    group=[r for r in trials if r['model']==model and r['deg']!=180]
    b.plot([r['deg'] for r in group],[r['peak_deg'] for r in group],marker='o',
           markersize=4,color=col,label=lab)
b.axhline(np.degrees(cap),ls='--',color=green,label='least universal cap')
b.set(xlabel='Angle from preparation to reported pole (degrees)',
      ylabel='Largest sampled turn (degrees)',ylim=(-4,190))
b.legend(fontsize=8,loc='lower right')
finish(fig,name)
print(c,np.degrees(cap),np.degrees(lstar),grids)
