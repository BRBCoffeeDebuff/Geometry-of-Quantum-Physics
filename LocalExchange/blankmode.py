"""General local effects. Sharp two-rate lower bound and a hidden-mode trap."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
name='blankmode'
rng=np.random.default_rng(73006)
alpha=.001/3
rows,checks,trial,tails,power=[],[],[],[],[]
def bound(a,p):
    return a*max(0.,p+a-1)
def haar(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def run(U,w,E,tag,table,detach=False):
    D=len(E)
    m=len(w)
    assert np.linalg.norm(U@U.conj().T-np.eye(D*m))<1e-9
    t,V=np.linalg.eigh(E)
    assert min(t)>-1e-10 and max(t)<=1+1e-10
    root=(V*np.sqrt(np.maximum(0,t)))@V.conj().T
    # First two inputs are the code, replace with the first mode.
    # Reference, output, retained memory and purifier.
    psi=U.reshape(D,m,D,m)[:,:,:2,:].transpose(2,0,1,3)*np.sqrt(w/2)
    M=psi.transpose(1,0,2,3).reshape(D,-1)
    G=M@M.conj().T
    p=np.trace(G@E).real
    a=G[0,0].real
    filtered=np.einsum('ab,rbmi->rami',root,psi)
    x=filtered.transpose(0,2,1,3).reshape(2*m,-1)
    post=x@x.conj().T
    # Alternate instrument: a measurement in the effect eigenbasis followed by
    # a fixed pure replacement. No information from it is given to the decoder.
    y=np.einsum('ab,rbmi->rami',np.sqrt(np.maximum(0,t))[:,None]*V.conj().T,psi)
    y=y.transpose(0,2,1,3).reshape(2*m,-1)
    diff=np.linalg.norm(post-y@y.conj().T)
    assert diff<1e-9 and abs(np.trace(post)-p)<1e-9
    if detach:
        post[:m,m:]=post[m:,:m]=0
    decode=np.kron(np.eye(2),U.conj().T[:,:m])
    out=(decode@post@decode.conj().T).reshape(2,D,m,2,D,m)
    z=np.einsum('abcdec->abde',out).reshape(2*D,2*D)
    bell=np.eye(2,D).ravel()/np.sqrt(2)
    F=(bell@z@bell).real
    # A direct calculation without reducing the retained system first.
    v=U.conj().T[:,:m].reshape(D,m,m)
    back=np.einsum('ijk,rbkl->rijbl',v,filtered)
    u=back[0,0]
    b=back[1,1]
    direct=((np.linalg.norm(u)**2+np.linalg.norm(b)**2) if detach
             else np.linalg.norm(u+b)**2)/2
    assert abs(F-direct)<1e-9
    exact=(G@E@G)[0,0].real
    if not detach:
        assert F>=exact-1e-9 and exact>=bound(a,p)-1e-9
    table.append(dict(case=tag,dout=D,memory=m,a=a,p=p,efficiency=E[0,0].real,
                      noncomm=np.linalg.norm(E@G-G@E),prediction=bound(a,p),
                      exact_overlap=exact,return_prob=F,return_error=abs(F-direct),
                      instrument_error=diff,detached=int(detach)))
    return F

def tight(a,p,detach=False):
    U=np.zeros((8,8))
    for i in range(2):
        U[i,4*i]=np.sqrt(a)
        U[6+i,4*i]=np.sqrt(1-a)
        U[i,4*(1-i)+1]=np.sqrt(1-a)
        U[6+i,4*(1-i)+1]=-np.sqrt(a)
        U[2+i,4*(1-i)+2]=1
        U[4+i,4*(1-i)+3]=1
    if p<=1-a and a<1:
        E=np.diag([0.,p/(1-a)])
    else:
        E=np.diag([(a+p-1)/a,1.])
    x=run(U,np.array([1.,0,0,0]),E,'tight',rows,detach)
    assert abs(x-bound(a,p)/(1+int(detach)))<1e-9

for a in np.linspace(0,1,21):
    for p in np.linspace(0,1,21):
        tight(a,p)
tight(.90,.93)
tight(.90,.93,True)
for d in (2,3,5):
    for m in (2,3,6):
        for j in range(8):
            V=haar(d)
            E=(V*rng.uniform(size=d))@V.conj().T
            w=np.ones(m) if j%2 else rng.uniform(size=m)
            run(haar(d*m),w/w.sum(),E,'random',checks)
# Identity detector on an unchanged signal. Efficiency 1 alone says nothing.
run(np.eye(4),np.array([1.,0]),np.eye(2),'unchanged',checks)
# Signal encoded in the first two input basis states. Output probe splits into
# visible and hidden bits. The visible bit is zero, hidden and memory store i.
U=np.eye(8)
U[:,[2,3]]=U[:,[3,2]]
run(U,np.array([1.,0]),np.eye(4),'hidden',checks)
# Countably many accepted directions, exact geometric tail of G at .1 mass.
for m in (1,2,4,8,16,32):
    a=.9
    e0=.92
    # tail G_j=.1*2^(-j), E_j=1-2^(-j), j>=1
    j=np.arange(1,m+1)
    observed=e0*a+.1*(2.**(-j)*(1-2.**(-j))).sum()
    remainder=.1*(2.**(-m)-4.**(-m)/3)
    p=observed+remainder
    assert abs(p-(a*e0+.1*2/3))<1e-12
    tails.append(dict(cap=m,partial=observed,remainder=remainder,p=p,limit=bound(a,p),
                      reference_return=a*a*e0))

def lo(k,n):
    return beta.ppf(alpha,k,n+1-k) if k>0 else 0.
def hi(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
for n in (5000,100000):
    c1=rng.binomial(n,.90)
    c2=rng.binomial(n,.93)
    al=max(0.,lo(c1,n)-.002)
    pl=max(0.,lo(c2,n)-.002)
    for z in (1.,.9,.75,0.):
        true=bound(.90,.93)*(1+z)/2
        observed=rng.binomial(n,true)
        for count,prob in [(c1,.90),(c2,.93),(observed,true)]:
            assert abs(count/n-prob)<5*np.sqrt(prob*(1-prob)/n)+.0001
        high=min(1,hi(observed,n)+.003)
        trial.append(dict(n=n,tag_overlap=z,mode=c1/n,accept=c2/n,a_low=al,p_low=pl,
                       prediction=bound(al,pl),joint=observed/n,true=true,
                       return_high=high,reject=int(high<bound(al,pl))))
        aa=int(binom.ppf(.0005,n,.898))
        pp=int(binom.ppf(.0005,n,.928))
        pred=bound(lo(aa,n)-.002,lo(pp,n)-.002)
        top=int(binom.ppf(alpha,n,pred-.003))-1
        assert hi(top,n)+.003<pred
        power.append(dict(n=n,tag_overlap=z,mode_min=aa,accept_min=pp,pred=pred,
                         return_max=top,lower_power=.999*binom.cdf(top,n,true+.003)))
for tag,table in [('data',rows),('controls',checks),('tail',tails),('power',power),('trials',trial)]:
    save(name+'-'+tag,table)
fig,(ax,bx)=figure(name,'How often is the output really in one known state?',(10.8,4.12))
x=np.linspace(0,1,401)
for p,c in [(1,green),(.93,blue),(.6,orange)]:
    ax.plot(x,x*np.maximum(0,x+p-1),label=f'Acceptance {p:.0%}',color=c,lw=2)
ax.scatter([.9],[.747],color=blue,zorder=3)
ax.set_xlabel('Occupation of the fresh replacement mode')
ax.set_ylabel('Minimum joint Bell return')
ax.legend(loc='upper left',fontsize=9)
base=[u for u in trial if u['n']==100000]
bx.bar(np.arange(4),[u['joint'] for u in base],.53,color=[blue,gray,gray,orange])
bx.axhline(base[0]['prediction'],color=green,ls='--',label='Calibrated minimum')
bx.axhline(.93/2,color=orange,ls=':',label='Classical limit at 93%')
bx.set_xticks(np.arange(4),['None','0.90','0.75','Perfect'])
bx.set_xlabel('Escaped copy (middle values are tag overlaps)')
bx.set_ylabel('Joint Bell return per launch')
bx.set_ylim(0,1)
bx.legend(loc='upper right',fontsize=9)
finish(fig,name)
