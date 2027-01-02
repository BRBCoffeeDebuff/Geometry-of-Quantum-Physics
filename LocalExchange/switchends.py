"""Two directions of a fixed device. Independent real comparison after diagonalizing H."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
name='switchends'
pi=np.pi
def bound(t,d):
    a=np.linspace(2*d-1,1,4097)
    val=max(np.sin(min(t*d,pi/2))**2,np.max(((np.cos(t*a)-np.cos(t))**2+
               (np.sin(t*a)-(a-2*d)*np.sin(t))**2)/4))
    return val+((t+1)**2/2+t*t)*((2-2*d)/4096)**2/8
def resolved(H,t):
    x,U=np.linalg.eigh(H)
    u=U[0].conj()
    v=U[-1].conj()
    phase=np.exp(-1j*np.angle(u))
    u=abs(u);v=v*phase
    d=abs(H[-1,0])
    Z=np.stack([v.real,v.imag])
    k=Z@(x*u)
    M=np.outer(k,k)-d*d*(Z@Z.T)
    a,b=np.linalg.eigh(M)
    W=np.array([[1,1],[1,-1]])@b.T@Z/np.sqrt(2)
    weights=(W**2).sum(axis=1)
    avg=0
    check=0
    for w,p in zip(W,weights):
        if p<1.e-16:continue
        w=w/np.sqrt(p)
        check=max(check,abs(abs(w@(x*u))-d),abs(w@u))
        avg+=p*abs(w@(np.exp(-1j*x*t)*u))**2
    assert check<1.e-8
    return avg,check
def sample(H,t,label,full=True):
    d=abs(H[-1,0]);top=bound(t,d)
    W=expm(-1j*H*t)
    f,r=abs(W[-1,0])**2,abs(W[0,-1])**2
    a,c=resolved(H,t)
    assert abs(a-.5*(f+r))<1.e-8 and a<top+1.e-8
    ode=0.
    if full:
        for j in [0,-1]:
            v=np.eye(len(H),dtype=complex)[j]
            g=solve_ivp(lambda s,w:-1j*H@w,(0,t),v,method='DOP853',rtol=2.e-12,atol=1.e-14)
            assert g.success
            ode=max(ode,np.max(abs(W[:,j]-g.y[:,-1])))
        assert ode<1.e-8
    return dict(device=label,time=t,d=d,forward=f,reverse=r,mean=(f+r)/2,real_upper=top,
                changed_device=abs(expm(-1j*H.conj()*t)[0,-1])**2,ode=ode if full else '',
                identity_error=abs((f+r)/2-a),moment_error=c)
def triangle(d):
    k=np.sqrt((1-d*d)/2)
    return 1j*np.array([[0,-k,-d],[k,0,-k],[d,k,0.]])
def realexample(d,y):
    m=y-2*d
    u=np.sqrt([.5,(1-m)/4,(1+m)/4]);v=u*[1,-1,-1]
    W=np.stack([u,np.cross(u,v),v])
    return (W*np.array([y,-1,1]))@W.T
def run():
    rows=[]
    for t,d,y in [(pi/2,.35,.17385254),(1.314,.287,.15)]:
        h=triangle(d)
        # A bipartite square with nontrivial loop phase and no diagonal terms.
        q=np.zeros((4,4),complex)
        q[0,1]=q[1,2]=q[2,3]=.35
        q[0,3]=1j*d
        q=q+q.conj().T
        for A,label in [(h,'triangle'),(-h,'reversed triangle'),(realexample(d,y),'real'),
                        (q,'bipartite')]:
            r=sample(A,t,label)
            if label=='bipartite':assert abs(r['forward']-r['reverse'])<1.e-12
            rows.append(r)
    save(name+'-data',rows)
    rng=np.random.default_rng(8607)
    examples=[]
    for n in [3,4,7,19]:
        for k in range(64):
            v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            H=v+v.conj().T
            H[-1,0]=H[0,-1]=0
            H=.63*H/np.linalg.norm(H,2)
            H[-1,0]=.35*np.exp(2j*pi*rng.random());H[0,-1]=H[-1,0].conj()
            examples.append(sample(H,pi/2,'fixed '+str(n),False))
            U=np.linalg.qr(v)[0];x=rng.uniform(-1,1,n)
            examples.append(sample((U*x)@U.conj().T,rng.uniform(.05,pi),'free '+str(n),False))
    save(name+'-trials',examples)
    fig,(a,b)=figure(name,'Send a pulse back through the same device',(10.4,4.2))
    x=np.linspace(0,.8,301)
    Q=bound(pi/2,.35)
    # Both directional caps and the average are necessary. The wedge alone is not sufficient.
    a.plot(x,2*Q-x,color=gray,label='Mean limit')
    a.plot(x,x,color=gray,lw=.9,ls='--',label='Equal responses')
    dots=examples[::2]
    a.scatter([i['forward'] for i in dots],[i['reverse'] for i in dots],s=9,color=blue,alpha=.35)
    for i,l,col in [(0,'Loop',orange),(2,'Real optimum',green)]:
        a.scatter([rows[i]['forward']],[rows[i]['reverse']],s=45,color=col,label=l,zorder=5)
    a.set(xlim=(-.01,.8),ylim=(-.01,.8),xlabel='Forward fraction',ylabel='Reverse fraction',title='At time π/2 and direct cap 0.35')
    a.legend(fontsize=8,loc='upper right')
    ts=np.linspace(0,pi,201)
    h=triangle(.35)
    b.plot(ts/pi,[abs(expm(-1j*h*t)[2,0])**2 for t in ts],color=orange,label='Forward')
    b.plot(ts/pi,[abs(expm(-1j*h*t)[0,2])**2 for t in ts],color=blue,label='Swap ends')
    b.axvline(.5,color=gray,ls='--',lw=1)
    b.set(title='Same three-mode loop at other times',xlabel='Time × half bandwidth / π',ylabel='Fraction at destination')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
