"""Compare complete adaptive binary records with a protected and a leaking register."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.linalg import block_diag
rng=np.random.default_rng(72013)
name='silentinputs'
I=np.eye(2)
e0,e1=I
W=np.vstack([np.kron(I,e0[:,None]),np.zeros((1,2))])
flag=np.eye(5)[:,-1]
P=W@W.T
def rotate(p):
    a,b=np.sqrt(1.-p),np.sqrt(p)
    return np.array([[a,-b],[b,a]])
def operations(p,q):
    U=block_diag(rotate(p),rotate(q),1.)
    # Hidden true rotation result t and recorded bit s. The silent flag always reports 0.
    paths=[]
    for t,s,w in ((0,0,1.),(1,0,.1),(1,1,.9)):
        reset=np.sqrt(w)*np.outer(e0,I[t])
        K=block_diag(np.kron(I,reset),float(t==0))@U
        paths.append((s,K))
    assert np.linalg.norm(sum(k.T@k for _,k in paths)-np.eye(5))<1.e-12
    return paths
def theoretical(label,leak):
    a=.9*.25
    b=.9*(.6 if leak and label else .1)
    c=.9*.8
    return np.array([(1-a)*(1-b),(1-a)*b,a*(1-c),a*c])
designs=[]
checks=[]
trials=[]
views=[]
for leak in (False,True):
    paths=[]
    for first,K in operations(.25,.25):
        for second,H in (operations(.8,.8) if first else operations(.1,.6 if leak else .1)):
            paths.append((2*first+second,H@K))
    effects=np.array([sum(A.T@A for k,A in paths if k==s) for s in range(4)])
    assert np.linalg.norm(effects.sum(axis=0)-np.eye(5))<1.e-10
    def rates(u):
        return np.array([(u.conj()@T@u).real for T in effects])
    assert np.max(abs(rates(flag)-[1,0,0,0]))<1.e-12
    expected=[theoretical(lab,leak) for lab in range(2)]
    stats=[rates(W@I[lab]) for lab in range(2)]
    views.append(stats)
    for label in (0,1):
        assert np.max(abs(stats[label]-expected[label]))<1.e-12
        for s,pr in enumerate(stats[label]):
            designs.append(dict(leak=int(leak),label=label,string=format(s,'02b'),
                                computed=pr,history=expected[label][s]))
    # A Bell pair between an untouched reference and the memory.
    bell=np.kron(I,W)@(np.array([1.,0.,0.,1.])/np.sqrt(2.))
    corr=0.
    for s in range(4):
        joint=sum(np.outer(t,t.conj()) for k,A in paths if k==s
                  for t in [np.kron(I,A)@bell])
        ref=joint.reshape(2,5,2,5).trace(axis1=1,axis2=3)
        assert np.linalg.norm(ref-.5*np.diag([p[s] for p in expected]))<1.e-12
        corr+=.5*np.linalg.svd(ref-np.trace(ref)*I/2,compute_uv=False).sum()
    worst=0.
    for (_,X),(_,Y) in product(paths,repeat=2):
        A=W.T@X.T@Y@W
        worst=max(worst,np.linalg.norm(A-.5*np.trace(A)*I))
    for theta in np.linspace(0.,2*np.pi,17):
        p=rates(W@np.array([1,np.exp(1j*theta)])/np.sqrt(2))
        assert np.max(abs(p-np.mean(expected,axis=0)))<1.e-10
    if leak:
        assert min(worst,corr)>.01
    else:
        assert max(worst,corr)<1.e-10
    checks.append(dict(leak=int(leak),product_defect=worst,reference_distance=corr,
                 total_variation=.5*sum(abs(stats[1]-stats[0])),flag00=rates(flag)[0]))
    for N in [500,5000]:
        out=[]
        for label in (0,1):
            # Generate each shot by two hidden Bernoulli turns and independent losses.
            p1=(rng.random(N)<.25)&(rng.random(N)<.9)
            b=np.where(p1,.8,.6 if leak and label else .1)
            p2=(rng.random(N)<b)&(rng.random(N)<.9)
            f=np.bincount(2*p1.astype(int)+p2,minlength=4)/N
            assert np.all(abs(f-expected[label])<5*np.sqrt(expected[label]*(1.-expected[label])/N)+2/N)
            out.append(f)
        gap=stats[1][1]-stats[0][1]
        risk=-N*((gap-.15-.04) if leak else (.15-.04))**2
        if N==5000:
            assert risk<np.log(.0005)
        trials.append(dict(leak=int(leak),n=N,prob0=out[0][1],prob1=out[1][1],
                   measured=out[1][1]-out[0][1],contrast=gap,log_risk=risk))
save(name+'-trials',trials)
save(name+'-checks',checks)
save(name+'-data',designs)
# Identical first effects are not enough. Swap the memory with the meter,
# with a deterministic first answer, then read the meter.
swap=np.eye(4)[[0,2,1,3]]
U=block_diag(swap,1.)
E=block_diag(np.kron(I,np.outer(e1,e1)),0.)
assert np.linalg.norm(W.T@U.T@U@W-I)<1.e-12
assert np.linalg.norm(W.T@E@W)<1.e-12
assert np.linalg.norm(W.T@U.T@E@U@W-np.diag([0.,1.]))<1.e-12
fig,axes=figure(name,'Reading the entire two-step record',(10.5,4.))
for j,ax in enumerate(axes):
    d=np.arange(4)
    for k,c in enumerate([blue,orange]):
        ax.bar(d+(2*k-1)*.18,views[j][k],width=.34,color=c,label='Input '+str(k))
    ax.set(title=['Only the meter is controlled','The second turn reads the memory'][j],
           xticks=d,xticklabels=['00','01','10','11'],xlabel='Recorded bits',ylabel='Probability',ylim=(0,.81))
    ax.legend(fontsize=8)
finish(fig,name)
