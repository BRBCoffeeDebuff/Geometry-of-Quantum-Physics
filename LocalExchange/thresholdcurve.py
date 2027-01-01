"""Reconstruct the allowable flag curve by rank, then optimize two late weights."""
from math import sqrt,cos,sin,pi,log,ceil
import numpy.linalg as la
from scipy.optimize import brentq,root
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray

name="thresholdcurve"
idx=np.arange(3)
center=np.ones(3)/3
omega=np.exp(2j*pi/3)
theta=log(2)/sqrt(3)
rng=np.random.default_rng(83001)
peak=lambda x:np.max(abs(x))
dag=lambda x:x.conj().T
data,pairs,checks,trials=[],[],[],[]
axes=np.array([[-2,1,1],[0,1,-1]])/np.array([[sqrt(6)],[sqrt(2)]])


def G(v,z):
    A=np.diag(.5*(1-v)+0j)
    A[idx,(idx+1)%3]=z*v[(idx+2)%3]
    A[(idx+1)%3,idx]=A[idx,(idx+1)%3].conj()
    return A


def cols(A,d):
    e,U=la.eigh(A)
    assert e[-d]>0
    return np.sqrt(e[-d:,None])*dag(U)[-d:]


def level(e):
    return 3+8*(.25+2*(e**3).real)/(4*abs(e)**2-1)


def radius(e,direction):
    # Only use physical positivity to find the rank-two boundary.
    edge=np.min((-center[direction<0]/direction[direction<0]))
    return brentq(lambda r:la.eigvalsh(G(center+r*direction,e))[0],0.,edge,xtol=1.e-15)


def K(v,z):
    u=sum(v*np.roll(v,1))
    F=sum(1/v)
    beta=.25+2*(z**3).real
    return (F-9)/(16*beta)-(F+6-27/F-4/u)/8


def orientation(angle,e):
    d=np.array([cos(angle),sin(angle)])@axes
    l,r=radius(e,d),radius(e,-d)
    return center+l*d,center-r*d,r/(r+l)


def pair_gate(e,g,v1,v2,p):
    S=cols(3*G(center,e),3)
    T=cols(3*G(center,g/e),3)
    I=np.zeros((3,3),complex)
    norm=wrong=broken=gram=0.
    for c,v in [(p,v1),(1-p,v2)]:
        L=cols(3*c*G(v,e),2)
        A=L@la.inv(S)
        I+=dag(A)@A
        M=np.stack([np.kron(A@S[:,i],T[:,i]) for i in idx],axis=1)
        Y=np.zeros((3,3),complex)
        for i in idx:
            Y[i,(i+1)%3]=sqrt(1.5*c*v[i])
            Y[i,(i+2)%3]=Y[i,(i+1)%3]*2*g
        gram=max(gram,peak(dag(M)@M-dag(Y)@Y))
        Z=Y@la.pinv(M)
        norm=max(norm,peak(Z@dag(Z)-np.eye(3)))
        out=Z@M
        wrong+=la.norm(out.diagonal())**2/3
        # Mix two final answers coherently by 0.10 radians.
        a=.10
        rot=np.array([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1]])
        broken+=la.norm((rot@out).diagonal())**2/3
    return peak(I-np.eye(3)),gram,norm,wrong,broken


def read_opt(v,g):
    # Score equalities in two variables with no exchange symmetry imposed.
    H=G(v,g)
    def evaluate(u):
        q=np.r_[u,1-sum(u)]
        assert min(q)>0
        d=np.sqrt(q)
        e,U=la.eigh(H*d[:,None]*d[None,:])
        assert e.min()>0
        r=-np.sqrt(e)
        r[-1]*=-1
        amp=(U*r)@dag(U)/d
        score=amp.diagonal().real/d
        return score[:-1]-score[-1],la.norm(amp.diagonal())**2,peak(dag(amp)@amp-H)
    res=root(lambda u:evaluate(u)[0],v[:2],tol=1.e-12)
    s,val,err=evaluate(res.x)
    assert peak(s)<1.e-11 and err<1.e-10
    return val,peak(s),err


