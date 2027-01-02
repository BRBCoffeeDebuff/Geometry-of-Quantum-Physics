"""Forward comparison of a marked local store with independent thermal replicas."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm

name='localcopy'
rng=np.random.default_rng(75024)
grid=np.arange(5)*.5
cases={
    'common':[(1,.9,[2]),(1.5,.6,[3])],
    'different':[(1,.9,[1]),(1.5,.6,[4])],
    'split':[(1,.9,[1,3]),(1.5,.6,[2,4])],
    'rare partner':[(1,.9,[2,3]),(1.5,.6,[3])],
    'missed color':[(1,.9,[2]),(1.5,0.,[4])],
    'third color':[(1,.9,[2]),(1.5,.6,[3]),(.5,.77,[1])],
    'coherent':[(1,.9,[1,3]),(1.5,.6,[2,4])],
    'mismatch':[(1,.9,[1]),(1.5,.6,[4])],
    'bypass':[(1,.9,[2]),(1.5,.6,[3])],
    'degenerate':[(1,.9,[2]),(1.5,.6,[3])],
    'degenerate split':[(1,.9,[1,3]),(1.5,.6,[2,4])]
}
def instrument(label,w,p,levels):
    # Complex change of common basis, including the ready vector.
    mult=2 if 'degenerate' in label else 1
    e=np.repeat(grid,mult)
    d=len(e)
    r=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    u=expm(.17*(r-r.conj().T))
    H=(u*e)@u.conj().T
    ready=u[:,0]
    # The marked vector lives on D x partner. Another tag denotes a miss.
    y=np.zeros((d,2),complex)
    for k,j in enumerate(levels):
        y[:,0 if label=='coherent' else k]+=np.exp(.98j*k)*u[:,j*mult]/np.sqrt(len(levels))
    blank=np.r_[1.,np.zeros(2*d)]
    z=np.r_[0.,y.ravel()]
    gen=np.outer(z,blank)-np.outer(blank,z.conj())
    out=expm(np.arcsin(np.sqrt(p))*gen)@blank
    V=out[1:].reshape(d,2)
    store=V@V.conj().T
    mark=np.trace(store).real
    assert abs(mark-p)<1.e-10
    S=np.eye(d*d).reshape(d,d,d,d).swapaxes(0,1).reshape(d*d,d*d)
    plus=(np.eye(d*d)+S)/2
    minus=(np.eye(d*d)-S)/2
    assert np.linalg.norm(S@S-np.eye(d*d))<1.e-10
    blanks=[]
    pairs=[]
    scale=w/grid[levels[0]] if label=='mismatch' else 1.
    for k in [1,2]:
        x=expm((-scale*k/w)*H)
        thermal=x/np.trace(x)
        blanks.append(np.vdot(ready,thermal@ready).real)
        pair=np.kron(store,thermal)
        pairs.append([np.einsum('ij,ji',P,pair).real for P in (plus,minus)])
    b1,b2=blanks
    rates=np.array([[mark*b1*b2,0.],np.array(pairs[0])*b2,np.array(pairs[1])*b1])
    means=rates[:,0]-rates[:,1]
    energy=grid[levels]
    # Independent spectral prediction, also the collision probability of energy microstates.
    a=np.mean(np.exp(-np.outer(np.arange(3),scale*energy/w)),axis=1)
    pred=p*b1*b2*a
    err=np.max(np.abs(means-pred))
    assert err<1.e-9
    raw=np.array([p,pairs[0][0]-pairs[0][1],pairs[1][0]-pairs[1][1]])
    true=energy/w
    if label=='bypass':  # Additional equally likely, untested store bit, energy .5.
        true=np.r_[true,true+.5/w]
    return rates,raw,dict(omega=w,mark=p,B1=b1,B2=b2,scale=scale,M0=means[0],
              M1=means[1],M2=means[2],true_mean=np.mean(true),true_second=np.mean(true**2),error=err)


rows=[]
per=[]
tables={}
for label,config in cases.items():
    data=[instrument(label,*c) for c in config]
    table=np.mean([x[0] for x in data],axis=0)
    tables[label]=table
    raw=np.mean([x[1] for x in data],axis=0)
    for x in data:
        per.append(dict(law=label,**x[2]))
    a,b,c=table[:,0]-table[:,1]
    probs=np.array([x[2]['mark'] for x in data])
    mean=np.average([x[2]['true_mean'] for x in data],weights=probs)
    var=np.average([x[2]['true_second'] for x in data],weights=probs)-mean**2
    score=c/a-(b/a)**2
    if label not in ('mismatch','bypass'):
        assert (abs(score)<1.e-10)==(abs(var)<1.e-10)
    else:
        assert abs(score)<1.e-10 and var>.01
    rows.append(dict(law=label,M0=a,M1=b,M2=c,action=-np.log(b/a),variance=score,
                     raw_error=raw[2]/raw[0]-(raw[1]/raw[0])**2,true_mean=mean,true_variance=var))
save(name+'-data',rows)
save(name+'-settings',per)
N=2**24
repeat=20000
def test(label,classic=False,adverse=0):
    rates=tables[label].copy()
    if classic:
        rates[:,0]-=rates[:,1]
        rates[:,1]=0
    rates[:,0]+=adverse*np.array([1,-1,1])*.0001
    size=np.array([1,1,1] if classic else [1,2,2])
    eps=size*np.sqrt(np.log(3000)/(2*N))+.0001
    obs=[]
    for plus,minus in rates:
        x=rng.multinomial(N,[plus,minus,1-plus-minus],size=repeat)
        obs.append((x[:,0]-x[:,1])/N)
    a,b,c=obs
    l0=np.maximum(0,a-eps[0])
    l2=np.maximum(0,c-eps[2])
    u1=np.maximum(0,b+eps[1])
    v=l0*l2-u1**2
    return dict(law=label,method='collision' if classic else 'exchange',adverse=adverse,
               launches=N,repeats=repeat,reject=sum(v>0),median_lower=np.median(v),
               allowance0=eps[0],allowance1=eps[1],allowance2=eps[2])


tests=[]
for lab in cases:
    for classic in (False,True):
        tests.append(test(lab,classic))
        if lab in ('common','different','split'):
            tests.append(test(lab,classic,1 if lab=='common' else -1))
save(name+'-trials',tests)
fig,(ax,bx)=figure(name,'Comparing the detector with a fresh copy at two temperatures',(11.8,4.35))
for k,col,ls,title in [(0,blue,'-','One common action'),(1,orange,'--','Different actions by color'),
                       (2,green,':','Same mean, varying amounts')]:
    z=rows[k]
    ax.plot([0,1,2],[1,z['M1']/z['M0'],z['M2']/z['M0']],marker='o',color=col,ls=ls,
            lw=2,label=title)
ax.set(yscale='log',xticks=[0,1,2],xlabel='Temperature setting index',ylabel='Relative score (log scale)',
       title='One action gives a straight line',ylim=(.115,2.9))
ax.legend(fontsize=8,loc='upper right')
labs=['different','split','rare partner','degenerate split']
for j,(method,col) in enumerate([('exchange',blue),('collision',green)]):
    power=[next(x['reject']/repeat for x in tests if x['law']==lab and x['method']==method
               and not x['adverse']) for lab in labs]
    bx.bar(np.arange(4)+.18*(2*j-1),power,width=.34,color=col,label=method.capitalize())
bx.set(xticks=np.arange(4),xticklabels=['Different\nby color','Equal\nmeans','One color\npartly split','Split, double\ndegeneracy'],
       ylim=(0,1.28),ylabel='Fraction rejected',title='Extra states can erase sensitivity')
bx.tick_params(axis='x',labelsize=9)
bx.legend(ncol=2,fontsize=8,loc='upper center')
finish(fig,name)
