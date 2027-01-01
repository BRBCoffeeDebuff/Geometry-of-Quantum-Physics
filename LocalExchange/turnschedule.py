"""Monotone pulse clocks, independent lattice optimization and random angle stops."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import quad

name='turnschedule'
rng=np.random.default_rng(75004)
pi=np.pi
G=np.array([[0.,-.5],[.5,0.]])
A=np.kron(G,np.eye(2))
B=np.kron(np.eye(2),G)
initial=np.array([1.,0,0,1.])/np.sqrt(2)


def envelope(h):
    return (1-np.cos(min(h,pi/2))+max(0.,h-pi/2))/2


def grid(h,n):
    # Horizontal / vertical steps only. Edge reward from the actual wave
    # propagated by the two drives at the midpoint of each horizontal edge.
    rot=np.array([expm(x*B) for x in np.linspace(0,h,n+1)])
    v=np.zeros(n+1)
    for x in (np.arange(n)+.5)*h/n:
        waves=rot@(expm(x*A)@initial)
        added=abs(waves[:,2:]*waves[:,:2]).sum(axis=1)*h/n
        v=np.maximum.accumulate(v+added)
    return v[-1]


def program(knots,mode):
    rows=[(0.,0.)]
    for x,y in zip(knots,knots[1:]):
        if mode=='best':
            d=min(pi/2,y-x)
            rows.extend([(x+d,x),(y,y-d)])
        if mode=='stage':
            rows.append((y,x))
        if mode=='wiggle':
            for _ in range(3):
                rows.extend([(y,x),(x,x)])
        if mode=='random':
            rows.extend(zip(*np.sort(rng.uniform(x,y,size=(2,4)),axis=1)))
        rows.append((y,y))
    return np.array(rows)


def measure(rows,n,start=initial):
    wave=start.astype(complex)
    count,avg,travel,tm=0.,0.,0.,0.
    for x,y in np.diff(rows,axis=0):
        if abs(x)+abs(y)<1.e-13:
            continue
        step=expm((x*A+y*B)/(2*n))
        u=step@step
        vector=step@wave
        # Recursively double a block of time samples. No angle-gap formula.
        block=vector[None,:]
        while len(block)<n:
            block=np.r_[block,block@u.T]
            u=u@u
        block=block[:n]
        odd=(abs(block[:,1])**2+abs(block[:,2])**2)
        rate=np.abs((block[:,2:].conj()*block[:,:2]).real).sum(axis=1)
        count+=abs(x)*rate.mean()
        avg+=abs(x)*odd.mean()
        travel+=abs(x)
        tm+=max(abs(x),abs(y))*odd.mean()
        wave=expm(x*A+y*B)@wave
    return count,avg,travel,tm,wave


mesh=[]
for h in [pi/9,pi/2,.68*pi,pi]:
    for n in (32,128,512,2048):
        best=grid(h,n)
        mesh.append(dict(gap=h,n=n,grid=best,target=envelope(h),error=abs(best-envelope(h))))
    assert abs(best-envelope(h))<1.e-5
save(name+'-grid',mesh)

rows=[]
for gaps in ([1],[.5,.5],[.25]*4,[.125]*8,[1/16]*16,[.08,.6,.11,.21]):
    knots=pi*np.r_[0.,np.cumsum(gaps)]
    top=sum(map(envelope,np.diff(knots)))
    for mode in ('sync','stage','best','random','wiggle'):
        line=program(knots,mode)
        for n in [64,512,4096]:
            f,tot,length,tavg,last=measure(line,n)
            m=tot/length
            assert np.linalg.norm(last-initial)<1.e-10
            assert f<=length*np.sqrt(max(m*(1-m),0))+1.e-8
            if mode=='best':
                assert abs(f-top)<3/n**2
            if mode!='wiggle':
                assert f<=top+3/n**2
            rows.append(dict(gaps=str(gaps),mode=mode,n=n,angle=length,changes=f,mid_stops=m,
                             random_bound=length*np.sqrt(max(m*(1-m),0)),cap=top))
        if mode=='best':
            assert abs(top-f)<1.e-5
save(name+'-data',rows)

# Mistimed anchors and nonuniform clock speed.
diagnostics=[]
for k in (2,4,8,16):
    knots=np.linspace(0,pi,k+1)
    h=pi/k
    for eps in [0.,.03,.07]:
        v=program(knots,'stage')
        v[:,1]=np.maximum(0.,v[:,1]-eps)
        v=np.vstack([v,[pi,pi]])
        f,tot,length,tavg,_=measure(v,4096)
        assert f<=k*envelope(h)+pi*eps/2+1.e-6
        for dwell in [0,4,50]:
            diagnostics.append(dict(intervals=k,max_error=eps,extra_idle=dwell,flux=f,
                                    cap=k*envelope(h)+pi*eps/2,random_angle=tot/length,
                                    clock_time=tavg/(2*pi+dwell)))
save(name+'-delay',diagnostics)

# Complex finite batteries, arbitrary path. Use sector waves directly.
battery=[]
for L in (2,4,8):
    c=rng.normal(size=(L,L))+1j*rng.normal(size=(L,L))
    c=c/np.linalg.norm(c)
    for kind in ('sync','random','stage'):
        line=program(np.linspace(0,pi,5),kind)
        f=m=0.
        for a,b in zip(np.pad(c,((0,1),(0,1))).ravel(),np.pad(c,((1,0),(1,0))).ravel()):
            val,tot,ang,_,_=measure(line,512,np.array([a,0,0,b])/np.sqrt(2))
            f+=val
            m+=tot/pi
        cap=pi*np.sqrt(m*(1-m))
        assert f<=cap+1.e-8
        battery.append(dict(width=L,schedule=kind,mean=f,random_angle=m,upper=cap))
save(name+'-battery',battery)

# Joint readout probabilities for stopped four-stage launches from matrix exponentials.
def odd(s):
    w=expm(s*A)@initial
    return (w[1:3]**2).sum()


h=pi/4
p=quad(odd,0,h)[0]/h
assert abs(p-(.5-np.sin(h)/(2*h)))<1.e-10
n=8192
cut=.01+np.sqrt(np.log(1000)/(2*n))
trials=[]
for label,q in [('ideal',0.),('adverse sync',.01),('staged',p),('adverse staged',p-.01),
                ('clock with rests',p*2*pi/(2*pi+50))]:
    z=rng.binomial(n,q,20000)/n
    trials.append(dict(law=label,n=n,rate=q,cut=cut,mean=z.mean(),
                       reject=(z>cut).sum(),repeats=len(z)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Two shortest paths can disagree between every planned check',(11.5,4.05))
k=4
line=program(np.linspace(0,pi,k+1),'stage')/pi
t=np.linspace(0,1,len(line))
a.plot(t,line[:,0],color=blue,lw=2.5,label='Alice')
a.plot(t,line[:,1],color=orange,lw=2.5,label='Bob')
a.scatter(t[::2],line[::2,0],color=green,s=35,label='Agreed check',zorder=4)
a.set(xlabel='Fraction of elapsed time',ylabel='Fraction of local half-turn',title='Four equal angular intervals')
a.legend(loc='upper left',fontsize=8)
k=np.arange(1,33)
b.plot(k,[j*envelope(pi/j) for j in k],color=blue,lw=2,
       label='Largest possible mean')
b.scatter([1,2,4,8,16],[v['changes'] for v in rows if v['mode']=='best' and v['n']==4096][:5],
          facecolors='white',edgecolors=orange,s=42,zorder=4,label='Full wave integration')
b.set(xlabel='Number of equal intervals',ylabel='Mean hidden changes on Alice’s arm',
      title='Perfect agreement at every boundary',ylim=(0,1.4),xlim=(0,32))
b.legend(loc='upper right',fontsize=8.5)
finish(fig,name)
