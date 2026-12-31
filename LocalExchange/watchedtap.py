"""66W. Monitor an arm loss, then recombine the transmitted fields."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(66023)
bits=np.array(list(product((0,1),repeat=3)))
pairs=[(0,1),(0,2),(1,2)]
noise=[.03,.96,.01]


def field(a,z,u,v):
    h=np.sqrt(a)*np.exp(1j*u)
    k=np.sqrt(max(0.,1-a-z))*np.exp(1j*v)
    return np.array([(h+k)/np.sqrt(2),(h-k)/np.sqrt(2),np.sqrt(z)])


def propagate(a,z,u,v):
    r,s=np.sqrt([a,1-a])
    t,c=np.sqrt(np.clip([1-z/(1-a),z/(1-a)],0,1))
    source=np.array([[r,-s,0],[s,r,0],[0,0,1.]])
    tap=np.array([[1,0,0],[0,t,-c],[0,c,t]])
    phase=np.diag([np.exp(1j*u),np.exp(1j*v),1])
    mix=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    W=mix@phase@tap@source
    assert np.linalg.norm(W.conj().T@W-np.eye(3))<1e-10
    h=W[:,0]
    assert max(abs(h-field(a,z,u,v)))<1e-10
    return h


def enumerate_counts(p,weights,eta,d):
    P=np.r_[eta*p,1-eta]
    result=np.zeros(8)
    for n,g in enumerate(weights):
        for event in product(range(4),repeat=n):
            q=g*np.prod([P[i] for i in event])
            signal=np.array([i in event for i in range(3)])
            for dark in bits:
                total=signal|dark
                result[total@[4,2,1]]+=q*d**sum(dark)*(1-d)**(3-sum(dark))
    return result


def law(p,model):
    if model=='phase erased':
        p=np.array([(1-p[2])/2,(1-p[2])/2,p[2]])
    if model=='laser':
        b=(1-.0001)*np.exp(-.85*p)
        return np.prod(np.where(bits,1-b,b),1)
    w,eta,d=([0.,1.],1.,0.) if model=='ideal' else (noise,.85,.0001)
    h=enumerate_counts(p,w,eta,d)
    for mask in bits:
        zero=h[(bits@mask)==0].sum()
        assert abs(zero-(1-d)**sum(mask)*sum(g*(1-eta*(mask@p))**n for n,g in enumerate(w)))<1e-10
    return h


rows,checks=[],[]
trials=[]
for a in [.25,.5]:
    theta=np.arccos(np.sqrt(a))
    z=2*np.sqrt(a)-2*a
    block=[(0,0,np.pi/2),(z,theta,theta),(z,-theta,np.pi-theta)]
    H=np.array([propagate(a,*s) for s in block])
    err=max(abs(H[0,0]-H[1,0]),abs(H[0,1]-H[2,1]),abs(H[1,2]-H[2,2]))
    assert err<1e-10
    for i,(h,(j,k)) in enumerate(zip(H,pairs)):
        p=abs(h)**2
        checks.append(dict(a=a,setting=i,tap=block[i][0],theta1=block[i][1],theta2=block[i][2],
             A=p[0],B=p[1],C=p[2],match_error=err))
        for model in ('ideal','noisy','laser','phase erased'):
            y=law(p,model)
            vals=bits[:,j]^bits[:,k]
            rows.append(dict(a=a,setting=i,model=model,score=y@vals,
                             **dict(zip(['p'+''.join(map(str,r)) for r in bits],y))))
    if a==.25:
        for model in ('noisy','laser','phase erased'):
            # Independent random setting per launch, with all setting and pattern counts retained.
            table=np.array([[row['p'+''.join(map(str,r))] for r in bits]
                  for row in rows if row['model']==model])
            counts=rng.multinomial(10000,table.flat[:]/3).reshape(3,8)
            for i,(j,k) in enumerate(pairs):
                trials.append(dict(model=model,setting=i,N=counts[i].sum(),
                    points=counts[i]@(bits[:,j]^bits[:,k]),**dict(zip(['p'+''.join(map(str,r)) for r in bits],counts[i]))))
save('watchedtap-trials',trials)
save('watchedtap-data',rows)
save('watchedtap-fields',checks)
control=[]
for _ in range(1000):
    a,u,v,w=rng.random(4)
    z=w*(1-a)
    x,y,r=abs(propagate(a,z,2*np.pi*u,2*np.pi*v))**2
    bounds=sorted([0.,x,1-y,1.])
    got=np.zeros(4)
    for l,h in zip(bounds[:-1],bounds[1:]):
        t=(l+h)/2
        got[2*int(t<x)+int(t>1-y)]+=h-l
    err=max(abs(got-[r,y,x,0.]))
    assert err<1e-10
    control.append(dict(a=a,tap=z,A=x,B=y,error=err))
save('watchedtap-control',control)
assert max(sum((r[j]!=r[k]) for j,k in pairs) for r in bits)==2
fig,(a,b)=figure('watchedtap','Count the light removed before the paths rejoin')
x=np.linspace(0.,1.,401)
a.plot(x,2*np.sqrt(x)-2*x,c=blue)
a.scatter([.25,.5],[.5,np.sqrt(2)-1],c=orange,s=35,zorder=5)
a.set(xlabel='Fraction in untouched arm',ylabel='Largest tap for repeated half pulses',ylim=(0,.57))
for model,c in [('noisy',blue),('laser',orange),('phase erased',green)]:
    items=[r for r in rows if r['a']==.25 and r['model']==model]
    b.plot([0,1,2],[r['score'] for r in items],marker='o',label=model.capitalize(),c=c)
b.axhline(2/3,c=gray,ls='--',label='Local average ceiling')
b.set(xticks=[0,1,2],xticklabels=['A and B','A and tap','B and tap'],ylabel='Chance of exactly one in pair',ylim=(.15,1.08))
b.legend(ncol=2,fontsize=8,loc='lower center')
finish(fig,'watchedtap')
