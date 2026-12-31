"""Can two filters acting within a starting space be read as fixed chances?"""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import permutations,product
from math import exp,sqrt,pi
rng=np.random.default_rng(68018)
eps=1e-9
eta=.96
bias=.005
gap=eta**6/8
N=5000
cut=gap/2
risk=exp(-N*(cut-2*bias)**2)
assert gap>.08 and risk<.001
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def dag(A):return A.conj().T
def power(A):return np.linalg.norm(A)**2
def proj(A):return A@dag(A)
def optics(u,s):
    # Complementary settings u and 1-u share B-C spectrum using 2 padding slots.
    e=np.eye(12)
    V=e[:,:4]
    B=[];C=[]
    for j,v in enumerate([u,1-u]):
        z=sqrt(v)*e[:,2*j]+sqrt(1-v)*e[:,2*j+1]
        B.append(sqrt(s)*e[:,2*j]+sqrt(1-s)*e[:,4+j])
        C.append(sqrt(s)*z+sqrt(1-s)*e[:,6+j])
    pad=([.5,.5] if u==1 else [1.,0.])
    for j,v in enumerate(pad):
        B.append(e[:,8+j])
        C.append(s*sqrt(v)*e[:,8+j]+sqrt(1-s*s*v)*e[:,10+j])
    return [V,np.stack(B,axis=1),np.stack(C,axis=1)]
def pair(F,G,n):
    # All output labels for an alternating run. Positive bit first in each split.
    W=F[None,:,:]/np.sqrt(F.shape[1])
    for i in range(n):
        Z=proj(G if i%2==0 else F)@W
        W=np.stack([Z,W-Z],axis=1).reshape(-1,*F.shape)
    dist=(abs(W)**2).sum((1,2))
    assert abs(dist.sum()-1)<eps
    return dist
def survive(o,word,rho=None):
    W=o[0]/np.sqrt(o[0].shape[1]) if rho is None else o[0]@rho
    for k in word:
        W=proj(o[0])@(proj(o[1 if k=='B' else 2])@W)
    return power(W)
def reduced(o):
    A,B,C=o
    return dag(A)@proj(B)@A,dag(A)@proj(C)@A
def audit(o):
    X,Y=reduced(o)
    t=power(X@X@Y-Y@X@X)/(2*len(X))
    d=survive(o,'BBC')-survive(o,'BCB')
    assert abs(d-t)<eps and -eps<=d<=1/8+eps
    return d
R=unit(12)
def rotate(o):return [R@v for v in o]
rows=[]
for s in [0.,.55,eta,1.]:
    U,V=optics(1.,s),rotate(optics(.5,s))
    for j,k in permutations(range(3),2):
        def singular(o):return np.linalg.svd(dag(o[j])@o[k],compute_uv=False)
        err=max(abs(singular(U)-singular(V)))
        assert err<eps
        for n in [2,4,6,8]:
            delta=max(abs(pair(U[j],U[k],n)-pair(V[j],V[k],n)))
            assert delta<eps
            rows.append(dict(eta=s,start=j,next=k,n=n,word_count=2**n,err=delta,spectrum=err))
save("thirdaxis-pairs",rows)
cases=[]
for n in range(1,5):
    for seq in product('BC',repeat=n):
        w=''.join(seq)
        a=survive(optics(1,eta),w)
        b=survive(optics(.5,eta),w)
        if n<=2:assert abs(a-b)<eps
        predicted=eta**(2*n)*(.25 if len(set(w))>1 else .5)
        switches=sum(x!=y for x,y in zip(w,w[1:]))
        expected=.5*eta**(2*n)*2**(-switches)
        assert abs(predicted-a)<eps and abs(expected-b)<eps
        cases.append(dict(word=w,fixed=a,mixed=b,scalar=predicted,switch_model=expected))
save("thirdaxis-data",cases)
controls=[]
for u,s in [(1.,eta),(.5,eta),(.35,eta),(.5,1.),(.5,.55),(.5,0.)]:
    o=optics(u,s)
    d=audit(o)
    assert abs(d-audit(rotate(o)))<eps and abs(d-s**6*u*(1-u)/2)<eps
    # A source entirely on the other B axes.
    a=np.eye(4)[:,1:2]
    dark=survive(o,'BBC',a)-survive(o,'BCB',a)
    controls.append(dict(u=u,eta=s,bbc=survive(o,'BBC'),bcb=survive(o,'BCB'),
                       gap=d,dark=dark,commuted=audit([o[0],o[2],o[1]])))
for _ in range(700):
    o=[unit(12)[:,:4] for i in range(3)]
    audit(o)
save("thirdaxis-controls",controls)
mesh=[]
for m in [9,35,141,512]:
    g=np.arange(m+1)*pi/(2*m)
    best=max(audit(optics(float(np.cos(z)**2),eta)) for z in g)
    assert best<=gap+eps
    mesh.append(dict(intervals=m,max_gap=best,error=gap-best))
save("thirdaxis-grid",mesh)
trials=[]
for name,p,q in [('fixed',2*gap,2*gap),('reordered',2*gap,gap),
                ('adverse fixed',2*gap+bias,2*gap-bias),
                ('adverse reordered',2*gap-bias,gap+bias),
                ('unbalanced loss',2*gap,gap),('swapped',gap,2*gap)]:
    L=20000
    m=rng.binomial(N,p,L)/N-rng.binomial(N,q,L)/N
    se=sqrt((p*(1-p)+q*(1-q))/(N*L))
    assert abs(m.mean()-(p-q))<5*se+eps
    trials.append(dict(case=name,blocks=L,N_each=N,expected=p-q,sim=m.mean(),se=se,
                    reject=(m>cut).sum(),threshold=cut,risk=risk))
save('thirdaxis-trials',trials)
fig,(ax,bx)=figure("thirdaxis","All pairs agree. A third visit separates the filters.",(10.3,3.85))
seq=['B','C','BB','BC','CB','CC','BBC','BCB']
a=np.arange(len(seq))
for i,(u,c,tag) in enumerate([(1.,blue,"aligned and crossed"),(.5,orange,"both at 45 degrees")]):
    vals=[survive(optics(u,eta),w) for w in seq]
    ax.bar(a+(i-.5)*.36,vals,width=.36,color=c,label=tag)
ax.set_xticks(a,seq)
ax.set(ylabel="fraction reaching the end",xlabel="visits, each followed by a return to A",ylim=(0,.62))
ax.legend(fontsize=8)
for s,c in [(1.,blue),(eta,orange),(.8,green)]:
    p=np.cos(g)**2
    bx.plot(g*180/pi,s**6*p*(1-p)/2,color=c,label=f"coupling {s:g}")
bx.set(xlabel="relative internal angle (degrees)",ylabel="BBC minus BCB",ylim=(-.005,.17),xlim=(0,90))
bx.legend(fontsize=8,ncol=3,loc="upper center",columnspacing=.9,handlelength=1.4)
finish(fig,"thirdaxis")
