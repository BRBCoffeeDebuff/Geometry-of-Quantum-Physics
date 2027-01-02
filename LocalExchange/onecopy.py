"""Four-mode comparison. Exact probability law for every threshold record and independent event simulation."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import expm,null_space
name='onecopy'
def signal(x,n=0):
    p=np.array([.3,.3,.4])
    def H(t):
        h=np.diag(np.r_[-.2+1.4*t*t*(3-2*t),x/(x+p)])
        h[1:,0]=h[0,1:]=.4*np.sin(np.pi*t)**2/np.sqrt(3)
        return -4j*h
    v=np.eye(4,dtype=complex)[0]
    if n:
        for j in range(n):v=expm(H((j+.5)/n)/n)@v
    else:
        sol=solve_ivp(lambda t,y:H(t)@y,(0,1),v,rtol=3.e-13,atol=1.e-15,method='DOP853',t_eval=[1])
        assert sol.success
        v=sol.y[:,-1]
    return v/np.linalg.norm(v)
def vectors():
    u=.3526330209155;x=np.array([.2,u,.8-u])
    v=np.array([signal(x),signal(x[[1,0,2]])])
    errors=[max(abs(signal(x,n)-v[0])) for n in [2048,8192]]
    assert errors[-1]<1.e-7
    g=np.vdot(*v)
    assert abs(g.imag)<1.e-12
    c=abs(g)
    V=np.array([np.outer(z,z.conj()) for z in v])
    top=.5+.25*sum(abs(np.linalg.eigvalsh(V[0]-V[1])))
    assert abs(top-(1+np.sqrt(1-c*c))/2)<1.e-12
    D=np.eye(4,dtype=complex)
    W=D.copy();W[1:3,1:3]=np.array([[1,1j],[1,-1j]])/np.sqrt(2)
    w=v[0]+v[1];z=v[0]-v[1];w/=np.linalg.norm(w);z/=np.linalg.norm(z)
    Q=np.stack([w+z,w-z]).conj()/np.sqrt(2)
    R=np.vstack([Q,null_space(Q).T.conj()])
    for U in [D,W,R]:assert np.max(abs(U@U.conj().T-D))<1.e-12
    erased=abs(v)**2
    assert np.max(abs(erased[0]-erased[1]))<1.e-12
    n95=int(np.ceil(np.log(.19)/(2*np.log(c))))
    save(name+'-copies',[dict(copies=j,overlap=c,success=(1+np.sqrt(1-c**(2*j)))/2,first95=n95,
          eigencheck=top,coarse=errors[0],refined=errors[1]) for j in sorted({1,2,4,16,64,128,n95-1,n95})])
    save(name+'-modes',[dict(receiver=tag,row=i,mode=j,real=U[i,j].real,imag=U[i,j].imag)
        for tag,U in zip(['ports','mixer','optimal'],[D,W,R]) for i in range(4) for j in range(4)])
    return v,[D,W,R],top
def exact(q,src,eff,dark):
    # Probability of all clicks falling inside S, then subset inversion.
    out=[]
    for s in range(16):
        p=1-eff*sum(q[i] for i in range(4) if not s&(1<<i))
        t=(1-dark)**(4-s.bit_count())*sum(b*p**n for n,b in enumerate(src))
        out.append(t-sum(out[u] for u in range(s) if (u&s)==u))
    assert abs(sum(out)-1)<1.e-12 and min(out)>-1.e-12
    y=np.maximum(out,0.);return y/y.sum()
def simulate(rng,n,q,src,eff,dark):
    label=rng.integers(2,size=n)
    emitted=rng.choice(3,p=src,size=n)
    pattern=np.zeros(n,dtype=int)
    for i in range(4):pattern|=(rng.random(n)<dark).astype(int)<<i
    for j in [0,1]:
        active=(emitted>j)&(rng.random(n)<eff)
        idx=np.sum(np.cumsum(q[label],axis=1)[:,:3]<rng.random((n,1)),axis=1)
        pattern[active]|=1<<idx[active]
    return label,pattern

def study():
    rng=np.random.default_rng(8725);v,devices,opt=vectors();n=100000;records=[];metrics=[]
    keys=['ports','mixer','optimal']
    for mode,src,eff,dark in [('ideal',[0.,1.,0.],1.,0.),('gate',[.08,.91,.01],.72,.0001)]:
        for tag,U in zip(keys,devices):
            q=abs(v@U.T)**2
            P=np.vstack([exact(x,src,eff,dark) for x in q])
            decision=np.where(abs(P[0]-P[1])<1.e-11,.5,(P[0]>P[1]).astype(float))
            label,y=simulate(rng,n,q,src,eff,dark)
            guess=(rng.random(n)>decision[y]).astype(int)
            expected=.5*(P[0]@decision+P[1]@(1-decision))
            if tag=='optimal' and mode=='ideal':assert abs(expected-opt)<1.e-10
            observed=np.mean(guess==label)
            band=np.sqrt(np.log(2*6/.05)/(2*n))
            assert abs(observed-expected)<band
            actual=np.bincount(y,minlength=16)/n
            counts=np.array([s.bit_count() for s in range(16)])
            pp=P.mean(0);channel_gap=max(abs(actual-pp))
            assert channel_gap<np.sqrt(np.log(2*96/.05)/(2*n))
            metrics.append(dict(mode=mode,receiver=tag,n=n,p0=pp[0],p1=sum(pp[counts==1]),p2=sum(pp[counts==2]),
                      p3plus=sum(pp[counts>=3]),idealdecision=expected,simulated=observed,
                      halfwidth=band,maximum_gap=channel_gap))
            for s in range(16):
                records.append(dict(mode=mode,receiver=tag,mask=s,clicks=s.bit_count(),A=P[0,s],B=P[1,s],
                     decide_A=decision[s],true_A=int(sum((label==0)&(y==s))),true_B=int(sum((label==1)&(y==s)))))
    save(name+'-data',records);save(name+'-trials',metrics)
    fig,(a,b)=figure(name,'One photon cannot report a list of phase angles',(11.4,4.4))
    for k,(mode,col) in enumerate([('ideal',blue),('gate',orange)]):
        d=[r for r in metrics if r['mode']==mode]
        a.bar(np.arange(3)+.18*(2*k-1),[100*(r['idealdecision']-.5) for r in d],.36,color=col,
              label=['Ideal photon','Illustrative source and detectors'][k])
    a.set(ylabel='Accuracy above chance (percentage points)',xticks=range(3),
          xticklabels=['Ports','Mixer','Optimal basis'],ylim=(0,11),title='Equal prior, every gate included')
    a.legend(fontsize=8)
    j=np.arange(1,161);c=abs(np.vdot(*v))
    b.plot(j,(1+np.sqrt(1-c**(2*j)))/2,color=blue)
    b.axhline(.95,ls='--',color=gray,lw=1)
    b.axhline(.5,ls=':',color=gray,lw=1)
    b.set(xlabel='Ideal copies with the same unknown choice',ylabel='Optimal success probability',
          title='Repeating the same state helps',ylim=(.47,1.03))
    finish(fig,name)
if __name__=='__main__':study()
