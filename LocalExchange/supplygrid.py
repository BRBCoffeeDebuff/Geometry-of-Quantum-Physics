"""89I. Joint energy-conserving construction and independent optimization."""
from math import log, ceil
from common import np, save, figure, finish, blue, orange, green

name = "supplygrid"
pi = np.pi
data, blocks, profiles, budgets, trials = [], [], [], [], []
populations = dict(binary=np.ones(2)/2, triple=np.ones(3)/3,
                   uneven=np.array([.57,.21,.15,.07]))


def sine(n):
    return (2/(n+1))*np.sin(pi*np.arange(1,n+1)/(n+1))**2


def purity(p,q,hess=False):
    # A row fixes the difference between the battery and signal indices.
    n,d = len(q),len(p)
    k = np.arange(d)
    loc = np.arange(1-d,n)[:,None]+k
    w = (loc>=0)&(loc<n)
    z = q[loc.clip(0,n-1)]*p*w
    t = z.sum(axis=1)
    assert t.min()>0
    r = z/t[:,None]
    norm = np.sum(r*r,axis=1)
    g = np.bincount(loc[w],weights=((2*r-norm[:,None])*p)[w],minlength=n)
    if not hess:
        return t@norm
    tmp = 2*(np.eye(d)-r[:,None,:]-r[:,:,None]+norm[:,None,None])
    tmp *= np.outer(p,p)/t[:,None,None]
    a,b = np.broadcast_arrays(loc[:,None,:],loc[:,:,None])
    on = w[:,None,:]&w[:,:,None]
    h = np.zeros((n,n))
    np.add.at(h,(a[on],b[on]),tmp[on])
    return t@norm,g,h


def optimize(p,n,tol):
    q = sine(n)
    for it in range(100):
        v,g,h = purity(p,q,True)
        gap = v-min(g)
        if gap<tol:
            return q,v,max(0.,gap),it
        linear = np.zeros((n+1,n+1))
        linear[:n,:n],linear[:n,n],linear[n,:n] = h,1,1
        step = np.linalg.solve(linear,np.r_[-g,0.])[:-1]
        alpha = min(1.,.98/max(-step/q))
        while alpha>1.e-12:
            cand = q+alpha*step
            cand /= sum(cand)
            if purity(p,cand)<=v+.01*alpha*(g@step)+1e-15:
                break
            alpha *= .5
        q = cand
    raise RuntimeError((n,p,gap))


def joint(labels,c):
    # labels[i] = (input index k, occupied supply index j).
    d = 1+max(k for k,j in labels)
    k,j = np.array(labels).T
    hin,bin0 = d-1-k,d+j
    count = len(c)
    u = np.zeros((count,count),complex)
    hout = np.zeros(count)
    bout = np.zeros(count)
    for energy in np.unique(hin+bin0):
        take = np.flatnonzero(hin+bin0==energy)
        v,_ = np.linalg.qr(c[take,None],mode="complete")
        u[np.ix_(take,take)] = v.conj().T
        hout[take] = d-1+.5
        hout[take[0]] = d-1
        bout[take] = energy-hout[take]
    dt = (hout+bout)[:,None]-(hin+bin0)[None,:]
    assert np.max(abs(u*dt))==0 and min(bout)>=0
    assert np.linalg.norm(u.conj().T@u-np.eye(count))<1.e-10
    # Compare interference with two actual projective energy operations.
    theta = np.linspace(0,4*pi,193)
    first = (np.exp(-1j*np.outer(theta,hin))*c)@u.T
    other = np.exp(-1j*np.outer(theta,hout))*(u@c)
    vis = np.sum(other.conj()*first,axis=1)
    expected = np.exp(1j*np.outer(theta,k))@abs(c)**2
    err = max(abs(vis-expected))
    assert err<1.e-10
    half = np.mod(hout,1)>.25
    sequential = 0.
    for a in np.unique(hin):
        sequential += np.linalg.norm((u@(c*(hin==a)))[half])**2
    warning = np.zeros(len(theta))
    for j0 in np.unique(j):
        vec = c*(j==j0)
        f = (np.exp(-1j*np.outer(theta,hin))*vec)@u.T
        g = np.exp(-1j*np.outer(theta,hout))*(u@vec)
        warning += np.sum(abs(f-g)**2,axis=1)/4
    coherent = np.linalg.norm((u@c)[half])**2
    assert abs(warning[96]-sequential)<1.e-10 and coherent<1.e-20
    return sequential,coherent,warning[96],err


