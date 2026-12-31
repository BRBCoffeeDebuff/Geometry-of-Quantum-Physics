"""Test the difference between a matching histogram and a calibrated local meter."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import erf
from scipy.stats import binom
rng=np.random.default_rng(71001)
name='onemeter'
fig,(a,b)=figure(name,"A blind generator can pass the entire untagged histogram test",(10.8,4))
scales=np.array([.25,1.75])
p=erf(.5/np.sqrt(2*(scales+.25)))
rows=[]
tests=[]
for kind,col,j in [('coupled',blue,0),('blind',orange,1)]:
    blind=j==1
    w=(p.mean()-.01 if blind else p[1]+.01)
    risk=binom.cdf(1309,4000,w) if blind else binom.sf(1309,4000,w)
    assert risk<.001
    tests.append(dict(kind=kind,large_rate=p.mean() if blind else p[1],worst=w,threshold=1310,
                      n=4000,risk=risk))
    a.bar(np.arange(3)+.34*(j-.5),[p.mean(),p.mean() if blind else p[0],p.mean() if blind else p[1]],
          color=col,label=kind,width=.33)
    for i,V in enumerate(scales):
        pr=p.mean() if blind else p[i]
        target=1 if blind else V
        for n in (25000,200000):
            v=rng.choice(scales,n) if blind else V
            y=rng.normal(size=n)*np.sqrt(v)+.5*rng.normal(size=n)
            hit=np.mean(abs(y)<=.5)
            val=y*y-.25
            se=val.std(ddof=1)/np.sqrt(n)
            assert abs(hit-pr)<5*np.sqrt(pr*(1-pr)/n)
            assert abs(val.mean()-target)<5*se
            rows.append(dict(kind=kind,V=V,n=n,mean_corrected=val.mean(),expected=target,se=se,
                             hits=hit,prob=pr))
save(name+'-data',rows)
save(name+'-trials',tests)
a.set(xticks=[0,1,2],xticklabels=['untagged','small gain','large gain'],ylabel='Probability inside interval',
      title="A gain tag exposes the difference",ylim=(0,.65))
a.legend(ncol=2,loc='upper right')
rows=[]
for key,col in [('coupled',blue),('blind',orange)]:
    M=[4,16,64,256]
    err=[]
    for n in M:
        v=rng.choice(scales,(12000,1))
        u=v if key=='coupled' else rng.choice(scales,(len(v),n))
        y=np.sqrt(u)*rng.normal(size=(len(v),n))+.5*rng.normal(size=(len(v),n))
        e=((y*y).mean(axis=1)-.25-v[:,0])**2
        within=2*np.mean((scales+.25)**2)
        pred=within/n if key=='coupled' else scales.var()+(within+scales.var())/n
        se=e.std(ddof=1)/np.sqrt(len(e))
        assert abs(e.mean()-pred)<5*se
        rows.append(dict(kind=key,modes=n,batches=len(v),mse=e.mean(),se=se,pred=pred))
        err.append(e.mean())
    b.plot(M,err,'o-',label=key,color=col)
b.axhline(scales.var(),linestyle=':',color=gray)
b.set(xscale="log",yscale="log",xlabel="Modes per preparation",ylabel="Mean squared gain error",
      title="Averaging cannot recover a missing tag")
b.set_xticks(M,labels=M)
b.legend()
save(name+'-batches',rows)
finish(fig,name)
