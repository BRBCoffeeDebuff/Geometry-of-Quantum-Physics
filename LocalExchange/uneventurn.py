"""92G. Near recurrence and exact finite-menu orthogonality."""
from common import np,save,figure,finish,blue,green,orange,gray
name='uneventurn'
rng=np.random.default_rng(92007)
menus={
    'uniform16':np.arange(16)/16,
    'rational':np.array([0.,5/37,14/37,21/37]),
    'pair':np.array([0.,np.sqrt(2)-1]),
    'three':np.array([0.,np.sqrt(2)-1,np.sqrt(3)-1]),
    'four':np.array([0.,np.sqrt(2)-1,np.sqrt(3)-1,np.sqrt(5)-2])}
weights={k:(np.ones(len(v))/len(v) if k=='uniform16' else rng.dirichlet(np.ones(len(v))))
         for k,v in menus.items()}
h=.35
D=.90
z0=(1-np.sqrt(1-D*D))/2


def direct(phases,w,n,z):
    v=np.column_stack([np.full(len(w),np.sqrt(1-z)),
                       np.sqrt(z)*np.exp(2j*np.pi*n*phases)])
    x=(v.T*w)@v.conj()
    y=np.diag([1,-1])@x@np.diag([1,-1])
    return np.linalg.eigvalsh(x-y)[1]


rows=[]
for key,ph in menus.items():
    w=weights[key]
    best=-1
    start=2
    for stop in [10,100,1000,10000,100000,1000000]:
        for k in range(start,stop+1,10000):
            nn=np.arange(k,min(k+10000,stop+1))
            v=abs(np.exp(2j*np.pi*np.outer(nn,ph))@w)
            j=np.argmax(v)
            if v[j]>best+1e-13:
                best=min(1.,v[j]); n=int(nn[j])
        observed=direct(ph,w,n,z0)
        assert abs(observed-best*D)<1e-8
        enough=best>=D
        if enough:
            z=(1-np.sqrt(max(0,1-(D/best)**2)))/2
            assert abs(direct(ph,w,n,z)-D)<1.e-8
        rows.append(dict(menu=key,cap=stop,best_n=n,fourier=best,advantage=observed,
                         uniform_circle=0,possible=int(enough),
                         required_weight=z if enough else '',
                         cost=z*(1-(1-h)**n) if enough else ''))
        start=stop+1
save(name+'-data',rows)
save(name+'-menus',[dict(menu=k,angle_turns=v,weight=w)
                    for k,ph in menus.items() for v,w in zip(ph,weights[k])])


def perfect(key,N):
    ph=menus[key]
    differences=np.unique((ph[:,None]-ph[None,:]).ravel())
    t=np.exp(2j*np.pi*differences)
    powers=np.arange(2,len(t)+2)
    matrix=t[:,None]**powers
    co=np.linalg.solve(matrix,np.exp(2j*np.pi*differences*N)-1)
    assert abs(co.imag).max()<1e-8
    coeff=np.r_[1.,co.real,-1.]
    ids=np.r_[0,powers,N]
    mass=abs(coeff)/sum(abs(coeff))
    u=np.sqrt(mass)*np.exp(2j*np.pi*np.outer(ph,ids))
    v=u*np.sign(coeff)
    cross=np.max(abs(u.conj()@v.T))
    w=weights[key]
    diff=(u.T*w)@u.conj()-(v.T*w)@v.conj()
    D1=np.maximum(0,np.linalg.eigvalsh(diff)).sum()
    assert cross<1e-8 and abs(D1-1)<1e-8
    return dict(menu=key,n=N,condition=np.linalg.cond(matrix),residual=cross,
                extra_weight=mass[1:-1].sum(),vacuum=mass[0],contrast=D1,
                click=mass@(1-.65**ids))


save(name+'-perfect',[perfect(k,r['best_n']) for k in ['pair','three','four']
                      for r in rows if r['menu']==k and r['best_n']>16 and r['cap']>=1000])


def hull(a,c,d):
    t=max(0,1-c/a)
    x=(1-t*t)/(1+t*t)
    if d<=x:
        return a*(1-np.sqrt(1-d*d))
    return c-(1-d)*a*x/np.sqrt(1-x*x)


points=[]
for eta in [.05,.1,.2,.35,.7]:
    for d in [.5,.9,.9635754699625,1.]:
        for k in [2,4,8,16,64,256,2048]:
            b=eta*(2-eta)
            old=hull((1-(1-eta)**k)/2,b,d)
            lim=hull(.5,b,d)
            assert old<=lim+1.e-8 and lim<=b*d+1e-8
            points.append(dict(eta=eta,D=d,K=k,uniform_menu=old,
                               finite_supremum=lim,uniform_circle=b*d))
save(name+'-limits',points)
fig,(ax,bx)=figure(name,'Uneven angles can postpone the return of a phase',(10.8,4.1))
for key,col in [('rational',gray),('pair',blue),('three',green),('four',orange)]:
    sub=[r for r in rows if r['menu']==key]
    ax.loglog([r['cap'] for r in sub],[max(1.e-12,1-r['fourier']) for r in sub],
              color=col,label=key.title(),marker='o')
ax.set(xlabel='Largest photon number searched',ylabel='Smallest phase mismatch (floor 10⁻¹²)',
       title='One minus the largest Fourier magnitude')
ax.legend(fontsize=8)
xx=np.linspace(0,1,401)
for val,col,label in [(.35,blue,'35% efficiency'),(.1,orange,'10% efficiency')]:
    b=val*(2-val)
    bx.plot(xx,[hull(.5,b,d) for d in xx],color=col,label=label)
    bx.plot(xx,b*xx,color=col,ls=':')
bx.set(title='Finite supremum vs continuous circle (dotted)',
       xlabel='Required sign advantage',ylabel='Minimum clicks without singles')
bx.legend(fontsize=8)
finish(fig,name)
