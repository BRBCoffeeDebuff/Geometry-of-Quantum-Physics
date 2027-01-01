"""Optimal instantaneous flux from circular node LPs and full closed flows."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
name='equatorflow'
pi=np.pi
def rate(d):
    return (pi*pi*d/4 if pi*d<=2 else pi-1/d)/(4*pi)
def best(m,d):
    # A level strictly between the minimum and maximum must be crossed on two
    # disjoint paths. Thus jumps between sorted nodes two apart are <= d*step.
    # Placing even ranks up one arc and odd ranks down the other realizes this.
    eye=np.eye(m)
    A=np.r_[eye[:-1]-eye[1:],eye[2:]-eye[:-2]]
    b=np.r_[np.zeros(m-1),np.full(m-2,d*2*pi/m)]
    top=-1.
    for k in range(1,m):
        result=linprog(-(np.arange(m)>=k).astype(float),A_ub=A,b_ub=b,
                       A_eq=np.ones((1,m)),b_eq=[0.],bounds=(-1,1),method='highs')
        assert result.success
        if -result.fun>top:
            top=-result.fun
            y=result.x
    loop=np.r_[y[::2],y[1::2][::-1]]
    assert abs(loop.mean())<1e-8
    assert abs(loop-np.roll(loop,1)).max()<=d*2*pi/m+1e-8
    return top/(2*m)
slopes=[.25,.5,2/pi,1.,2.,5.]
rows=[]
for d in slopes:
    for m in [24,48,96]:
        num=best(m,d)
        rows.append(dict(slope=d,nodes=m,continuum=rate(d),lp=num,error=num-rate(d),
                         min_normal_budget=.25/rate(d)))
        if m==96:
            assert abs(num-rate(d))<.01
print('LP',max(abs(r['error']) for r in rows if r['nodes']==96),flush=True)
# Normal waveforms at unit peak. Rigid and distorted profiles both have zero mean.
phi=2*pi*np.arange(16384)/16384
s=np.sin(phi)
controls=[]
for label,y in [('sine',s),('third_harmonic',1.5*s-.5*s**3),
                ('slope_one',np.clip(np.arcsin(s),-1,1))]:
    slope=abs(y-np.roll(y,1)).max()*len(y)/(2*pi)
    flux=np.maximum(y,0).mean()/2
    controls.append(dict(shape=label,peak=abs(y).max(),slope_sample=slope,
                         flux=flux,unit_slope_margin=rate(1)-flux))
assert controls[1]['unit_slope_margin']<0

rng=np.random.default_rng(80008)
N=160000
z0=rng.uniform(-1.,1.,N)
theta=rng.uniform(0,2*pi,N)
x0,y0=np.sqrt(1-z0*z0)*np.array([np.cos(theta),np.sin(theta)])
def simulate(L,twist,m,reverse=False):
    x,y,z=x0.copy(),y0.copy(),z0.copy()
    h=L/m
    def twist_step(x,y,z,t):
        u=twist*z*t
        c,s=np.cos(u),np.sin(u)
        return c*x-s*y,s*x+c*y
    x,y=twist_step(x,y,z,h/2)
    cross=np.zeros(N,int)
    for i in range(m):
        a=h*(-1 if reverse and i>=m//2 else 1)
        c,s=np.cos(a),np.sin(a)
        y,w=c*y-s*z,s*y+c*z
        cross+=(z>0)&(w<=0)
        z=w
        x,y=twist_step(x,y,z,h if i<m-1 else h/2)
    return dict(budget=L,twist=twist,reverse=int(reverse),steps=m,n=N,
                AA=np.mean((z0>0)&(z>0)),marginal=np.mean(z>0),
                down_per_pair=cross.mean(),bound=.5-L/(2*pi),
                norm_error=abs(x*x+y*y+z*z-1).max())
trials=[]
for L,k,back in [(pi/3,0,False),(pi/2,0,False),(pi/3,3,False),(pi/3,9,False),
                 (pi/2,9,False),(pi/3,0,True)]:
    a,b=(simulate(L,k,m,back) for m in (24,48))
    assert abs(a['AA']-b['AA'])<.0005
    assert b['norm_error']<1e-9 and b['AA']>=b['bound']-.006
    assert abs(b['down_per_pair']-L/(2*pi))<.006 and abs(b['marginal']-.5)<.006
    if k==0:
        assert abs(b['AA']-(.5 if back else b['bound']))<.006
    trials.extend([a,b])
floor=.5-pi/3*rate(1)
risk=[dict(n=5000,highest_rejection=1424,AA_floor=floor,
           false_reject=binom.cdf(1424,5000,floor-.01),miss=binom.sf(1424,5000,.26))]
assert max(risk[0]['false_reject'],risk[0]['miss'])<.005
for key,table in [('data',rows),('control',controls),('trials',trials),('risk',risk)]:
    save(name+'-'+key,table)
fig,(a,b)=figure(name,'How much can cross the equator?',(10.6,4.2))
for d,col in [(.5,gray),(1,blue),(2,orange)]:
    a.plot(phi/np.pi,np.clip(d*np.arcsin(s),-1,1),color=col,label='slope limit '+str(d))
a.set(xlabel='Equatorial angle in units of π',ylabel='Normal speed in peak units',ylim=(-1.19,1.19))
a.legend(loc='lower left',fontsize=8)
L=np.linspace(0,pi/2,201)
b.plot(180*L/pi,.5-L*rate(1),color=blue,label='unit slope limit')
b.plot(180*L/pi,.5-L/(2*pi),color=orange,label='single sine')
b.plot(180*L/pi,.5-L/4,color=gray,ls=':',label='peak only')
b.axhline(.25,color=green,ls='--',label='independent')
b.set(xlabel='Integrated normal speed ceiling (degrees)',ylabel='Guaranteed minimum AA',
      xlim=(0,90),xticks=[0,15,30,45,60,75,90])
b.legend(loc='upper right',fontsize=8)
finish(fig,name)
