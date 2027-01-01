"""One qubit to disjoint sites. All local probabilities fixed in a specified basis."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(73012)
name='manyexits'
scan,checks,edge,bad,trial,power=[],[],[],[],[],[]
I=np.eye(2)
X,Y,Z=np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])
paulis=[X,Y,Z]
ops=np.array([np.kron(A,B) for A in paulis for B in paulis])
omega=I.ravel()/np.sqrt(2)
quat=np.column_stack([np.kron(I,A)@omega for A in [I,1j*X,1j*Y,1j*Z]])
def singlet(r):
    return (1+np.sqrt(np.clip(r,0,1)))**2/4
def corr(J):
    return np.einsum('iab,ba->i',ops,J).real.reshape(3,3)
def fit(C):
    s=np.linalg.svd(C,compute_uv=False)
    return (1+s[0]+s[1]+(-1 if np.linalg.det(C)>0 else 1)*s[2])/4
def best(J):
    return np.linalg.eigvalsh((quat.conj().T@J@quat).real)[-1]
def local(V,i,dim=None):
    n=int(round(np.log2(len(V))))
    shape=[2]*n if dim is None else dim
    x=V.T.reshape([2]+shape)
    z=np.moveaxis(x,i+1,1).reshape(2*shape[i],-1)/np.sqrt(2)
    return z@z.conj().T
def wave(w,phi):
    n=len(w)
    V=np.zeros((2**n,2),complex)
    V[0,0]=1
    for i,r in enumerate(w):
        V[2**(n-i-1),1]=np.sqrt(r)*np.exp(1j*phi[i])
    return V
def interval(x,i):
    y=np.minimum(x,1-x)
    a=1-2*np.delete(y,i).sum()
    # Normalize floating zero before a square root at the exact 1/2 boundary.
    return (0. if a<1e-14 else a),2*max(0.,y[i])
def inspect(V,tag,out,selected=None):
    n=int(round(np.log2(len(V))))
    assert np.linalg.norm(V.conj().T@V-I)<1e-9
    J=[local(V,j) for j in range(n)]
    x=np.array([np.trace(A[1::2,1::2]).real for A in J])
    assert np.minimum(x,1-x).sum()>=.5-1e-9
    for i,A in enumerate(J):
        if selected is not None and i!=selected:
            continue
        a,b=interval(x,i)
        F=fit(corr(A))
        err=abs(best(A)-F)
        assert err<1e-9 and F>=singlet(a)-1e-9 and F<=singlet(b)+1e-9,(i,x,F,a,b,err,selected,tag)
        out.append(dict(case=tag,n=n,site=i,total=np.minimum(x,1-x).sum(),
                        occupied=x[i],lower=singlet(a),upper=singlet(b),optimum=F,err=err))
    return x
def rotate_to_counts(w,x):
    V=wave(w,rng.uniform(-np.pi,np.pi,len(w)))
    A=np.eye(1)
    for r,p in zip(w,x):
        f=np.clip((p-r/2)/(1-r),0,1) if abs(1-r)>1e-12 else 0.
        c,s=np.sqrt(1-f),np.sqrt(f)
        A=np.kron(A,np.array([[c,-s],[s,c]]))
    return A@V
for n in range(2,7):
    for j in range(14):
        V=np.linalg.qr(rng.normal(size=(2**n,2))+1j*rng.normal(size=(2**n,2)))[0]
        inspect(V,'random',checks)
        w=rng.dirichlet(np.ones(n))
        V=wave(w,rng.normal(size=n))
        x=inspect(V,'minimum',checks)
        assert np.max(abs(x-w/2))<1e-9
    for e in (0.,1e-8,1e-5,.001,.01,.1,.5,1):
        V=wave(np.ones(n)/n,np.zeros(n))
        V[:,1]*=np.sqrt(1-e)
        V[-1,1]=np.sqrt(e)
        inspect(V,'all_occupied',edge)
        assert abs(edge[-1]['total']-(.5+e*(n-1)/2))<1e-9
for x in [np.array([.25,.15,.10]),np.array([.35,.18,.12]),
          np.array([.3,.7]),np.array([.11,.35,.85,.8]),np.array([.5,.5,.5]),
          np.array([0.,.5]),np.array([1.,.5,.25,.25,.9])]:
    cap=2*np.minimum(x,1-x)
    for i in range(len(x)):
        a,b=interval(x,i)
        for t in np.linspace(0.,1.,11):
            r=np.clip(a+t*(b-a),0.,1.)
            w=cap.copy()
            w[i]=0
            if w.sum()>0:
                w*=(1-r)/w.sum()
            w[i]=r
            V=rotate_to_counts(w,x)
            inp=inspect(V,'interval',scan,i)
            assert np.max(abs(inp-x))<1e-9 and abs(scan[-1]['optimum']-singlet(r))<1e-9
            scan[-1].update(target=' '.join(f'{j:.2f}' for j in x),fraction=t,share=r)
# Four local states. Decode A to Q,C in a Bell basis and leave B untouched.
decoder=np.column_stack([np.kron(P,I)@omega for P in [I,X,Y,Z]])
for x in (0.,.01,.10,.25,.50,.75):
    V=np.vstack([np.sqrt(p)*P for p,P in zip([1-x]+[x/3]*3,[I,X,Y,Z])])
    U=np.kron(decoder,I)@V
    J=local(U,0)
    score=(omega@J@omega).real
    assert abs(score-(np.sqrt(1-x)+np.sqrt(3*x))**2/4)<1e-9
    bad.append(dict(case='four_states',occupied=x,qubit_claim=singlet(2*min(x,1-x)),
                    achieved=score))
# A missing output can carry all the input. Declared two sites always look empty.
V=np.zeros((8,2))
V[:2]=I
assert abs(best(local(V,0))-.25)<1e-9
bad.append(dict(case='missed_qubit',occupied=0.,qubit_claim=1.,achieved=best(local(V,0))))
x=np.array([.25,.15,.10])
V=wave(2*x,[.37,-.83,.5])
J=local(V,0)
# Explicit environment copies the whole output string, then is discarded.
Vtag=np.zeros((64,2),complex)
Vtag[np.arange(8)*9]=V
K=local(Vtag,0)
assert abs(best(J)-singlet(.5))<1e-9 and abs(best(K)-.375)<1e-9
for case,A in [('wave',J),('tag',K)]:
    bad.append(dict(case=case,occupied=x[0],qubit_claim=singlet(.5),achieved=best(A)))
def radii(n):
    t=np.sqrt(np.log(24/.001)/(2*n))
    return .002+t,.004+2*t
def allowed(obs,b):
    y=.5-np.abs(.5-obs)
    upper=np.minimum(.5,y+b)
    return singlet(1-2*upper[1:].sum()),singlet(2*upper[0]),upper.sum()>=.5
for n in (5000,100000):
    obs=rng.binomial(n,x)/n
    px,pc=radii(n)
    lo,hi,ok=allowed(obs,px)
    assert np.all(abs(obs-x)<5*np.sqrt(x*(1-x)/n)+.0001)
    for tag,A in [('wave',J),('tag',K)]:
        p=(corr(A)+1)/2
        f=rng.binomial(n,p.clip(0,1))/n
        assert np.all(abs(f-p)<5*np.sqrt(p*(1-p)/n)+.0001)
        score=fit(2*f-1)
        rad=3*np.sqrt(3)*pc/4
        trial.append(dict(n=n,case=tag,x1=obs[0],x2=obs[1],x3=obs[2],lower=lo,upper=hi,
                 score=score,corr_low=max(.25,score-rad),corr_high=min(1.,score+rad),
                 reject=int(not ok or score+rad<lo or score-rad>hi),
                 **{f'c{i}{j}':2*f[i,j]-1 for i in range(3) for j in range(3)}))
for n in (500,1000,2000,5000,10000,20000,50000,100000):
    px,pc=radii(n)
    # A second simultaneous interval, coverage .999, around the true damaged circuit.
    lo,_,_=allowed(x,2*px)
    top=best(K)+2*pc*3*np.sqrt(3)/4
    power.append(dict(n=n,launches=12*n,lower=lo,tag_ceiling=top,
                      guaranteed_power=.999 if top<lo else 0.))
for k,r in [('data',scan),('checks',checks),('edge',edge),('controls',bad),
            ('trials',trial),('power',power)]:
    save(name+'-'+k,r)
fig,(ax,bx)=figure(name,'When do local counts determine the best recovery?',(10.8,4.3))
ex=np.linspace(0,.25,250)
lower=singlet(.5-2*ex)
upper=singlet(.5)+0*ex
ax.fill_between(ex,lower,upper,color=blue,alpha=.13)
ax.plot(ex,lower,color=blue,label='Lowest possible return')
ax.plot(ex,upper,color=green,label='Highest possible return')
ax.set(xlabel='Extra occupancy in the other two sites',ylabel='Best return from site one',ylim=(.2,.88))
ax.legend(loc='lower left',fontsize=9)
for i,r in enumerate(trial):
    bx.vlines(i-.09,r['lower'],r['upper'],color=blue,lw=6,label='From counts' if i==0 else '')
    c=orange if r['case']=='tag' else green
    bx.vlines(i+.09,r['corr_low'],r['corr_high'],color=c,lw=6)
    bx.scatter([i+.09],[r['score']],color='white',s=16,zorder=3)
bx.plot([],[],lw=5,color=green,label='Wave')
bx.plot([],[],lw=5,color=orange,label='Copied label')
bx.set_xticks(range(4),['Wave','Copy','Wave','Copy'])
bx.set(xlabel='5,000 each                         100,000 each',ylabel='Allowed optimal return',ylim=(.2,1.02))
bx.axvline(1.5,color=gray,lw=.7,alpha=.4)
bx.legend(fontsize=8,loc='upper center',ncols=3)
finish(fig,name)
