"""Transport a round patch by its slice areas. No empirical outcome fits."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import cumulative_trapezoid,quad
from scipy.interpolate import PchipInterpolator

name='latitude'
rng=np.random.default_rng(80001)
n=250000

def step(v):
    w=np.clip(v,1e-7,1-1e-7)
    smooth=1/(1+np.exp(np.clip(1/w-1/(1-w),-700,700)))
    return np.where(v<=0,0.,np.where(v>=1,1.,smooth))

def rise(v):
    u=np.clip((v-1/16)*16/3,0,1)
    return np.where(u<=0,0.,np.sqrt(u+(1-u)*step(u)))

def bump(v):
    return step(8*(v-.25))*step(8*(.875-v))

# Integrate the shortfall in the rounded end only.
delta=quad(lambda x:1-rise(x),0,.25,points=[1/16],epsabs=1e-13)[0]
def profile(v,fix=True):
    return rise(v)+(2*delta*bump(v) if fix else 0.)

def oldwidth(t,q):
    return np.arccos(np.minimum(1.,(1-2*q)/(2*np.sqrt(t*(1-t)))))/np.pi

def newwidth(t,q,e):
    return q*profile(np.minimum(t,1-t)/e)

def chart(grid,w):
    cum=cumulative_trapezoid(w,grid,initial=0)
    mass=cum[-1]
    u=cum/mass
    if not (np.diff(u)>0).all():
        raise ValueError('grid too fine')
    return PchipInterpolator(grid,u),PchipInterpolator(u,grid),mass

def charts(q,e,m):
    # Source and destination grids cluster at tips, with separate cap meshes.
    w=.5*(1-np.cos(np.linspace(0,np.pi,m+1)))
    t=.5+np.sqrt(q*(1-q))*(2*w-1)
    edge=e*(1/16+(15/16)*w)
    s=np.r_[edge,1-edge[::-1]]
    return chart(t,oldwidth(t,q)),chart(s,newwidth(s,q,e))

def capint(u,fix=True):
    cuts=[1/16,.25,.375,.75,.875]
    return quad(lambda v:profile(v,fix),0,u,points=[z for z in cuts if z<u],
                epsabs=2e-12,epsrel=2e-12)[0]

def mass(p,e,fix=True):
    if p<=e:
        return e*capint(p/e,fix)
    if p<=1-e:
        return e*capint(1,fix)+p-e
    return 1-2*e+e*(2*capint(1,fix)-capint((1-p)/e,fix))

results=[]
diagnostics=[]
trials=[]
for q,e in [(.25,.02),(.25,.0002),(.37,.02)]:
    ps=sorted(set([e*x for x in (.05,.12,.25,.6,1,2,4)]+
                  [.0004,.0064,.18,.5,.79,1-e,1-e/2,1-e/32]))
    # Generate initial cap points about the +x axis by rotating a uniform polar cap.
    x=1-2*q*rng.random(n)
    angle=2*np.pi*rng.random(n)
    y,z=np.sqrt(1-x*x)*np.array([np.cos(angle),np.sin(angle)])
    t,f=(1-z)/2,np.arctan2(y,x)/(2*np.pi)
    for m in (1024,4096):
        (F,I,M),(G,J,L)=charts(q,e,m)
        def forward(t,f):
            T=J(F(t))
            return T,f*newwidth(T,q,e)/oldwidth(t,q)
        T,U=forward(t,f)
        assert (np.abs(U)<=newwidth(T,q,e)/2+1e-11).all()
        test=I(np.linspace(.01,.99,501))
        # Also probe the curved end at fixed fractions of its length.
        test=np.r_[test,I(G(e*np.array([.14,.21,.305,.71,.83])))]
        dx=2e-7
        dt=(forward(test+dx,0)[0]-forward(test-dx,0)[0])/(2*dx)
        df=(forward(test,dx)[1]-forward(test,-dx)[1])/(2*dx)
        jac=abs(dt*df-1).max()
        back=I(G(T))
        inverse=abs(back-t).max()
        err=max(abs(M-q),abs(L-q))
        diagnostics.append(dict(q=q,epsilon=e,m=m,cap_mass=M,transport_mass=L,
                                delta=delta,mass_error=err,max_jac_error=jac,
                                inverse_height_error=inverse,max_turn=abs(U).max()))
        assert jac<.002 and err<.0001 and inverse<.0001
        for p in ps:
            target=mass(p,e)
            if e<=p<=1-e:
                assert abs(target-p)<1e-12
            empirical=np.mean(T<=p)
            cdf=G(np.clip(p,e/16,1-e/16))
            assert abs(cdf-target)<.0001 and abs(empirical-target)<.006
            trials.append(dict(q=q,epsilon=e,p=p,m=m,draws=n,measured=empirical,
                               reference=target,grid=cdf,error=empirical-target))
            if m==4096:
                joint=q*target
                results.append(dict(q=q,epsilon=e,p=p,in_range=int(e<=p<=1-e),
                                    AA=joint,AB=q-joint,BA=p-joint,BB=1-q-p+joint,
                                    independent=q*p,first_A_given_second_A=joint/p,
                                    uncompensated_overlap=q*mass(p,e,False),
                                    uncompensated_area=q*(1-2*e*delta)))
save(name+'-data',results)
save(name+'-control',diagnostics)
save(name+'-trials',trials)
print('delta',delta,'jac',max(d['max_jac_error'] for d in diagnostics),
      'cdf',max(abs(d['grid']-d['reference']) for d in trials),
      'sample',max(abs(d['error']) for d in trials))
fig,(a,b)=figure(name,'Hiding a quarter in every accessible window',(10.4,4.2))
v=np.linspace(.001,1.3,1001)
a.fill_between(v,-profile(v)/8,profile(v)/8,alpha=.85,color=blue)
a.axvline(1,ls='--',color=gray)
a.axhline(.125,ls=':',color=orange)
a.axhline(-.125,ls=':',color=orange)
a.set(xlim=(0,1.3),ylim=(-.21,.21),xlabel='Distance from pole in area units  /  ε',
      ylabel='Longitude in turns',title='One rounded end of the patch')
grid=np.linspace(0,1.8,18001)
for fix,col,label in [(True,blue,'compensated'),(False,orange,'without added area')]:
    frac=cumulative_trapezoid(profile(grid,fix),grid)/grid[1:]/4
    b.plot(grid[1:],frac,label=label,color=col)
b.axvline(1,ls='--',color=gray)
b.axhline(.25,ls=':',color=green,label='independent')
b.set(xlim=(0,1.8),ylim=(-.01,.33),xlabel='Second A probability  /  ε',
      ylabel='First A fraction among second A',title='Agreement across the allowed range')
b.legend(loc='lower right',fontsize=8)
finish(fig,name)
