"""Independent sensor simulation and piecewise-polynomial matched scores."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(64004)
W=.2
def trap(x,h):return np.clip((W/2+h-abs(x))/(2*h),0,1)
def profile(x,h):return trap(x,h)+trap(x-1,h)
def exact(t,h):
    # Breakpoints of both templates. Integrate products of affine functions.
    b=(np.array([0.,1.])[:,None]+np.array([-.1-h,-.1+h,.1-h,.1+h])).ravel()
    u=np.unique(np.r_[b,b-t])
    f=profile(u,h)
    g=profile(u+t,h)
    return np.sum(np.diff(u)*(2*f[:-1]*g[:-1]+f[1:]*g[:-1]+f[:-1]*g[1:]+2*f[1:]*g[1:]))/(12*W)
def direct(t,h,n):
    x=(np.arange(n)+.5)*(1+W+2*h)/n-W/2-h
    return np.mean(profile(x,h)*profile(x+t,h))*(1+W+2*h)/(2*W)
sets=[('unit',[1],[1]),('modest',[np.exp(.1)],[1]),('side',[np.e],[1]),('zero',[0],[1]),
      ('triangle',[.05,.5,40],[.09229545050186543,.6448998351962172,.26280471430191743]),
      ('erased',[np.exp(.1)],[1]),('false',[np.exp(.1)],[1])]
rows=[];curve=[];steps=[]
for h in (.02,.04):
    k0=exact(0,h)
    assert abs(k0-(1-2*h/(3*W)))<1.e-12
    for t in (0,.1,.12,1,.317,.983):
        for n in (64,256,1024,4096,16384,65536,262144):
            err=abs(exact(t,h)-direct(t,h,n))
            steps.append(dict(noise=h,shift=t,n=n,error=err))
        assert err<1.e-8
    for t in np.linspace(-1.4,1.4,1121):
        curve.append(dict(noise=h,shift=t,conditional=exact(t,h),raw=exact(t,h)/np.e))
    for label,J,p in sets:
        N=100000
        n=rng.poisson(1,N)
        j=rng.choice(J,N,p=p)
        u=rng.integers(0,2,size=N)+rng.uniform(-W/2,W/2,N)
        x=u+np.log(np.where(j>0,j,1))+rng.uniform(-h,h,N)
        value=np.where(j>0,profile(x,h),0.)
        keep=n==1
        prediction=sum(b*exact(np.log(a),h) for a,b in zip(J,p) if a>0)/np.e
        if label=='erased':
            # Only retain the flat top of the response, disjoint bands.
            keep&=value>=1-1.e-12
            prediction=(.1-h)/W/np.e
        if label=='false':
            # Overwrite 20% of the non-single trials with false unit scores.
            altered=(n!=1)&(rng.random(N)<.20)
            keep|=altered
            value[altered]=1
            prediction+=.2*(1-1/np.e)
        rows.append(dict(noise=h,model=label,N=N,kept=keep.sum(),conditional=value[keep].mean(),
                    observed=(value*keep).mean(),pred=prediction,err=abs((value*keep).mean()-prediction)))
save('logmatch-data',rows);save('logmatch-steps',steps);save('logmatch-series',curve)
fig,(a,b)=figure('logmatch','One counted energy can be compared with both colors',size=(10.6,3.95))
x=np.linspace(-.35,1.6,901)
a.fill_between(x,0,profile(x,.02),color=blue,alpha=.17)
a.plot(x,profile(x,.02),color=blue,label='Target score')
a.plot(x,profile(x-.1,.02),color=orange,label='Shifted profile, same height')
a.set(xlabel='Log energy in calibrated units',ylabel='Relative profile',ylim=(-.04,1.35))
a.legend(fontsize=8,loc='upper center',ncol=2)
for h,c in [(.02,blue),(.04,green)]:
    v=[row for row in curve if row['noise']==h]
    b.plot([r['shift'] for r in v],[r['raw'] for r in v],color=c,label=f'Log error up to {h}')
b.axhline(exact(1,.02)/np.e,color=orange,ls='--',label='Largest outside tolerance')
b.axvspan(-.12,.12,color=gray,alpha=.09)
b.set(xlabel='Log of actual payment divided by target',ylabel='Mean score per launch',ylim=(-.01,.44))
b.legend(loc='upper left',fontsize=8)
finish(fig,'logmatch')
print(max(r['err'] for r in rows))
