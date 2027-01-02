"""A fixed real generator with individual real input and output modes."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.integrate import solve_ivp
name='realarrival'
pi=np.pi
def candidate(t,d,m):
    y=np.linspace(2*d-1,1,m+1)
    z=(np.exp(1j*t*y)-np.cos(t)-1j*(y-2*d)*np.sin(t))/2
    i=np.argmax(abs(z))
    q=abs(z[i])**2
    err=((t+1)**2/2+t*t)*((2-2*d)/m)**2/8
    r=min(t*d,pi/2)
    if np.sin(r)**2>=q:
        return np.sin(r)**2,err,None
    return q,err,y[i]
def synth(t,d,y):
    if y is None:
        k=min(d,pi/(2*t))
        return np.array([[0,k],[k,0]])
    m=y-2*d
    v=np.sqrt(np.maximum([.5,(1-m)/4,(1+m)/4],0))
    w=v*np.array([1,-1,-1])
    U=np.stack([v,w,np.cross(v,w)])
    return (U*np.array([y,-1,1]))@U.T
def optimize_lp(t,d,n,k):
    # Signed probability measures, no restriction to three nodes.
    x=np.linspace(-1,1,n)
    m=np.r_[x,-x]
    eq=np.kron(np.eye(2),np.ones((1,n)))
    val=0
    for phi in np.linspace(0,pi/2,k):
        z=np.cos(t*x-phi)
        g=linprog(-np.r_[z,-z],A_ub=np.stack([m,-m]),b_ub=[2*d,2*d],
                   A_eq=eq,b_eq=[1,1],method='highs')
        assert g.success
        val=max(val,(-g.fun/2)**2)
    return val
def chiral(t,d):
    r=min(d,1/np.tan(t/2))
    k=np.sqrt((1-r*r)/2)
    A=np.array([[0,-k,-r],[k,0,-k],[r,k,0.]])
    return expm(t*A)[2,0]**2
def run():
    table=[];lp=[]
    for t in [pi/4,pi/2,1.314,2.4,pi]:
        for d in [0.,.15,.35,.5,.75,1.,.287]:
            q,e,y=candidate(t,d,65536)
            H=synth(t,d,y)
            v=np.eye(len(H))[:,0].astype(complex)
            assert np.linalg.norm(H,2)<=1+1.e-12 and abs(H[1,0])<=d+1.e-12
            z=solve_ivp(lambda s,u:-1j*H@u,(0,t),v,method='DOP853',atol=1.e-14,rtol=1.e-12)
            x=expm(-1j*t*H)@v
            assert z.success and max(abs(abs(x[1])**2-q),np.max(abs(x-z.y[:,-1])),e)<1.e-8
            table.append(dict(time=t,d=d,real=q,interp_limit=e,complex=chiral(t,d),lines=len(H),
                 interior=y if y is not None else 'two',ode_error=abs(abs(z.y[1,-1])**2-q)))
            if (t,d) in [(pi/2,.35),(1.314,.287),(2.4,.5),(pi/2,.75)]:
                for n,m in [(17,13),(65,13),(65,49),(129,97)]:
                    best=optimize_lp(t,d,n,m)
                    assert best<=q+e+1.e-8
                    lp.append(dict(time=t,d=d,nodes=n,directions=m,lp=best,gap=q-best))
    save(name+'-data',table);save(name+'-trials',lp)
    rng=np.random.default_rng(8605)
    random=[]
    for n in [3,4,9,23]:
        for _ in range(24):
            o=np.linalg.qr(rng.normal(size=(n,n)))[0]
            H=(o*rng.uniform(-1,1,n))@o.T
            t=rng.uniform(.03,pi)
            val=abs(expm(-1j*t*H)[1,0])**2
            d=abs(H[1,0]);q,e,_=candidate(t,d,1024)
            assert val<=q+e+1.e-10
            random.append(dict(modes=n,time=t,d=d,arrival=val,slack=q+e-val))
    save(name+'-random',random)
    fig,(a,b)=figure(name,'A loop phase changes the fastest arrival at one resolved mode',(10.6,4))
    for ax,t,title in [(a,pi/2,'Time × half bandwidth = π/2'),(b,2.4,'Time × half bandwidth = 2.4')]:
        d=np.linspace(0,1,201)
        ax.plot(d,[chiral(t,x) for x in d],color=orange,label='Any phases')
        ax.plot(d,[candidate(t,x,2048)[0] for x in d],color=blue,label='Real couplers')
        ax.plot(d,np.sin(np.minimum(t*d,pi/2))**2,color=gray,ls='--',label='Two modes')
        dots=[v for v in lp if v['time']==t and v['nodes']==129]
        ax.scatter([v['d'] for v in dots],[v['lp'] for v in dots],color=green,zorder=5,s=28)
        ax.set(title=title,xlabel='Direct strength cap / half bandwidth',ylim=(-.04,1.17))
        ax.legend(loc='upper center',fontsize=8,ncol=3)
    a.set_ylabel('Greatest arrival fraction')
    finish(fig,name)
if __name__=='__main__':run()