def case(label,e,g):
    F=level(e)
    small,large,p=orientation(0.,e)
    kmin,kmax=K(small,g),K(large,g)
    assert kmin<kmax
    for deg in range(0,180,2):
        va,vb,p=orientation(pi*deg/180,e)
        ce,ge,me,E,noise=pair_gate(e,g,va,vb,p)
        assert max(ce,ge,me,E)<1.e-9 and E<1.e-20
        kpair=p*K(va,g)+(1-p)*K(vb,g)
        assert kmin<kpair<kmax
        pairs.append(dict(setting=label,angle=deg,flag_probability=p,coefficient=kpair,
                          smallest=kmin,largest=kmax,completeness=ce,gram=ge,coisometry=me,
                          perfect=E,wrong_rotation=noise))
        for which,v in enumerate([va,vb]):
            r=abs(sum(1/v)-F)
            assert r<1.e-9 and kmin-1.e-10<=K(v,g)<=kmax+1.e-10
            a,b=axes@v
            low=np.linalg.eigvalsh(G(center+.93*(v-center),e))[0]
            high=np.linalg.eigvalsh(G(center+1.07*(v-center),e))[0]
            assert low>0>high
            data.append(dict(setting=label,angle=deg+180*which,a=v[0],b=v[1],c=v[2],X=a,Y=b,
                             reciprocal=F,residual=r,coefficient=K(v,g),
                             inward_eigenvalue=low,outward_eigenvalue=high))
            if deg in [0,14,30,46,60,84]:
                for x in [.001,.0001,.00001]:
                    z=g*sqrt(1+x)
                    assert min(la.eigvalsh(G(center,z/e)))>0
                    Q,s,ge=read_opt(v,z)
                    # Joint cost from the three Fourier probabilities.
                    r0=np.sort(np.sqrt((1+2*(z*omega**(-idx)).real)/3))
                    J=(r0[2]-r0[1]-r0[0])**2/3
                    checks.append(dict(setting=label,angle=deg+180*which,x=x,
                                       observed=(Q/J-1)/x,limit=K(v,g),
                                       difference=(Q/J-1)/x-K(v,g),score_residual=s,gram=ge))
    if label=="half":
        # A single prospective all-launch diagnostic of the last rotation.
        _,_,_,err,bad=pair_gate(e,g,*orientation(pi/6,e))
        assert abs(bad-sin(.1)**2/3)<1.e-12
        N=1
        while binom.sf(1,N,bad-.000020)<.99:
            N+=1
        for which,p in [("ideal",err+.000020),("misaligned",bad-.000020)]:
            observed=(rng.binomial(N,p,size=30000)>1).mean()
            trials.append(dict(setting=label,angle=30,model=which,seed=83001,launches=N,
                               adverse=p,reject_two=binom.sf(1,N,p),reps=30000,observed=observed))
        assert trials[0]["reject_two"]<.01
    rows=[r for r in pairs if r["setting"]==label]
    print(label,F,kmin,kmax,min(r["coefficient"] for r in rows),
          max(r["coefficient"] for r in rows),flush=True)


for label,f in [("half",.5),("quarter",.25),("late",.75)]:
    case(label,2**(-f)*np.exp(1j*f*theta),.5*np.exp(1j*theta))
case("real",.70,.5+0j)
case("shift",.65*np.exp(.07j),.5*np.exp(-.02j))
for x in [.001,.0001,.00001]:
    print(x,max(abs(r["difference"]) for r in checks if r["x"]==x and r["setting"]=="half"))
assert max(abs(r["difference"]) for r in checks if r["x"]==.00001 and r["setting"]=="half")<.001
for suffix,rows in [("-data",data),("-pairs",pairs),("-checks",checks),("-trials",trials)]:
    save(name+suffix,rows)

fig,(ax,bx)=figure(name,"Which early readings can still give a perfect answer?",(10.9,4.1))
rows=sorted((r for r in data if r["setting"]=="half"),key=lambda r:r["angle"])
xy=np.array([[r["X"],r["Y"]] for r in rows])
ax.plot(*np.vstack([xy,xy[0]]).T,color=blue,lw=2,label="Allowed weights")
ax.plot(*xy[[15,105]].T,color=orange,lw=2,label="A two-flag choice")
ax.scatter(*xy[[15,105]].T,s=30,color=orange,zorder=3)
tri=xy[[0,60,120,0]]
ax.plot(*tri.T,ls="--",color=green,lw=1.35,label="Best three flags")
ax.scatter(*tri.T,s=28,color=green,zorder=4)
ax.plot(0,0,"o",ms=4,color=gray)
ax.set_aspect("equal")
ax.set_xlim(-.19,.42)
ax.legend(loc="center right",fontsize=9)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("Plane of weights, equal shares at center")
bx.plot([r["angle"] for r in rows],[r["coefficient"] for r in rows],color=blue,lw=2,label="One flag contribution")
r=[r for r in pairs if r["setting"]=="half"]
bx.plot([q["angle"] for q in r]*1+[q["angle"]+180 for q in r],
        [q["coefficient"] for q in r]*2,color=orange,lw=2,label="Two flags, averaged")
bx.plot([0,120,240],[rows[0]["coefficient"]]*3,"o",color=green,label="Optimal flags")
bx.set_xlabel("Direction about the center (degrees)")
bx.set_ylabel("Leading relative error coefficient")
bx.set_xticks(np.arange(0,361,60))
bx.set_ylim(.046,.080)
bx.legend(fontsize=9,loc="lower center",ncol=1)
finish(fig,name)
