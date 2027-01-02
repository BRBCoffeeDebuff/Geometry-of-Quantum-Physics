"""A fixed real quadrature against the surviving center. Pair signs checked using physical effects."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import adaptive,propagate
from scipy.integrate import quad
name='zerotrace'

def pulse():
    F=lambda s:s-np.sin(2*np.pi*s)/(2*np.pi)
    H=lambda s:-.7*s+1.4*s**3-.7*s**4
    E=lambda f:quad(lambda s:(1-np.cos(2*np.pi*s))*f(s),0.,1.,epsabs=1.e-13)[0]
    R=lambda f:E(lambda s:2*(1-s)*f(s))
    a=E(H);vh=E(lambda s:(H(s)-a)**2)
    assert -.18625<a<-.18624 and vh<.00139
    data=[]
    for u in [0.,.5,1.]:
        f=lambda s:a-H(s)+(.5-u)*(1-s)
        mu=R(f);var=R(lambda s:(f(s)-mu)**2)
        assert var<.0114 and abs(mu)<.28275 and R(lambda s:F(s)**2)<.23
        data.append(dict(u=u,alpha=a,vh=vh,rmean=mu,rvar=var,rf2=R(lambda s:F(s)**2)))
    save(name+'-moments',data)
    return a

def effects(m,beta):
    # beta multiplies the conjugate central amplitude by exp(i beta).
    a=np.eye(m+1)[0];r=(np.eye(m+1)[1:]-(1-a)/m)/np.sqrt(1-1/m)
    D=np.exp(1j*beta)*a[None,:,None]*r[:,None,:]
    W=(np.eye(m+1)+D+D.conj().transpose(0,2,1))/m
    assert max(abs(W.sum(0)-np.eye(m+1)).max(),-np.linalg.eigvalsh(W).min())<1.e-11
    return W

def answers(v,beta):
    m=v.shape[1]-1;z=v[:,1:];u=z-z.mean(1,keepdims=True)
    center=v[:,:1]*np.exp(-1j*beta)
    linear=np.einsum('ni,kij,nj->nk',v.conj(),effects(m,beta),v,optimize=True).real
    swap=abs(u+center/np.sqrt(m))**2+abs(z.mean(1,keepdims=True))**2
    assert abs(linear-(1+2*(center.conj()*u).real/np.sqrt(1-1/m))/m).max()<1.e-10
    assert max(abs(linear.sum(1)-1).max(),abs(swap.sum(1)-1).max())<1.e-10
    return linear,swap

def checks():
    a=pulse();rng=np.random.default_rng(8802);data=[];trials=[];bad=[];special=[]
    for m in [3,2,5,11]:
        I,J=np.triu_indices(m,1)
        for T in [4,1,3,8]:
            p=rng.dirichlet(.6*np.ones(m),size=512);x=rng.dirichlet(.6*np.ones(m),size=512)
            d=x/(p+x);n=64*T;v=propagate(p,x,T,n)
            change=abs(v[:32]-propagate(p[:32],x[:32],T,n//2)).max()
            err=max(max(abs(v[j]-adaptive(p[j],x[j],T,np.zeros(m)))) for j in [0,1,3])
            assert max(change,err)<1.e-7
            v/=np.linalg.norm(v,axis=1)[:,None]
            A,B=answers(v,T*a);C,_=answers(v,0.)
            gap=d[:,J]-d[:,I];keep=abs(gap)>1.e-7
            for label,y in [('linear',A),('swap',B),('raw',C)]:
                oriented=(y[:,I]-y[:,J])*np.sign(gap)
                score=np.where(keep,oriented/np.maximum(abs(gap),1.e-15),np.inf)
                r,k=np.unravel_index(score.argmin(),score.shape);i=I[k];j=J[k]
                scaled=score.min()*m*np.sqrt(m-1)/(.2*T*T)
                if T<=4 and label=='linear':assert scaled>.0068
                def report(s):return int((keep&s).sum())
                data.append(dict(m=m,T=T,setting=label,launches=len(p),pairs=gap.size,close=int((~keep).sum()),
                     unresolved=report(abs(oriented)<=1.e-9),reversed=report(oriented< -1.e-9),
                     reversal_draws=int((keep&(oriented< -1.e-9)).any(1).sum()),min_slope=score.min(),scaled=scaled,
                     mean_success=y[np.arange(len(x)),d.argmin(1)].mean(),step=change,dop=err))
                rec=dict(m=m,T=T,setting=label,row=r,i=i+1,j=j+1,gap=gap[r,k],pi=y[r,i],pj=y[r,j],
                         p=' '.join('%.17g'%t for t in p[r]),x=' '.join('%.17g'%t for t in x[r]))
                trials.append(rec)
                if score.min()<0:
                    z=adaptive(p[r],x[r],T,np.zeros(m))[None,:]
                    u=answers(z,0 if label=='raw' else T*a)[int(label=='swap')][0]
                    assert abs(u-y[r]).max()<1.e-7
                    bad.append(dict(**rec,adaptive_difference=u[i]-u[j]))
    for x in [.2,.200000001,.3526330209155,.01,.67]:
        p=np.array([.3,.3,.4]);X=np.array([.2,x,.8-x])
        v=adaptive(p,X,4,np.zeros(3))[None,:];A,B=answers(v,4*a)
        special.append(dict(x2=x,dgap=x/(x+.3)-.4,p1=A[0,0],p2=A[0,1],p3=A[0,2],
                         swap1=B[0,0],swap2=B[0,1],power1=abs(v[0,1])**2,power2=abs(v[0,2])**2))
    save(name+'-data',data);save(name+'-trials',trials);save(name+'-examples',special)
    if bad:save(name+'-failures',bad)
    return data,a

def draw(data,a):
    fig,(ax,b)=figure(name,'One calibrated central wave can rank every pair',(10.9,4.2))
    x=np.linspace(.01,.79,301);p=np.tile([.3,.3,.4],(len(x),1));X=np.c_[x*0+.2,x,.8-x]
    v=propagate(p,X,4,512);A,B=answers(v,4*a)
    for j,c in enumerate([blue,orange,green]):
        ax.plot(x,A[:,j],color=c,label='Answer '+str(j+1))
    ax.axvline(.2,ls=':',color=gray);ax.legend(fontsize=8,ncol=3,loc='upper center')
    ax.set(xlabel='Second launch share (first held at .20)',ylabel='Probability',title='Three leaves at duration 4',ylim=(0,.66))
    for i,(q,label,c) in enumerate([('raw','raw',gray),('linear','corrected',blue),('swap','swap',orange)]):
        f=[min(r['scaled'] for r in data if r['T']==t and r['setting']==q) for t in [1,3,4,8]]
        b.bar(np.arange(4)+(i-1)*.24,f,width=.23,color=c,label=label)
    b.axhline(0,color=gray,lw=.9);b.legend(fontsize=8,ncol=3)
    b.set_xticks(range(4),['1','3','4','8']);b.margins(y=.23)
    b.set(xlabel='Duration',ylabel='Smallest scaled slope',title='A negative slope means a reversal')
    finish(fig,name)
if __name__=='__main__':draw(*checks())
