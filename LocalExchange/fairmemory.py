"""Causal prediction under an exactly fair transcript constraint."""
from common import np,save,figure,finish,blue,orange,green,gray
from matplotlib.ticker import NullLocator
from itertools import product
from scipy.optimize import linprog
from scipy.stats import binom
from scipy.linalg import solve

name='fairmemory'
N=120000
rng=np.random.default_rng(74026)


def exact(s,p):
    k=np.arange(s)
    w=p**k*(1-p)**(s-1-k)
    w/=w.sum()
    return w,((1-p)*w[0]+p*w[-1])/2


def matrices(s,p,start=False):
    # Enumerate all transitions by summing over incoming bit, fair coin.
    states=[(m,j) for m in (range(1,s+1) if start else [s]) for j in range(m)]
    idx={a:i for i,a in enumerate(states)}
    P=np.zeros((2,len(idx),len(idx)))
    err=np.zeros(len(idx))
    for i,(m,j) in enumerate(states):
        for bit,coin in product(range(2),repeat=2):
            mass=(p if bit else 1-p)/2
            v=j+bit
            edge=v in (0,m)
            g=coin if edge else bit
            if m<s:
                dest=(m+1,v) if edge or coin else (m-1,v-1)
            else:
                dest=(s,j if edge else v-coin)
            P[g,i,idx[dest]]+=mass
            err[i]+=mass*(g!=bit)
    return P,err


def words(P,a,t):
    x=a[None,:]
    for _ in range(t):
        x=np.vstack([x@m for m in P])
    return x.sum(axis=1)


def optimize(s,p):
    # Variables normalized masses v_k of a polynomial degree, then
    # errors in each new degree j, from two signed inequalities.
    loss=np.zeros((s+1,s))
    for k in range(s):
        loss[k,k]=1-p
        loss[k+1,k]=-p
    mat=np.block([[loss,-2*np.eye(s+1)],[-loss,-2*np.eye(s+1)]])
    sol=linprog(np.r_[np.zeros(s),np.ones(s+1)],A_ub=mat,b_ub=np.zeros(2*s+2),
                A_eq=[np.r_[np.ones(s),np.zeros(s+1)]],b_eq=[1],bounds=(0,None))
    assert sol.success
    return sol.fun


def run(s,p,cold=False):
    if cold:
        # Correct growing initialization with no public readiness flag.
        m=np.ones(N,dtype=int)
        j=np.zeros(N,dtype=int)
    else:
        m=np.full(N,s,dtype=int)
        j=rng.choice(s,size=N,p=exact(s,p)[0])
    start=np.zeros(N,dtype=int)
    out=np.zeros(N,dtype=int)
    for t in range(1,4001):
        y=(rng.random(N)<p).astype(int)
        coin=rng.integers(2,size=N)
        v=j+y
        edge=(v==0)|(v==m)
        g=np.where(edge,coin,y)
        grow=m<s
        up=edge|(coin==1)
        j=np.where(grow,v-(~up),np.where(edge,j,v-coin))
        m+=np.where(grow,np.where(up,1,-1),0)
        assert (j>=0).all() and (j<m).all()
        start+=grow
        if t<=4:
            out=2*out+g
        if t>=4 and np.min(m)==s:
            break
    assert t<4000
    return np.mean(g!=y),np.max(abs(np.bincount(out,minlength=16)/N-1/16)),start


data=[]
warm=[]
for p in [0.,.1,(.75-.25*(np.sqrt(2)+.5)),.5,1/np.sqrt(2),.93,1.]:
    for s in [1,2,3,4,8,16]:
        w,e=exact(s,p)
        P,v=matrices(s,p)
        error=max(abs(words(P,w,8)-1/256))
        assert error<1.e-9 and abs(w@v-e)<1.e-9
        val=optimize(s,p)
        assert abs(val-e)<1.e-9
        sim,word,_=run(s,p)
        assert max(abs(sim-e),word)<.007
        data.append(dict(p=p,states=s,minimum=e,lp=val,analytic_words=error,
                         n=N,mc_error=sim,mc_words=word))
        Q,v=matrices(s,p,True)
        init=np.eye(len(v))[0]
        dev=max(abs(words(Q,init,8)-1/256))
        assert dev<1.e-9
        expected=0. if s==1 else solve(np.eye(len(v)-s)-Q.sum(axis=0)[:-s,:-s],
                                       np.ones(len(v)-s))[0]
        assert expected<=(s*s-1)/3+1.e-8
        if p==.5:
            assert abs(expected-(s*s-1)/3)<1.e-8
        mc=mx=mcwords=None
        if s<=8 and p in (.1,.5,.93):
            _,mcwords,arr=run(s,p,True)
            mc,mx=arr.mean(),arr.max()
            assert mcwords<.007 and abs(mc-expected)<.015*(expected+1)
        warm.append(dict(p=p,steady=s,including_start=len(v),time=expected,
                         time_bound=(s*s-1)/3,word_error=dev,mc_mean=mc,mc_max=mx,
                         mc_words=mcwords))
