"""Compare adding records with reading the sum. Frequencies in one fixed unit."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.signal import fftconvolve
beta=np.log(2.)
def source(low,d,w,m,ramp=False):
    n=int(round(d*m/w))
    assert n>m and abs(n*w/m-d)<1.e-10
    p=np.zeros(n+m)
    u=(np.arange(m)+.5)/m
    shape=(2*u if ramp else np.ones_like(u))/m
    p[:m]=low*shape
    p[-m:]=(1-low)*shape
    return p
def convolve(p,q):
    r=fftconvolve(p,q)
    assert min(r)>-1.e-12
    return np.maximum(r,0)/r.sum()
def rate(p,h,mode):
    x=h*np.arange(len(p))
    if mode=='ordinary':return p
    if mode=='square':w=p*p
    else:
        b=beta
        if mode=='copies':
            u=x-p@x
            b=(p@(u*u))/np.log(p@np.exp(u))
        w=p*np.exp(-b*x)
    return w/w.sum()
def check(p,q,h,mode):
    a,b=[rate(y,h,mode) for y in (p,q)]
    recorded=convolve(a,b)
    total=rate(convolve(p,q),h,mode)
    return recorded,total,.5*abs(total-recorded).sum()
def analytic(b,d,p=.7):return p/(p+(1-p)*np.exp(-b*d))
rows=[]
for w in (.0625,.125):
    for d in (.5,1.,2.):
        m=128;h=w/m
        p=source(.7,d,w,m)
        for mode in ('ordinary','tilt','square','copies'):
            one=rate(p,h,mode)[:m].sum()
            a,b,err=check(p,p,h,mode)
            q=source(.22,1.,w,m,True)
            mixed=check(p,q,h,mode)[2]
            if mode in ('ordinary','tilt'):
                assert max(abs(one-analytic(beta if mode=='tilt' else 0,d)),mixed,err)<1.e-8
            if mode=='copies':assert err<1.e-8
            rows.append(dict(width=w,d=d,rule=mode,one=one,low_recorded=a[:2*m-1].sum(),
                         low_grouped=b[:2*m-1].sum(),same_TV=err,mixed_TV=mixed))
save("balancebias-data",rows)
steps=[]
for m in (4,16,64,256,1024,4096):
    w=.125;h=w/m
    p=source(.7,1.,w,m)
    est=rate(p,h,'tilt')
    mean=(np.arange(m)+.5)@est[:m]*h/est[:m].sum()
    steps.append(dict(nodes=m,low=est[:m].sum(),mean_error=abs(mean-1/beta+w/np.expm1(beta*w)),
                      copies_mixed=check(p,source(.22,1.,w,m,True),h,'copies')[2]))
assert steps[-1]['mean_error']<1.e-8
save("balancebias-steps",steps)
curve=[dict(d=d,ordinary=.7,red=analytic(beta,d),blue=analytic(-beta,d)) for d in np.linspace(0,2.5,151)]
save("balancebias-series",curve)
fig,(A,B)=figure("balancebias","Independence permits a systematic preference for one color",size=(10.5,3.8))
for key,col,label in [('red',orange,'Lower favored'),('ordinary',gray,'Ordinary'),('blue',blue,'Higher favored')]:
    A.plot([r['d'] for r in curve],[r[key] for r in curve],color=col,label=label)
A.set(xlabel='Frequency separation',ylabel='Lower-band fraction',ylim=(.17,1.))
A.legend(fontsize=8)
subset=[r for r in rows if r['width']==.125 and r['d']==1]
for k,label,sgn,col in [('same_TV','Identical inputs',-1,blue),('mixed_TV','Different inputs',1,orange)]:
    B.bar(np.arange(4)+sgn*.17,[r[k] for r in subset],.33,label=label,color=col)
B.set_xticks(range(4),['Ordinary','Tilt','Square','Variable tilt'])
B.set(ylabel='Difference between sum distributions',ylim=(0,max(r["same_TV"] for r in subset)*1.35))
B.legend(fontsize=8)
finish(fig,'balancebias')
print(subset,steps[-1])
