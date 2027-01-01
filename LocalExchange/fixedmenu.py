"""Calibrate pulses on a moving edge, then replay on unselected points."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad,cumulative_trapezoid
from scipy.interpolate import PchipInterpolator

name='fixedmenu'
rng=np.random.default_rng(80003)
cases=[(.25,np.array([.2,.5,.8])),(.37,np.array([.16,.34,.55,.79]))]
k=24
half=.5-1/k**2
base=quad(lambda v:half*np.sin(v)*np.tanh(k*np.sin(v)),0,np.pi,epsabs=1e-13)[0]
n=200000
results=[]
pulses=[]
controls=[]
checks=[]
trials=[]

def edge(q,m):
    u=np.linspace(0,np.pi,m+1)
    return .5-half*np.cos(u),q/(2*base)*np.tanh(k*np.sin(u))

def area(state,p):
    t,f=state
    assert np.all(np.diff(t)>0) and f.min()>-1e-12 and f.max()<.5
    return PchipInterpolator(t,cumulative_trapezoid(2*f,t,initial=0))(p)

def flow(state,j,duration,steps,skip=-1):
    # Polynomial in height times the y coordinate on the sphere.
    pj=menu[j]
    roots=np.delete(menu,[j] if skip<0 else [j,skip])
    norm=1/(2*np.sin(np.pi*q)*(pj*(1-pj))**1.5)
    def rate(t,f):
        assert np.all((t>0)&(t<1))
        L,dL=1.,0.
        for v in roots:
            L,dL=L*(t-v)/(pj-v),(dL*(t-v)+L)/(pj-v)
        b=t*(1-t)
        a=norm*b**1.5*L
        da=norm*np.sqrt(b)*(1.5*(1-2*t)*L+b*dL)
        return 2*np.pi*a*np.cos(2*np.pi*f),-da*np.sin(2*np.pi*f)
    t,f=state
    h=duration/steps
    for _ in range(steps):
        a,b=rate(t,f)
        c,d=rate(t+h*a/2,f+h*b/2)
        e,g=rate(t+h*c/2,f+h*d/2)
        r,s=rate(t+h*e,f+h*g)
        t,f=t+h*(a+2*c+2*e+r)/6,f+h*(b+2*d+2*g+s)/6
    return t,f

for q,menu in cases:
    initial=edge(q,8192)
    state=initial
    plan=[]
    for j,p in enumerate(menu):
        before=area(state,menu)
        total=0.
        for _ in range(6):
            v=flow(state,j,total,4)
            err=area(v,p)-q*p
            if abs(err)<1e-13:
                break
            # Signed boundary flux is minus the difference of the endpoint values.
            grad=-np.sin(2*np.pi*np.interp(p,*v))/np.sin(np.pi*q)
            total-=err/grad
        state=flow(state,j,total,8)
        plan.append((j,total))
        after=area(state,menu)
        pulses.append(dict(q=q,j=j,p=p,time=total,before=before[j],after=after[j],
                           target=q*p,max_other_shift=abs(np.delete(after-before,j)).max()))
        assert abs(after[j]-q*p)<1e-8
    scan=np.linspace(.1,.9,161)
    for p,u,v in zip(scan,area(initial,scan),area(state,scan)):
        results.append(dict(q=q,p=p,listed=int(abs(menu-p).min()<1e-10),
                            initial=u,corrected=v,ideal=q*p,error=v-q*p))
    for m,steps in [(2048,4),(8192,4),(8192,8),(16384,8)]:
        cur=edge(q,m)
        for j,dt in plan:
            cur=flow(cur,j,dt,steps)
        err=abs(area(cur,menu)-q*menu).max()
        for j,dt in plan[::-1]:
            cur=flow(cur,j,-dt,steps)
        rev=np.max(abs(np.array(cur)-np.array(edge(q,m))))
        checks.append(dict(q=q,mesh=m,rk_steps=steps,max_error=err,reverse_error=rev))
        assert err<1e-5 and rev<1e-6
    for j,p in enumerate(menu):
        for skip in [-1, (j+1)%len(menu)]:
            h=1e-5
            plus=area(flow(initial,j,h,4,skip),menu)
            minus=area(flow(initial,j,-h,4,skip),menu)
            deriv=(plus-minus)/(2*h)
            other=abs(np.delete(deriv,j)).max()
            controls.append(dict(q=q,j=j,skip=skip,own=deriv[j],other=other))
            if skip==-1:
                assert other<.001
            else:
                assert other>.01
    # Full initial sphere. First label computed once from the starting shape.
    t,f=rng.random((2,n))
    f-=.5
    first=abs(f)<q/(2*base)*np.tanh(k*np.sqrt(np.maximum(0,1-((t-.5)/half)**2)))
    for j,dt in plan:
        t,f=flow((t,f),j,dt,3)
    for p in menu:
        last=t<=p
        counts=np.bincount(2*first+last,minlength=4)
        trials.append(dict(q=q,p=p,n=n,BB=counts[0],BA=counts[1],AB=counts[2],AA=counts[3],
                           ideal=q*p,empirical=counts[3]/n,error=counts[3]/n-q*p))
        assert abs(counts[3]/n-q*p)<.006
for suffix,rows in [('data',results),('pulse',pulses),('control',controls),('refine',checks),('trials',trials)]:
    save(name+'-'+suffix,rows)
fig,axes=figure(name,'One fixed motion fits every marked setting',(10.4,4.1))
for a,(q,menu) in zip(axes,cases):
    rows=[r for r in results if r['q']==q]
    a.plot(scan,[1e6*(r['initial']-r['ideal']) for r in rows],color=gray,ls='--',label='before correction')
    a.plot(scan,[1e6*r['error'] for r in rows],color=blue,label='after correction')
    a.axhline(0,color=green,lw=.8)
    a.scatter(menu,0*menu,color=orange,s=28,zorder=5,label='listed settings')
    a.set(title='First probability '+str(q),xlabel='Second probability',ylabel='Excess AA pairs per million')
    a.legend(loc='upper left',fontsize=8)
finish(fig,name)
print('worst',max(x['max_error'] for x in checks),max(abs(x['error']) for x in trials))
