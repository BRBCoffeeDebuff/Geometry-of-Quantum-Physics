"""Separate gross motion from a hidden geometric fit. No inputs beyond common.py."""
from common import np,save,figure,finish,blue,orange,gray,green
from scipy.optimize import linprog
from scipy.integrate import quad
from math import sqrt,pi
name='movetheanswer'
rng=np.random.default_rng(79006)
h=sqrt(2/3)
def c(t):return (1+2*t*t-3*t**4)/16
def W(k):return 1/3-k**3/12
def C(k):return 1/15-k**3/24+3*k**5/80
def A(k):return 1-k**3/3
curve=[]
for k in np.r_[np.linspace(0,h,51)[:-1],np.linspace(h,1,101)]:
    curve.append(dict(cut=k,transfer=W(k),residual=C(k),alignment=A(k),
                      efficient=int(k>=h),price=max(0.,(3*k*k-2)/4) if k>=h else ''))
save(name+'-data',curve)
# Independent optimization. Symmetric area laws reduce to d=abs(1-2a).
# Use only grid hinges, no prescribed switch, and include every candidate d.
checks=[]
for count in (12,37,113,251):
    grid=np.linspace(0,1,count+1)
    M=np.maximum(grid[None,:]-grid[:,None],0.)
    rhs=(1-grid)**2/2
    for price in np.r_[0,.005,.05,.125,.199,.237,.25,.27,3.,.16817]:
        obj=c(grid)+price*grid**2/4
        lp=linprog(obj,A_ub=M,b_ub=rhs,A_eq=np.ones((1,count+1)),b_eq=[1.],
                   method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        assert lp.success
        b=lp.ineqlin.marginals@rhs+lp.eqlin.marginals[0]
        violation=max(M@lp.x-rhs)
        assert abs(b-lp.fun)<1e-8 and violation<1e-8
        k=min(1,sqrt((2+4*price)/3))
        v=C(k)+price*(W(k)-.25)
        if count==251:assert abs(v-lp.fun)<.001
        checks.append(dict(intervals=count,price=price,cut=k,LP=lp.fun,dual=b,continuum=v,
                       difference=lp.fun-v,largest_slack_violation=violation,mass_at_zero=lp.x[0]))
save(name+'-lp',checks)
quadrows=[]
for price in np.r_[0,.25,rng.uniform(0,.25,36),rng.uniform(.25,2,10)]:
    k=min(1,sqrt((2+4*price)/3))
    v=C(k)+price*(W(k)-.25)
    # Adaptive integration at a cusp. Split into 1000 cells to avoid missing narrow tails.
    ans=sum(quad(lambda t:min(1/16,c(t)+price*t*t/4),j/1000,(j+1)/1000,
                 epsabs=2e-14,epsrel=2e-14)[0] for j in range(1000))
    assert abs(ans-v)<1e-9
    quadrows.append(dict(price=price,cut=k,target=v,integral=ans,error=abs(v-ans)))
save(name+'-prices',quadrows)
# Generate headings independently by bisection instead of the algebraic inverse.
def unit(n):
    v=rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1,keepdims=True)
def assign(k,n):
    T=rng.uniform(-1,1,n)
    axes=np.zeros((n,3));axes[:,2]=1
    take=abs(T)<k
    m=take.sum()
    if m:
        U=rng.random(m)*k; lo=np.zeros(m);hi=np.full(m,float(k))
        for j in range(44):
            t=(lo+hi)/2
            low=t*np.sqrt(1-k*k+t*t)<U
            lo=np.where(low,t,lo);hi=np.where(low,hi,t)
        a=rng.uniform(0,2*pi,m)
        x=np.sqrt(k*k-t*t)
        axes[take]=np.c_[x*np.cos(a),x*np.sin(a),np.sqrt(1-x*x)]
        T[take]=0.
    return axes,T
dot=lambda x,y:np.sum(x*y,axis=1)
trials=[];fixed=[]
for k in [0,.331,h,.837,.9,sqrt((2+4*.16817)/3),.992,1]:
    n=180000
    axis,T=assign(k,n)
    settings=unit(n)
    y=dot(settings,axis)>T
    moment=(2*settings[:,2]*(2*y-1)).mean()
    assert abs(moment-2/3)<.006
    for kind,r,target,align in [('direct',axis,W(k),A(k)),('reversed',-axis,1-W(k),-A(k)),
                            ('aligned',np.broadcast_to([0.,0.,1.],axis.shape),1/3,1.)]:
        shares=(1+dot(r,settings))/2
        move=abs(y.astype(float)-shares)
        err=abs(move.mean()-target)
        assert err<.006 and abs(r[:,2].mean()-align)<.006
        trials.append(dict(cut=k,n=n,source=kind,mean_plus=y.mean(),label_moment=moment,
               alignment=r[:,2].mean(),predicted_alignment=align,transfer=move.mean(),
               prediction=target,error=err,se=move.std(ddof=1)/sqrt(n)))
    for z in [-1.,-.743,-.1,0.,.4,.821,1.]:
        u=[sqrt(1-z*z),0.,z]
        win=(axis@u)>T
        p=(1+z)/2
        assert abs(win.mean()-p)<.006
        fixed.append(dict(cut=k,z=z,n=n,plus=win.mean(),photon_plus=p,
                          incident_mean=((axis@u+1)/2).mean(),wave_aligned=p,
                          continuous_split=int(0<p<1),quantum_coincidence_ideal=0))
save(name+'-fixed',fixed)
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Which answer rule moves the least action?',(11.6,4.35))
for ks,color,label in [(np.linspace(h,1,301),blue,'Efficient choices'),(np.linspace(0,h,301),gray,'Dominated choices')]:
    a.plot(W(ks),C(ks),lw=2.4,color=color,label=label)
a.axhline(C(h),ls=':',color=gray)
for j,(k,title,offset) in enumerate([(1,'Hemispheres',(8,5)),(h,'Least residual',(3,9)),(0,'Thresholds',(-75,-16))]):
    a.scatter(W(k),C(k),color=orange,zorder=4)
    a.annotate(title,(W(k),C(k)),xytext=offset,textcoords='offset points',fontsize=9)
a.set(title='Two different minima',xlabel='Mean fraction moved between pads',ylabel='Mean squared error of the affine fit',
      xlim=(.247,.338),ylim=(.0568,.0674))
a.legend(fontsize=8,loc='upper left')
b.axhline(1,color=orange,ls='--',label='Perfectly aligned source')
ks=np.linspace(h,1,301)
b.plot(W(ks),A(ks),color=blue,lw=2.4,label='At the joint optimum')
for t in trials:
    if t['source']=='direct' and t['cut']>=h:b.scatter(t['transfer'],t['alignment'],s=27,color=green,zorder=4)
b.scatter([],[],color=green,label='Simulated source readings')
b.set(title='The input field would change',xlabel='Mean fraction moved between pads',ylabel='Mean polarization along preparation axis',
      xlim=(.247,.291),ylim=(.63,1.04))
b.legend(fontsize=8,loc='center left')
finish(fig,name)
