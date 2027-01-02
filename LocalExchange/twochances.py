"""91O. Three phase signals, two incompatible deadlines."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.linalg import polar
from scipy.optimize import minimize
from scipy.stats import beta
from itertools import permutations
name="twochances"
rng=np.random.default_rng(91015)
S=np.array([[1,1,1],[-1,1,1],[1,-1,1],[1,1,-1]],complex)/2
xbest=3-np.sqrt(2)
limit=(10-4*np.sqrt(2))/12


def circuit(x):
    y=2-2/(3-x)
    targets=np.array([[0,0,0],[x,0,0],[x,y,y],[4,4,4]])/4
    prev=np.zeros(3)
    memory=np.zeros((0,3))
    controls=[]
    for i,row in enumerate(S):
        a=np.vstack([memory,row])
        K=S[:i+1].conj().T@S[:i+1]-np.diag(targets[i])
        vals,vecs=np.linalg.eigh(K)
        assert vals[0]>-1.e-10
        use=vals>1e-10
        memory=np.sqrt(vals[use,None])*vecs[:,use].conj().T
        b=np.vstack([np.diag(np.sqrt(targets[i]-prev)),memory])
        assert a.shape[0]<=b.shape[0]
        a=np.pad(a,((0,b.shape[0]-a.shape[0]),(0,0)))
        U=polar(b@a.conj().T)[0]
        assert np.max(abs(U.conj().T@U-np.eye(U.shape[0])))<1e-8
        assert np.max(abs(U@a-b))<1e-8
        controls.append(U)
        prev=targets[i]
    return controls


def propagate(controls,s):
    mem=np.empty((0,3))
    c=[]
    w=[]
    for u,row in zip(controls,s):
        inp=np.vstack([mem,row])
        out=u@np.pad(inp,((0,len(u)-len(inp)),(0,0)))
        mem=out[3:]
        prob=abs(out[:3])**2/3
        c.append(np.trace(prob))
        w.append(np.sum(prob[~np.eye(3,dtype=bool)]))
    assert np.max(abs(sum(abs(s)**2)-1))<1e-8
    assert abs(sum(c)+sum(w)-1)<1e-8
    return np.cumsum(c),np.cumsum(w)


def solve(s,weight):
    # Find the pair of proportional prefixes. Only the remaining label
    # can be read early. Optimize the four probabilities independently.
    early=4*(s[:2].conj().T@s[:2])
    singled=np.argmin(abs(early).sum(axis=1))
    G=(4*s[:3].conj().T@s[:3]).real

    def margins(v):
        h=G-np.diag(v[:3])
        diag=h.diagonal()
        return np.r_[v[singled]-v[3],diag,
                     diag*np.roll(diag,1)-1,np.linalg.det(h)]

    coeff=np.array([1.,1.,1.,weight])/12
    opt=minimize(lambda v:-v@coeff,[.6,.6,.6,.5],jac=lambda v:-coeff,
                 method='SLSQP',constraints=dict(type='ineq',fun=margins),
                 bounds=[(0,3)]*3+[(0,2)],options=dict(ftol=1e-10,maxiter=500))
    if not opt.success: print(order,weight,opt,margins(opt.x))
    assert opt.success and min(margins(opt.x))>-1e-8
    return -opt.fun


rows=[]
for x in np.r_[np.linspace(1,2,101),xbest]:
    c,w=propagate(circuit(x),S)
    assert abs(12*c[1]-x)<1e-8 and max(w)<1e-8
    assert c[1]+c[2]<limit+1e-8
    rows.append(dict(x=x,C2=c[1],C3=c[2],sum23=c[1]+c[2],mean_bin=4-sum(c[:3]),
                     final=c[-1],wrong=w[-1]))
save(name+'-data',rows)
checks=[]
for order in permutations(range(4)):
    for weight in [0.,.25,1.,2.,3.,5.]:
        got=solve(S[list(order)],weight)
        x=min(2.,3-2/np.sqrt(1+weight))
        theory=((1+weight)*x+4-4/(3-x))/12
        assert abs(theory-got)<1e-8
        checks.append(dict(order=''.join(str(k+1) for k in order),weight=weight,
                           computed=got,expected=theory,residual=got-theory))
save(name+'-solver',checks)
U=circuit(xbest)
noise=[]
for phi in [0,1e-4,.001,.01,.05,.1,.25,.5,1.]:
    s=S.copy()
    s[1,2]*=np.exp(1j*phi)
    c,w=propagate(U,s)
    noise.append(dict(radians=phi,C2=c[1],C3=c[2],W3=w[2],final=c[3],final_wrong=w[3]))
save(name+'-noise',noise)

N=100000
radius=2*np.sqrt(np.log(400)/(2*N))
def ceiling(w):
    return (np.sqrt(limit)+np.sqrt(3*w))**2+2*w


def power(case,c2,c3,w3,eta):
    p=eta*np.array([c2,c3-c2,w3])
    trials=rng.multinomial(N,np.r_[p,1-sum(p)],size=20000)
    x,y,w=trials[:,:3].T
    u,indices=np.unique(w,return_inverse=True)
    upper=np.ones(len(u))
    ok=u<N
    upper[ok]=beta.ppf(.9975,u[ok]+1,N-u[ok])
    bound=ceiling(upper[indices]+.00001)+.002
    hit=(2*x+y)/N-radius-.002>bound
    return dict(case=case,efficiency=eta,C2=p[0],C3=sum(p[:2]),W3=p[2],
                N=N,mean_ceiling=np.mean(bound),power=hit.mean(),mc_se=hit.std()/np.sqrt(len(hit)))


powerrows=[]
for eta in [1,.98,.95,.9]:
    powerrows.append(power('extra_label',1/6,1/4,0,eta))
    for idx in [0,3,5]:
        r=noise[idx]
        powerrows.append(power('shift_'+str(r['radians']),r['C2'],r['C3'],r['W3'],eta))
save(name+'-power',powerrows)
fig,(ax,bx)=figure(name,'Reading the first label can cost two later answers',(10.7,4.0))
def draw(values,col,label,style):
    ax.step(np.arange(1,5),np.array(values)*100,where='post',color=col,label=label,ls=style)
    ax.scatter(range(1,5),np.array(values)*100,color=col,s=19)


for i,col,lab,style in [(0,blue,'Best by slot three','-'),(-1,green,'Shortest mean wait','--'),
                        (-2,orange,'Best by slot two',':')]:
    r=rows[i]
    draw([0,r['C2'],r['C3'],1],col,lab,style)
ax.set(xlabel='Slot just received',ylabel='Correct by this time (%)',xticks=range(1,5),ylim=(-4,105))
ax.legend(loc='upper left',fontsize=8)
cx=100*np.array([r['C2'] for r in rows])
cy=100*np.array([r['C3'] for r in rows])
bx.plot(cx[:-1],cy[:-1],color=blue)
bx.fill_between(cx[:-1],cx[:-1],cy[:-1],color=blue,alpha=.08)
bx.scatter(cx[-1],cy[-1],color=green,s=45,label='Best combined result')
bx.plot([10.5,16.5],100*limit-np.array([10.5,16.5]),'--',color=green,lw=1)
bx.scatter(100/6,25,marker='x',color=orange,s=65,label='Separate maxima')
bx.set(xlabel='Correct by slot two (%)',ylabel='Correct by slot three (%)',
       xlim=(8,17.3),ylim=(15,26))
bx.legend(fontsize=8,loc='lower left')
finish(fig,name)
