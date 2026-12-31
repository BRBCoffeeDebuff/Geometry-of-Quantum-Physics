"""66X. Sharp efficiency region for a monitored arm and a balanced recombiner."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import linprog
rng=np.random.default_rng(66024)
bits=np.array(list(product([0,1],repeat=3)))
pairs=[(0,1),(0,2),(1,2)]


def envelope(a,z):
    return .5*(np.sqrt(a)+np.sqrt(np.maximum(0,1-a-z)))**2


def demand(a,e,z):
    h,l=sorted(e[:2],reverse=True)
    g=envelope(a,z)
    return e[2]*z+(h-l)*g+l*np.minimum(1,2*g)


def best(a,e):
    h,l=sorted(e[:2],reverse=True)
    c=e[2]
    m=np.sqrt(1-a)
    d=1-np.sqrt(a)
    rs=[0.,m,d]
    for b,lo,hi in [(h+l,0,d),(h-l,d,m)]:
        if 2*c>b:
            rs.append(np.clip(b*np.sqrt(a)/(2*c-b),lo,hi))
    z=np.clip(1-a-np.square(rs),0,1-a)
    v=demand(a,e,z)
    i=np.argmax(v)
    return z[i],v[i]


def realize(a,z,x,phase=0):
    # One relative angle sets the power. A common downstream phase sets the field.
    r=np.sqrt(max(0.,1-a-z))
    h=np.sqrt(a)
    cs=(2*x-1+z)/(2*r*h) if r*h>1e-13 else 0.
    v=np.arccos(np.clip(cs,-1,1))
    return np.array([(h+r*np.exp(1j*v))*np.exp(1j*phase)/np.sqrt(2),
                     (h-r*np.exp(1j*v))*np.exp(1j*phase)/np.sqrt(2),np.sqrt(z)])


def strategy(a,z,e):
    g=envelope(a,z)
    x=g
    y=min(g,1-g)
    if e[1]>e[0]:
        x,y=y,x
    ref=realize(a,max(0.,1-x-y),x)
    raw=[realize(a,z,x),realize(a,z,1-z-y)]
    fields=[ref]
    for i,v in enumerate(raw):
        change=np.angle(ref[i])-np.angle(v[i])
        v[:2]*=np.exp(1j*change)
        assert abs(v[i]-ref[i])<1e-7
        fields.append(v)
    P=abs(np.array(fields))**2
    assert max(abs(P[0,:2]-[x,y]))<1e-8
    return P,np.array([x,y,z])*e


def lp(w):
    # Maximize the common scale, with arbitrary joint binary answers.
    columns=[]
    rhs=[]
    for j in range(3):
        columns.append(np.r_[bits[:,j],-w[j]])
        rhs.append(0.)
    for i,j in pairs:
        columns.append(np.r_[bits[:,i]*bits[:,j],0.])
        rhs.append(0.)
    columns.append(np.r_[np.ones(8),0.]);rhs.append(1.)
    solve=linprog(np.r_[np.zeros(8),-1.],A_eq=columns,b_eq=rhs,
                  bounds=[(0.,1.)]*9,method='highs')
    assert solve.success
    return -solve.fun


def threshold(x,y,z,e):
    # Exact cell lengths of a piecewise linear map of a single uniform seed.
    swap=e[1]>e[0]
    if swap:
        x,y=y,x
    h,l=sorted(e[:2],reverse=True)
    d=h-l
    c=e[2]*z
    breaks=[0.,l,h,1.,l*x,l*(1-y),l/2,l+d*x,h+c]
    for slope,offset in [(h+l,0.),(d,l)]:
        if slope>0:
            k=(1-offset-c)/slope
            breaks.extend([k*l,(1-k)*l,l+d*k])
    stops=np.unique(np.clip(breaks,0,1))
    joint=np.zeros(8)
    for left,right in zip(stops[:-1],stops[1:]):
        u=(left+right)/2
        if u<l:
            a,b=u/l,1-u/l
        elif u<h:
            a,b=(u-l)/d,np.inf
        else:
            a=b=np.inf
        k=min(a,b)
        rank=u-h if np.isinf(k) else 1-d*k-l*min(1,2*k)
        flags=[int(x>a),int(y>b),int(rank<c)]
        if swap:
            flags[:2]=flags[1::-1]
        joint[np.dot(flags,[4,2,1])]+=right-left
    return joint


def detect(p,e):
    output=np.zeros(8)
    # One more photon ORs one independent detection into the existing bit pattern.
    first=np.r_[1-np.dot(e,p),e*p]
    for k,w in enumerate([.03,.96,.01]):
        for choices in product(range(4),repeat=k):
            mask=0
            for j in choices:
                mask|=(0,4,2,1)[j]
            for j,r in enumerate(bits):
                output[mask|j]+=w*np.prod([first[f] for f in choices])*.0001**sum(r)*.9999**(3-sum(r))
    assert abs(sum(output)-1)<1e-10
    return output


profiles=[[1,1,1],[.98,.62,.9],[1,.2,.85],[.45,.85,.55],[.3,.9,0],[0.,.76,.81],[0,0,0]]
rows,grids=[],[]
for a in [0.,.01,.25,.45,.5,.64,.9,1.]:
    for b in profiles:
        e=np.array(b)
        z,D=best(a,e)
        powers,w=strategy(a,z,e)
        assert abs(sum(w)-D)<1e-9
        factor=1/max(1,D)
        scale=lp(w)
        assert abs(factor-scale)<1e-7
        worst=0
        for zz in np.r_[0,1-a,z,rng.random(30)*(1-a)]:
            for v in [0.,np.pi,np.pi/2,rng.uniform(0,np.pi)]:
                d=np.sqrt(max(0.,a*(1-a-zz)))*np.cos(v)
                x,y=(1-zz)/2+d,(1-zz)/2-d
                law=threshold(x,y,zz,e*factor)
                target=np.zeros(8)
                target[[4,2,1]]=e*factor*[x,y,zz]
                target[0]=1-sum(target)
                worst=max(worst,max(abs(law-target)))
        assert worst<1e-9
        rows.append(dict(a=a,A=e[0],B=e[1],C=e[2],best_z=z,demand=D,scale=factor,LP=scale,
                         half=demand(a,e,2*np.sqrt(a)-2*a),cell_error=worst))
        for n in [8,32,128,512]:
            scan=np.max(demand(a,e,np.linspace(0,1-a,n+1)))
            if a==.45 and b==profiles[2]:
                phis=2*np.pi*(np.arange(n)+.5)/n
                maximum=np.max((1-z)/2+np.sqrt(.45*(.55-z))*np.cos(phis))
                grids.append(dict(steps=n,z_error=D-scan,angle_error=envelope(.45,z)-maximum))
save('tapefficiency-data',rows)
save('tapefficiency-grid',grids)
a=.5
e=np.array(profiles[1])
z,D=best(a,e)
probs,w=strategy(a,z,e)
table=[]
for i,p in enumerate(probs):
    dist=detect(p,e)
    j,k=pairs[i]
    val=bits[:,j]^bits[:,k]
    ideal=p[j]*e[j]+p[k]*e[k]
    def silent(ss):
        t=1-sum(e[m]*p[m] for m in ss)
        return .9999**len(ss)*(.03+.96*t+.01*t*t)
    assert abs(dist@val-(silent([j])+silent([k])-2*silent([j,k])))<1e-10
    table.append(dict(setting=i,x=p[0],y=p[1],z=p[2],ideal=ideal,score=dist@val,
                      **dict(zip(['p'+''.join(map(str,t)) for t in bits],dist))))
save('tapefficiency-law',table)
trials=[]
counts=rng.multinomial(20000,np.hstack([detect(p,e) for p in probs])/3).reshape(3,8)
for i,(j,k) in enumerate(pairs):
    trials.append(dict(setting=i,N=sum(counts[i]),points=counts[i]@(bits[:,j]^bits[:,k]),
                  **dict(zip(['p'+''.join(map(str,t)) for t in bits],counts[i]))))
save('tapefficiency-trials',trials)
fig,(a,b)=figure('tapefficiency','Where can a local wave and shared thresholds match all three counters?')
x=np.linspace(0,1,401)
a.plot(x,1/(1+2*np.sqrt(x)-2*x),color=blue)
a.axhline(2/3,c=gray,ls='--')
a.set(xlabel='Power fraction in untouched arm',ylabel='Highest common efficiency',ylim=(.6,1.05))
for e,c,title in [(profiles[2],orange,'Unequal, held out'),([.7,.7,.7],blue,'Equal')]:
    z=np.linspace(0,.55,401)
    b.plot(z,demand(.45,e,z),color=c,label=title)
b.axhline(1,c=gray,ls='--',label='Local ceiling')
b.set(xlabel='Power diverted to tap',ylabel='Required probability mass',ylim=(.68,1.09))
b.legend(fontsize=8)
finish(fig,'tapefficiency')
