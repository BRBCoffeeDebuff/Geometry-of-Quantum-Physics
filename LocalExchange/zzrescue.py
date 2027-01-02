"""Erase the interrogated carrier after each use, announce the loss, count all attempts."""
from common import np,save,figure,finish,blue,orange,green,gray
from zzcopies import column,answers,alpha
from zzpasses import second,taper
from scipy.special import roots_legendre,betainc
name='zzrescue'

def length(j):return 2**(j+1)-3
def plan(n,e):
    a=1
    while 2**(a+3)-4-3*(a+1)<=n and e*length(a+1)<=1:a+=1
    paths=[length(j) for j in range(a,0,-1)]
    return paths,n//sum(paths)
def majority(p,n):
    h=(n+1)//2
    return betainc(h,h,p)
def run(p,T,N):
    t,w=roots_legendre(N);t=(t+1)/2;w/=2
    x=np.r_[p-p*t,p+(1-p)*t];w=np.r_[p*w,(1-p)*w]
    q=answers(column(p,x,T),T*alpha)[0][:,1]
    errors={}
    for j in range(1,12):
        y=second(q,taper(2**j-1)) if j>1 else q
        errors[length(j)]=np.where(x>p,1-y,y)
        assert min(errors[length(j)])>=-1.e-9 and max(errors[length(j)])<=.5000001
    data=[];lists=[]
    for n in [32,128,512,2048,8192]:
        for model,e in [('zero',0.),('inverse',1/n),('fixed',.005),('large',.1)]:
            paths,K=plan(n,e);alive=1.;err=0.;photons=0.;charge=0.
            for b in paths:
                survive=(1-e)**b
                lists.append(dict(p=p,T=T,cap=n,model=model,passes=b,reached=alive,
                                  use=alive*survive,single_error=w@errors[b]))
                err=err+alive*survive*errors[b]
                charge+=alive*b;photons+=alive;alive*=1-survive
            err+=.5*alive
            risk=w@majority(err,K)
            single=lists[-len(paths)];surv=single['use']
            no_retry=w@majority(surv*errors[paths[0]]+.5*(1-surv),K)
            fresh=w@majority((1-e)*errors[1]+.5*e,n)
            data.append(dict(p=p,T=T,cap=n,model=model,loss=e,b=paths[0],K=K,max_used=K*sum(paths),
                  mean_scheduled=K*charge,mean_photons=K*photons,all_lost_one_list=alive,
                  error=risk,scaled=risk/max(1/n,np.sqrt(e/n)),skip_retries=no_retry,fresh=fresh))
    return data,lists

def sample(goal):
    # Independent trial of the complete first-success process using random loss times.
    n=goal['cap'];e=goal['loss'];paths,K=plan(n,e)
    rng=np.random.default_rng(8807);N=60000;x=rng.random(N)
    q=np.concatenate([answers(column(.7,xs,4,64),4*alpha)[0][:,1] for xs in np.array_split(x,24)])
    prob={b:second(q,taper((b+1)//2)) if b>1 else q for b in paths}
    npass=np.zeros(N,int);src=np.zeros(N,int);votes=np.zeros(N,int)
    for _ in range(K):
        hit=np.zeros(N,bool);y=np.full(N,.5)
        for b in paths:
            idx=np.where(~hit)[0];src[idx]+=1;npass[idx]+=b
            ok=idx[rng.geometric(e,size=len(idx))>b]
            hit[ok]=True;y[ok]=prob[b][ok]
        votes+=rng.random(N)<y
    assert max(npass)<=n
    guess=(votes>K/2)|((votes==K/2)&(rng.random(N)<.5))
    rows=[]
    for label,v in [('mean_scheduled',npass),('mean_photons',src),('error',guess!=(x>.7))]:
        se=v.std(ddof=1)/np.sqrt(N)
        rows.append(dict(label=label,cap=n,blocks=N,exact=goal[label],sample=v.mean(),se=se))
        assert abs(v.mean()-goal[label])<=5*se+1.e-10
    save(name+'-sample',rows)

def study():
    rows=[];tr=[]
    for p,T in [(.7,4),(.5,4),(.25,2)]:
        A,_=run(p,T,512);B,trials=run(p,T,1024)
        for a,b in zip(A,B):
            b['refine']=max(abs(a[k]-b[k]) for k in ['error','fresh','skip_retries'])
        rows.extend(B);tr.extend(trials)
    save(name+'-data',rows);save(name+'-trials',tr)
    sample(next(r for r in rows if r['cap']==512 and r['model']=='fixed'))
    return rows[:20]
def draw(A):
    fig,(a,b)=figure(name,'Shorter retries protect a decision when long paths fail',(11,4.2))
    X=[r for r in A if r['model']=='inverse'];n=np.array([r['cap'] for r in X])
    for label,key,c in [('no retries','skip_retries',orange),('shorter retries','error',blue),('fresh copies','fresh',green)]:
        a.loglog(n,100*np.array([r[key] for r in X]),'o-',ms=5,label=label,color=c)
    for label,key,c in [('no loss','zero',gray),('loss = 1/n','inverse',blue),('loss = .005','fixed',orange),('loss = .1','large',green)]:
        b.loglog(n,[r['scaled'] for r in A if r['model']==key],'o-',ms=4,label=label,color=c)
    a.set(title='Loss per use = 1/n',ylabel='Mean error (%)')
    b.set(title='Divide error by the predicted order',ylabel='Error / max(1/n, √(loss/n))')
    for ax in [a,b]:
        ax.set_xlabel('Maximum scheduled uses n');ax.grid(alpha=.18);ax.legend(fontsize=8,ncol=2)
    finish(fig,name)
if __name__=='__main__':draw(study())
