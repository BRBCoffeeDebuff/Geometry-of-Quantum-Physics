"""Adaptive cost using independent batches and an integrating count of every request."""
from common import np,save,figure,finish,blue,orange,green,gray
from zzcopies import column,answers,alpha
from scipy.special import betainc,roots_legendre
name='zzwaiting'
def signal(p,t,x):
    q=answers(column(p,x,t,64),t*alpha)[0][:,1]
    return np.where(x>p,q,1-q)
def cutoff(L,j,broken=False):
    return int(np.floor(4**j/2+np.sqrt(4**j*(1 if broken else L-j)*np.log(2))))+1

def calc(p,t,N):
    u,w=roots_legendre(N);u=(1+u)/2;w/=2
    q=signal(p,t,np.r_[p-p*u,p+(1-p)*u]);wt=np.r_[p*w,(1-p)*w]
    data=[];trials=[]
    for L in range(2,9):
        for broken in [False,True]:
            reach=np.ones_like(q);cost=0.;risk=0.;cum=0;er2=0.
            for j in range(1,L+1):
                n=4**j;cum+=n;cost+=n*(wt@reach)
                c=cutoff(L,j,broken)
                if j==L:
                    wrong=betainc(n//2,n//2,1-q)
                    fixed=wt@wrong;stop=np.ones_like(q)
                elif c>n:
                    wrong=stop=np.zeros_like(q)
                else:
                    wrong=betainc(c,n-c+1,1-q)
                    stop=wrong+betainc(c,n-c+1,q)
                prob=wt@(reach*stop);err=wt@(reach*wrong)
                trials.append(dict(p=p,T=t,L=L,broken=int(broken),stage=j,total=cum,reach=wt@reach,
                         cutoff=c if j<L else n//2,stop=prob,error_contribution=err))
                risk+=err;er2+=prob*cum**2;reach*=(1-stop)
            stops=trials[-L:]
            assert abs(sum(a['stop'] for a in stops)-1)<1.e-10
            assert abs(sum(a['stop']*a['total'] for a in stops)-cost)<1.e-7
            data.append(dict(p=p,T=t,L=L,broken=int(broken),deadline=cum,mean=cost,sd=np.sqrt(max(0.,er2-cost**2)),
                        error=risk,at_deadline=prob,product=risk*cost,fixed_n=n,fixed_error=fixed))
    return data,trials
def mc(target):
    rng=np.random.default_rng(8805);N=100000;L=6
    # Actual label 2 probability from the optical array, then sample all binomial counts.
    x=rng.random(N);q=np.concatenate([answers(column(.7,u,4,64),4*alpha)[0][:,1] for u in np.array_split(x,25)])
    cost=np.zeros(N,int);alive=np.ones(N,bool);yes=np.zeros(N,bool)
    for j in range(1,L+1):
        n=4**j;cost[alive]+=n
        b=rng.binomial(n,q);c=cutoff(L,j)
        if j<L:
            yes[alive&(b>=c)]=True;alive&=(b<c)&(b>n-c)
        else:yes[alive]=((b>n//2)|((b==n//2)&(rng.random(N)<.5)))[alive]
    rows=[]
    for key,v in [('mean',cost),('error',yes!=(x>.7)),('at_deadline',alive)]:
        se=v.std(ddof=1)/np.sqrt(N)
        rows.append(dict(key=key,blocks=N,predicted=target[key],empirical=v.mean(),se=se))
        assert abs(v.mean()-target[key])<5*se
    save(name+'-sample',rows)
def study():
    results=[];runs=[]
    for p,t in [(.7,4),(.5,4),(.25,2)]:
        A,_=calc(p,t,192);B,H=calc(p,t,384)
        for a,b in zip(A,B):
            b['refine']=max(abs(a[k]/b[k]-1) for k in ['mean','error','fixed_error','at_deadline'])
            assert b['refine']<1.e-5
        results.extend(B);runs.extend(H)
    save(name+'-data',results);save(name+'-trials',runs)
    mc(results[8])
    return results[:14],runs
def charts(A,H):
    fig,(a,b)=figure(name,'Ask for more photons only when the answer is uncertain',(11,4.3))
    good=A[::2];bad=A[1::2]
    for l,B,c in [('staged',good,blue),('fixed boundary',bad,orange)]:
        a.loglog([z['mean'] for z in B],[100*z['error'] for z in B],'-o',ms=4,color=c,label=l)
    a.loglog([z['fixed_n'] for z in good],[100*z['fixed_error'] for z in good],'--',color=gray,label='fixed size')
    a.set(title='70/30, duration 4',xlabel='Mean photons requested per block',ylabel='Wrong answers (%)')
    a.legend(fontsize=8);a.grid(alpha=.18)
    r=[z for z in H if z['p']==.7 and z['L']==6 and not z['broken'] and z['stop']>0]
    x=np.arange(len(r))
    b.bar(x-.18,[100*z['stop'] for z in r],.36,label='blocks stopping here',color=blue)
    b.bar(x+.18,[100*z['total']*z['stop']/good[4]['mean'] for z in r],.36,label='share of all photons',color=green)
    b.set_xticks(x,[str(z['total']) for z in r]);b.set(title='Which blocks cost the most?',ylabel='Percent',
              xlabel='Total photons in a completed block');b.legend(fontsize=8);b.margins(y=.25)
    finish(fig,name)
if __name__=='__main__':charts(*study())
