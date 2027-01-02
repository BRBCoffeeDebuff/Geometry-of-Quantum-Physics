"""A smooth shear with a polar cutoff. Integrate complete material trajectories."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import kstest
name='smoothturn'
rng=np.random.default_rng(80006)
pi=np.pi
def wave(z,e):
    s=np.sin(2*pi*z)
    g=s/np.sqrt(s*s+e*e)
    B=-np.arcsin(np.cos(2*pi*z)/np.sqrt(1+e*e))/(2*pi)
    return g,B
def profile(e):
    c=2/pi*np.arctan(1/e)
    D=1/(4*c)
    return c,D,np.arcsin(2*D)
def ceiling(e,h,n):
    c,D,a=profile(e)
    assert D+h<.5
    return np.sqrt((.25-D*D)/(.25-(D+h)**2)+(pi/(2*n*h))**2)
def cut(x,d,h):
    t=(abs(x-.5)-d)/h
    u=np.clip(2*t-1,-.99999,.99999)
    y=np.tanh(2*u/(1-u*u))
    chi=.5*(1-y)
    grad=-2*(1+u*u)/(1-u*u)**2*(1-y*y)*np.sign(x-.5)/h
    return chi,grad
def vector(x,z,a,e,h,broken):
    s=np.cos(a)/2
    chi,grad=cut(x,np.sin(a)/2,h)
    g,B=wave(z,e)
    return s*chi*g,np.zeros_like(z) if broken else -s*grad*B

def integrate(x,z,e,h,m,direction=1,broken=False):
    length=profile(e)[2]
    dt=length/m
    for j in range(2*m):
        start=min(j,2*m-j)*dt
        end=min(j+1,2*m-1-j)*dt
        mid=.5*(start+end)
        k=dt*direction
        a,b=vector(x,z,start,e,h,broken)
        c,d=vector(x+a*k/2,z+b*k/2,mid,e,h,broken)
        u,v=vector(x+c*k/2,z+d*k/2,mid,e,h,broken)
        w,r=vector(x+u*k,z+v*k,end,e,h,broken)
        x,z=x+k*(a+2*c+2*u+w)/6,z+k*(b+2*d+2*v+r)/6
    return x,z

data=[]
quads=[]
ns=200000
x,f=rng.random((2,ns))
for j in range(8):
    e=.25/2**j
    h=.10/2**j
    n=128*4**j
    c,D,a=profile(e)
    g=wave(n*f,e)[0]
    first=x<=.5+D*g
    second=x<=.5-D*g
    joint=np.mean(first&second)
    assert abs(joint-.25)<.006
    C=ceiling(e,h,n)
    data.append(dict(eps=e,collar=h,waves=n,mean_abs=c,peak_shift=D,half_parameter=a,
                     speed_ceiling=C,budget_deg=2*a*C*180/pi,lower_deg=60,
                     no_compensation=.5-.25*c,first=first.mean(),second=second.mean(),
                     midpoint_draws=ns,AA=joint))
    for size in (8192,32768):
        g=wave((np.arange(size)+.5)/size,e)[0]
        area=np.mean(.5-D*abs(g))
        quads.append(dict(eps=e,cells=size,AA=area,error=area-.25))
        if size==32768:
            assert abs(area-.25)<.00001

e,h,n=.25,.1,128
u,z=rng.random((2,3072))
refine=[]
prev=None
for m in (48,96,192):
    y,t=integrate(u,z,e,h,m)
    yy,tt=integrate(y,t,e,h,m,direction=-1)
    rev=max(abs(yy-u).max(),abs(tt-z).max())
    diff='' if prev is None else max(abs(y-prev[0]).max(),abs(t-prev[1]).max())
    refine.append(dict(steps_per_half=m,points=len(u),reverse=rev,step_difference=diff,
                       max_height_change=abs(y-u).max(),max_cell_change=abs(t-z).max()))
    prev=(y,t)
print('refinement',refine,flush=True)
assert rev<.0001 and diff<.0001
# Sample entire trajectories on the periodic cell z=n*f, including its collar.
u,z=rng.random((2,24000))
trials=[]
for broken in [False,True]:
    y,t=integrate(u,z,e,h,96,broken=broken)
    assert y.min()>0 and y.max()<1
    counts=np.bincount(2*(u<=.5)+(y<=.5),minlength=4)
    trials.append(dict(no_return_term=int(broken),n=len(u),BB=counts[0],BA=counts[1],
                       AB=counts[2],AA=counts[3],rate=counts[3]/len(u),
                       final_rank_KS=kstest(y,'uniform').statistic,
                       final_cell_KS=kstest(t%1,'uniform').statistic))
print('trials',trials)
assert abs(trials[0]['rate']-.25)<.006 and trials[1]['final_rank_KS']>.04
speed=[]
for n0 in (1,128):
    x,z=np.meshgrid(np.linspace(.001,.999,301),np.arange(160)/160)
    vmax=0
    for a in np.linspace(0,profile(e)[2],31):
        dx,dz=vector(x,z,a,e,h,False)
        w=np.sqrt(x*(1-x))
        vmax=max(vmax,np.hypot(dx/w,4*pi*w*dz/n0).max())
    speed.append(dict(waves=n0,grid_speed=vmax,upper=ceiling(e,h,n0)))
    assert vmax<=ceiling(e,h,n0)
for key,rows in [('data',data),('quad',quads),('trials',trials),('refine',refine),('speed',speed)]:
    save(name+'-'+key,rows)
fig,(a,b)=figure(name,'How a single smooth wave approaches the limit',(10.8,4.1))
x=np.linspace(0,1,2001)
D=profile(e)[1]
g=wave(3*x,e)[0]
lo,hi=.5-D*abs(g),.5+D*abs(g)
a.fill_between(x,0,lo,color=blue,alpha=.9,label='AA')
a.fill_between(x,lo,hi,where=g>0,color=orange,alpha=.85,label='AB')
a.fill_between(x,lo,hi,where=g<=0,color=green,alpha=.78,label='BA')
a.fill_between(x,hi,1,color='#d4dfe4',label='BB')
a.set(xlabel='Longitude over three repeated cells',ylabel='Cap area from the north pole',
      xlim=(0,1),ylim=(1,0),xticks=[],title='At the middle of the motion')
a.legend(loc='lower center',ncol=4,fontsize=8)
b.semilogx([r['waves'] for r in data],[r['budget_deg'] for r in data],'o-',color=blue,label='certified upper bound')
b.axhline(60,ls='--',color=green,label='lower limit')
b.axhline(90,ls=':',color=orange,label='rigid turn')
b.set(xlabel='Number of repeated cells',ylabel='Angular travel budget (degrees)',title='More control buys less travel')
b.legend(loc='upper right',fontsize=8)
finish(fig,name)
