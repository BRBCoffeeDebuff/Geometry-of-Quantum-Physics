"""Stability of relative-phase data for two distinct preparations."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import adaptive,propagate
name='readangles'
def reference(z):
    return np.angle(z*z[...,-1:].conj())
def summary(p,x,y,T,z,w):
    a=reference(z);b=reference(w)
    dx=np.max(abs(x-y),axis=-1);dd=np.max(abs(x/(x+p)-y/(y+p)),axis=-1)
    da=np.ptp(a-b,axis=-1)
    return dx,dd,da,da/(T*np.where(dd==0,np.inf,dd))
def study():
    rng=np.random.default_rng(8723);rows=[];records=[];cases=[];allcurves={}
    for tag,p,x,y in [('cross',[.3,.3,.4],[.2,.3526330209155,.4473669790845],[.3526330209155,.2,.4473669790845]),
        ('second',[.6,.3,.1],[.201,.349,.45],[.315601629613,.3242326515192,.3601657188678]),
        ('vertex',[.7,.3],[1.,0],[0.,1.]),('identical',[.7,.3],[.7,.3],[.7,.3]),
        ('weak',[1.e-6,.999999],[.9,.1],[.8,.2]),('near',[.7,.3],[.7,.3],[.700001,.299999])]:
        p,x,y=map(np.array,(p,x,y))
        for T in [1,4,8]:
            z,w=(adaptive(p,A,T,np.zeros(len(p)))[1:] for A in [x,y])
            dx,dd,da,r=summary(p,x,y,T,z,w)
            hide=w*np.exp(1j*(reference(z)-reference(w)))
            masked=summary(p,x,y,T,z,hide)[2]
            assert masked<1.e-10
            if T<=4 and dd:assert .23<r<1.50
            cases.append(dict(tag=tag,T=T,dx=dx,dd=dd,span=da,ratio=r,ref_max=max(abs(reference(z)-reference(w))),
                       hidden_span=masked,first=reference(z)[0],other=reference(w)[0]))
    for m in [2,3,8,16]:
        n=256
        for T in [1,4,8]:
            p=rng.dirichlet(np.ones(m),n);x=rng.dirichlet(np.ones(m),n);y=rng.dirichlet(np.ones(m),n)
            y[::3]=x[::3]*.999+y[::3]*.001
            P=np.concatenate([p,p]);X=np.concatenate([x,y])
            u=propagate(P,X,T,64*T);v=propagate(P,X,T,32*T)
            step=np.max(abs(u-v))
            ex=max(np.max(abs(u[k]-adaptive(P[k],X[k],T,np.zeros(m)))) for k in [0,1,n,n+1])
            assert max(step,ex)<1.e-7
            z,w=u[:n,1:],u[n:,1:]
            dx,dd,da,r=summary(p,x,y,T,z,w)
            allcurves[m,T]=r
            if T<=4:assert np.min(r)>.23 and np.max(r)<1.5
            rows.append(dict(m=m,T=T,lower=min(r),upper=max(r),below=sum(r<.23),above=sum(r>1.5),
                       n=n,step=step,adaptive=ex))
            records.extend(dict(m=m,T=T,run=j,share=dx[j],detuning=dd[j],span=da[j],ratio=r[j]) for j in range(n))
    save(name+'-data',cases);save(name+'-trials',rows);save(name+'-ratios',records)
    fig,(a,b)=figure(name,'Relative angles can identify the whole preparation',(11.4,4.3))
    for m,col in [(2,blue),(3,orange),(8,green),(16,gray)]:
        a.plot(np.sort(allcurves[m,4]),np.arange(1,257)/256,color=col,label=f'{m} leaves')
    a.axvline(.23,color=gray,ls='--',lw=.85);a.axvline(1.5,color=gray,ls='--',lw=.85)
    a.set(xlabel='Angle span / (duration × frequency change)',ylabel='Cumulative fraction',xlim=(.17,1.56),
          title='Certified interval at duration 4')
    a.legend(fontsize=8)
    xx=np.linspace(0,1,151);x=np.stack([xx,1-xx],axis=1)
    p=np.broadcast_to([.7,.3],x.shape)
    for T,col in [(1,green),(4,blue),(8,orange)]:
        y=reference(propagate(p,x,T,T*64)[:,1:])[:,0]
        b.scatter(xx,y,s=6,color=col,label=f'T = {T}')
    b.set(xlabel='Share in port 1',ylabel='Relative angle (radians)',title='70/30, angle relative to port 2',
           ylim=(-3.5,3.5));b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':study()
