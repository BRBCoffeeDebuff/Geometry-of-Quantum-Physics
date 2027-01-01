"""Two independent ways to test the total clock score, plus visible quadratures."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import skellam

name='manycolors'
rng=np.random.default_rng(72024)
data, trials, checks, geometry, resonance=[],[],[],[],[]
count=500000
bias=.005

def gap(r,lam,cut,sgn):
    if not cut:
        nbar=1/np.expm1(r)
        k=np.arange(-32,33)
        if lam==0:
            return k,(k==0).astype(float)
        p=skellam.pmf(k,lam*(nbar+1),lam*nbar)
        assert abs(p.sum()-1)<1e-13
        return k,p/p.sum()
    n=np.arange(cut)
    b=np.diag(np.sqrt(n[1:]),1)
    U=expm(sgn*np.sqrt(lam)*(b.T-b))
    weights=np.exp(-r*n)
    pt=(U**2)*weights[None,:]/weights.sum()
    d=(n[:,None]-n[None,:]).ravel()
    return n[0]+np.arange(1-cut,cut),np.bincount(d+cut-1,pt.ravel())

def law(s,r,lam,cut,reverse):
    (k,p),(l,q)=[gap(e,a,cut,-1 if reverse else 1) for e,a in zip(r,lam)]
    w=np.outer(p,q).ravel()
    u,v=np.meshgrid(k,l,indexing='ij')
    y=(s[0]*u+s[1]*v).ravel()
    work=(r[0]*u+r[1]*v).ravel()
    assert abs(w.sum()-1)<1e-12
    return w,y,work

def compare(pair,key,s,r,lam):
    n=1/np.expm1(r)
    exact=lam@(r-s)+np.expm1(lam@((n+1)*np.expm1(-s)+n*np.expm1(s)))
    for cut in (0,16,32,64):
        w,y,W=law(s,r,lam,cut,False)
        v,z,_=law(s,r,lam,cut,True)
        components=[(w,W),(w,-np.clip(y,-4,4)),(v,np.expm1(np.clip(-z,-4,4)))]
        means=np.array([p@x for p,x in components])
        var=np.array([p@(x-m)**2 for (p,x),m in zip(components,means)])
        score=means.sum()
        if not cut:
            ref=score,var.sum(),components
        if cut==64:
            assert abs(ref[0]-score)<1e-6
        data.append(dict(pair=pair,model=key,cutoff_or_zero_for_Skellam=cut,
             s1=s[0],s2=s[1],r1=r[0],r2=r[1],power1=lam[0],power2=lam[1],
             clock=w@y,work=means[0],clock_sd=np.sqrt(w@(y-w@y)**2),
             tail=w@(abs(y)>4),full_exact=exact,minus_forward=means[1],
             reverse=means[2],clipped=score,error=abs(score-ref[0]),variance_sum=var.sum()))
    return ref

def sample(pair,models):
    mid=(models[0][0]+models[1][0])/2
    margin=abs(models[0][0]-mid)-bias
    assert margin>0
    for key,(mean,var,components) in zip(('common','matched'),models):
        for size in (5000,count):
            est=sum(rng.choice(x,size,p=p/p.sum()).mean() for p,x in components)
            se=np.sqrt(var/size)
            assert abs(est-mean)<5*se+.0001
            trials.append(dict(pair=pair,model=key,n_per_arm=size,score=mean,
                estimate=est,se=se,midpoint=mid,bias=bias,risk_bound=var/size/margin**2,
                n_for_risk_below_001=int(var/.001/margin**2)+1))

for label,f in [('primary',np.sqrt(2)),('held',2.)]:
    s=np.array([1.,f])
    sample(label,[compare(label,key,s,r,np.array([.5,.5])) for key,r in
          [('common',s),('matched',s+[.6,-.6])]])
for label,f in [('unlit',2.),('degenerate_bright_dark_basis',1.)]:
    s=np.array([1.,f])
    for key,r in [('common',s),('invisible',s+[0.,.6])]:
        score=compare(label,key,s,r,np.array([1.,0.]))[0]
        if key=='common':
            ref=score
        else:
            assert abs(score-ref)<1e-12

for label,omega,L,energy in [
    ('one_sum',[1,2,3],[[1,1,-1]],[1,3,4]),
    ('all_sums',[1,2,3],[[1,1,-1],[2,-1,0]],[1,3,4]),
    ('one_irrational_sum',[1,np.sqrt(2),1+np.sqrt(2)],[[1,1,-1]],[1,3,4])]:
    L=np.array(L)
    assert np.linalg.norm(L@omega)<1e-12
    resonance.append(dict(case=label,rank=np.linalg.matrix_rank(L),
          independent_costs=len(omega)-np.linalg.matrix_rank(L),
          alternative_residual=np.linalg.norm(L@energy)))
t=np.linspace(0,2*np.pi,257)
def orbit(label,f,amps):
    diff=np.expm1(1j*t[:,None]*np.array(f))*np.array(amps)
    A=np.column_stack((diff.real,diff.imag))/np.sqrt(len(t))
    sv=np.linalg.svd(A,compute_uv=False)
    rank=np.count_nonzero(sv>1e-12)
    expected=2*len(set(w for w,z in zip(f,amps) if z!=0))
    assert rank==expected
    geometry.append(dict(case=label,detuning=f[1]-f[0],rank=rank,expected=expected,
           sigma_max=sv[0],sigma_min=sv[-1],relative=sv[-1]/sv[0]))
    return sv[-1]/sv[0]

steps=np.geomspace(1e-6,1,73)
ratios=[orbit('two',[1.,1.+h],[1/np.sqrt(2)]*2) for h in steps]
orbit('exact_tie',[1,1],[1/np.sqrt(2)]*2)
orbit('unlit',[1,2],[1,0])
orbit('three',[1,2,3],[1/np.sqrt(3)]*3)
orbit('irrational',[1,np.sqrt(2)],[1/np.sqrt(2)]*2)
save(name+'-data',data)
save(name+'-trials',trials)
save(name+'-orbit',geometry)
save(name+'-conversion',resonance)
fig,(ax,bx)=figure(name,'Equal mean work can hide different energy scales',(10.2,4.05))
for j,(key,c) in enumerate([('common',blue),('matched',orange)]):
    rows=[r for r in trials if r['model']==key and r['n_per_arm']==count]
    xs=np.arange(2)+.18*(2*j-1)
    ax.bar(xs,[r['score'] for r in rows],.32,color=c,label=['Common scale','Unequal scales'][j])
    ax.errorbar(xs,[r['estimate'] for r in rows],yerr=[2*r['se'] for r in rows],
                fmt='o',markersize=4,color='black',capsize=3)
ax.set_xticks([0,1],[r'$1,\sqrt{2}$',r'$1,2$'])
ax.set_xlabel('Clock frequencies')
ax.set_ylabel('Clipped score')
ax.legend(fontsize=9,loc='upper left')
ax.set_ylim(0,ax.get_ylim()[1]*1.22)
bx.loglog(steps,ratios,color=green,lw=2)
bx.set_xlabel('Frequency difference (first frequency = 1)')
bx.set_ylabel('Smallest / largest singular value')
bx.set_title('One cycle of clock rotations',fontsize=11)
bx.grid(alpha=.15)
finish(fig,name)
