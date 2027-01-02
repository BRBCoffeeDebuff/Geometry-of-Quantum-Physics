"""66Z. Causal threshold allocation on separated temporal modes."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(66026)
rows=[(0.,0.,np.pi/2),(.5,np.pi/3,np.pi/3),(.5,-np.pi/3,2*np.pi/3)]
pairs=[(0,1),(0,2),(1,2)]


def launch(d,a,z,u,v):
    ends=np.unique([0.,1.,d,1.+d])
    t=(ends[1:]+ends[:-1])/2
    p=(t<1).astype(float)
    q=(t>=d).astype(float)
    # Physical paths, including a tap upstream of the delay.
    first=np.sqrt(a)*np.exp(1j*u)*p
    second=np.sqrt(max(0.,1-a-z))*np.exp(1j*v)*q
    paths=np.vstack([first,second,np.sqrt(z)*p])
    H=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    return ends,(H@paths)


def segment(x,y):
    return [(max(0.,x),min(1.,y))] if min(1.,y)>max(0.,x) else []


def receive(arm,d,a):
    # Coroutine observes one local constant field at the start of each interval.
    # Each message sent back gives the subset of uniform seeds making a NEW mark.
    total=0.
    out=[]
    front=None
    tap=None
    while True:
        t,end,value=yield out
        prev=total
        total+=(end-t)*abs(value)**2
        if arm==2:
            if tap is None:
                tap=abs(value)**2
            low=(1-tap)/2
            out=segment(low+prev,low+total)
            continue
        if front is None:
            front=value
        if t<d:
            out=segment(prev,total)
        else:
            if tap is None:
                unchanged=front if t<1 else 0.
                tap=np.clip(1-a-2*abs(value-unchanged)**2,0,1-a)
            low=(1-tap)/2
            out=segment(prev,min(total,low))+segment(max(prev,low)+tap,total+tap)
        if arm==1:
            out=[(1-v,1-u) for u,v in out]


def length(parts):
    return sum(v-u for u,v in parts)


def overlap(A,B):
    return sum(max(0.,min(v,y)-max(u,x)) for u,v in A for x,y in B)


def run(d,a,z,u,v):
    ends,F=launch(d,a,z,u,v)
    senders=[receive(j,d,a) for j in range(3)]
    for c in senders:
        next(c)
    cells=[[],[],[]]
    peak=0.
    for i,(l,h) in enumerate(zip(ends[:-1],ends[1:])):
        # Separate formula for arrival probability, integrating coherent cross term.
        f=float(l<1)
        g=float(l>=d)
        base=(a*f+(1-a-z)*g)/2
        cross=np.sqrt(max(0,a*(1-a-z)))*np.cos(u-v)*f*g
        target=(h-l)*np.array([base+cross,base-cross,z*f])
        for j in range(3):
            group=senders[j].send((l,h,F[j,i]))
            peak=max(peak,abs(length(group)-target[j]))
            cells[j].extend(group)
    spans=sum(cells,[])
    err=sum(overlap([one],spans[:i]) for i,one in enumerate(spans))
    assert max(peak,err,abs(length(spans)-1))<1e-9
    return ends,F,cells,peak,err


data,control=[],[]
for d in [.25,1/64,1/4096,1.,1.25]:
    primary=[run(d,.25,*s) for s in rows]
    for m,(ends,F,cells,peak,err) in enumerate(primary):
        x,y,z=map(length,cells)
        data.append(dict(delay=d,setting=m,A=x,B=y,C=z,interval_error=peak,overlap=err))
    change=0.
    for j,left,right in [(0,0,1),(1,0,2),(2,1,2)]:
        a,b=primary[left][2][j],primary[right][2][j]
        change+=length(a)+length(b)-2*overlap(a,b)
    assert abs(change-(1-min(1,d)/2))<1e-9
    # Different continuations with the same first piece must give identical early sets.
    err=0.
    for a in [0.,.25,.5,.8,1.]:
        for _ in range(25):
            u=rng.uniform(0,2*np.pi)
            two=[]
            for z in [0.,(1-a)*rng.random(),1-a]:
                ends,F,cells,dev,cross=run(d,a,z,u,rng.uniform(0,2*np.pi))
                err=max(dev,cross,err)
                active=[]
                for j in (0,1):
                    c=receive(j,d,a)
                    next(c)
                    active.append(c.send((0,ends[1],F[j,0])))
                two.append(active)
            assert two[0]==two[1]==two[2]
    A,B=primary[0][1][0],primary[1][1][0]
    norm=np.sqrt(np.sum(abs(A-B)**2*np.diff(primary[0][0])))
    assert abs(norm-.5*np.sqrt(min(d,1)))<1e-9
    control.append(dict(delay=d,total_change=change,norm=norm,sensitivity=change/(2*norm),
                        max_error=err))
save('earlypiece-data',data)
save('earlypiece-controls',control)
shape=[]
for d in [.25,1/64,1/4096]:
    rho=(1-d)*np.cos(np.pi*d)+np.sin(np.pi*d)/np.pi
    for n in [8,32,128,512,2048]:
        t=d+(np.arange(n)+.5)*(1-d)/n
        numeric=2*np.sin(np.pi*t)@np.sin(np.pi*(t-d))*(1-d)/n
        shape.append(dict(delay=d,N=n,exact=rho,overlap=numeric,absolute=abs(rho-numeric),
                       gram_min=1-rho))
save('earlypiece-shape',shape)
trials=[]
N=20000
d=1/64
ctx=rng.integers(3,size=N)
n=rng.choice(3,N,p=[.03,.96,.01])
for i,(j,k) in enumerate(pairs):
    ends,F,_cells,_,_=run(d,.25,*rows[i])
    P=abs(F)**2@np.diff(ends)
    def silent(q):
        t=1-.85*sum(P[h] for h in q)
        return .9999**len(q)*(.03+.96*t+.01*t*t)
    true=silent([j])+silent([k])-2*silent([j,k])
    local=n[ctx==i]
    h=rng.random((len(local),3))<.0001
    for photon in [0,1]:
        ix=np.flatnonzero((local>photon)&(rng.random(len(local))<.85))
        h[ix,rng.choice(3,size=len(ix),p=P)]=True
    hist=np.bincount(h@[4,2,1],minlength=8)
    trials.append(dict(setting=i,N=len(h),prediction=true,points=sum(h[:,j]^h[:,k]),
                       **{f'p{m:03b}':v for m,v in enumerate(hist)}))
save('earlypiece-trials',trials)
fig,(a,b)=figure('earlypiece','Can the lamp infer the missing share from the first part of the wave?')
for i,(label,c) in enumerate([('No tap',blue),('Tap on',orange)]):
    ends,F=launch(.25,.25,*rows[i])
    a.stairs(abs(F[0])**2,ends,color=c,label=label,baseline=0.)
a.axvline(.25,color=gray,ls=':',lw=1)
a.set(xlabel='Time in pulse durations',ylabel='Instantaneous power at A',ylim=(0,.76))
a.legend(fontsize=8)
for name,c in [('Rectangle',blue),('Sine',orange)]:
    ds=np.geomspace(1/4096,.65,100)
    rho=(1-ds) if name=='Rectangle' else (1-ds)*np.cos(np.pi*ds)+np.sin(np.pi*ds)/np.pi
    b.loglog(ds,(1+rho)/(2*np.sqrt(1-rho)),color=c,label=name)
b.set(xlabel='Relative delay in pulse durations',ylabel='Minimum sensitivity on repeated inputs')
b.legend(fontsize=8)
finish(fig,'earlypiece')
