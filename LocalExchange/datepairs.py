"""64Y. One pair at a time. Date and color are outputs of the same device."""
from common import np,save,figure,finish,blue,orange,green,gray

pi=np.pi
n=8
j=np.arange(n)
design=np.array([(a,b,k*pi/2) for a in j for b in j if a<b for k in range(4)])
rng=np.random.default_rng(64025)
runs=40000
bound=1+1/np.sqrt(n)


def bin_device(m,count=64):
    w=(np.arange(m)+.5)/m/count-.5/count
    waves=np.exp(2j*pi*w[:,None]*j)/np.sqrt(m)
    u,_,vh=np.linalg.svd(waves,full_matrices=False)
    decoder=vh.conj().T@u.conj().T
    label=2*pi*(np.arange(count)+.5)/count
    return (decoder@waves)[None,:,:]*np.exp(1j*label[:,None,None]*j)/np.sqrt(count),label


def fair_device(tilt):
    theta=2*pi*j/n
    c=np.cos(tilt)*np.eye(n)+np.sin(tilt)*(1-np.eye(n))/np.sqrt(n-1)
    return c[None,:,:]*np.exp(1j*theta[:,None,None]*j)/np.sqrt(n),theta


def observe(name,mat,angle,independent=False,flag=False,shift=0.,simulate=False):
    # rows are (label, guessed date), columns are possible input dates
    flat=mat.reshape(-1,n)
    err=abs(flat.conj().T@flat-np.eye(n)).max()
    assert err<1.e-10
    p=abs(mat[:,j,j])**2
    hit=p.sum(axis=0)
    if independent or flag:
        hit=np.ones(n)
    stats=[]
    for i,k,phi in design:
        v=np.zeros(n,complex)
        v[int(i)]=1/np.sqrt(2)
        v[int(k)]=np.exp(1j*phi)/np.sqrt(2)
        prob=(abs(mat@v)**2).sum(axis=1)
        assert abs(prob.sum()-1)<1.e-10
        h=1/n+(1-1/n)*2*np.cos(phi+(angle+shift)*(k-i))
        stats.append((prob,h))
    phase=np.mean([a@b for a,b in stats])
    if simulate:
        idx=rng.integers(n,size=runs)
        date=(rng.random(runs)<hit[idx]).mean()
        pairs=rng.integers(len(stats),size=runs)
        score=np.empty(runs)
        for i,(p,g) in enumerate(stats):
            used=pairs==i
            score[used]=rng.choice(g,p=p,size=int(used.sum()))
        trials.append(dict(model=name,date=date,phase=score.mean(),total=date+score.mean(),
                           reject=int(date+score.mean()>bound+.1)))
    return dict(model=name,success=hit.mean(),phase=phase,total=hit.mean()+phase,unitarity_error=err)


def gram(count):
    g=np.sinc(np.subtract.outer(j,j)/count)
    d,v=np.linalg.eigh(g)
    root=(v*np.sqrt(np.maximum(d,0)))@v.T
    return np.mean(np.diag(root)**2),g.mean()


rows,trials,mesh=[],[],[]
for count in [1,4,16,64]:
    hit,q=gram(count)
    for m in [16,64,256,1024]:
        rec=observe('filter',*bin_device(m,count))
        gap=max(abs(rec['success']-hit),abs(rec['phase']-q))
        mesh.append(dict(bins=count,cells=m,analytic_hit=hit,analytic_phase=q,worst_error=gap))
    assert gap<1.e-6
data=bin_device(1024)
for key,kwargs in [('filter',{}),('independent',dict(independent=True)),
                   ('wrong_scale',dict(shift=pi/2)),('preparation_flag',dict(flag=True))]:
    rows.append(observe(key,*data,simulate=True,**kwargs))
optimal=fair_device(.5*np.arccos(1/np.sqrt(n)))
rows.append(observe('balanced',*optimal,simulate=True))
assert abs(rows[-1]['total']-bound)<1.e-12
assert [x['reject'] for x in trials]==[0,1,0,1,0]
save('datepairs-data',rows)
save('datepairs-trials',trials)
save('datepairs-mesh',mesh)
sweep=[]
for angle in np.linspace(0,np.arccos(1/np.sqrt(n)),51):
    z=observe('adjustable',*fair_device(angle))
    p=z['success']
    # Do not reconstruct sin(angle) by subtracting adjacent floats at p=1.
    assert abs(p-np.cos(angle)**2)<1.e-12
    expect=((np.cos(angle)+np.sqrt(n-1)*np.sin(angle))**2)/n
    assert abs(z['phase']-expect)<1.e-10
    sweep.append(z)
save('datepairs-curve',sweep)

fig,(a,b)=figure('datepairs','Can one device report the date and retain the phase?')
x=[s['success'] for s in sweep]
y=[s['phase'] for s in sweep]
a.plot(x,y,color=blue,lw=2,label='Best simultaneous scores')
a.fill_between(x,0,y,color=blue,alpha=.08)
for i,c,label in [(0,green,'Bin filter'),(1,orange,'Separate draws'),(4,gray,'Equal scores')]:
    a.scatter(rows[i]['success'],rows[i]['phase'],color=c,label=label,zorder=4)
a.set(xlabel="Date success",ylabel="Phase score",xlim=(.085,1.045),ylim=(.04,1.045))
a.legend(loc='lower left',fontsize=8)
p=np.array([z['date'] for z in trials])
q=np.array([z['phase'] for z in trials])
names=['Filter','Separate','Bad scale','Flag','Balanced']
b.bar(names,p,color=blue,width=.65,label='Date')
b.bar(names,q,bottom=p,color=green,width=.65,label='Phase')
b.axhline(bound,color=orange,ls='--',label='Sum limit')
b.set(ylabel='Sum of scores',ylim=(-.06,2.48))
b.tick_params(axis='x',labelsize=8)
b.legend(fontsize=8,ncol=3,loc="upper center")
finish(fig,'datepairs')
