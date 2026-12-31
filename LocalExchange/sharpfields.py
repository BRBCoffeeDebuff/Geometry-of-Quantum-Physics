"""Distance from the four-particle polynomial sector and a bounded mode average."""
from common import np,save,figure,finish,blue,orange,green,gray
from decimal import Decimal as D, localcontext

name="sharpfields"
rng=np.random.default_rng(70025)

def gap(power,degree):
    # Eliminate the normalized Gram system for the projection.
    m=degree+1
    kernel=lambda i,j:(-D(power)*(i-j)**2/2).exp()
    M=[[kernel(i,j) for j in range(m+1)] for i in range(m+1)]
    for j in range(m,0,-1):
        for i in range(j):
            c=M[i][j]/M[j][j]
            for r in range(j):
                M[i][r]-=c*M[j][r]
    ratio=D(1)
    for k in range(1,m+1):
        ratio*=1-(-D(power)*k).exp()
    assert abs(M[0][0]-ratio)<D('1e-90')
    return float(ratio)

v=np.array([.25,1.75])
rows=[]
fig,(a,b)=figure(name,"Sharp local measurements place a density test on the scale law",(10.6,4))
with localcontext() as ctx:
    ctx.prec=130
    for d in range(12):
        design=v[:,None]**(2+np.arange(min(d,1)+1))
        fit=design@np.linalg.lstsq(design,v,rcond=None)[0]
        err=np.sum((fit-v)**2)/(v@v)
        if d:
            assert err<1e-9
        rows.append(dict(degree=d,two_atoms=err,logvar4=gap(4,d),logvar1=gap(1,d)))
        assert rows[-1]['logvar4']>.98
save(name+"-data",rows)
for k,col,label in [('two_atoms',blue,'two gains'),('logvar1',green,'log variance 1'),('logvar4',orange,'log variance 4')]:
    a.plot(range(12),[r[k] for r in rows],color=col,label=label,marker='.')
a.set(xlabel="Degree allowed in p",ylabel="Relative squared residual",title="Approximating v by v² p(v)",ylim=(-.06,1.06))
a.legend(loc='center right',bbox_to_anchor=(.98,.72),fontsize=9)
rows=[]
for V,col in zip(v,[blue,orange]):
    mu=np.exp(-V)
    var=(1+np.exp(-4*V))/2-mu**2
    for n in (32,512):
        batches=np.concatenate([np.cos(np.sqrt(2*V)*rng.normal(size=(500,n))).mean(axis=1)
                                for _ in range(40)])
        mean=batches.mean()
        dev=(batches-mu)**2
        se=dev.std(ddof=1)/np.sqrt(len(batches))
        risk=np.exp(-n*(abs(mu-.47)-.01)**2/2)
        assert abs(dev.mean()-var/n)<5*se
        assert abs(mean-mu)<5*np.sqrt(var/n/len(batches))
        if n==512:
            assert risk<.001
            b.hist(batches,bins=40,color=col,alpha=.85,label=f"V = {V}")
        errors=np.count_nonzero((batches>.47)!=(V<1))
        rows.append(dict(V=V,modes=n,batches=len(batches),mean=mean,exact=mu,
                         mse=dev.mean(),exact_mse=var/n,mse_se=se,errors=errors,risk_bound=risk))
b.axvline(.47,color=gray,ls=':')
b.set(xlabel="Mean cosine over 512 modes",ylabel="Batches",title="Estimating a shared scale")
b.legend(loc="upper center")
save(name+"-trials",rows)
finish(fig,name)
