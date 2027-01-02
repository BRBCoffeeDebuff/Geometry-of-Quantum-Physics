"""One-photon return channel. Independent lossless splitter amplitudes with thermal input."""
from common import np,figure,finish,save,blue,orange,green,gray
from scipy.stats import nbinom
name='warmfront'
eta=.6
def split(mu):
    bath=mu/(1-eta)
    r=bath/(1+bath)
    m=int(np.ceil(np.log(2e-13)/np.log(r))) if r else 1
    a=np.sqrt(eta);b=np.sqrt(1-eta)
    T0=np.zeros(m+1); T1=T0.copy(); T10=np.zeros(m)
    # Amplitudes for |0,j> and |1,j>, retained count k in each fixed-total sector.
    u=np.ones(1)
    for j in range(m):
        k=np.arange(j+1)
        v=np.zeros(j+2)
        v[1:]+=a*np.sqrt(k+1)*u
        v[:-1]+=b*np.sqrt(j-k+1)*u
        w=(1-r)*r**j
        assert max(abs(v@v-1),abs(u@u-1))<1e-10
        T0[:j+1]+=w*u**2
        T1[:j+2]+=w*v**2
        T10[:j+1]+=w*u*v[1:]
        h=np.zeros(j+2)
        h[1:]-=b*np.sqrt((k+1)/(j+1))*u
        h[:-1]+=a*np.sqrt((j+1-k)/(j+1))*u
        u=h
    k=np.arange(m+1)
    p=(mu/(1+mu))**k/(1+mu)
    q=p*(1-eta/(1+mu)+eta*k/(mu*(1+mu))) if mu else np.r_[1-eta,eta]
    z=np.sqrt(eta*k[1:])*p[:-1]/(1+mu)
    err=max(abs(T0-p).sum(),abs(T1-q).sum(),abs(T10-z).sum())
    assert err<1e-8 and r**m<1e-8
    return T0,T1,T10,dict(mu=mu,levels=m+1,tail=r**m,error=err)
tests=[split(mu)[-1] for mu in (0,.03,.25,1.3)]
save(name+'-checks',tests)
mu=.25
p,q,z,_=split(mu)
# Two-mode channel with no cutoff inside the relevant input sectors.
def two(G):
    size=len(p)
    td=0.;pix=0.;err=0.;mc=0.
    for n in range(2*size-1):
        x=np.arange(max(0,n+1-size),min(n+1,size)); y=n-x
        blank=p[x]*p[y]
        real=G[0,0]*q[x]*p[y]+G[1,1]*p[x]*q[y]
        off=G[0,1]*z[x[:-1]]*z[y[:-1]-1]
        Q=np.diag(real)+np.diag(off,-1)+np.diag(off.conj(),1)
        L=np.diag((G[0,0]*x+G[1,1]*y).real-mu)
        o=G[0,1]*np.sqrt((x[:-1]+1)*y[:-1])
        L=np.diag(np.ones(len(x)))+eta*(L+np.diag(o,-1)+np.diag(o.conj(),1))/(mu*(1+mu))
        theory=L*(mu/(1+mu))**n/(1+mu)**2
        err+=abs(Q-theory).sum()
        td+=abs(np.linalg.eigvalsh(Q-np.diag(blank))).sum()/2
        pix+=abs(real-blank).sum()/2
        mc+=real.sum().real
    def compare(lam):
        k=np.arange(35)
        pp=(mu/(1+mu))**k/(1+mu)
        l=(lam[0]*k[:,None]+lam[1]*k-mu)*eta/(mu*(1+mu))
        return pp@abs(l)@pp/2
    eig=np.linalg.eigvalsh(G)
    assert min(eig)>-1e-12
    assert max(err,abs(mc-1),abs(td-compare(eig)),abs(pix-compare(G.diagonal().real)))<1e-8
    return dict(G11=G[0,0].real,re=G[0,1].real,im=G[0,1].imag,purity=eig@eig,
                tv=td,counts=pix,operator_difference=err,missing=1-mc)
