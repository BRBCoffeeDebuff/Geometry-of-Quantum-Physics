"""Physical Jacobians and the mathematical detuning-box check. Coordinates in branch order, last omitted."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.optimize import root
name='resolveall'
def prop(d,T,jac=None,cut=False,method='DOP853',factor=None):
    m=len(d);n=1 if jac is None else m
    init=np.zeros((m+1,n),complex);init[0,0]=1
    def f(t,y):
        y=y.reshape(m+1,n)
        g=np.full(m,.4/np.sqrt(m if factor is None else factor)*np.sin(np.pi*t)**2)
        if cut:g[0]=0
        z=np.empty_like(y)
        z[0]=(-.2+1.4*t*t*(3-2*t))*y[0]+g@y[1:]
        z[1:]=d[:,None]*y[1:]+g[:,None]*y[0]
        if jac is not None:z[1:,1:]+=jac*y[1:,:1]
        return (-1j*T*z).ravel()
    s=solve_ivp(f,(0.,1.),init.ravel(),rtol=1.e-11,atol=5.e-15,t_eval=[1],method=method)
    assert s.success
    return s.y[:,-1].reshape(m+1,n)
def intensity(p,x,T,mode='jac',cut=False):
    m=len(p)
    D=(p/(p+x)**2)[:,None]*np.vstack((np.eye(m-1),-np.ones(m-1))) if mode=='jac' else None
    v=prop(x/(p+x),T,D,cut,'RK45' if mode=='fd' else 'DOP853')[1:]
    return abs(v[:,0])**2,2*np.real(v[:,:1].conj()*v[:,1:])
def boxes():
    p=np.array([.6,.3,.1]);T=4;m=len(p);b=.4/np.sqrt(m)
    y=2-p[-1];C=prop(np.array([y/2]),T,factor=m)[0,0]
    phi=np.angle(-np.conj(C))
    checks=[]
    for r in [1,3,6,12,24]:
        lo=2*np.pi*r+phi
        for side in [1,2]:
            for u in [1.,1.25,1.5,1.75,2.]:
                L=lo*np.array([side,u])
                a=p[:-1]*L/(T-L);x=np.r_[a,1-sum(a)]
                v=prop(x/(p+x),T)[1:,0]
                leader=-2j*T*b*np.pi**2*(C-np.exp(-1j*L))/(1j*L)**3
                norm=2*T*b*np.pi**2/lo**3
                checks.append(dict(n=r,L=lo,face=side,other=u,scaled=abs(v[0])/norm,
                 leading=abs(leader[0])/norm,err=max(abs(v[:-1]-leader))/norm))
    save(name+'-box',checks)
    return checks
def solve_inverse(p,x,T):
    target=x+np.array([.001,-.001,0.]);y=intensity(p,target,T,'fd')[0]
    rows=[]
    for tag,a in [('nominal',x[:2]),('far',np.array([.55,.36])),('other',np.array([.06,.15]))]:
        def eq(v):
            z=np.r_[v,1-sum(v)]
            u,J=intensity(p,z,T)
            return u[:-1]-y[:-1],J[:-1]
        sol=root(eq,a,jac=True,method='hybr',tol=2.e-10)
        xx=np.r_[sol.x,1-sum(sol.x)]
        uu=intensity(p,xx,T)[0]
        rows.append(dict(tag=tag,ok=int(sol.success and min(xx)>=0),x1=xx[0],x2=xx[1],x3=xx[2],
           seen_gap=max(abs(uu[:2]-y[:2])),omitted_gap=abs(uu[-1]-y[-1]),share_gap=max(abs(xx-target))))
    assert rows[0]['share_gap']<1.e-6
    save(name+'-inverse',rows)
def tests():
    p=np.array([.6,.3,.1]);x=np.array([.2,.35,.45])
    rows=[];diag=[]
    for tag,pp,xx,T in [('primary',p,x,8),('tie',p,p,8),('fast',p,x,.5),
          ('slow',p,x,64),('two',[.7,.3],[.35,.65],8),('four',[.4,.3,.2,.1],[.1,.2,.3,.4],8),
          ('eight',[.125]*8,[.1,.2,.06,.11,.19,.08,.12,.14],8),('cut',p,x,8)]:
        P=np.array(pp);X=np.array(xx);m=len(P)
        assert abs(sum(X)-1)<1.e-12 and abs(sum(P)-1)<1.e-12
        v,J=intensity(P,X,T,cut=tag=='cut')
        tests=[]
        def base(z):return intensity(P,z,T,'fd',tag=='cut')[0]
        for h in [1.e-4,1.e-5]:
            B=np.array([(base(X+h*d)-base(X-h*d))/(2*h) for d in (np.eye(m)[:-1]-np.eye(m)[-1])]).T
            tests.append(np.max(abs(B-J)))
        assert tests[-1]<1.e-5,(tag,tests)
        for i in range(m):
            K=np.delete(J,i,axis=0)
            s=np.linalg.svd(K,compute_uv=False)
            rows.append(dict(tag=tag,m=m,T=T,drop=i+1,minimum=s[-1],maximum=s[0],det=np.linalg.det(K),
                             coarse=tests[0],refined=tests[1]))
        if tag in ['primary','tie','fast','slow','cut']:
            d=np.array([.001,-.001,0]);u=base(X+d)
            diag.append(dict(tag=tag,y1=v[0],y2=v[1],change1=u[0]-v[0],change2=u[1]-v[1],
                      linear1=J[0]@d[:2],linear2=J[1]@d[:2],distance=max(abs(u[:2]-v[:2]))))
    save(name+'-data',rows);save(name+'-trials',diag)
    solve_inverse(p,x,8)
    return rows
def plot(rows,checks):
    fig,(a,b)=figure(name,'Local recovery can be exact and still require high precision',(11.55,4.45))
    for side,col,label in [(1,blue,'Lower face'),(2,orange,'Upper face')]:
        q=[r for r in checks if r['face']==side]
        a.scatter([r['L'] for r in q],[r['scaled'] for r in q],s=22,color=col,label=label)
    a.axhline(.5,color=gray,lw=.7,ls='--');a.set(xscale='log',xlabel='Lower edge L',ylabel='Scaled amplitude',
         title='Proof check outside the share simplex');a.legend(fontsize=8)
    for i,col in enumerate([blue,orange,green]):
        q=[r for r in rows if r['tag'] in ['primary','tie','fast','slow'] and r['drop']==i+1]
        b.scatter(np.arange(4)+.13*(i-1),[r['minimum'] for r in q],color=col,label=f'Omit {i+1}')
    b.set(yscale='log',ylabel='Smallest singular value',xticks=range(4),
         xticklabels=['T = 8','Tie, T = 8','T = 0.5','T = 64'],title='Two real readings for three branches')
    b.legend(fontsize=8,ncol=3,loc='lower left')
    finish(fig,name)
if __name__=='__main__':plot(tests(),boxes())
