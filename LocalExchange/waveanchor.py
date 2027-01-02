"""Reference extracted from the same pulse. No state moments used in the swap."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import propagate,adaptive
from unknownchoice import solve
from scipy.integrate import quad
name='waveanchor'

def swap(m,sign):
    a=np.eye(m+1)[0];b=(1-a)/np.sqrt(m)
    W=np.eye(m+1)-np.outer(a,a)-np.outer(b,b)+np.outer(a,b)+sign*np.outer(b,a)
    assert np.max(abs(W@W.T-np.eye(m+1)))<1.e-11
    return W

def experiment():
    rng=np.random.default_rng(8801);data=[];checks=[];trials=[]
    for m in [3,2,8]:
        x=rng.dirichlet(np.ones(m),size=4096);p=np.ones_like(x)/m
        w=x.argmin(1);k=np.arange(len(w));d=x/(p+x)
        samp=.2/m*(d.mean(1)-d[k,w])
        coeff,err=quad(lambda y:.2/m*(m-1)*(1-y)**(m-2)*(m*y/(1+m*y)-y/(1+y)),0,1,
                       epsabs=1.e-13,epsrel=1.e-13)
        for T in [.25,.125,.5,1.,2.,4.,8.]:
            n=max(64,int(64*T));v=propagate(p,x,T,n)
            step=np.max(abs(v[:64]-propagate(p[:64],x[:64],T,n//2)))
            check=max(max(abs(v[j]-adaptive(p[j],x[j],T,np.zeros(m)))) for j in [0,7,35])
            norm=np.max(abs(np.linalg.norm(v,axis=1)-1))
            assert max(step,check,norm)<1.e-7
            v/=np.linalg.norm(v,axis=1)[:,None]
            E,info=solve(v,w)
            def correct(W):
                q=abs(v@W.T)**2
                return q[k,w+1]+q[:,0]/m
            direct=correct(np.eye(m+1));good=correct(swap(m,1));bad=correct(swap(m,-1))
            opt=info['opt'];exact=np.einsum('bi,bij,bj->b',v.conj(),E[w],v).real
            assert abs(exact.mean()-opt)<1.e-9 and opt>good.mean()-1.e-10
            def error(z):return abs((z-1/m)/(T*T*samp.mean())-1)
            if m==3 and T==.25:assert max(error(good.mean()),error(opt))<.02
            data.append(dict(m=m,T=T,N=len(w),chance=1/m,direct=direct.mean(),swap=good.mean(),
                       reverse=bad.mean(),opt=opt,gap=opt-good.mean(),scaled=(good.mean()-1/m)/T**2,
                       theory=coeff,empirical=samp.mean(),coef_se=samp.std(ddof=1)/np.sqrt(len(w)),
                       swap_se=good.std(ddof=1)/np.sqrt(len(w)),paired_se=(good-direct).std(ddof=1)/np.sqrt(len(w))))
            checks.append(dict(m=m,T=T,n=n,step=step,dop=check,norm=norm,quad=err,dual=info['check'],
                          opt_relative=error(opt),swap_relative=error(good.mean())))
            for j in range(3):
                trials.append(dict(m=m,T=T,j=j,w=w[j]+1,min_x=x[j,w[j]],direct=direct[j],swap=good[j],
                            reverse=bad[j],conditional_success_opt_receiver=exact[j],coeff=samp[j]))
    save(name+'-data',data);save(name+'-checks',checks);save(name+'-trials',trials)
    return sorted([r for r in data if r['m']==3],key=lambda r:r['T'])
def chart(R):
    fig,(a,b)=figure(name,'A reference from the center makes weak differences visible',(10.6,4.25))
    t=np.array([r['T'] for r in R])
    for key,l,col,marker in [('opt','optimized',blue,'o'),('swap','center swap',orange,'s'),
                             ('direct','direct',green,'D'),('reverse','sign reversed',gray,'x')]:
        y=np.array([r[key] for r in R])
        a.plot(t,100*y,'-',marker=marker,color=col,label=l,ms=5)
        b.plot(t[:5],((y-1/3)/t**2)[:5],'-',marker=marker,color=col,label=l,ms=5)
    a.axhline(100/3,ls=':',color=gray);b.axhline(R[0]['theory'],ls='--',color=blue,lw=1.1,label='analytic limit')
    a.set(ylabel='Correct answer (%)',title='Three branches, uniform launches')
    b.set(ylabel='(Success − 1/3) / T²',title='Zoom in on short sweeps')
    for ax,tt in [(a,t),(b,t[:5])]:
        ax.set_xscale('log',base=2);ax.set_xticks(tt,[f'{s:g}' for s in tt]);ax.set_xlabel('Sweep duration T')
        ax.grid(alpha=.18)
    a.legend(fontsize=8,ncol=2,loc='upper left');b.legend([b.lines[-1]],['analytic limit'],fontsize=9,loc='upper right',bbox_to_anchor=(1,.89))
    finish(fig,name)
if __name__=='__main__':chart(experiment())
