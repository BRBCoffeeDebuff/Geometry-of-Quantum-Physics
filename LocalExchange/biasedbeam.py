"""Biased illumination controls for Note 68O."""
from common import np,save,figure,finish,blue,green,gray,orange
from math import sqrt,exp
rng=np.random.default_rng(68015)
eps=1e-9
weights=np.array([4,11,9,9])/33
def score(v):return weights@np.array([v[3],1-v[0],v[1],v[2]])
def charge(z):return 25*sqrt(max(0,z-1))/66
N=120000
cut=2/3+.012
sys=.002
alpha=exp(-2*N*(cut-2/3-charge(1.0001)-sys)**2)
miss=exp(-2*N*(2/3+.02-sys-cut)**2)
assert max(alpha,miss)<.001
def proj(v):return np.outer(v,v.conj())
def light(D,F):
    y=F@D@F
    return y/y.trace().real
def calc(P,Q,M,A,B):
    c=Q@A@Q
    return np.array([c.trace(),(M@A).trace(),(M@B).trace(),(P@c).trace()]).real
def wave(D,F):
    # Individual eigenmodes of the incident beam propagated without renormalizing.
    w,z=np.linalg.eigh(D)
    out=F@z
    return out*np.sqrt(np.maximum(0,w))
def power(W):return np.linalg.norm(W)**2
def independent(P,Q,M,D):
    a,b=wave(D,P),wave(D,Q)
    return np.array([power(Q@a)/power(a),power(M@a)/power(a),power(M@b)/power(b),
                     power(P@Q@a)/power(a)])
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def case(tag,P,Q,M,D):
    r=round(P.trace().real)
    R=unit(len(D))
    A=light(D,P)
    B=light(D,Q)
    x=calc(P,Q,M,A,B)
    assert max(abs(x-independent(P,Q,M,D)))<eps
    assert max(abs(x-independent(*(R@a@R.conj().T for a in [P,Q,M,D]))))<eps
    z=max(r*(L@L).trace().real for L in [A,B])
    assert score(x)<2/3+charge(z)+eps
    out=dict(case=tag,rank=r,prior_P=(P@D).trace().real,prior_Q=(Q@D).trace().real,
             prior_M=(M@D).trace().real,scaled=z,c=x[0],p=x[1],q=x[2],Y=x[3],score=score(x))
    return out,x
P=np.diag([1.,1,0]);Q=np.diag([1.,0,1])
M=np.eye(3)-proj(np.sqrt([.96,.02,.02]))
D=np.diag([1.,3,3])/7
target=np.array([.25,.745,.745,.25])
out,x=case('shared diagonal beam',P,Q,M,D)
assert max(abs(x-target))<eps
rows=[out,case('even illumination',P,Q,M,np.eye(3)/3)[0]]
# A pure input with known phase can also pass every check.
u=np.sqrt([1.,3,3])/sqrt(7)
v=P@u/np.linalg.norm(P@u)
w=Q@u/np.linalg.norm(Q@u)
g=(v+w)/np.linalg.norm(v+w)
h=np.cross(v,w)
h/=np.linalg.norm(h)
p=.255/.625
N0=np.eye(3)-proj(sqrt(p)*g+sqrt(1-p)*h)
out,x=case('one coherent wave',P,Q,N0,proj(u))
assert max(abs(x-target))<eps
rows.append(out)
# Six mutually exclusive source directions. The last can be dark.
r=np.array([.25,.745,.005,.745,.005,0.])
out,x=case('all commuting',np.diag([1.,1,1,0,0,0]),np.diag([1.,0,0,1,1,0]),
           np.diag([0.,1,0,1,0,1]),np.diag(r/r.sum()))
assert max(abs(x-target))<eps
rows.append(out)
save("biasedbeam-data",rows)
# Independent input jitters with arbitrary coherence and almost coincident lines.
checks=[]
for z in [1.0001,1.001,1.01,1.25]:
    largest=0.;shift=0.
    for _ in range(500):
        r=6
        def source(U):
            d=unit(r)
            v=U@d
            return (v*((1+sqrt(z-1)*np.tile([-1,1],r//2))/r))@v.conj().T
        X=np.eye(2*r)[:,:r]
        t=np.r_[0,1,1-1e-9,.5,rng.uniform(size=2)]
        W=np.vstack([np.diag(t),np.diag(np.sqrt(1-t*t))])
        L=X+W
        L/=np.linalg.norm(L,axis=0)
        if _%2:L=unit(2*r)[:,:r]
        R,S,T=[V@V.conj().T for V in (X,W,L)]
        A,B=source(X),source(W)
        assert abs(r*np.trace(A@A)-z)<eps
        a=score(calc(R,S,T,A,B))
        b=score(calc(R,S,T,R/r,S/r))
        largest=max(largest,a)
        shift=max(shift,abs(a-b))
        assert abs(a-b)<=charge(z)+eps and a<=2/3+charge(z)+eps
    checks.append(dict(scaled=z,max_seen=largest,max_shift=shift,allowance=charge(z),
                       ceiling=2/3+charge(z)))
save('biasedbeam-check',checks)
grid=[]
for m in [51,501,5001]:
    t=np.linspace(.15,.55,m)
    c=t
    p=.04*t+.98*(1-t)
    s=(4*c+11*(1-c)+18*p)/33
    highest=t[s>2/3].max()
    grid.append(dict(steps=m,max_weight_rejected=highest,score_at_point=s[t==highest][0]))
save("biasedbeam-grid",grid)
samples=[]
for tag,p in [("null ceiling+bias",2/3+charge(1.0001)+sys),("reset-bias",score(target)-sys),
              ("biased ideal",score(x))]:
    L=10000
    v=rng.binomial(N,p,L)/N
    se=sqrt(p*(1-p)/(N*L))
    assert abs(v.mean()-p)<5*se
    samples.append(dict(case=tag,N=N,blocks=L,mean=p,sim=v.mean(),se=se,cut=cut,
                   rejected=(v>cut).sum(),alpha=alpha,miss=miss))
save('biasedbeam-trials',samples)
fig,(ax,bx)=figure("biasedbeam","One beam can imitate the reset in all four readings",(9.8,3.7))
ax.plot(t,s,color=blue)
ax.scatter([.25,.5],[score(target),rows[1]["score"]],color=[orange,green],zorder=9)
ax.axhline(2/3,color=gray,ls="--",label="ideal equal-weight ceiling")
ax.set(xlabel="share in the common direction",ylabel="mean score")
ax.legend(fontsize=8)
d=np.linspace(0,.003,301)
bx.plot(1+d,2/3+25*np.sqrt(d)/66+sys,label="ideal upper bound with bias",color=blue)
bx.axhline(2/3+.02-sys,color=orange,label="reset with adverse bias")
bx.axvline(1.0001,color=gray,ls=":")
bx.ticklabel_format(style="plain",axis="x",useOffset=False)
bx.set(xlabel="rank times purity",ylabel="mean score")
bx.legend(fontsize=8,loc="lower right")
finish(fig,'biasedbeam')
