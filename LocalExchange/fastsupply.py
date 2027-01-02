"""Fastest transfer with two store modes and fixed couplers."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
name='fastsupply'
F=np.pi/2
S,X,Y,D=np.eye(4)
B=(X+Y)/np.sqrt(2)
C=(X-Y)/np.sqrt(2)
def outer(x,y):
    return np.outer(x,y.conj())
def driver(p,r):
    a,b=np.sqrt(p),np.sqrt(1-p)
    u,v=a*S+b*B,a*D+b*C
    w,h=b*S-a*B,b*D-a*C
    rot=lambda i,j:1j*(outer(j,i)-outer(i,j))
    H=rot(u,v)+r*rot(w,h)+np.sqrt(1-r*r)*(outer(w,w)-outer(h,h))
    return u,v,H
def fit(p,r,n=51):
    u,v,h=driver(p,r)
    def func(t,y):
        x=y[:4]
        f=2*np.imag(x[3].conj()*h[3]*x)
        return np.r_[-1j*h@x,f]
    t=np.linspace(0,F,n)
    z=solve_ivp(func,(0,F),np.r_[u,np.zeros(4)].astype(complex),method='DOP853',
                t_eval=t,rtol=2.e-12,atol=1.e-14)
    assert z.success
    same=np.max(abs(z.y[:4]-np.stack([expm(-1j*h*s)@u for s in t],axis=1)))
    path=np.max(abs(z.y[:4]-np.outer(u,np.cos(t))-np.outer(v,np.sin(t))))
    flow=z.y[4:,-1].real
    spectrum=np.max(abs(np.linalg.eigvalsh(h)-np.array([-1,-1,1,1])))
    assert max(path,same,spectrum,abs(flow.sum()-p),abs(flow[0]-p*(p+r*(1-p))))<1.e-9
    return dict(incident=p,dark=r,direct=flow[0],store=flow[1]+flow[2],control_norm=np.linalg.norm(h),
                path_error=path,expm_error=same,spectrum_error=spectrum)
def measure(phi,r):
    h=driver(.5,r)[2]
    y=expm(-1j*h*F)@((S+np.exp(1j*phi)*B)/np.sqrt(2))
    return y,abs(D@y)**2,abs((D+C)@y)**2/2,abs((D-1j*C)@y)**2/2
def run():
    records=[]
    for p in [0.,.1,.25,.4,.5,.6,.8,.93,1.]:
        for r in [-1.,-.63,0.,.37,1.]+([-p/(1-p)] if p>0 and p<.5 else []):
            records.append(fit(p,r))
    save(name+'-data',records)
    rows=[]
    for phi in (0,F,2*F,.37*np.pi,3*F):
        ys=[]
        for r in (1,-1):
            y,d,x,q=measure(phi,r)
            ys.append(y)
            assert max(abs(d-.5),abs(x-.5-.5*np.cos(phi)),abs(q-.5-.5*r*np.sin(phi)))<1.e-10
            rows.append(dict(phi_pi=phi/np.pi,dark=r,pad=d,real_plus=x,quadrature_plus=q))
        assert abs(abs(np.vdot(*ys))**2-np.cos(phi)**2)<1.e-10
    save(name+'-trials',rows)
    fig,(a,b)=figure(name,'Two fastest transfers can have different energy suppliers at the pad',(10.8,4.0))
    p=np.linspace(0,1,151)
    a.fill_between(p,p*(2*p-1),p,color=blue,alpha=.15)
    for r,col,txt in [(1.,blue,'Maximum'),(-1.,orange,'Minimum')]:
        dot=[k for k in records if k['dark']==r]
        a.plot(p,p*(p+(1-p)*r),color=col,label=txt)
        a.scatter([k['incident'] for k in dot],[k['direct'] for k in dot],color=col,s=16)
    a.axhline(0,color=gray,lw=.7)
    a.set(xlabel='Initial share in incident mode',ylabel='Direct contribution to pad',title='Full range at fixed speed')
    a.legend()
    ph=np.linspace(0,2*np.pi,161)
    for r,col,label in [(1,blue,'Direct'),(-1,orange,'Via store')]:
        b.plot(ph/np.pi,[measure(phi,r)[3] for phi in ph],color=col,label=label)
    b.axhline(.5,ls='--',color=gray,label='Pad alone')
    b.set(xlabel='Added phase on store / π',ylabel='Fraction in comparison output',title='Equal shares, quadrature comparison',ylim=(-.04,1.17))
    b.legend(loc='upper center',ncol=3,fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
