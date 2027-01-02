"""Fixed contact. Drive with an incident mode. No time-dependent Hamiltonian parameters."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp,quad,simpson
from scipy.signal import lfilter
a=.5
k=a*np.sqrt(2-np.sqrt(3.))
T=2*np.pi/np.sqrt(3*(a*a-k*k))
def trial(t,n):
    x=np.pi*t/T;s=np.sin(x)
    d=n*(np.pi/T)*s**(n-1)*np.cos(x)
    dd=n*(np.pi/T)**2*((n-1)*s**(n-2)-n*s**n)
    return s**n,d,dd
def source(t,n):
    if n==0:return np.ones_like(t)
    z,d,dd=trial(t,n)
    return dd+2*k*d+(k*k+a*a)*z
def norm(n):
    return np.sqrt(quad(lambda t:source(t,n)**2,0,T,epsabs=1.e-13)[0])
def nominal(t,sign):
    z,d,dd=trial(t,2)
    return (dd+(a*a-k*k+2j*k*a*sign)*z)/ref
def inner(x,y,t):
    return simpson(x.conjugate()*y,x=t)
def solve(sign,n,width,shift,loss,t):
    decay=width+loss+1j*(sign*a+shift)
    c=np.sqrt(2*width)
    scale=norm(n)
    res=solve_ivp(lambda s,z:-decay*z+c*source(s,n)/scale,[0,T],[0j],
                  t_eval=t,rtol=2.e-13,atol=2.e-15,method='DOP853')
    assert res.success
    store=res.y[0]
    return source(t,n)/scale-c*store,store
ref=norm(2)
t=np.linspace(0,T,4097)
rows=[];paths=[];steps=[]
for case,n,width,shift,loss in [('matched',2,k,0.,0.),('wider',2,1.1*k,0.,0.),
                               ('offset',2,k,.05,0.),('loss',2,k,0.,.02),
                               ('smooth',4,k,0.,0.),('square',0,k,0.,0.)]:
    x,z=solve(1,n,width,shift,loss,t)
    y,v=solve(-1,n,width,shift,loss,t)
    overlap=inner(x,y,t)
    power=abs(x)**2;other=abs(y)**2
    for sign,j,u in [(1,x,z),(-1,y,v)]:
        p=abs(j)**2
        stored=abs(u)**2
        area=simpson(stored,x=t)
        proj=abs(inner(nominal(t,1),j,t))**2
        index=t<=T/2
        early=simpson(p[index],x=t[index])
        balance=abs(simpson(p,x=t)+stored[-1]+2*loss*area-1.)
        assert balance<1.e-8
        rows.append(dict(case=case,sign=sign,duration=T,kappa=width,overlap=abs(overlap),
                         prob=proj,first_half=early,final_down=stored[-1],peak=max(stored),
                         area=area,lost=2*loss*area,conservation=balance,time_tv=simpson(abs(power-other),x=t)/2))
        if case=='matched':
            assert max(abs(proj-int(sign==1)),np.max(abs(j-nominal(t,sign))),stored[-1],
                       abs(area-1/(2*k)),abs(overlap),np.max(abs(power-other)))<1.e-8
    if case=='matched':
        paths=[dict(t=u,input_power=f*f,down=abs(b)**2,real=j.real,imag_low=j.imag,
                    imag_high=l.imag,power=abs(j)**2)
               for u,f,b,j,l in zip(t[::8],source(t[::8],2)/ref,z[::8],x[::8],y[::8])]
save('scatter-data',rows);save('scatter-series',paths)
for N in [256,1024,4096,16384,65536,131072]:
    tt=np.linspace(0,T,N+1)
    ds=T/N
    q=k+1j*a
    decay=np.exp(-q*ds)
    weight=-np.expm1(-q*ds)/q*np.sqrt(2*k)
    f=source(tt[:-1]+ds/2,2)/ref
    u=np.r_[0j,lfilter([weight],[1.,-decay],f)]
    y=source(tt,2)/ref-np.sqrt(2*k)*u
    steps.append(dict(N=N,wave=np.max(abs(y-nominal(tt,1))),end=abs(u[-1]),
                      overlap=abs(inner(y,y.conj(),tt)),area=abs(simpson(abs(u)**2,x=tt)-1/(2*k))))
assert max(list(steps[-1].values())[1:])<1.e-8
save('scatter-steps',steps)
fig,(ax,bx)=figure('scatter','The same intensity history can carry two perfectly distinct waves',size=(10.6,3.88))
tt=[r['t'] for r in paths]
for key,label,col,sty in [('input_power','Incident',gray,'--'),('power','Reflected, either gap',blue,'-')]:
    ax.plot(tt,[r[key] for r in paths],color=col,ls=sty,label=label)
ax.set(xlabel='Time',ylabel='Flux per unit time')
ax.legend(fontsize=8,loc='upper right')
for key,label,col,sty in [('real','Real part, both',gray,':'),('imag_low','Imaginary, low gap',blue,'-'),('imag_high','Imaginary, high gap',orange,'--')]:
    bx.plot(tt,[r[key] for r in paths],color=col,ls=sty,label=label)
bx.set(xlabel='Time',ylabel='Output amplitude',ylim=(-.48,.72))
bx.legend(fontsize=8,loc='upper center',ncol=2)
finish(fig,'scatter')
print(rows[0],steps[-1])
