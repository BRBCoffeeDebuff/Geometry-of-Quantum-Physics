"""Intermediate-ring surplus from a common stretch certificate."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.optimize import brentq
name='equatorgap'
rng=np.random.default_rng(80007)
pi=np.pi
def low(l):
    return .5*(1-np.sin(l))
def width(t,l,K):
    # arcsin form avoids loss from subtracting two nearly equal cosines.
    arg=np.sin((l+t)/2)*np.sin((l-t)/2)/np.cos(t)
    return t/K-2*np.arcsin(np.sqrt(np.clip(arg,0,1)))
def bound(l,K,points=0):
    t0=brentq(lambda t:width(t,l,K),0,l,xtol=1e-15)
    def integrand(s):
        t=l-s*s*(l-t0)
        return 2*s*(l-t0)*width(t,l,K)*np.cos(t)/(4*pi)
    if points:
        return np.mean(integrand((np.arange(points)+.5)/points))
    return quad(integrand,0,1,epsabs=1e-14)[0]
data=[]
checks=[]
L=pi/6
for K in (1,1.25,1.5,2,3,4,6,8,12,16,32,64,128):
    g=bound(L,K)
    coarse=bound(L,K,128)
    fine=bound(L,K,4096)
    assert abs(fine-g)<1e-7 and g>0
    # This is a crossing of a sufficient exclusion inequality.
    root=brentq(lambda l:low(l)+bound(l,K)-.25,L,pi/4)
    data.append(dict(K=K,extra_AA=g,scaled_K3=g*K**3,crossing_deg=2*root*180/pi,
                     midpoint_128=coarse,midpoint_4096=fine,abs_error=abs(fine-g)))
g=bound(L,2)
pairs=int(np.ceil(np.log(200)/(2*(.3*g)**2)))
risk=[dict(K=2,half_deg=30,extra=g,bias=g/5,threshold=.25+g/2,n=pairs,
           risk=np.exp(-2*pairs*(.3*g)**2))]
trials=[]
n=220000
z=rng.uniform(-1,1,n)
f=rng.uniform(-pi,pi,n)
x,y=np.sqrt(1-z*z)*np.array([np.cos(f),np.sin(f)])
for l in [pi/9,pi/6,.56,pi/4]:
    for tag in ['rigid','twist']:
        rigid=tag=='rigid'
        K=1. if rigid else .5*(np.sqrt(4+l*l)+l)
        angle=l if rigid else l*x
        ini=z*np.cos(angle)-y*np.sin(angle)
        end=z*np.cos(angle)+y*np.sin(angle)
        observed=np.mean((ini>0)&(end>0))
        exact=.5-l/pi*(1 if rigid else .5)
        floor=low(l)+bound(l,K)
        assert abs(observed-exact)<.006 and exact>=floor
        trials.append(dict(type=tag,half_budget=l,K=K,n=n,old_floor=low(l),
                           new_floor=floor,AA_exact=exact,AA_sample=observed,
                           error=observed-exact))
        # A common equator point is at azimuth 0. Test both reflected latitudes.
        t=np.linspace(0,l,501)[:,None]
        rad=width(t,l,K)
        ph=rad*np.linspace(-.999,.999,401)
        sx,sy,sz=np.cos(t)*np.cos(ph),np.cos(t)*np.sin(ph),np.sin(t)
        turn=l if rigid else l*sx
        def signs(z):
            return z*np.cos(turn)-sy*np.sin(turn)>0,z*np.cos(turn)+sy*np.sin(turn)>0
        a,b=signs(sz)
        c,d=signs(-sz)
        bad=((rad>0)&~((a&b)|(~c&~d))).sum()
        assert bad==0
        checks.append(dict(type=tag,l=l,K=K,witnesses=(rad>0).sum()*ph.shape[1],
                           violations=int(bad)))
cost=[]
for j in range(8):
    e=.25/2**j
    waves=128*4**j
    D=pi/(8*np.arctan(1/e))
    cost.append(dict(smoothing=e,waves=waves,peak_shift=D,
                     proved_min_K=np.hypot(1,2*D*waves/e)))
for tag,rows in [('data',data),('risk',risk),('trials',trials),
                 ('witness',checks),('stretch',cost)]:
    save(name+'-'+tag,rows)
print('risk',risk,'max error',max(abs(r['error']) for r in trials))
fig,(a,b)=figure(name,'Stretch changes the clock test, but only slightly',(10.6,4.05))
for l,col,lab in [(pi/6,blue,'upper ring'),(-pi/6,orange,'reflected ring')]:
    t=np.linspace(0,abs(l),1201)
    for K,alpha in [(1,.25),(2,.8)]:
        w=width(t,abs(l),K).clip(0)*180/pi
        a.fill_betweenx(np.sign(l)*t*180/pi,-w,w,color=col,alpha=alpha,where=w>0,
                        label='K = '+str(K) if l>0 else None)
a.axhline(0,color=gray,ls=':')
a.set(xlabel='Longitude from an equator crossing (degrees)',ylabel='Latitude (degrees)',xlim=(-32,32),
      title='At least one of each mirrored pair stays')
a.legend(loc='upper center',bbox_to_anchor=(.5,.76),fontsize=8,title='Stretch limit')
b.loglog([r['K'] for r in data],[r['extra_AA']*1e6 for r in data],color=blue,marker='o',ms=4)
b.set(xlabel='Upper bound on stretch of each half',ylabel='Extra AA pairs per million',
      title='Additional guaranteed signal at 60°')
finish(fig,name)
