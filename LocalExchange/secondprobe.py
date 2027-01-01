"""A mean-conjugating channel from orthonormal columns, tested in output Fock space."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.stats import binom
from math import sqrt,floor
name="secondprobe"


def columns(h,n):
    # Keys are (photon number, environmental flag). All flags are orthogonal.
    def lower(d):
        return {(k-1,f):sqrt(k)*x for (k,f),x in d.items() if k>0}
    def scaled(d,s):
        return {e:x*s for e,x in d.items()}
    m=floor(h)
    r={m:1-(h-m),m+1:h-m} if h>=6 else {0:1-h/17,17:h/17}
    t={j+2:2*(j+1)*w/((h+1)**2*(j+2)) for j,w in r.items() if w>0}
    d=2/(h+1)
    p={0:d-sum(t.values()),1:1-d,**t}
    x0={(k,("initial",k)):sqrt(w) for k,w in p.items()}
    x1=lower(x0)
    x2={(j,("initial",j+2)):sqrt(w) for j,w in r.items() if w>0}
    x3=scaled(lower(x2),sqrt(3)/h)
    x3[16,("extra",3)]=sqrt(1-3/h)
    out=[x0,x1,x2,x3]
    if h<6 and n>=5:
        x4=scaled(lower(x3),1/8)
        x4[20,("extra",4)]=sqrt(.75)
        out.append(x4)
    for j in range(len(out)-1,n-1):
        b=.5/out[j][4*(j+1),("extra",j)]
        out.append({(4*j+3,("extra",j)):b,(4*(j+2),("extra",j+1)):sqrt(1-b*b)})
    return out


def check(cols,dephase=False):
    # Build the annihilation operator on a basis containing every populated state
    # and every one-step lower image. No input ladder identity used for its action.
    def flag(i,f):
        return (i,f) if dephase else f
    support={(k,flag(i,f)) for i,d in enumerate(cols) for k,f in d}
    basis=sorted(support|{(k-1,f) for k,f in support if k},key=repr)
    row={e:j for j,e in enumerate(basis)}
    V=np.zeros((len(row),len(cols)))
    b=np.zeros((len(row),len(row)))
    for i,d in enumerate(cols):
        for (k,f),x in d.items():
            V[row[k,flag(i,f)],i]=x
    for k,f in support:
        if k:
            b[row[k-1,f],row[k,f]]=sqrt(k)
    return np.array([k for k,f in basis]),V,b


def test(h,cols,dephase=False):
    k,v,b=check(cols,dephase)
    n=len(cols)
    gain=v.T@b@v
    expected=np.diag(np.sqrt(np.arange(1,n)),-1)
    N=v.T@(k[:,None]*v)
    p=np.bincount(k,v[:,0]**2)
    alpha=1+0.5j
    ket=alpha**np.arange(n)/np.sqrt(np.cumprod([1.]+list(range(1,n))))
    f=v@ket/np.linalg.norm(ket)
    z=f.conj()@b@f
    row=dict(H=h,n=n,dephased=int(dephase),orthogonality=np.max(abs(v.T@v-np.eye(n))),
             gain_error=np.max(abs(gain-expected)),second_entry=gain[2,1],
             number_off_diagonal=np.max(abs(N-np.diag(N.diagonal()))),
             H0=N[0,0],H1=N[1,1],H2=N[2,2],H3=N[3,3] if n>3 else "",
             ratio_max=np.max(N.diagonal()/np.arange(1,n+1)),
             p0=p[0],p1=p[1],p2plus=p[2:].sum(),mean_real=z.real,mean_imag=z.imag,
             coherent_error=abs(z-alpha.conjugate()))
    return row,p


def counters(pgf):
    # Model from 83I, same balanced splitter and pair of threshold counters.
    none=.999**2*pgf(.2)
    single=2*(.999*pgf(.6)-none)
    double=1-none-single
    return dict(no_click=none,one_click=single,both=double,
                at_least_20_lower=binom.sf(19,512,max(0,double-.003)),
                at_least_20_upper=binom.sf(19,512,min(1,double+.003)))


rows,probes,control=[],[],[]
trials=[dict(law="Gaussian",**counters(lambda z:1/(2-z)))]
for h in [6,12,99,7.3,1000,3,3.1,4.5,5.999]:
    for n in [4,8,16,32,64]:
        row,p=test(h,columns(h,n))
        rows.append(row)
        assert max(row["orthogonality"],row["number_off_diagonal"],row["gain_error"])<1e-9
        assert row["ratio_max"]<=max(4,h/3)+1e-9
    assert row["coherent_error"]<1e-9
    assert abs(row["p1"]-(1-2/(1+h)))<1e-9
    probes.extend(dict(H=h,photons=k,prob=q,contribution=k*q) for k,q in enumerate(p) if q)
    trials.append(dict(law=f"H={h}",**counters(lambda z:p@z**np.arange(p.size))))
    control.append(test(h,columns(h,32),True)[0])
# A unitary passing only the first probe.
control.append(test("swap",[{(k,"same"):1.} for k in (1,0,2,3,4,5)])[0])
# A short test of a proposed way to avoid high output on the two-photon probe.
# A really rare n=M event with mass 4/(M*(M-1)) keeps H1=4, but H2 grows.
for m in [12,102,1002,10002]:
    u=4/(m-1)
    v=[{(0,0):sqrt(u*(1-1/m)),(1,1):sqrt(1-u),(m,m):sqrt(u/m)},
       {(0,1):sqrt(1-u),(m-1,m):sqrt(u)},
       {(m-2,m):sqrt(.5),(0,"fresh"):sqrt(.5)}]
    control.append(test("rare_"+str(m),v)[0])
# The original, underpowered fresh Fock level gives a wrong transition.
failed=columns(6,8)
failed=[{(k-(2*(f[1]+1) if f[0]=="extra" else 0),f):v for (k,f),v in x.items()} for x in failed]
control.append(test("half_level",failed)[0])
save(name+"-data",rows)
save(name+"-laws",probes)
save(name+"-control",control)
save(name+"-trials",trials)
# General robust bound from absolute transition errors and a vacuum mean interval.
robust=[]
for eps in (0,1e-5,1e-4,.001,.005,.01,.02):
    for h in (6,12,99):
        gap=max(0,(sqrt(2)-eps)/sqrt(1+h)-sqrt(3*eps))**2-eps
        robust.append(dict(H=h,max_first_and_second_error=eps,vacuum_mean_tolerance=eps,
                           ceiling=min(1,1-gap)))
save(name+"-robust",robust)
fig,(ax,ay)=figure(name,"Near certainty on vacuum has a price on a two-photon input",(10.6,4.15))
z=np.geomspace(3,1100,301)

ax.plot(z,2/(1+z),color=blue,label="Sharp bound for H ≥ 3")
ax.scatter([r['H'] for r in rows if r['n']==64],[1-r['p1'] for r in rows if r['n']==64],c=blue,zorder=5)
ax.scatter([3],[.75],marker="s",color=orange,label="Gaussian conjugator")
ax.set(xscale="log",yscale="log",xlabel="Mean output H on a two-photon input",
       ylabel="Chance of anything except one on vacuum",title="A second probe bounds the exceptions")
ax.legend(fontsize=9)
j=np.arange(3)
ay.bar(j-.18,[.5,.25,.25],.36,color=orange,label="Gaussian")
r=next(r for r in rows if r["H"]==99)
ay.bar(j+.18,[r["p0"],r["p1"],r["p2plus"]],.36,color=blue,label="H = 99")
ay.set(xticks=j,xticklabels=["None","One","Two or more"],ylabel="Probability",
       title="Both devices average one photon on vacuum")
ay.legend(loc="upper right",fontsize=9)
finish(fig,name)
