"""A launch-time guess and an energy-corrected score at the same receiver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm

name='phasedates'
rng=np.random.default_rng(76001)
n=8
w=np.arange(1,n+1)
t=2*np.pi*np.arange(n)/n
uniform=np.ones(n)/n
energy=np.tile(w,n)
output=np.repeat(np.arange(n),n)
def beams(times):
    return np.exp(-1j*w[:,None]*times)/np.sqrt(n)


basis=beams(t)
def make(delta,p=.8):
    # A clock state from a common amplitude and a regular simplex of deviations.
    x=np.ones((n,n))/np.sqrt(n)
    y=(np.eye(n)-1/n)/np.sqrt(1-1/n)
    clock=np.sqrt(1-delta)*x+np.sqrt(delta)*y
    target=np.einsum('ij,kj->ikj',clock,basis).reshape((n*n,n))*np.sqrt(p)
    A=target@basis.conj().T
    assert np.linalg.norm(A,2)<1.+1.e-10
    return A


def bound(z,h):
    z=np.clip(z,0.,1.)
    return np.where(z<h,1.,(np.sqrt(h*z)+np.sqrt((1-h)*(1-z)))**2)


def statistics(A,q,times,prob,mask):
    v=A@beams(times)
    rate=abs(v)**2
    p=rate.sum(axis=0)@prob
    correct=(rate*mask).sum(axis=0)@prob
    aligned=np.exp(1j*np.outer(q,times))*v
    score=np.linalg.norm(aligned@prob)**2
    h=(mask@prob).max()
    top=bound(score/p,h) if p>0 else 1.
    assert correct<=top*p+1.e-8
    return dict(p=p,correct=correct,score=score,h=h,conditional=correct/p if p>0 else 0.,
                match=score/p if p>0 else 0.,ceiling=float(top))


def mixture(A,q,times,prob,k):
    # Use the physical recombined superposition as a subnormalized input.
    i,j=np.indices((len(times),len(times))).reshape(2,-1)
    arm=beams(times)
    coef=prob[i]*prob[j]/k
    shift=np.outer(q,times[j]-times[i])
    mass=[]
    value=[]
    for phase in 2*np.pi*np.arange(k)/k:
        x=(arm[:,i]+np.exp(1j*phase)*arm[:,j])/2
        rate=abs(A@x)**2*coef[None,:]
        mass.append(rate.ravel())
        value.append((4*np.cos(phase-shift)).ravel())
    return np.concatenate(mass),np.concatenate(value)


mask=np.equal.outer(output,np.arange(n))
cases=[
    ('matched',make(0),energy,uniform),
    ('partial',make(.04),energy,uniform),
    ('clock',make(1-1/n),energy,uniform),
    ('alias',make(0),energy+n,uniform),
    ('wrong action',make(0),energy/1.4,uniform),
    ('variable loss',make(0,np.linspace(.05,.98,n)),energy,uniform),
    ('prior',make(.04),energy,np.arange(1,n+1)/36),
    ('blind',make(0,0.),energy,uniform)]
z=rng.normal(size=(n*n,n))+1j*rng.normal(size=(n*n,n))
cases.append(('complex hidden',np.linalg.qr(z)[0]*np.linspace(.2,.98,n),energy,uniform))
rows=[]
phase=[]
hist={}
for label,A,q,r in cases:
    info=statistics(A,q,t,r,mask)
    if label in ('matched','partial','clock'):
        assert abs(info['conditional']-info['ceiling'])<1.e-7
    rows.append(dict(case=label,**info))
    for k in [2,3,4,9]:
        mass,val=mixture(A,q,t,r,k)
        score=mass@val
        phase.append(dict(case=label,k=k,score=score,expected=info['score'],
                       error=abs(score-info['score']),click=mass.sum()))
        if k>=3:
            assert abs(score-info['score'])<1.e-9 and abs(mass.sum()-info['p']/2)<1.e-9
        if k==4 and label in ('matched','partial','clock','alias','variable loss'):
            vals,ix=np.unique(np.round(val,12),return_inverse=True)
            probs=np.bincount(ix,weights=mass)
            hist[label]=(info,np.r_[vals,0.],np.r_[probs,1-probs.sum()])
save(name+'-data',rows)
save(name+'-phase',phase)
grid=[]
for m in [32,128,512,2048]:
    # Midpoints. Each circular correct bin occupies exactly one eighth of the dates.
    dates=2*np.pi*(np.arange(m)+.5)/m
    diff=np.angle(np.exp(1j*(dates[None,:]-t[output,None])))
    hit=abs(diff)<np.pi/n
    for label,A,q,r in cases[:5]:
        z=statistics(A,q,dates,np.ones(m)/m,hit)
        assert abs(z['h']-1/n)<1.e-12
        grid.append(dict(case=label,m=m,**z))
save(name+'-windows',grid)
assert grid[-2]['match']<1.e-10
# A source register that also carries the date is retained even if inaccessible.
# Including its orthogonal tag kills all cross terms j != k.
tag=make(0)@basis
coupled=np.einsum('ij,kj->ikj',tag,np.eye(n)).reshape(n**3,n)
tag_score=np.linalg.norm((coupled*np.exp(1j*np.outer(np.repeat(energy,n),t)))@uniform)**2
assert abs(tag_score-.8/n)<1.e-10
# A timing measurement in the Fourier basis erases the spectral record.
v=tag.reshape(n,n,n)
erase=np.einsum('lk,ikj->ilj',basis.conj().T,v)
fake=np.mean(np.sum(abs(erase[:,np.arange(n),np.arange(n)])**2,axis=0))
assert abs(fake-.8)<1.e-9
N=2**17
rep=20000
eps=np.sqrt(np.log(3000)/(2*N))
bias=.002
trials=[]
for lab,key in [('matched','matched'),('partial','partial'),('clock','clock'),('alias','alias'),
                ('variable loss','variable loss'),('erased energy','matched')]:
    info,values,probs=hist[key]
    p=info['p']
    corr=info['correct'] if lab!='erased energy' else fake
    counts=rng.multinomial(N,[corr,max(0.,p-corr),1-p],size=rep)
    good=counts[:,0]/N
    success=counts[:,:2].sum(axis=1)/N
    power=rng.multinomial(N,probs,size=rep)@values/N
    for adversary in (0,-1 if lab=='erased energy' else 1):
        a=np.maximum(0,good+adversary*bias-eps-bias)
        b=np.minimum(1,success-adversary*bias+eps+bias)
        c=np.maximum(0,power+adversary*bias-8*eps-bias)
        up=b*bound(c/np.maximum(1.e-12,b),1/n)
        trials.append(dict(case=lab,shift=adversary,n=N,truth_correct=corr,ideal_score=info['score'],
                    mid_lower=np.median(a),mid_upper=np.median(up),
                    reject=sum(a>up),repeats=rep))
save(name+'-trials',trials)
fig,(left,right)=figure(name,'A more precise energy match leaves less room for a clock',(11.9,4.35))
z=np.linspace(0.,1.,2001)
left.plot(z,bound(z,1/n),lw=2,color=blue,label='Best allowed guess rate')
for j,col,s in [(0,green,'Energy only'),(1,orange,'Partial clock'),(2,gray,'Perfect clock')]:
    row=rows[j]
    left.scatter(row['match'],row['conditional'],color=col,s=45,zorder=4,label=s)
left.axhline(1/n,lw=1,ls=':',color=gray)
left.set(xlabel='Fraction of marked intensity aligned in phase',ylabel='Correct date among marks',
         title='Eight equally likely times',ylim=(0,1.07),xlim=(-.02,1.04))
left.legend(fontsize=8,loc='lower left')
offset=np.linspace(0,10,701)
right.plot(offset,np.abs(np.exp(1j*np.outer(offset,t))@uniform)**2,lw=2,color=orange,label='Eight dates')
right.plot(offset,np.sinc(offset)**2,lw=2,color=blue,ls='--',label='Continuous dates')
right.set(xlabel='Extra energy in the store (trial action = 1)',ylabel='Fraction aligned',
          title='A perfect score can be an alias',ylim=(-.04,1.2))
right.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,name)
