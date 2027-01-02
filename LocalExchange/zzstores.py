"""Hard caps on visits and input carriers. A nondestructive exchange saves completed decisions."""
from common import np,save,figure,finish,blue,orange,green,gray
from zzcopies import column,answers,alpha
from zzpasses import second,taper
from zzrescue import length,majority
from scipy.special import roots_legendre
name='zzstores'
def design(n,h,e):
    pair=min(2,h);K=min(h//pair,n//pair,max(1,int(n*e)))
    b=[1];j=2
    while sum(b)+length(j)<=n//(K*pair) and e*length(j)<=1:
        b.append(length(j));j+=1
    return pair,K,np.array(b)
def run(p,T,N):
    u,w=roots_legendre(N);u=(u+1)/2;w/=2
    x=np.r_[p-p*u,p+(1-p)*u];w=np.r_[p*w,(1-p)*w]
    q=answers(column(p,x,T),T*alpha)[0][:,1]
    E={0:np.full(len(q),.5)}
    for j in range(1,12):
        b=length(j);y=q if j==1 else second(q,taper((b+1)//2))
        E[b]=np.where(x>p,1-y,y)
    H=[];D=[]
    for n in [32,128,512,2048,8192]:
        for label,e in [('inverse',1/n),('fixed',.005),('large',.1)]:
            for h in [1,2,16]:
                pair,K,b=design(n,h,e);s=b.cumsum();A=s[-1]
                assert A*pair*K<=n and pair*K<=h
                survive=(1-e)**s
                weights=np.diff(np.r_[0.,(1-survive)**pair,1.])
                assert min(weights)>=0 and abs(weights.sum()-1)<1.e-12
                v=0.
                for j,mass in enumerate(weights):
                    stage=0 if j==0 else b[j-1]
                    v+=mass*E[stage]
                    H.append(dict(p=p,T=T,cap=n,model=label,h=h,stage=stage,prob=mass,
                                  error=w@E[stage],one_list_weighted=mass*(w@E[stage])))
                risk=w@majority(v,K)
                def dropped(l):
                    # Entire record vanishes at any loss. Use the final stage only.
                    empty=(1-(1-e)**l)**pair
                    return w@majority(empty*.5+(1-empty)*E[b[-1]],K)
                lost=K*pair*(1-survive[-1])
                calls=K*pair*np.sum((1-e)**np.arange(A))
                assert abs(lost-e*calls)<1.e-9
                scale=1/n+e*np.log1p(min(n,1/e)) if h==1 else max(1/n,np.sqrt(e/n),e/np.sqrt(h))
                D.append(dict(p=p,T=T,cap=n,model=label,loss=e,h=h,photons=pair*K,groups=K,
                   largest=b[-1],max_calls=A*pair*K,calls=calls,lost=lost,error=risk,
                   discard=dropped(A),terminal=dropped(b[-1]),scale=scale,scaled=risk/scale))
    return D,H

def check(D):
    rng=np.random.default_rng(8808);N=50000;rows=[]
    for d in D:
        if d['cap']!=512 or d['model']!='fixed' or d['p']!=.7:continue
        n=d['cap'];h=d['h'];e=d['loss'];pair,K,b=design(n,h,e)
        s=b.cumsum()
        x=rng.random(N);q=np.concatenate([answers(column(.7,u,4,64),4*alpha)[0][:,1] for u in np.array_split(x,20)])
        p=np.array([np.full(N,.5)]+[q if j==1 else second(q,taper((j+1)//2)) for j in b])
        die=rng.geometric(e,size=(K,pair,N))
        calls=np.minimum(die,s[-1]).sum((0,1));lost=(die<=s[-1]).sum((0,1))
        assert calls.max()<=n and lost.max()<=h
        # Select the result of the longest stage completed by at least one photon in this group.
        best=die.max(1);ix=np.searchsorted(s,best,side='left')
        votes=(rng.random((K,N))<p[ix,np.arange(N)]).sum(0)
        yes=(votes>K/2)|((votes==K/2)&(rng.random(N)<.5))
        for key,v in [('calls',calls),('lost',lost),('error',yes!=(x>.7))]:
            se=v.std(ddof=1)/np.sqrt(N)
            rows.append(dict(h=h,N=N,key=key,exact=d[key],sample=v.mean(),se=se))
            assert abs(d[key]-v.mean())<5*se
    save(name+'-sample',rows)

def study():
    data=[];trials=[]
    for p,T in [(.7,4),(.5,4),(.25,2)]:
        a,_=run(p,T,512);b,H=run(p,T,1024)
        for r,t in zip(a,b):
            t['refine']=max(abs(r[k]-t[k]) for k in ['error','discard','terminal'])
            assert t['refine']<1.e-5
        data.extend(b);trials.extend(H)
    save(name+'-data',data);save(name+'-trials',trials)
    check(data)
    return data[:len(a)]

def draw(A):
    fig,(a,b)=figure(name,'An earlier record can survive the loss of the photon',(11,4.25))
    for h,col in [(1,blue),(2,orange),(16,green)]:
        d=[r for r in A if r['h']==h and r['model']=='fixed']
        a.loglog([r['cap'] for r in d],[100*r['error'] for r in d],'-o',color=col,label=f'Supply {h}',ms=5)
    d=[r for r in A if r['h']==1 and r['model']=='fixed']
    a.loglog([r['cap'] for r in d],[100*r['discard'] for r in d],':',color=gray,label='1, erase saved results')
    a.set(title='Fixed loss of 0.5% per visit',ylabel='Mean error (%)',xlabel='Maximum visits')
    for h,col in [(1,blue),(2,orange)]:
        d=[r for r in A if r['h']==h and r['model']=='inverse']
        b.semilogx([r['cap'] for r in d],[r['cap']*r['error'] for r in d],'-o',color=col,label=f'Supply {h}',ms=5)
    b.set(title='Loss falls as 1/n',xlabel='Maximum visits n',ylabel='Mean error × n')
    for ax in [a,b]:ax.grid(alpha=.18);ax.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':draw(study())