save(name+'-pairs',[two(np.array([[w,c],[np.conj(c),1-w]],complex))
                  for w,c in ((.5,0),(.5,.5j),(.35,.21-.27j),(.5,.45))])
def stats(m,mu):
    p=1/(1+mu)
    t=int(np.floor(m*mu))+1
    # Sum over count bins, independently check with tails via size bias.
    k=np.arange(int(nbinom.ppf(1-1e-13,m,p))+12)
    blank=nbinom.pmf(k,m,p)
    hit=blank*(1+eta*(k/m-mu)/(mu*(1+mu)))
    tv=abs(hit-blank).sum()/2
    dark=nbinom.sf(t-1,m,p)
    rate=dark+eta*p*(nbinom.sf(t-2,m+1,p)-dark)
    var=mu*(1+mu)
    high=eta/(2*np.sqrt(m*var))
    low=high/np.sqrt(9+1/var)
    assert max(abs(hit.sum()-1),abs(rate-dark-tv),low-tv,tv-high)<1e-8
    return dict(rank=m,mu=mu,purity=1/m,alarm_at=t,dark=dark,hit=rate,
                tv=tv,low=low,high=high)
rows=[stats(2**l,m0) for m0 in (.25,.03,1.3) for l in range(13)]
save(name+'-data',rows)
rng=np.random.default_rng(8506)
trials=[]
for r in rows:
    m=r['rank']
    if m not in (1,4,64,1024): continue
    b=r['mu'];p0=1/(1+b)
    N=120000
    for arm,signal in [('dark',0),('hit',1)]:
        other=rng.negative_binomial(m-1,p0,N) if m>1 else np.zeros(N)
        weights=split(b)[signal]
        assert abs(weights.sum()-1)<1e-8
        counts=other+rng.choice(len(weights),N,p=weights/weights.sum())
        obs=(counts>=r['alarm_at']).mean()
        target=r[arm]
        se=np.sqrt(target*(1-target)/N)
        assert abs(obs-target)<=6*se
        trials.append(dict(rank=m,mu=b,arm=arm,observed=obs,expected=target,se=se,N=N))
save(name+'-trials',trials)
# A fully enumerated two-bin, on-off readout with one dark mechanism per bin.
alarms=[]
dark=.002
for tag,weights in [('blank',(0,0)),('matched',(1,0)),('shuffled',(.5,.5)),('reversed',(0,1))]:
    s=(1-dark)/(1+mu)
    x,y=[s*(1-eta*r/(1+mu)) for r in weights]
    none=s*s*(1-eta*sum(weights)/(1+mu))
    out=np.array([none,y-none,x-none,1-x-y+none])
    assert min(out)>=0 and abs(out.sum()-1)<1e-12
    alarms.append(dict(input=tag,neither=out[0],first=out[1],second=out[2],both=out[3],
                       first_including_both=1-x))
save(name+'-clicks',alarms)
fig,(a,b)=figure(name,'One photon with the same intensity at every site',(10.8,4.05))
data=rows[:13]
x=[r['rank'] for r in data]
a.loglog(x,[data[0]['tv']]*len(x),'-',color=green,label='Coherent, recombined')
a.loglog(x,[r['tv'] for r in data],'o-',color=blue,label='Site counts or random site')
a.loglog(x,[stats(max(1,m//4),mu)['tv'] for m in x],'s--',color=orange,label='Recombine groups of four',ms=4)
a.set(xlabel='Number of illuminated sites',ylabel='Largest alarm probability difference',title='Mean background 0.25 per site')
a.legend(fontsize=8)
for m0,c in [(.03,orange),(.25,blue),(1.3,green)]:
    t=[r for r in rows if r['mu']==m0]
    b.loglog(x,[r['tv'] for r in t],'o-',color=c,label=f'Background {m0:g}')
b.fill_between(x,[r['low'] for r in data],[r['high'] for r in data],color=blue,alpha=.12)
b.set(xlabel='Number of equally weighted modes',ylabel='Best contrast after mode sorting',title='Shading bounds the blue curve')
b.legend(fontsize=8)
finish(fig,name)
print(tests);print(rows[6])
