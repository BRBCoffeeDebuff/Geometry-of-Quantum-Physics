"""65K. Apply two controlled integer shifts to a counter and trace it only at the end."""
from common import np, save, figure, finish, blue, orange, green, gray
from itertools import product
from collections import defaultdict, Counter
rng=np.random.default_rng(65011)
angles=[np.pi/2,np.arccos(4/(1+np.sqrt(33))),np.pi/4]
settings=[('bare',1.,0.),('subtract',1.,0.),('subtract',.25,0.),
          ('separate',1.,0.),('detuned',1.,0.),('hidden',.25,.75)]


def propagate(theta,n,mode,q,waste):
    # Work in integer ticks so boundary cells are assigned reproducibly.
    unit=400*n
    width=(8 if mode=='detuned' else 5)*unit//100
    step=np.zeros((2,4,2,2,2,2))
    balances=Counter()
    for ix in range(n):
        x=(2*ix+1)*unit//(20*n)
        heat=int(unit*waste)+x//2
        cols=defaultdict(lambda: np.zeros((2,2,2)))
        for j,k in product(range(2),repeat=2):
            total=unit*(1+j+k)+x
            before=total//width
            for h in range(2):
                if j==k and h!=j:
                    continue
                b=j+k-h
                amp=1. if j==k else (np.cos(theta) if h==k else np.sin(theta))
                escape=unit*(1+b)+x-int(q*unit)-heat
                assert escape>=0 and escape+heat+int(q*unit)+unit*h==total
                shift=h*unit//width
                visible=escape//width
                counter=before-shift
                tag=() if mode=='bare' else ((before,shift) if mode=='separate' else (counter,))
                D=(counter-visible)*width
                if mode!='bare':
                    balances[D/unit]+=1
                    if mode in ('subtract','separate'):
                        assert D-3*width<=int(q*unit)<=D+width
                for y in range(2):
                    cols[b,y,tag,visible][h,j,k]=(-1)**(k*y)*amp/np.sqrt(2)
        a=np.stack(list(cols.values())).reshape(-1,4)
        assert abs(a.T@a-np.eye(4)).max()<1.e-11
        for (b,y,_,_),z in cols.items():
            for sign,s in enumerate([1,-1]):
                K=(z[:,0,:]+s*z[:,1,:])/np.sqrt(2)
                step[sign,2*b+y]+=np.einsum('ik,jl->ijkl',K,K)/(2*n)
    return step,balances


def block(n,mode,q,waste):
    rho=np.diag([1.,0.])[None,...]
    for t in angles:
        maps,bs=propagate(t,n,mode,q,waste)
        rho=np.einsum('saijkl,nkl->nsaij',maps,rho).reshape(-1,2,2)
        assert abs(rho.sum(axis=0).trace()-1)<1.e-10
    keys=np.array(list(np.ndindex((2,4)*3)))
    signs=1-2*keys[:,::2]
    pairs=(1-2*(keys[:,3::2]%2))*signs[:,1:]*signs[:,:-1]
    prob=rho.trace(axis1=1,axis2=2)
    return rho,bs,prob@pairs,pairs.mean(axis=1)


data=[]
draws=[]
cells=[]
for n in (8,32,128,512):
    for mode,q,waste in settings:
        r,b,v,scores=block(n,mode,q,waste)
        if mode=='bare':
            base=r
        dist=abs(np.linalg.eigvalsh(r-base)).sum()/2
        if mode in ('subtract','hidden'):
            assert dist<1.e-9
        if mode=='separate':
            assert max(abs(v))<1.e-10
        if mode=='detuned':
            assert .001<dist<1.
        data.append(dict(cells=n,setting=mode,deposit=q,extra_heat=waste,
                         first=v[0],second=v[1],mean=v.mean(),with_memory=dist,
                         low_balance=min(b,default=''),high_balance=max(b,default='')))
        if n==512:
            for d in sorted(b):
                cells.append(dict(setting=mode,deposit=q,extra_heat=waste,
                                  displayed=d,paths=b[d],consistent_05=int(d-.15-1.e-10<=q<=d+.05+1.e-10)))
            samples=rng.choice(scores,20000,p=r.trace(axis1=1,axis2=2))
            # For each setting the entire support is on one side of .65.
            if b:
                assert min(b)>.65 or max(b)<.65
            hit=int(min(b)>.65) if b else None
            draws.append(dict(setting=mode,deposit=q,extra_heat=waste,blocks=len(samples),
                              contrast=samples.mean(),standard_error=samples.std(ddof=1)/np.sqrt(len(samples)),
                              hits=hit*len(samples) if b else '',phase_reject=int(samples.mean()<.38),
                              balance_reject=int(hit<.85) if b else ''))
save('balanceprobe-data',data)
save('balanceprobe-bins',cells)
save('balanceprobe-trials',draws)
fig,(a,b)=figure('balanceprobe','Reading one difference can protect a later comparison')
vals=[data[i]['mean'] for i in [-6,-5,-2,-3]]
a.bar(['No probe','One record','Off grid','Two records'],vals,color=[gray,blue,orange,orange])
a.axhline(.38,color=gray,linestyle='--',lw=1)
a.set(ylabel='Mean adjacent contrast',ylim=(0,.505))
for i,t in enumerate(vals):
    a.text(i,t+.01,f'{abs(t):.3f}',ha='center',fontsize=9)
for y,q,w,caption in [(2,1.,0.,'One unit'),(1,.25,0.,'Quarter'),(0,.25,.75,'Hidden heat')]:
    col=orange if w else blue
    for delta in [0,.05]:
        d=q+w+delta
        b.plot([d-.15,d+.05],[y+2*delta]*2,lw=4,c=col)
    b.plot(q,y+.05,'D',color=green,ms=6)
b.axvline(.65,color=gray,linestyle='--',lw=1)
b.set(yticks=[.05,1.05,2.05],yticklabels=['Hidden heat','Quarter','One unit'],
      xlabel='Inferred intervals and actual gain (diamond)',xlim=(0,1.2),ylim=(-.45,2.55))
finish(fig,'balanceprobe')
