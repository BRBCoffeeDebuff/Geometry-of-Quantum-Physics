"""Three threshold receivers. Orbit integration and independent Haar trials."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from math import comb
from matplotlib.patches import Polygon
name='threeports'
rng=np.random.default_rng(78001)
def square(x):return np.maximum(0.,x)**2
def layer(b,t):
    # Integrate squared positive affine pieces in layer height z. Use split
    # trapezoid-endpoint formula for a quadratic, avoiding subtraction of cubes.
    t=np.asarray(t)
    if b==0.:
        return 3*(square(1-t)-2*square(1-2*t)+square(1-3*t))
    if b==1.:
        return 3*(square(2*t-1)-square(3*t-2))
    top=np.minimum(min(b,1-b),np.minimum(t,1-t))
    def moment(k):
        s=0.
        for i in range(k+1):
            for j in range(4-k):
                p=1+b-(k-i)*t-(i+j)
                q=p+top*(-3+k-i+2*(i+j))
                a=np.maximum(0.,p)
                c=np.maximum(0.,q)
                frac=np.where(np.minimum(p,q)<0.,np.maximum(a,c)/np.maximum(1e-32,abs(p-q)),1)
                s+=(-1)**(i+j)*comb(k,i)*comb(3-k,j)*frac*(a*a+a*c+c*c)*top/3
        return s
    return 3*(moment(1)-2*moment(2)+moment(3))/(b*(1-b))
def quadrature(b,t):
    # Direct uniform interlacing integral: eigenvalues h,l of leading 2 x 2
    # minor and first diagonal entry between them. Split lines, not orbit layers.
    assert 0<b<1
    r=1+b-t
    hcuts=sorted({b,1.,*[x for x in [t,2*t,2*t-b,r,r-b,r-t] if b<x<1]})
    total=0.
    for h1,h2 in zip(hcuts,hcuts[1:]):
        # The inner integral is piecewise quadratic in h, not linear.
        for xi in (-1/np.sqrt(3),1/np.sqrt(3)):
            h=(h1+h2)*.5+(h2-h1)*.5*xi
            ls=sorted({0.,b,*[x for x in [t,2*t-h,r-h] if 0<x<b]})
            for a,c in zip(ls,ls[1:]):
                l=(a+c)*.5
                if h+l<=r:
                    length=max(0.,min(h,t)-max(l,l+h-t))
                else:
                    length=2*max(0.,h-max(l,t,l+h-t))
                total+=.5*(h2-h1)*(c-a)*length
    return 2*total/(b*(1-b))
mesh=[]
for m in [40,80,160,320]:
    bs=np.linspace(0,1,m+1)
    ts=np.linspace(0,1,m+1)
    grid=np.array([layer(b,ts) for b in bs])
    i,j=np.unravel_index(np.argmax(grid),grid.shape)
    assert grid.min()>-1e-9 and grid.max()<=6/7+1e-9
    mesh.append(dict(steps=m,points=grid.size,largest=grid.max(),middle=bs[i],threshold=ts[j],
                     shortfall=6/7-grid.max()))
save(name+'-mesh',mesh)
bs=[0.,.1,.25,.5,.75,1.]
ts=np.linspace(0,1,201)
rows=[]
for b in bs:
    vals=layer(b,ts)
    for t,v in zip(ts,vals):
        rows.append(dict(middle=b,threshold=t,single=v))
save(name+'-data',rows)
assert abs(layer(0.,3/7)-6/7)<1e-12
check=[]
for b in [1.e-5,.071,.25,.49,.50,.72,.991,1-1.e-5]:
    ts2=np.r_[rng.random(60),b/2,b,(b+1)/3,.5,3/7]
    v=layer(b,ts2)
    independent=np.array([quadrature(b,t) for t in ts2])
    err=abs(v-independent)
    assert err.max()<1e-8
    check.append(dict(middle=b,thresholds=len(ts2),error=err.max(),largest=max(independent)))
save(name+'-checks',check)
# Random bases computed by complex QR. Do not sample a diagonal law.
def trials(m,n):
    z=rng.standard_normal((n,m,m))+1j*rng.standard_normal((n,m,m))
    Q,R=np.linalg.qr(z)
    return abs(Q)**2
cases=[(0,3/7),(0,.5),(1e-5,3/7),(.13,.47),(.38,.55),(.5,.5),(.92,.72),(1.,.8)]
counts=np.zeros((len(cases),4),int)
sample=[]
for block in range(64):
    v=trials(3,4096)
    for k,(b,t) in enumerate(cases):
        val=v[:,:,0]+b*v[:,:,1]
        counts[k]+=np.bincount((val>=t).sum(axis=1),minlength=4)
        if block in [0,7,63]:
            n=(block+1)*4096
            p=layer(b,t)
            blank,single,pair,three=counts[k]/n
            sample.append(dict(n=n,middle=b,threshold=t,blank=blank,single=single,two=pair,
                 three=three,target=p,stderr=np.sqrt(p*(1-p)/n)))
save(name+'-samples',sample)
tests=[]
for kind,vals,t in [
    ('two equal thresholds',2*trials(2,8192)[:,:,0],1.),
    ('different thresholds',np.ones((1,3)),[.99,1.01,1.01]),
    ('identical eigenvalues on cutoff',np.ones((1,3)),1.),
    ('blank',np.zeros((1,3)),1.)]:
    hits=(vals>=t).sum(axis=1)
    tests.append(dict(test=kind,trials=len(hits),single=np.mean(hits==1),all_lit=np.mean(hits==vals.shape[1])))
save(name+'-controls',tests)
p0=6/7+.015
N=1600
cut=int(binom.isf(.001,N,p0))+1
assert binom.sf(cut-1,N,p0)<=.001<binom.sf(cut-2,N,p0)
stats=[]
for case,p in [('ceiling',p0),('protected photon',.935),('reference only',.95),('best wave',6/7)]:
    draws=rng.binomial(N,p,100000)
    stats.append(dict(case=case,n=N,p=p,cut=cut,upper=binom.sf(cut-1,N,p),
                miss=binom.cdf(cut-1,N,p),sim_reject=(draws>=cut).mean()))
save(name+'-trials',stats)
fig,(a,b)=figure(name,'What happens when three identical counters share a wave?',(11.3,4.48))
P=np.array([[0,0],[1,0],[.5,np.sqrt(.75)]])
# Exact colored polygons: simplex clipped by each detection plane.
def clip(poly,i,high):
    out=[]
    for x,y in zip(poly,poly[1:]+poly[:1]):
        keep=lambda v:(v[i]>=3/7)==high
        if keep(x): out.append(x)
        if keep(x)!=keep(y):out.append(x+(3/7-x[i])/(y[i]-x[i])*(y-x))
    return out
for k in range(7):
    tri=list(np.eye(3))
    for i in range(3):
        tri=clip(tri,i,bool(k&(1<<i)))
    if not tri:continue
    a.add_patch(Polygon(np.array(tri)@P,facecolor=[gray,blue,orange][k.bit_count()],ec='white',lw=1.6))
for x,y,txt in [(.18,.067,'1'),(.82,.067,'1'),(.5,.620,'1'),(.5,.286,'0'),(.5,.036,'2'),(.281,.41,'2'),(.719,.41,'2')]:
    a.text(x,y,txt,ha='center',va='center',weight='bold',color='white',fontsize=10)
a.set_aspect('equal')
a.set(xlim=(-.04,1.04),ylim=(-.135,.924),title='One wave shape at the best threshold')
a.text(.5,-.076,'Number of marks for each division of the action',fontsize=9,ha='center')
a.axis('off')
for u,col,ls in [(0,blue,'-'),(.25,green,'-'),(.5,orange,'-'),(1,gray,'--')]:
    b.plot(ts,100*layer(u,ts),color=col,ls=ls,label=f'Middle level {u:g}')
b.scatter([3/7],[600/7],color=blue,zorder=3)
b.axhline(95,c=gray,ls=':',lw=1.2)
b.text(.97,96,'Photon at 95% efficiency',fontsize=8,ha='right',color=gray)
b.annotate('6 in 7',(3/7,600/7),xytext=(.53,81),fontsize=9,arrowprops=dict(arrowstyle='-',color=gray))
b.set(xlim=(0,1),ylim=(0,104),xlabel='Threshold between lowest and highest levels',
     ylabel='Exactly one mark (%)',title='Unresolved modes do not raise the peak')
b.legend(loc='upper left',bbox_to_anchor=(0,.90),fontsize=8)
finish(fig,name)
