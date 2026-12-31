"""64S. Compare one dim interval with complementary pure outputs."""
from common import np,save,figure,finish,blue,orange,green,gray

rng=np.random.default_rng(64019)
mix=np.array([[1,1],[1,-1]])/np.sqrt(2)
w=np.pi/3
r=.4


def direct(model,setting,e=.01,angle=np.arccos(r),cells=1,width=0.,jitter=0.,bins=16384):
    # Vectorized spectral integration of masses and complex cross terms.
    omega=width*((np.arange(cells)+.5)/cells-.5)
    value=np.array([1,np.exp(-1j*angle)])/np.sqrt(2.)
    arms=mix@np.stack([value,value*0])
    v=np.tile(arms[:,None,:],(1,cells,1))
    aligned=int(setting=='pure_red')
    v[1]*=np.exp(2j*angle*(omega[:,None]+np.arange(2)-aligned))
    if setting!='open':
        v=np.einsum('ij,jkc->ikc',mix,v)[1:,:,:]
    # Open counts include both tags. A closed minus counts the named tag alone.
    label={'open':[1,1],'pure_blue':[e,1-e],'pure_red':[1-e,e]}[setting]
    shape=np.array(label)
    if model=='filter':
        if setting=='open':
            # The two tag channels are summed as separate records at each exit.
            v=np.concatenate([v*np.sqrt([1-e,e]),v*np.sqrt([e,1-e])])
        else:
            v=v*np.sqrt(shape)
        p=np.ones(len(v))
    else:
        en=np.mean(abs(v)**2,axis=1)
        p=(en@shape)/np.maximum(en.sum(axis=1),1.e-20)
    # Diagonalize phase jitter as a reduction of the interference term.
    power=np.mean((abs(v)**2).sum(axis=2),axis=1)
    cross=np.mean(v[:,:,0].conj()*v[:,:,1],axis=1)*np.exp(-.5*jitter*jitter)
    theta=np.pi+w*(2*(np.arange(bins)+.5)/bins-1)
    density=p@power+2*np.real((p@cross)*np.exp(-1j*theta))
    assert density.min()>=-1.e-12
    return w/np.pi*density.mean()


def analytic(e,d,r,jitter=0):
    floor=(1-e)*(1-r*r)*w/np.pi
    return np.array([(w-r*d*np.exp(-.5*jitter*jitter)*np.sin(w))/np.pi,
                     floor/2,floor/2])


def score(x):
    return x[1]+x[2]-x[0]


cases=['open','pure_blue','pure_red']
trials,grid,refine=[],[],[]
for model in ['filter','separate']:
    for e in [.01,.1,.5]:
        d = 1. if model=='separate' else 2*np.sqrt(e*(1-e))
        for jitter in [0.,.3,1.,2.]:
            q=analytic(e,d,r,jitter)
            f=[direct(model,case,e=e,jitter=jitter) for case in cases]
            err=max(abs(q-f))
            assert err<1.e-8
            grid.append(dict(model=model,error=e,jitter=jitter,open=q[0],blue=q[1],
                             red=q[2],excess=score(q),quadrature_error=err))
            if e==.01 and jitter==0.:
                vals=rng.binomial(100000,f)
                trials.append(dict(model=model,opens=vals[0],blues=vals[1],reds=vals[2],
                                   expected=score(q),simulated=score(vals)/100000))
    for width in [0.,.05,.2]:
        for cells,bins in [(4,64),(16,256),(64,1024),(256,4096),(1024,16384)]:
            f=[direct(model,case,cells=cells,bins=bins,width=width) for case in cases]
            refine.append(dict(model=model,width=width,cells=cells,bins=bins,excess=score(f)))
save('dimclock-data',grid)
save('dimclock-trials',trials)
save('dimclock-steps',refine)
assert trials[0]['simulated']<0 and trials[1]['simulated']>.025
fig,(a,b)=figure('dimclock','How often can the dimmest part of a beat be empty?')
t=np.linspace(0,2*np.pi,500)
for model,color,name in [(1,orange,'Separate draws'),(2*np.sqrt(.99*.01),blue,'Color filter')]:
    a.plot(t/(2*np.pi),1+r*model*np.cos(t),color=color,lw=2,label=name)
a.axhline(.99*(1-r*r),ls='--',color=green,label="Two pure exits")
a.axvspan(1/3,2/3,color=gray,alpha=.13)
a.set(xlabel="Fraction of a beat",ylabel="Open density per beat",ylim=(.18,1.5))
a.legend(loc='lower center',fontsize=8)
rr=np.linspace(0,1,300)
for e,d,color,name in [(.01,1,orange,"Separate draws"),(.01,2*np.sqrt(.99*.01),blue,"Color filter")]:
    vals=[score(analytic(e,d,t)) for t in rr]
    b.plot(rr,vals,color=color,lw=2,label=name)
    b.scatter([r],[score(analytic(e,d,r))],color=color)
b.axhline(.025,color=green,ls='--',label="Rejection level")
b.axhline(0,color=gray,lw=1)
b.set(xlabel="Cosine of the half phase difference",ylabel="Two partial rates minus open rate")
b.legend(fontsize=8)
finish(fig,'dimclock')
