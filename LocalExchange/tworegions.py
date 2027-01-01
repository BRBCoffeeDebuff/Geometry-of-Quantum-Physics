"""Two fixed laboratories, a shared or independent gain and a classical label in a code."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import ndtr,rel_entr
from scipy.stats import binom
from math import comb
rng=np.random.default_rng(72014)
name='tworegions'
v=np.array([.05,1.95])
r=2*ndtr(-.5/np.sqrt(v+.04))
cut=r.mean()
def classify(n):
    k=int(np.floor(cut*n))
    err0=binom.sf(k,n,r[0])
    err1=binom.cdf(k,n,r[1])
    for p,a,I in [(r[0],err0,range(k+1,n+1)),(r[1],err1,range(k+1))]:
        b=sum(comb(n,j)*p**j*(1-p)**(n-j) for j in I)
        assert abs(a-b)<1.e-11
    same=err0*(1-err0)+err1*(1-err1)
    diff=err0*err1+(1-err0)*(1-err1)
    prod=(same+diff)/2
    assert abs(prod-2*(.5+.5*(err0-err1))*(.5-.5*(err0-err1)))<1.e-12
    near=.99*same+.01*diff
    def d(p,q):
        return rel_entr(p,q)+rel_entr(1-p,1-q)
    return dict(n=n,first_high=k+1,low=r[0],high=r[1],error0=err0,error1=err1,
                shared=same,product=prod,near=near,
                upper=min(1.,2*np.exp(-n*(r[1]-r[0])**2/2)),
                forward=d(same,prod),reverse=d(prod,same),near_reverse=d(prod,near))
rows=[classify(n) for n in [1,4,16,64,256]]
save(name+'-data',rows)

def lab(bit,n):
    signal=rng.normal(size=(len(bit),n))*np.sqrt(v[bit,None])
    noise=.2*rng.normal(size=signal.shape)
    return (abs(signal+noise)>.5).mean(axis=1)>cut
trials=[]
for n in (4,64):
    row=classify(n)
    for N in [500,5000]:
        for key,p in [('shared',0.),('product',.5),('near',.01)]:
            x=rng.integers(0,2,N)
            y=x^(rng.random(N)<p).astype(int)
            records=2*lab(x,n).astype(int)+lab(y,n).astype(int)
            counts=np.bincount(records,minlength=4)
            rate=(counts[1]+counts[2])/N
            truth=row[key]
            se=np.sqrt(truth*(1-truth)/N)
            assert abs(rate-truth)<5*se+2/N
            false=-2*N*(row['product']-.20-.03)**2
            miss=-2*N*(.20-.03-row['shared'])**2
            if N==5000 and n==64:
                assert row['product']>.23 and row['shared']<.17 and max(false,miss)<np.log(.001)
            trials.append(dict(n=n,batches=N,law=key,both0=counts[0],onlyB=counts[1],onlyA=counts[2],
                         both1=counts[3],predicted=truth,observed=rate,se=se,log_false_bound64=false,
                         log_miss_bound64=miss))
save(name+'-trials',trials)
# Redundant computational-basis label on two boundary qubits.
I=np.eye(2)
Z=np.diag([1.,-1.])
X=I[::-1]
W=np.eye(4)[:,[0,3]]
out=[]
for base,O in [('Z',Z),('X',X)]:
    for axis,U in [('A',np.kron(O,I)),('B',np.kron(I,O))]:
        err=np.linalg.norm(U@W-W@O,ord=2)
        assert (base=='Z' and err<1.e-12) or (base=='X' and abs(err-np.sqrt(2))<1.e-12)
        out.append(dict(operator=base,side=axis,operator_error=err,
                        compressed_norm=np.linalg.norm(W.T@U@W)))
save(name+'-code',out)
fig,(a,b)=figure(name,'Two regions reading a common label',(11.,4.15))
scan=[classify(k) for k in range(1,257)]
def plot(ax,key,label,color,log):
    fn=ax.loglog if log else ax.semilogx
    fn([s['n'] for s in scan],[s[key] for s in scan],color=color,label=label)
for key,lab,col in [('product','Independent',orange),('near','1% label mismatch',green),('shared','Shared',blue)]:
    plot(a,key,lab,col,True)
a.set(title='How often the estimates disagree',xlabel='Packets per region',ylabel='Probability')
a.legend(fontsize=8)
for key,lab,col in [('reverse','Product to shared',blue),('near_reverse','Product to 1% mismatch',green),
                    ('forward','Shared to product',orange)]:
    plot(b,key,lab,col,False)
b.set(title='Information in the disagreement event',xlabel='Packets per region',ylabel='Relative entropy in nats')
b.legend(fontsize=8)
finish(fig,name)
