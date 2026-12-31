"""66A. Independent local switches. Keep initial activation and every reversal."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import quad
rng=np.random.default_rng(66001)
# (current two-bit mask, visited mask, index of first active switch)
states=[(0,0,-1)]+[(b,v,i) for v in (1,2,3) for b in range(4) for i in (0,1)
                    if b&v==b and v&(1<<i)]
index={s:i for i,s in enumerate(states)}


def pulses(p,order):
    w=np.diag([p,1-p])
    if order=='both':
        w=np.array([[p,1-p],[0.,0.]])
    elif order=='BA':
        w=w[::-1]
    return w


def generator(rates,ratio):
    Q=np.zeros((len(states),len(states)))
    for j,(b,v,i) in enumerate(states):
        for a,rate in enumerate(rates):
            mask=1<<a
            dest=(b^mask,v|mask,a if i<0 else i)
            Q[j,index[dest]]+=rate*(ratio if b&mask else 1)
        Q[j,j]=-Q[j].sum()
    return Q


def prob(p,q):
    return np.array([(1-p)*(1-q),p*(1-q),(1-p)*q,p*q])


def predict(w,d=.02,ratio=3.,power=1):
    h=d+1.6*w**power
    x=np.eye(len(states))[0]
    for row in h:
        x=x@expm(generator(row,ratio))
    assert abs(x.sum()-1)<1.e-10 and min(x)>-1.e-12
    b,v,i=np.array(states).T
    end=np.bincount(b,x)
    ever=np.bincount(v,x)
    first=np.bincount(i+1,x)
    A=h.sum(axis=0)
    assert abs(ever-prob(*(1-np.exp(-A)))).max()<1.e-10
    assert abs(end-prob(*(-np.expm1(-(1+ratio)*A)/(1+ratio)))).max()<1.e-10
    first_formula=np.zeros(2)
    survival=1.
    for row in h:
        if row.sum()>0:
            first_formula+=survival*row/row.sum()*(-np.expm1(-row.sum()))
            survival*=np.exp(-row.sum())
    assert abs(first-np.r_[survival,first_formula]).max()<1.e-10
    return first,ever,end,x


def photon(w,d=.02):
    eta=1-np.exp(-1.6)
    out=np.zeros(2)
    # Unconditional probability density for the first dark event while
    # the photon is still unregistered, plus the photon arrival term.
    for k,row in enumerate(w):
        for a in range(2):
            def integrand(t):
                no=1-eta*(w[:k].sum()+t*row.sum())
                return np.exp(-2*d*(k+t))*(d*no+eta*row[a])
            out[a]+=quad(integrand,0,1)[0]
    ever=np.zeros(4)
    for j,initial in enumerate(np.r_[1-eta,eta*w.sum(axis=0)]):
        for i,dark in enumerate(prob(*([1-np.exp(-2*d)]*2))):
            ever[i|j]+=initial*dark
    assert abs(ever[0]+out.sum()-1)<1.e-10
    return np.r_[ever[0],out],ever


def simulate(h,ratio,n):
    # Direct event times. At a bin edge resample because rates change.
    b=np.zeros(n,int)
    v=b.copy()
    f=b.copy()-1
    jumps=np.zeros((n,2),int)
    for a0,a1 in h:
        left=np.ones(n)
        ids=np.arange(n)
        while ids.size:
            k=a0*np.where(b[ids]&1,ratio,1)
            l=a1*np.where(b[ids]&2,ratio,1)
            left[ids]-=rng.exponential(1/(k+l))
            keep=left[ids]>0
            ids=ids[keep]
            a=(rng.random(len(ids))>=k[keep]/(k+l)[keep]).astype(int)
            f[ids]=np.where(f[ids]<0,a,f[ids])
            jumps[ids,((b[ids]>>a)&1)]+=1
            b[ids]^=1<<a
            v[ids]|=1<<a
    assert np.array_equal(jumps[:,0]-jumps[:,1],(b&1)+(b>>1))
    return np.bincount([index[s] for s in zip(b,v,f)],minlength=len(states))/n,jumps.mean(axis=0)


rows=[]
for p in np.linspace(0,1,101):
    for order in ('both','AB','BA'):
        w=pulses(p,order)
        first,ever,end,x=predict(w)
        pho,pe=photon(w)
        rows.append(dict(p=p,order=order,firstA=first[1],firstB=first[2],ever0=ever[0],
                         everA=ever[1],everB=ever[2],everAB=ever[3],
                         end0=end[0],endA=end[1],endB=end[2],endAB=end[3],
                         photon_firstA=pho[1],photon_firstB=pho[2],photon0=pe[0],
                         photonA=pe[1],photonB=pe[2],photonAB=pe[3]))
save('firstheat-data',rows)

ctrl=[]
w=pulses(.7,'both')
for name,z,d,r,power in [('specified',w,.02,3.,1),('no dark',w,0.,3.,1),('quadratic',w,0.,3.,2),
                         ('blank',w*0,.02,3.,1),('frozen',w*0,0.,3.,1),('larger gap',w,.02,9.,1)]:
    f,e,b,x=predict(z,d,r,power)
    ctrl.append(dict(case=name,firstA=f[1],firstB=f[2],neither=e[0],everAB=e[3],endAB=b[3],
                     final_count=b[1]+b[2]+2*b[3],gap_kBT=np.log(r)))
save('firstheat-check',ctrl)
trials=[]
joint=[]
for order in ('AB','BA','both'):
    w=pulses(.7,order)
    f,e,b,x=predict(w)
    obs,jumps=simulate(.02+1.6*w,3.,50000)
    for (mask,v,i),y,o in zip(states,x,obs):
        joint.append(dict(order=order,final=mask,ever=v,first=i,exact=y,sampled=o))
    assert max(abs(obs-x))<.012
    trials.append(dict(order=order,firstA=obs[np.array(states)[:,2]==0].sum(),prediction=f[1],
                       upward=jumps[0],downward=jumps[1],net=jumps[0]-jumps[1]))
save('firstheat-joint',joint)
save('firstheat-trials',trials)
assert trials[0]['firstA']-trials[1]['firstA']>.1
fig,(a,b)=figure('firstheat','Which switch moved first and which marks survived?')
for order,col,label in [('AB',blue,'A earlier'),('both',green,'Together'),('BA',orange,'B earlier')]:
    pts=[r for r in rows if r['order']==order]
    a.plot([r['p'] for r in pts],[r['firstA'] for r in pts],c=col,lw=2,label=label)
a.set(xlabel='Action fraction sent to A',ylabel='A moved first per launch')
a.legend(fontsize=8)
pt=[r for r in rows if r['order']=='AB' and abs(r['p']-.7)<1.e-10][0]
for i,(key,col,label) in enumerate([('ever',blue,'Ever moved'),('end',orange,'Still raised'),('photon',green,'One photon, clicks')]):
    b.bar(np.arange(4)+(i-1)*.25,[pt[key+j] for j in ('0','A','B','AB')],width=.24,color=col,label=label)
b.set(xticks=np.arange(4),xticklabels=['Neither','Only A','Only B','Both'],ylabel='Probability at 70/30',ylim=(0,.94))
b.legend(fontsize=8)
finish(fig,'firstheat')
