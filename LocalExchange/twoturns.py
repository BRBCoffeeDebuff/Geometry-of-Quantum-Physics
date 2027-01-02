"""Two phase checks on a common complex residual. Direct pointer and sharp envelope."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.optimize import brentq
name="twoturns"
pi=np.pi
r=pi/4
def rule(u,w):
    return np.clip(u*w[0]+w[1],0,1)
def optimum(K,p,n=32):
    if K==0 or p in (0.,1.):
        return 2*np.arcsin(np.sqrt(p))/pi,4*p*(1-p)
    y,z=roots_legendre(n)
    def stats(b):
        a,c=np.clip(np.array([-b,1-b])/K,-r,r)
        s=(a+c)/2+y*(c-a)/2
        h=np.sin((b+K*s)*pi/2)**2
        w=z*(c-a)/2*np.cos(2*s)
        return (.5-.5*np.sin(2*c)+w@h,w@(4*h*(1-h)))
    b=brentq(lambda x:stats(x)[0]-p,-K*r,1+K*r,xtol=2.e-14)
    return b,stats(b)[1]
def pointer(x):
    v=np.exp(1j*pi*x)
    return np.array([np.mean(abs(1-u)**2)/4 for u in [v,v*v]])
def balanced(K):
    h=min(r,1/(2*K)) if K else r
    return np.sin(2*h)/2+h/2*(np.sinc(2*(K*pi-1)*h/pi)+np.sinc(2*(K*pi+1)*h/pi))
def run():
    gen=np.random.default_rng(85021)
    N=131072
    v=gen.normal(size=(N,4))
    v=(v[:,0:2]+1j*v[:,2:4])/np.linalg.norm(v,axis=1)[:,None]
    t=np.arccos(abs(v[:,0]))-r
    nx,ny=np.array([(v[:,0].conj()*v[:,1]*2).real,(v[:,0].conj()*v[:,1]*2).imag])
    nz=abs(v[:,0])**2-abs(v[:,1])**2
    rows=[];trials=[];grid=[]
    for K in (0,.2,1/pi,2/pi,1,2,4,8,16):
        for p in (.5,.7,.1,.95):
            b,f=optimum(K,p)
            diff=abs(f-optimum(K,p,16)[1])
            assert diff<1.e-10
            if p==.5:assert abs(f-balanced(K))<1.e-12
            x=rule(t,(K,b))
            q,d=pointer(x)
            assert max(abs(q-p),abs(d-f))<.008
            fine=[]
            for m in (2048,32768):
                a=np.arcsin(np.sqrt((np.arange(m)+.5)/m))-r
                u,w=pointer(rule(a,(K,b)))
                fine.append(max(abs(u-p),abs(w-f)))
            rows.append(dict(K=K,half=p,intercept=b,full_min=f,quad_change=diff,
                        coarse=fine[0],fine=fine[1],sample_half=q,sample_full=d))
            for label,z in [('step',(abs(v[:,0])**2<p).astype(float)),
                            ('seed',(gen.random(N)<p).astype(float)),
                            ('tilted',b+K*(nx+.4*ny*nz)/2.8),
                            ('flat',np.full(N,2*np.arcsin(np.sqrt(p))/pi))]:
                u,w=pointer(z)
                ref=optimum(K,u)[1]
                if label in ('tilted','flat'):assert w>=ref-.008
                trials.append(dict(K=K,target=p,test=label,half=u,full=w,bound_at_half=ref,margin=w-ref))
    save(name+'-data',rows);save(name+'-trials',trials)
    fig,(a,l)=figure(name,'Two pointer settings test one smooth response',(10.6,3.95))
    s=np.linspace(-r,r,501)
    for K,col in [(1,blue),(4,orange),(16,green)]:
        b,f=optimum(K,.7)
        a.plot(np.sin(s+r)**2,rule(s,(K,b)),color=col,label=f'K = {K}')
        ps=np.linspace(0,1,151)
        d=np.array([optimum(K,p)[1] for p in ps])
        for p,y in zip(ps,d):grid.append(dict(K=K,half=p,minimum=y))
        l.plot(ps,d,color=col,label=f'K = {K}')
        l.scatter(.7,f,color=col,s=18)
    a.set(xlabel='Uniform residual share',ylabel='Shift in step units',title='Least visible transition at 70%')
    l.axhline(0,color=gray,lw=1,ls='--')
    l.set(xlabel='Half-turn dark probability',ylabel='Minimum full-turn dark probability',title='An integer shift stays on the dashed line')
    a.legend(fontsize=8);l.legend(fontsize=8)
    save(name+'-curve',grid)
    finish(fig,name)
if __name__=='__main__':run()
