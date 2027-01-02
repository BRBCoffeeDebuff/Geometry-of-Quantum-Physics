"""Early reading of the full coupled star. No rank enters the solver."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.integrate import solve_ivp,quad
from scipy.special import roots_legendre
from scipy.stats import qmc
name='earlyorder'
def settings(mode):
    return {'prefix8':(1.,8.,-.2),'prefix16':(2.,16.,-.2),'flat':(1.5,0.,-.2),
            'above':(1.5,0.,1.2),'long':(13.,0.,-.2),'unequal':(1.5,0.,-.2)}[mode]
def drive(t,mode):
    L,T,a=settings(mode)
    if T:
        s=t/T
        return a+1.4*s*s*(3-2*s),.40*np.sin(np.pi*s)**2
    return t*0+a,t*0+.4
def links(m,mode):
    w=np.ones(m)
    if mode=='unequal': w[0]=.80
    return w/np.linalg.norm(w)
def independent(d,mode,steps):
    L=settings(mode)[0]
    u=links(d.shape[1],mode)
    x=np.zeros((len(d),d.shape[1]+1),complex)
    x[:,0]=1
    def rhs(t,y):
        a,b=drive(t,mode)
        f=np.empty_like(y)
        f[:,0]=a*y[:,0]+b*(y[:,1:]*u).sum(axis=1)
        f[:,1:]=d*y[:,1:]+b*y[:,0,None]*u
        return -1j*f
    h=L/steps
    for t in np.arange(steps)*h:
        k1=h*rhs(t,x)
        k2=h*rhs(t+h/2,x+k1/2)
        k3=h*rhs(t+h/2,x+k2/2)
        k4=h*rhs(t+h,x+k3)
        x+=(k1+2*(k2+k3)+k4)/6
    return abs(x)**2
def ref(d,mode):
    m=len(d)
    tmax,T,a=settings(mode)
    A=np.diag(np.r_[a,d])
    u=links(m,mode)
    def rhs(t,v):
        A[0,0],b=drive(t,mode)
        A[0,1:]=A[1:,0]=b*u
        return -1j*(A@v)
    sol=solve_ivp(rhs,(0,tmax),np.eye(m+1,dtype=complex)[0],rtol=1e-12,atol=1e-14,
                  method='DOP853',dense_output=True)
    assert sol.success
    y=abs(sol.y[:,-1])**2
    E=0.
    if not T:
        v,U=np.linalg.eigh(A)
        E=max(abs(abs(U@(np.exp(-1j*v*tmax)*U[0]))**2-y))
    z,w=roots_legendre(96)
    t=(z+1)*tmax/2
    b=drive(t,mode)[1]
    F=lambda c:abs(np.exp(1j*d[:,None]*t)@(w*b*c*tmax/2)*u)**2
    c=sol.sol(t)[0]
    phase=a*t+(1.4*(t**3/T**2-.5*t**4/T**3) if T else 0)
    weak=F(np.exp(-1j*phase))
    return y,E,max(abs(F(c)-y[1:])),max(abs(weak-y[1:]))
def bounds(mode):
    L,T,a=settings(mode)
    B,S,V=[quad(lambda t:drive(t,mode)[1]*t**r,0,L)[0] for r in range(3)]
    h=-drive(L,mode)[0]
    C=(1-a)*L-np.log(np.cos(B))
    common=2*(B*V-S*S)
    assert B<np.pi/2 and C<np.pi and h>0
    return dict(mode=mode,tau=L,h=h,B=B,C=C,low=common*np.cos(B)**2*h*np.sin(C)/C,
                high=common*(1-a+drive(L,mode)[1]*np.tan(B)),at_most=np.sin(B)**2)
plans=['prefix8','prefix16','flat']
bound=[bounds(z) for z in plans]
save(name+'-bounds',bound)
rng=np.random.default_rng(8419)
check=[]
for m in [2,3,4,8]:
    for mode in plans+['above','long','unequal']:
        for index,d in enumerate([np.full(m,.5),np.linspace(.01,.99,m),rng.uniform(0.,1.,m),np.r_[1e-9,1e-7,np.full(m-2,.999999)]]):
            y,diag,fourier,weak=ref(d,mode)
            steps=int(np.ceil(112*settings(mode)[0]))
            a=independent(d[None,:],mode,steps)[0]
            b=independent(d[None,:],mode,steps*2)[0]
            err=max(abs(b-y))
            assert max(diag,fourier,err)<1e-9
            check.append(dict(m=m,mode=mode,case=index,diag=diag,fourier=fourier,
                coarse=max(abs(a-y)),fine=err,weak=weak,center=y[0],
                largest=np.argmax(y[1:])+1,smallest_frequency=np.argmin(d)+1,
                spread=np.ptp(y[1:])))
save(name+'-checks',check)
rows=[]
trials=[]
plot={}
for p in [np.array([.7,.3]),np.array([.6,.3,.1]),np.array([.5,.25,.15,.10]),
          np.array([.999,.001]),np.ones(8)/8]:
    m=len(p)
    N=4096
    u=qmc.Sobol(m-1,scramble=True,seed=8419+m).random_base2(12)
    X=np.diff(np.sort(u,axis=1),axis=1,prepend=0.,append=1.)
    d=X/(X+p)
    ids=np.argsort(d,axis=1)
    gap=np.take_along_axis(d,ids,axis=1)
    for mode in plans+(['above','unequal','long'] if m==3 else []):
        if mode in ('flat','above','unequal','long'):
            # Independent vectorized diagonalization for the longer or fixed drives.
            A=np.zeros((N,m+1,m+1))
            L,_,A[:,0,0]=settings(mode)
            A[:,0,1:]=.4*links(m,mode)
            A[:,1:,0]=A[:,0,1:]
            A[:,np.arange(1,m+1),np.arange(1,m+1)]=d
            v,W=np.linalg.eigh(A)
            y=abs((W@(np.exp(-1j*L*v)*W[:,0,:])[:,:,None])[:,:,0])**2
        else:
            y=independent(d,mode,144)
        q=y[:,1:]
        ordered=np.take_along_axis(q,ids,axis=1)
        slope=-m*np.diff(ordered,axis=1)/np.diff(gap,axis=1)
        errs=(np.argmax(q,axis=1)!=ids[:,0])
        if mode in plans:
            limit=bound[plans.index(mode)]
            assert slope.min()>limit['low'] and slope.max()<limit['high']
            assert not errs.any()
        margins=np.sort(q,axis=1)[:,-1]-np.sort(q,axis=1)[:,-2]
        rows.append(dict(m=m,p1=p[0],mode=mode,points=N,min_slope=slope.min(),max_slope=slope.max(),
                    wrong=sum(errs),any_inversion=sum(slope.min(axis=1)<0),
                    av_center=y[:,0].mean(),median_gap=np.median(margins),min_gap=min(margins),
                    norm=max(abs(y.sum(axis=1)-1))))
        if m==3:
            for e in (1e-9,1e-8,1e-7,1e-6,1e-5,1e-4,.001):
                use=margins>2*e
                trials.append(dict(mode=mode,err=e,resolved=sum(use),wrong=sum(use&errs),
                                   uncertain=sum(~use),total=N))
            plot[mode]=(gap[:,1]-gap[:,0],ordered[:,0]-ordered[:,1])
save(name+'-data',rows)
save(name+'-trials',trials)
fig,(a,b)=figure(name,'The order appears before most of the action moves',(10.8,4.2))
for mode,c,s in zip(plans,[green,orange,blue],['Early, duration 8','Early, duration 16','Constant drive']):
    x,y=plot[mode]
    a.loglog(x[::8],y[::8],'.',color=c,ms=2.6,label=s)
a.set(xlabel='Difference of two lowest frequencies',ylabel='Difference of their deposits',title='60 / 30 / 10 inputs')
a.legend(fontsize=8.4)
for mode,c,s in [('flat',blue,'Equal links'),('unequal',orange,'One link weaker')]:
    x,y=plot[mode]
    b.scatter(x[::6],y[::6],s=4,color=c,label=s)
b.axhline(0,color=gray,ls=':')
b.set(xlabel='Difference of two lowest frequencies',ylabel='First minus second by pitch',title='The weaker link can reverse the answer')
b.legend(fontsize=9,loc='lower right')
finish(fig,name)
print(max(z['fine'] for z in check),max(z['fourier'] for z in check))
