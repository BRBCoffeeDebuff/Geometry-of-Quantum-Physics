"""66I. Single material transition, two outgoing continua in each energy shell."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.special import roots_legendre
rng=np.random.default_rng(66009)


def sample(nodes,gap,g0=1.,g1=1.,mesh=False):
    if mesh:
        x=(np.arange(nodes)+.5)*2/nodes-1
        weights=np.full(nodes,1/nodes)
    else:
        x,weights=roots_legendre(nodes)
        weights/=2
    # Resonance driven from either channel. Solve its linear balance
    # equation in each energy shell and subtract the reradiated waves.
    g=np.sqrt([g0,g1])
    source=np.broadcast_to(g,(nodes,2))
    a=source/(np.dot(g,g)/2-1j*x[:,None])
    S=np.eye(2)-g[None,:,None]*a[:,None,:]
    assert abs(S@S.conj().transpose(0,2,1)-np.eye(2)).max()<1.e-10
    incoming=np.sqrt(weights)[:,None]*np.array([np.ones(nodes),np.exp(1j*np.pi*x)]).T
    assert abs(incoming.T.conj()@incoming-np.eye(2)).max()<1.e-10
    out=S[:,:,0,None]*incoming[:,None,:]
    overlap=[np.vdot(out[:,j,0],out[:,j,1]) for j in range(2)]
    assert abs(sum(overlap))<1.e-10
    data=[]
    for name,u in [('single',[1,0]),('shift',[0,1]),('plus',[1,1]),('minus',[1,-1])]:
        u=np.array(u)/np.linalg.norm(u)
        field=out@u
        masses=abs(field)**2
        charge=masses[:,1].sum()
        elastic=(20+x)@masses[:,0]
        red=(20+x-gap)@masses[:,1]
        deposit=gap*charge
        assert abs(elastic+red+deposit-20)<1.e-10
        data.append(dict(input=name,gap=gap,g0=g0,g1=g1,prob=charge,elastic=elastic,red=red,
                         material=deposit,missing_if_discarded=20-elastic-deposit))
    return data,overlap[1].real


rows=[]
for gap,g0,g1 in [(8,1,1),(4,1,1),(8,1,.25),(8,1,0)]:
    r,c=sample(96,gap,g0,g1)
    rows+=r
    for v,q in zip(r,[0,0,1,-1]):
        exact=quad(lambda x:(1+q*np.cos(np.pi*x))*g0*g1/((g0+g1)**2/4+x*x),0,1,
                   epsabs=1.e-13,epsrel=1.e-13)[0]
        assert abs(v['prob']-exact)<1.e-9
    assert abs(r[2]['prob']-r[3]['prob']-2*c)<1.e-9
save('redexit-data',rows)
checks=[]
for n in [16,32,64,128,256,512,1024,2048,4096,8192]:
    r,c=sample(n,8,mesh=True)
    checks.append(dict(bins=n,single=r[0]['prob'],plus=r[2]['prob'],minus=r[3]['prob'],
                       max_error=max(abs(a['prob']-b['prob']) for a,b in zip(rows[:4],r)),
                       conditional_overlap=c/r[0]['prob']))
save('redexit-steps',checks)
scan=[]
for B in np.geomspace(.05,8.,121):
    p=np.arctan(B)/B
    c=quad(lambda t:np.cos(np.pi*t)/(1+(B*t)**2),0,1)[0]
    assert abs(c)<=np.sin(np.pi*p)/np.pi+1.e-10
    scan.append(dict(width=B,prob=p,contrast=2*c,arc_limit=2*np.sin(np.pi*p)/np.pi))
save('redexit-scan',scan)
trials=[]
for name,p in [('plus',rows[2]['prob']),('minus',rows[3]['prob']),('mixture',rows[0]['prob'])]:
    hits=rng.binomial(10000,p)
    trials.append(dict(input=name,expected=p,marks=hits,blank=10000-hits,observed=hits/10000))
save('redexit-trials',trials)
fig,(a,b)=figure('redexit','The pulse phase can change how often a mark forms while the gap stays fixed')
x=np.arange(3)
acc=np.zeros(3)
for key,col,lab in [('material',blue,'Mark'),('red',orange,'Shifted light'),('elastic',green,'Unshifted')]:
    y=np.array([r[key] for r in [rows[2],rows[0],rows[3]]])
    a.bar(x,y,bottom=acc,color=col,width=.62,label=lab)
    acc+=y
a.set(xticks=x,xticklabels=['Sum','Mixture','Difference'],ylim=(0,24.5),ylabel='Mean energy in calibrated units')
a.legend(ncol=3,loc='upper center',fontsize=8)
p=np.linspace(0,1,250)
b.plot(p,2*np.sin(np.pi*p)/np.pi,c=gray,ls='--',label='Any stationary acceptance')
b.plot([r['prob'] for r in scan],[r['contrast'] for r in scan],c=blue,label='Single resonance')
b.scatter([rows[0]['prob']],[rows[2]['prob']-rows[3]['prob']],color=orange,label='Test',zorder=3)
b.set(xlabel='Mark probability for one input mode',ylabel='Difference in mark probabilities',ylim=(0,.83))
b.legend(fontsize=8,loc='upper left',ncol=2)
finish(fig,'redexit')