save(name+'-data',data)
save(name+'-start',warm)

# Smoothed rank reader. Compare conditional accuracy to a binomial sum.
ranks=[]
for p in [.1,.5,1/np.sqrt(2)]:
    hits=np.zeros(N,dtype=int)
    outputs=np.zeros(N,dtype=int)
    for t in range(1,129):
        y=rng.random(N)<p
        hits+=y
        u=rng.random(N)
        r=np.where(y,hits*u,hits+(t-hits)*u)
        g=r<t/2
        if t<=5:
            outputs=2*outputs+g
        if t in [1,2,4,8,16,64,128]:
            j=np.arange(t+1)
            ref=binom.pmf(j,t,p)@abs(j/t-.5)
            empirical=np.mean(g!=y)
            assert abs(ref-empirical)<.007
            ranks.append(dict(p=p,t=t,expected=ref,error=empirical,answer=g.mean(),
                              n=N,prior_five_words=None))
    dev=max(abs(np.bincount(outputs,minlength=32)/N-1/32))
    assert dev<.007
    ranks[-1]['prior_five_words']=dev
save(name+'-count',ranks)

controls=[]
for s in [2,4,8]:
    for old,new in [(.5,.5),(.1,.5),(.5,.1),(.93,.1)]:
        P,_=matrices(s,new)
        w,_=exact(s,old)
        for label,init in [('prepared',w),('first cell',np.eye(s)[0])]:
            controls.append(dict(s=s,old=old,new=new,init=label,yes=(init@P[1]).sum(),
                                 error_words=max(abs(words(P,init,6)-1/64))))
# A shared random output mask keeps each marginal fair but leaves correlations.
for p in [.1,.5,.93]:
    controls.append(dict(s=2,old=p,new=p,init='reused mask',yes=.5,
                         error_words=abs((p**6+(1-p)**6)/2-1/64)))
    w,_=exact(4,p)
    # One repeated input bit, from a single history, independent of the register.
    a,b=[matrices(4,j)[0] for j in [0.,1.]]
    probs=(1-p)*words(a,w,6)+p*words(b,w,6)
    controls.append(dict(s=4,old=p,new=p,init='repeated bit',yes=.5,
                         error_words=max(abs(probs-1/64))))
save(name+'-controls',controls)
trials=[]
for n in [512,16384]:
    cap=1/8-.002-np.sqrt(np.log(1000)/(2*n))
    for s in [4,8]:
        p=1/(2*s)+(-.002 if s==4 else .002)
        v=rng.binomial(n,p,size=20000)/n
        trials.append(dict(states=s,n=n,cap=cap,true_rate=p,mean=v.mean(),
                           rejects=(v<cap).sum(),repeats=len(v)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A fair stream can follow hidden switches, at a memory cost',(11.15,4.05))
q=np.linspace(0,1,301)
for s,c in [(2,orange),(4,green),(16,blue)]:
    a.plot(q,[exact(s,t)[1] for t in q],color=c,label=f'{s} states',lw=2.3)
a.plot(q,abs(q-.5),color=gray,ls=':',label='Unlimited limit')
a.set(xlim=(0,1),ylim=(-.015,.57),xlabel='Probability of a hidden switch in the window',
      ylabel='Least fraction guessed wrong',title='One report per turn in steady operation')
a.legend(fontsize=8,ncol=2,loc='upper center')
for p,c,label in [(.5,blue,'Balanced input'),(.1,orange,'10% input')]:
    row=[r for r in warm if r['p']==p and r['steady']>1]
    b.plot([r['steady'] for r in row],[r['time'] for r in row],'-o',color=c,label=label)
b.set(xscale='log',yscale='log',xticks=[2,3,4,8,16],xticklabels=[2,3,4,8,16],
      xlabel='Number of steady states',ylabel='Mean turns before steady operation',
      title='The same reader starting from a blank')
b.xaxis.set_minor_locator(NullLocator())
b.legend(fontsize=8)
finish(fig,name)
