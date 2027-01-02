"""Three resonant modes. No analytic path enters either numerical solver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp,simpson
from scipy.linalg import expm
name='lastlink'
pi=np.pi
F=pi/2
def A(t,l):
    s,c=np.sin(t),np.cos(t)
    return np.array([[0,-l*s,l-1],[l*s,0,-l*c],[1-l,l*c,0.]])
def R(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,0,-s],[0,1,0],[s,0,c]])
def exact(t,u,l,x):
    return R(u)@expm((u-t)*l*(A(0,1)-A(0,0)))@R(-t)@x
def adaptive(t,u,l,x,grid=None):
    out=solve_ivp(lambda s,v:A(s,l)@v,(t,u),x,method='DOP853',
                  rtol=1.e-12,atol=1.e-14,t_eval=grid)
    assert out.success
    return out.y.T if grid is not None else out.y[:,-1]
def frozen(t,u,l,x,n):
    h=(u-t)/n
    for k in range(n):
        tmid=t+(k+.5)*h
        v=A(tmid,l)*h
        r=np.linalg.norm(v)/np.sqrt(2)
        a=v@x
        x=x+np.sinc(r/pi)*a+.5*np.sinc(r/(2*pi))**2*(v@a)
    return x
def test(fun,l,angle,t=F/2,charge=1.,scale=1.):
    x=scale*np.array([1,charge,0],complex)/np.sqrt(2)
    y=fun(0,t,l,x)
    y[1]*=np.exp(1j*angle)
    return fun(t,F,l,y)
def run():
    rows=[];trials=[];flows=[]
    ts=np.linspace(0,F,401)
    x=np.array([1,1,0],complex)/np.sqrt(2)
    for l in (0.,.25,.5,1.,1.25):
        z=adaptive(0,F,l,x,ts)
        assert np.max(abs(z-np.stack([R(t)@x for t in ts])))<1.e-10
        rates=[]
        for t,v in zip(ts,z):
            h=A(t,l)
            e=np.linalg.eigvalsh(1j*h)
            j=np.array([2*(v[i].conj()*h[i,k]*v[k]).real for k,i in [(0,1),(1,2),(0,2)]])
            rates.append(j)
            if l in (0.,.5,1.):
                flows.append(dict(lam=l,angle=t,source=abs(v[0])**2,store=abs(v[1])**2,
                  pad=abs(v[2])**2,source_store=j[0],store_pad=j[1],source_pad=j[2],
                  max_freq=e[-1],bare_rate=np.sum(2*(v.conj()*(h@v)).real)))
        sb,bd,sd=simpson(np.array(rates),x=ts,axis=0)
        assert abs(bd-.5*l)<1.e-10 and abs(sd+bd-.5)<1.e-10 and abs(bd-sb)<1.e-10
        for label,phi,t,b,s in [('base',0,F/2,1,1),('flip',pi,F/2,1,1),
                  ('quarter',pi/2,F/3,1,1),('empty',0,F/2,0,1),
                  ('double',0,F/2,1,2),('off',0,F/2,1,0)]:
            y=test(adaptive,l,phi,t,b,s)
            ref=test(exact,l,phi,t,b,s)
            assert max(abs(ref-y))<1.e-10
            rows.append(dict(lam=l,case=label,source=abs(y[0])**2,store=abs(y[1])**2,
                       pad=abs(y[2])**2,ode_max=max(abs(ref-y)),base_SB=sb,base_BD=bd,base_SD=sd))
            if label in ('flip','quarter','base'):
                for n in (16,128,1024,2048):
                    f=test(lambda a,b,l,v:frozen(a,b,l,v,n),l,phi,t,b,s)
                    err=max(abs(f-ref))
                    trials.append(dict(lam=l,case=label,steps=2*n,max_error=err))
                    if n==2048:assert err<1.e-7
    # Setting the whole interaction envelope to zero leaves the pad empty.
    blank=solve_ivp(lambda t,y:0.*(A(t,1.)@y),(0,F),x).y[:,-1]
    assert np.array_equal(blank,x)
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-flow',flows)
    fig,(a,b)=figure(name,'Same wave history, different connections into the pad',(10.6,3.95))
    for i,txt,col in [(0,'Source',blue),(1,'Local store',green),(2,'Pad',orange)]:
        a.plot(ts/F,abs(adaptive(0,F,1.,x,ts)[:,i])**2,label=txt,color=col)
        j=np.arange(0,len(ts),32)
        a.scatter(ts[j]/F,abs(adaptive(0,F,0.,x,ts)[:,i][j])**2,color=col,s=16)
    a.set(title='Direct (dots) and through the store (lines)',xlabel='Fraction of sweep',ylabel='Fraction of initial total',ylim=(-.02,.61))
    a.legend(ncol=3,loc='upper center',fontsize=8)
    ph=np.linspace(0,2*pi,161)
    for l,col,txt in [(0.,blue,'Direct'),(.5,gray,'Mixed'),(1.,orange,'Through store')]:
        b.plot(ph/pi,[abs(test(exact,l,y)[2])**2 for y in ph],color=col,label=txt)
    b.scatter([1],[abs(test(adaptive,1.,pi)[2])**2],color=orange)
    b.set(title='Change only the store phase halfway',xlabel='Added phase / π',ylabel='Final fraction at pad',ylim=(0,.615))
    b.legend(ncol=3,loc='upper center',fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
