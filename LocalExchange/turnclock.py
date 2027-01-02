"""First passage of directly rotated classical modes against residual intensities."""
from common import np,save,figure,finish,green,orange,blue,gray
from scipy.integrate import quad

name = 'turnclock'
rng = np.random.default_rng(74017)


def expose(u,delay):
    a = np.sin(np.pi*u/2)**2
    if delay:
        a[1] = np.sin(np.pi*u[1]**2/2)**2
    return a


def joint_density(t,p,delay):
    time = np.full(len(p),float(t))
    v = expose(time,delay)
    dv = (np.pi/2)*np.sin(np.pi*time)
    if delay:
        dv[1] = np.pi*t*np.sin(np.pi*t*t)
    return (len(p)-1)*p*dv*max(0.,1-v@p)**(len(p)-2)


def signals(p,n):
    z = rng.normal(size=(n,len(p)))+1j*rng.normal(size=(n,len(p)))
    z /= np.linalg.norm(z,axis=1,keepdims=True)
    g = np.sqrt(p)*np.exp(2j*np.pi*rng.uniform(size=z.shape))
    return z,g


def rotate(g,u,delay):
    # Upper rotation row and lower rotation row on (g,0).
    theta = np.pi/2*np.broadcast_to(u,g.shape).copy()
    if delay:
        theta[:,1] = np.pi/2*np.broadcast_to(u,g.shape)[:,1]**2
    return g*np.cos(theta),g*np.sin(theta)


def first(z,g,delay,bits):
    x = abs(z)**2
    l = np.zeros(len(z))
    r = np.ones(len(z))
    for _ in range(bits):
        mid = (l+r)/2
        _,m = rotate(g,mid[:,None],delay)
        hit = (abs(m)**2>=x).any(1)
        r[hit] = mid[hit]
        l[~hit] = mid[~hit]
    a,m = rotate(g,r[:,None],delay)
    assert abs(abs(m)**2+abs(a)**2-abs(g)**2).max()<1e-12
    over = abs(m)**2>=x
    assert over.any(1).all()
    return r,over.argmax(1),over.sum(1)


summary,grids,checks = [],[],[]
N = 65536
for m in [2,3,4,8]:
    values = {'left':[1,0]+[0]*(m-2),'right':[0,1]+[0]*(m-2),
              'balanced':[.5,.5]+[0]*(m-2),'other':[.25]+[.75/(m-1)]*(m-1)}
    for label,weights in values.items():
        p = np.array(weights,float)
        z,g = signals(p,N)
        for delayed in [False,True]:
            # A 41-point scan of actual rotations, retaining all launches.
            err = 0.
            for u in np.linspace(0,1,41):
                a,b = rotate(g,u,delayed)
                alive = (abs(b)**2<abs(z)**2).all(1).mean()
                theory = max(0.,1-p@expose(np.full(m,u),delayed))**(m-1)
                grids.append(dict(m=m,profile=int(delayed),source=label,u=u,
                                  survival=alive,predicted=theory))
                err = max(err,abs(alive-theory))
            assert err<.012
            # Bisection independently locates the first sign change.
            t,w,hits = first(z,g,delayed,26)
            int1 = quad(lambda t:joint_density(t,p,delayed)[0],0.,1.)[0]
            _,end = rotate(g,1.,delayed)
            crossings = (abs(end)**2>=abs(z)**2).sum(1)
            power = abs(z[np.arange(N),w])**2
            summary.append(dict(m=m,profile=int(delayed),source=label,samples=N,
                                max_grid_error=err,alive_half=(t>.5).mean(),mean_u=t.mean(),
                                first_arm_rate=(w==0).mean(),arm_integral=int1,
                                second_seen=(crossings>=2).mean(),no_record=(crossings==0).mean(),
                                above_half=(power>.5).mean(),multiple_at_resolution=(hits>1).mean()))
            if label=='other':
                coarse,win,_ = first(z[:2048],g[:2048],delayed,14)
                fine,w2,_ = first(z[:2048],abs(g[:2048]),delayed,34)
                check = abs(fine-t[:2048]).max()
                assert check<=2**(-26) and abs(fine-coarse).max()<=2**(-14)
                checks.append(dict(m=m,profile=int(delayed),coarse_error=abs(fine-coarse).max(),
                                   fine_error=check,changed=(w2!=w[:2048]).sum(),
                                   coarse_changed=(w2!=win).sum()))
save(name+'-data',summary)
save(name+'-cdf',grids)
save(name+'-checks',checks)

# Equality remains a multiple threshold. Never choose a detector at random
# and count it as a physical single response in this control.
for m in [2,3,8]:
    z = np.full((1,m),np.sqrt(1/m),complex)
    t,w,count = first(z,z,False,26)
    assert count[0]==m and abs(t[0]-1)<1e-6

a,b = 1/2,np.sin(np.pi/8)**2
axes = ((1-a)**2+(1-b)**2)/2
mix = (1-(a+b)/2)**2
gap = axes-mix
bias = .002
cut = gap/2
n0 = int(np.ceil(np.log(1000)/(cut-2*bias)**2))
assert abs(gap-1/32)<1e-14
trials = []
for n in [2048,n0]:
    for label,ra,rb in [('different profiles',axes-bias,mix+bias),
                        ('fixed instrument',.5+bias,.5-bias)]:
        d = (rng.binomial(n,ra,20000)-rng.binomial(n,rb,20000))/n
        trials.append(dict(case=label,n=n,axes=ra,balanced=rb,bias_per_mean=bias,cut=cut,
                           allowance=np.sqrt(np.log(1000)/n),above=(d>cut).sum(),
                           equal=(d==cut).sum(),repeats=len(d)))
save(name+'-trials',trials)

fig,(a,b) = figure(name,'Compare two intensities while an ordinary rotation fills each empty mode',(11.1,4.3))
x = np.linspace(0,1,401)
for arm,(p,z,col) in enumerate(zip([.7,.3],[.35,.65],[blue,orange])):
    a.plot(x,p*np.sin(np.pi*x/2)**2,lw=2.6,color=col,label=f'Arm {arm+1}')
    a.axhline(z,lw=1.3,color=col,ls='--')
a.scatter([.5],[.35],s=52,color=green,zorder=5)
a.annotate('First equality',xy=(.5,.35),xytext=(.13,.48),
           arrowprops={'arrowstyle':'->','color':green},fontsize=9)
a.set(xlabel='Fraction of the turn time',ylabel='Fraction of total intensity',
      xlim=(0,1),ylim=(0,.84),title='Dashed lines are the residual shares')
a.legend(ncol=2,fontsize=9,loc='upper left')
for m,color in [(2,blue),(3,green),(8,orange)]:
    d = [r for r in grids if r['m']==m and r['source']=='other' and r['profile']==0]
    b.plot(x,np.cos(np.pi*x/2)**(2*(m-1)),lw=2,color=color,label=f'{m} modes')
    b.scatter([r['u'] for r in d[::3]],[r['survival'] for r in d[::3]],
              s=18,ec=color,fc='white',zorder=5)
b.set(xlabel='Fraction of the turn time',ylabel='Fraction still waiting',xlim=(0,1),
      ylim=(-.03,1.04),title='What a common rotation predicts')
b.legend(fontsize=9)
finish(fig,name)
