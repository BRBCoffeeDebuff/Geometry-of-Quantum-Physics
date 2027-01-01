"""Probabilistic receivers on three optical paths. No threshold solver imported."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.special import logsumexp
from scipy.optimize import isotonic_regression
from fractions import Fraction as F
name='softlamp'
rng=np.random.default_rng(78006)
cert=[]
for label,a,b,c,target in [
    ('r=t',F(153,7),-18,F(26,7),F(1,119)),
    ('r=1/2',F(15),-12,F(17,7),F(1,35)),
    ('t=3c/4',F(473,21),F(-142,7),F(32,7),F(13,3311))]:
    low=c-b*b/(4*a)
    assert low==target>0
    cert.append(dict(boundary=label,a=str(a),b=str(b),c=str(c),minimizer=str(-b/(2*a)),minimum=str(low)))
save(name+'-cert',cert)
t=3/7
cases=[
 ('hard',[t],lambda x: (x>=t).astype(float)),
 ('narrow',[t-.004,t+.004],lambda x:np.clip(.5+(x-t)/.008,0,1)),
 ('ramp',[.28,.56],lambda x:np.clip((x-.28)/.28,0,1)),
 ('steps',[.09,.36,.475,.72],lambda x: np.select([x<.09,x<.36,x<.475,x<.72],[0.,.04,.42,.9],1.)),
 ('dark',[t],lambda x:.015+.96*(x>=t)),
 ('constant',[],lambda x: np.full_like(x,1/3)),
 ('almost flat',[.15,.31,.54],lambda x:np.select([x<.15,x<.31,x<.54],[.05,.332,.334],1.))]
def stats(p):
    q=1-p
    blank=q.prod(axis=-1)
    one=(p*np.roll(q,1,axis=-1)*np.roll(q,-1,axis=-1)).sum(axis=-1)
    return np.stack([blank,one,1-blank-one],axis=-1)

# Integrate over a clipped simplex. Split where either integration limit
# meets a knot of the piecewise affine response, then use Gauss polynomials.
def integrate(r,knots,f,order):
    c=1-r
    b=[0.,c]+[k for k in knots if 0<k<c]
    u,w=np.polynomial.legendre.leggauss(order)
    def quadrature(edges):
        e=np.unique(edges)
        for l,a in zip(e,e[1:]):
            for node,weight in zip(u,w):
                yield (l+a+(a-l)*node)/2,weight*(a-l)/2
    xyz=[]
    weights=[]
    for x,wx in quadrature(b+[1-i-j for i in b for j in b if 0<1-i-j<c]):
        s=1-x
        start,end=max(0.,s-c),min(c,s)
        for y,wy in quadrature([start,end]+[k for k in b+[s-j for j in b] if start<k<end]):
            xyz.append([x,y,s-y])
            weights.append(wx*wy)
    return np.array(weights)@stats(f(np.array(xyz)))*2/(1-3*r*r)
ref={}
rows=[]
for r in [0.,.15,.35,.39,.4,7/17,.45,.49,.5]:
    for label,knots,f in cases:
        p=integrate(r,knots,f,4)
        dif=max(abs(p-integrate(r,knots,f,7)))
        assert dif<1e-8 and abs(p.sum()-1)<1e-8
        ref[r,label]=p[1]
        rows.append(dict(r=r,curve=label,blank=p[0],sole=p[1],multiple=p[2],order_difference=dif))
assert abs(ref[0.,'hard']-6/7)<1e-8
save(name+'-data',rows)

# Independent area approximation by cell centroids on the full simplex.
mesh=[]
for m in [20,50,100,250,500,1000]:
    i,j=np.triu_indices(m)
    k=j<m-1
    x=np.r_[i+1/3,i[k]+2/3]/m
    y=np.r_[j-i+1/3,j[k]-i[k]+2/3]/m
    xyz=np.array([x,y,1-x-y]).T
    for r in [0.,.4,.5]:
        W=xyz[xyz.max(axis=1)<=1-r+1e-14]
        for label,_,f in cases[:3]:
            est=stats(f(W))[:,1].mean()
            mesh.append(dict(mesh=m,r=r,curve=label,retained=len(W),estimate=est,
                      expected=ref[r,label],error=est-ref[r,label]))
save(name+'-mesh',mesh)

# For an arbitrary staircase response integrate the cubic exactly by box cuts.
# Then perform projected ascent over monotone bin heights from several starts.
def boxes(r,bins):
    e=np.linspace(0,1-r,bins+1)
    area=np.maximum(1-e[:,None,None]-e[None,:,None]-e[None,None,:],0.)**2
    for d in [0,1,2]:
        area=-np.diff(area,axis=d)
    area/=1-3*r*r
    assert abs(area.sum()-1)<1e-8 and area.min()>-1e-8
    i,j,k=np.where(area>1e-12)
    w=area[i,j,k]
    def obj(p):
        h=1-p
        g=3*np.bincount(i,weights=w*(3*h[j]*h[k]-h[j]-h[k]),minlength=bins)
        return 3*np.sum(w*p[i]*h[j]*h[k]),g
    return e,obj
runs=[]
for r in [0.,.1,.25,.35,.39,.4,.41,7/17,.425,.46,.5]:
    for m in [14,35,70]:
        e,obj=boxes(r,m)
        mid=(e[1:]+e[:-1])/2
        hard=max(obj((mid>a).astype(float))[0] for a in e)
        for j in range(6):
            p=rng.uniform(size=m)
            if j==0:p[:]=1/3
            elif j==1:p=np.clip(8*(mid-.38),0,1)
            else:p=np.sort(p)**j
            y,g=obj(p)
            d=rng.normal(size=m)
            diff=abs((obj(p+1e-6*d)[0]-obj(p-1e-6*d)[0])/2e-6-g@d)
            assert diff<1e-8
            first=y
            for iteration in range(200):
                scale=m/5
                for back in range(30):
                    v=np.clip(isotonic_regression(p+scale*g).x,0,1)
                    z,grad=obj(v)
                    if z>=y-1e-13:break
                    scale*=.5
                p=v
                if z-y<1e-12:
                    y=z
                    break
                y,g=z,grad
            runs.append(dict(r=r,bins=m,start=j,first=first,final=y,iterations=iteration+1,
                             best_grid_cut=hard,excess=y-hard,derivative_error=diff))
save(name+'-search',runs)

# Actual independent marks at a Haar mixer. For diagonal inputs the phases
# of Gaussian QR columns cancel. Treat a scalar input analytically in the matrix step.
samples=[]
spectra=[('rank one',[1.,0,0],0.),('two equal',[.5,.5,0],.5),
         ('scalar',[1/3]*3,None),('mixed',[.68,.27,.05],None)]
counts=np.zeros((len(spectra),len(cases),3))
ctrl=np.zeros(6)
for j in range(64):
    m=4096
    Q=np.linalg.qr(rng.normal(size=(m,3,3))+1j*rng.normal(size=(m,3,3)))[0]
    weights=abs(Q)**2
    for i,(kind,levels,r) in enumerate(spectra):
        x=np.full((m,3),1/3) if kind=='scalar' else weights@np.array(levels)
        u=rng.random((m,3))
        for k,(label,_,f) in enumerate(cases):
            n=(u<f(x)).sum(axis=1)
            counts[i,k]+=np.bincount(np.minimum(n,2),minlength=3)
            if j in [0,7,63]:
                N=m*(j+1)
                z,s,many=counts[i,k]/N
                expected=ref[r,label] if r!=None else (stats(f(x[:1]))[0,1] if kind=='scalar' else None)
                se=None if expected==None else np.sqrt(expected*(1-expected)/N)
                if se!=None:assert abs(s-expected)<=6*se+1e-8
                samples.append(dict(n=N,shape=kind,response=label,blank=z,sole=s,multiple=many,
                                   integral=expected,se=se))
        if i==0:
            # The same steep ramp, either independent local randomness or a shared threshold.
            a,b=t-.004,t+.004
            shared=a+(b-a)*u[:,0]
            ctrl[0]+=np.sum((x>=shared[:,None]).sum(axis=1)==1)
            ctrl[1]+=np.sum((x>=t).sum(axis=1)>=1)
        if i==2:
            # All three have the same 1/3 marginal even in this dependent construction.
            ctrl[5]+=np.sum((x>=np.array([.31,.35,.35])).sum(axis=1)==1)
            ctrl[2:5]+=np.bincount(np.floor(u[:,0]*3).astype(int),minlength=3)
save(name+'-samples',samples)
control=[]
for label,num,exact in [('shared cutoff',ctrl[0],6/7-21*.004**2/3),('double veto',ctrl[1],45/49),
                          ('exclusive uniform label',ctrl[2:5].sum(),1.),('different fixed curves',ctrl[5],1.)]:
    control.append(dict(case=label,estimate=num/N,expected=exact))
for i in range(3):
    control.append(dict(case='exclusive marginal '+str(i),estimate=ctrl[2+i]/N,expected=1/3))
save(name+'-controls',control)

n=16384
p0=6/7+.002
cut=int(binom.isf(.001,n,p0))+1
assert binom.sf(cut-1,n,p0)<=.001<binom.sf(cut-2,n,p0)
trials=[]
for label,p in [('ceiling',p0),('photon floor',.948),('nominal',.95)]:
    sim=rng.binomial(n,p,100000)
    trials.append(dict(case=label,n=n,cut=cut,p=p,reject=binom.sf(cut-1,n,p),
                 log_miss=logsumexp(binom.logpmf(np.arange(cut),n,p)),simulated=np.mean(sim>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can a gradual response beat a sharp threshold?',(11.5,4.1))
grid=np.linspace(0,1,1200)
for idx,color in [(0,blue),(2,orange),(3,green)]:
    label,_,f=cases[idx]
    a.plot(grid,f(grid),c=color,label=label.capitalize())
    data=[v for v in rows if v['curve']==label]
    b.plot([v['r'] for v in data],[v['sole'] for v in data],'-o',ms=4,c=color)
a.set(xlabel='Fraction of action at one port',ylabel='Local probability of a mark',title='Three possible receiver laws')
a.legend(loc='lower right')
b.axhline(6/7,c=gray,ls='--',label='Sharp ceiling 6/7')
b.axhline(.95,c=gray,ls=':',label='Single-photon reference')
b.set(xlabel='Fraction cut along each triangle edge',ylabel='Probability of exactly one mark',
      title='Integrated over a clipped triangle',ylim=(.36,1.0))
b.legend(fontsize=8,loc='lower left')
finish(fig,name)