for case,p in populations.items():
    d = len(p)
    free = 1-p@p
    i = np.arange(d)
    asym = 4*pi*pi*np.sum(p**2*(i-p@i)**2)
    for n in (2,3,4,8,16,32,64,128):
        q,v,gap,it = optimize(p,n,1e-9)
        _,coarse,coarse_gap,_ = optimize(p,n,1e-6)
        assert gap<1.e-6 and abs(coarse-v)<1.e-6
        flat = np.full(n,1/n)
        rough = np.where(np.arange(n)%2==0,1.,.07)
        rough /= sum(rough)
        sn = sine(n)
        assert v<=min(purity(p,r) for r in (flat,rough,sn))+1.e-9
        data.append(dict(case=case,n=n,free=free,optimal=1-v,certificate_gap=gap,
                         iterations=it,coarse_gap=coarse_gap,refine=coarse-v,
                         flat=1-purity(p,flat),sine=1-purity(p,sn),
                         rough=1-purity(p,rough),scaled=(v-p@p)*n*n,
                         limit=asym))
        for index,mass in enumerate(q):
            profiles.append(dict(case=case,n=n,j=index,optimal=mass,sine=sn[index]))
        if n in (2,4,8):
            for lab,r in (("optimized",q),("uniform",flat),("sine",sn)):
                labels = [(k,j) for k in range(d) for j in range(n)]
                vec = np.kron(np.sqrt(p),np.sqrt(r))*np.exp(
                    1j*np.array([.13*k+.32*j for k,j in labels]))
                f,quiet,lost,err = joint(labels,vec)
                assert abs(f+purity(p,r)-1)<1.e-10
                blocks.append(dict(case=case,n=n,supply=lab,sequential=f,coherent=quiet,
                                   dephased=lost,partial=.83*quiet+.17*lost,scan_error=err))
                if case=="binary" and n==4:
                    for bias in (.0,.02):
                        budgets.append(dict(supply=lab,scrambled=lost,threshold=lost/2,bias=bias,
                                            launches=ceil(log(20)/(2*(lost/2-bias)**2))))
    # Correlated one-sector control, with individually stationary marginals.
    f,quiet,lost,err = joint([(k,k) for k in i],np.sqrt(p))
    assert abs(f-free)<1e-11
    blocks.append(dict(case=case,n=d,supply="correlated",sequential=f,coherent=quiet,
                       dephased=lost,partial=.83*quiet+.17*lost,scan_error=err))
    for n in (128,256,512,1024,2048,4096):
        q = sine(n)
        v = purity(p,q)
        if case=="binary":
            h = np.sum(2*q[:-1]*q[1:]/(q[:-1]+q[1:]))
            assert abs(2*(1-v)-h)<1e-11
        trials.append(dict(case=case,n=n,scaled=n*n*(v-p@p),limit=asym,
                           ratio=n*n*(v-p@p)/asym))
for key,tab in (("data",data),("blocks",blocks),("profiles",profiles),
                ("trials",trials),("budget",budgets)):
    save(name+"-"+key,tab)

fig,(a,b) = figure(name,"A supply with a stable phase can conceal half steps",(11.35,4.25))
sel = [r for r in data if r["case"]=="binary"]
for k,color,lab,style in (("optimal",blue,"Best profile","o-"),("flat",orange,"Uniform","s--"),
                          ("rough",green,"Alternating high and low","^-")):
    a.semilogx([r["n"] for r in sel],[r[k] for r in sel],style,base=2,color=color,label=lab)
a.axhline(.5,color=blue,ls=":",lw=1.2)
a.set(xlabel="Initially occupied supply levels",ylabel="Hidden half-step fraction",
      title="Two equally weighted input levels",ylim=(-.01,.54))
a.legend(loc="center right",fontsize=9)
for case,color,lab in (("binary",blue,"Two equal"),("triple",orange,"Three equal"),
                       ("uneven",green,"Four unequal")):
    rows = [z for z in data if z["case"]==case]
    b.semilogx([v["n"] for v in rows],[v["scaled"]/v["limit"] for v in rows],"o-",
               base=2,color=color,label=lab)
b.axhline(1,color=blue,ls=":",lw=1.2)
b.set(xlabel="Initially occupied supply levels",ylabel="Penalty divided by predicted large-size value",
      title="The penalty approaches an inverse square",ylim=(0,1.12))
for ax in (a,b):
    ax.set_xticks([2,4,8,16,32,64,128],labels=[2,4,8,16,32,64,128])
    ax.grid(alpha=.13)
b.legend(loc="lower right",fontsize=9)
finish(fig,name)
