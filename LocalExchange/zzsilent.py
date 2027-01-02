"""Passive exits. Only a silent prefix and loss time remain after complete erasure."""
from common import np,save,figure,finish,blue,orange,green,gray
from zzcopies import column,answers,alpha
from zzpasses import second,taper,direct
from zzrescue import length
from zerotrace import effects
from scipy.special import roots_legendre,betainc
name='zzsilent'
def sizes(L,broken=False):
    for j in range(1,L+1):
        r=1 if j==L else (9 if broken else 8*(L-j)+1)
        yield j,r,length(j)*r,(3*r+3)//4
def rates(y,r,c):
    return betainc(c,1+r-c,1-y),betainc(c,1+r-c,y)
def check():
    # Factor the effects into four physical modes. Expand all 4^9 coherent paths before summing.
    rows=[];T=4
    U=[]
    for e in effects(2,T*alpha):
        d,H=np.linalg.eigh(e)
        U.extend(np.sqrt(d[1:])[:,None]*H[:,1:].conj().T)
    U=np.array(U)
    assert abs(U.conj().T@U-np.eye(3)).max()<1.e-11
    for x in [.12,.7,.71,.89]:
        v=column(.7,np.array([x]),4)[0];z=U@v
        joint=np.ones(1,complex);count=np.zeros(1,int)
        for _ in range(9):
            joint=np.kron(joint,z);count=(count[:,None]+[0,0,1,1]).ravel()
        prob=abs(joint)**2
        p1=prob[count<=2].sum();p2=prob[count>=7].sum()
        y=answers(v[None,:],T*alpha)[0][0,1];a,b=rates(y,9,7)
        f=direct(.7,4,x,3)
        first=p2+(1-p1-p2)*f['integrated'];other=b+(1-a-b)*f['formula']
        err=max(abs(p1-a),abs(p2-b),abs(first-other))
        assert err<1.e-7
        rows.append(dict(x=x,paths=len(count),exit1=p1,exit2=p2,continue_prob=1-p1-p2,
                    answer2=first,formula=other,error=err))
    save(name+'-paths',rows)

def study(p,T,N):
    u,w=roots_legendre(N);u=(u+1)/2;w/=2
    x=np.r_[p-p*u,p+(1-p)*u];w=np.r_[p*w,(1-p)*w]
    q=answers(column(p,x,T),T*alpha)[0][:,1]
    probs={j:(q if j==1 else second(q,taper(2**j-1))) for j in range(1,12)}
    R=[];D=[]
    for L in range(2,12):
        for broken in [False,True]:
            stages=list(sizes(L,broken));cap=sum(z[2] for z in stages)
            reach=np.ones_like(x);ideal=[];cost=0.
            for j,r,b,c in stages:
                le,ri=rates(probs[j],r,c)
                left=np.sum(w*reach*(x<p));right=np.sum(w*reach*(x>p))
                ideal.append((j,r,b,c,left,right,w@(reach*(le+ri)),w@(reach*np.where(x<p,ri,le))))
                reach*=np.maximum(0,1-le-ri);cost+=(left+right)*b
            for model,e in [('ideal',0.),('inverse',1/cap),('small',1/(10*cap))]:
                alive=1.;used=loss=wrong=extra=0.;done=0.;calls=0
                for j,r,b,c,a,d,g,h in ideal:
                    eta=(1-e)**b;lose=alive*(1-eta)*(a+d)
                    used+=alive*(a+d)*(b if not e else (1-eta)/e)
                    loss+=lose;wrong+=alive*eta*h;extra+=alive*(1-eta)*min(a,d)
                    done+=alive*eta*g;calls+=b
                    D.append(dict(p=p,T=T,L=L,broken=int(broken),model=model,j=j,r=r,c=c,stop_time=calls,
                       reach=alive*(a+d),erasure=lose,guess=1 if a>=d else 2,exit=alive*eta*g,wrong=alive*eta*h))
                    alive*=eta
                assert abs(done+loss-1)<1.e-9 and abs(loss-e*used)<1.e-9
                R.append(dict(p=p,T=T,L=L,broken=int(broken),model=model,cap=cap,loss=e,ideal_mean=cost,
                       visits=used,erased=loss,early_or_final_error=wrong,loss_error=extra,error=wrong+extra,
                       fair=wrong+loss/2,gain_over_fair=loss/2-extra))
    return R,D

def sample(D,R):
    rng=np.random.default_rng(8809);N=50000;L=6;cap=sum(s[2] for s in sizes(L))
    d=[r for r in D if r['p']==.7 and r['model']=='inverse' and r['L']==L and not r['broken']]
    exact=next(r for r in R if r['p']==.7 and r['model']=='inverse' and r['L']==L and not r['broken'])
    x=rng.random(N);q=np.concatenate([answers(column(.7,u,4,64),4*alpha)[0][:,1] for u in np.array_split(x,20)])
    die=rng.geometric(1/cap,size=N);stop=np.zeros(N,int);guess=np.zeros(N,int)
    for (j,r,b,c),stage in zip(sizes(L),d):
        y=q if j==1 else second(q,taper(2**j-1))
        arrived=stage['stop_time'];lost=(stop==0)&(die<=arrived)
        stop[lost]=die[lost];guess[lost]=stage['guess']
        cnt=rng.binomial(r,y)
        for hit,label in [(cnt>=c,2),(r-cnt>=c,1)]:
            take=(stop==0)&hit;stop[take]=arrived;guess[take]=label
    assert min(stop)>0 and max(stop)<=cap
    rows=[]
    for k,v in [('error',guess!=1+(x>.7)),('visits',stop),('erased',stop==die)]:
        se=v.std(ddof=1)/np.sqrt(N)
        rows.append(dict(key=k,N=N,exact=exact[k],simulated=v.mean(),se=se))
        assert abs(v.mean()-exact[k])<=5*se
    save(name+'-sample',rows)

def alltests():
    check();data=[];trials=[]
    for p,t in [(.7,4),(.5,4),(.25,2)]:
        A,_=study(p,t,512);B,D=study(p,t,1024)
        for a,b in zip(A,B):
            b['refine']=max(abs(a[k]/b[k]-1) for k in ['error','visits','fair'])
            assert b['refine']<1.e-5
        data.extend(B);trials.extend(D)
    sample(trials,data)
    save(name+'-data',data);save(name+'-trials',trials)
    return [r for r in data if r['p']==.7]
def draw(R):
    fig,(a,b)=figure(name,'Early exits save visits but a loss can erase the evidence',(11.3,4.25))
    for model,broken,k,col,l in [('ideal',0,'error',green,'no loss'),('inverse',0,'error',blue,'best guess on loss'),
                      ('inverse',0,'fair',orange,'fair on loss'),('ideal',1,'error',gray,'fixed confidence, no loss')]:
        A=[r for r in R if r['model']==model and r['broken']==broken]
        a.loglog([r['cap'] for r in A],[100*r[k] for r in A],'-o',ms=4,color=col,label=l)
    a.set(xlabel='Visit cap n',ylabel='Mean error (%)',title='70/30, duration 4, loss 1/n where present')
    a.grid(alpha=.18);a.legend(fontsize=8)
    A=[r for r in R if r['model']=='ideal' and not r['broken']]
    L=np.array([r['L'] for r in A])
    b.plot(L,[r['visits'] for r in A],'o-',color=blue,label='mean visits')
    b.plot(L,[r['cap'] for r in A],'s--',color=gray,label='maximum visits')
    b.set(yscale='log',xlabel='Number of stages',ylabel='Visits, no loss',title='Early exits cut the mean cost')
    b.grid(alpha=.18);b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':draw(alltests())
