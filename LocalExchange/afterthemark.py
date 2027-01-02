"""91B. Common prefixes with a jump at the tag and rate limited additions."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from scipy.integrate import quad
name='afterthemark'
rng=np.random.default_rng(91002)

def top(b,k):
    if k==0:
        return b
    if b>=-np.expm1(-k)/k:
        return 1.
    t=-np.log1p(-k*b)/k
    return t+k*b*(1-t)


def linear(b,k,n):
    G=np.eye(n)+np.tril(np.full((n,n),k/n),k=-1)
    # Mass z of the selected group, jump j, post-mark rate contributions y.
    I=np.eye(n)
    O=np.zeros_like(I)
    H=G-I
    # A nonselected group can use initial jumps and later additions too.
    lhs=np.block([[-I,I,O],[-H,O,I],[O,I,I],[G,-I,-I]])
    rhs=np.r_[np.zeros(2*n),np.ones(n),G@np.ones(n)-1]
    z=linprog(np.r_[np.zeros(n),-np.ones(2*n)]/n,A_ub=lhs,b_ub=rhs,
              A_eq=np.r_[np.ones(n),np.zeros(2*n)][None,:],b_eq=[b*n],
              bounds=(0,1),method='highs')
    assert z.success
    alive=(1-k/n)**np.arange(n)/n
    mass=np.minimum(alive,np.maximum(0,b-(np.cumsum(alive)-alive)))
    ref=mass@(1+k*(n-1-np.arange(n))/n)
    assert abs(-z.fun-ref)<1e-8 and ref<=top(b,k)+1e-8
    return -z.fun


meshes=[]
for k in [0,.2,1,.8/.65,2]:
    for n in [8,16,32,64,128]:
        for b in [.12,.35,.58,.77,.92]:
            v=linear(b,k,n)
            meshes.append(dict(rate=k,grid=n,group=b,lp=v,limit=top(b,k),bias=top(b,k)-v))
save(name+'-mesh',meshes)
rows,stops=[],[]
for floor,rate in [(0,0),(0,.2),(0,.5),(0,1),(.5,1),(.35,.8),(.25,.2),(.9,1)]:
    k=rate/(1-floor)
    active=1 if k==0 else -np.expm1(-k)/k
    variance=(1-floor)**2*(k+active-1)
    t=rng.random(300000)
    on=rng.random(len(t))<np.exp(-k*t)
    for x in [.1,.2,.5,.77,1]:
        val=(t<=x)*(floor+on*(1-floor+rate*(x-t)))
        m,s=[quad(lambda z: floor**j+(np.exp(-k*z))*((1+rate*(x-z))**j-floor**j),0,x)[0]
             for j in [1,2]]
        assert abs(m-x)<1e-8
        stops.append(dict(floor=floor,rate=rate,stop=x,mean=m,mc=val.mean(),
                          se=val.std()/np.sqrt(len(t)),variance=s-m*m,mc_variance=val.var()))
    assert abs(variance-(s-1))<1e-8
    rows.append(dict(floor=floor,rate=rate,active=active,variance=variance,mc=val.var(),
                     delayed_mean=(1-floor)*(1-active)))
save(name+'-data',rows)
save(name+'-stops',stops)

# Postponed release with a store. Fill early tags up to a moving boundary.
buffer=[]
for x in np.linspace(0,1,61):
    b=1+x-np.sqrt(1+x*x)
    first=b*(1+x)-b*b/2
    second=((1+x)**3-(1+x-b)**3)/3
    assert abs(first-x)<1e-8
    buffer.append(dict(stop=x,cut=b,mean=first,variance=second-first**2))
assert buffer[-1]['variance']>rows[3]['variance']
save(name+'-control',buffer)

n=2000
cut=.02+np.sqrt(np.log(200)/(2*n))
power=[]
for g in [0,.08,.12,.2,.5,1]:
    means=[]
    for _ in range(40):
        t=rng.random((125,n))
        w=(rng.random(t.shape)<np.exp(-g*t))*g*(1-t)
        means.extend(w.mean(axis=1))
    power.append(dict(rate=g,cut=cut,mean=1+np.expm1(-g)/g if g else 0,
                      simulated=np.mean(means),power=np.mean(np.array(means)>cut)))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'One mean curve, many irreversible histories',(10.5,3.9))
for t,color in [(.15,blue),(.45,green),(.8,orange)]:
    ax.plot([0,t,t,1],[0,0,1,2-t],color=color,label=f'Active at {t:g}')
ax.plot([0,1],[0,1],ls='--',color=gray,label='Mean over all launches')
ax.set(xlabel='Energy delivered so far',ylabel='Load energy',ylim=(-.06,2.1))
ax.legend(loc='upper left',fontsize=8)
x=np.linspace(.0001,1,401)
for a,color in [(0,blue),(.35,orange),(.75,green)]:
    k=x/(1-a)
    bx.plot(x,(1-a)**2*(k-np.expm1(-k)/k-1),color=color,label=f'Minimum jump {a:g}')
bx.scatter([1],[buffer[-1]['variance']],color=gray,marker='x',s=80,label='Stored energy released later')
bx.set(xlabel='Allowed continued uptake per input unit',ylabel='Largest final variance')
bx.legend(loc='upper left',fontsize=8)
finish(fig,name)
