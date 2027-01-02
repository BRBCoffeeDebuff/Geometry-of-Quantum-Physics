"""Two successive alarms. The early bit is accessible later, as is the residual state."""
from common import np,figure,finish,save,blue,green,orange,gray
from scipy.stats import nbinom
from scipy.linalg import expm
name='earlyink'
eta=.6
def pos(A):
    return np.maximum(0,np.linalg.eigvalsh(A)).sum()
def block(m,mu):
    k=np.arange(m+1)
    b=np.sqrt(k[1:]*(m+1-k[1:]))
    J=np.diag(b,1);A=J+J.T
    I=np.eye(m+1)
    # Pulse versus blank and plus versus minus.
    D=(m/2-mu)*I+A/2
    V=A
    R=expm(np.pi/4*(J-J.T))
    plus=R@np.diag(k)@R.T
    err=max(abs(plus-mu*I-D).max(),abs(2*plus-m*I-V).max())
    assert err<1e-8
    weight=eta*(mu/(1+mu))**m/(mu*(1+mu)**3)
    return weight*D,weight*V,err
def after(A,strength):
    e=np.full(len(A),(1+strength)/2)
    e[0]=1-e[0]
    t=0
    for h in (e,1-e):
        W=np.sqrt(np.outer(h,h))*A
        t+=pos(W)
    return t
def robust(mu,frac):
    w=eta/(1+mu)**4
    c=(1-mu)/(1+mu)
    r=min(1,np.sqrt((1-frac)*(1+1/c)))
    return eta/(1+mu)**2-w*max(0,min(mu,1-mu)-r/2),eta/(1+2*mu)-w*(1-r)
rows=[];checks=[];end=[]
for mu in (.25,.60):
    cut=int(nbinom.ppf(1-1e-13,3,1/(1+mu)))+1
    blocks=[block(m,mu) for m in range(cut+1)]
    d=eta/(2*(1+mu)**2)
    for s in np.linspace(0,1,41):
        u=sum(after(x,s) for x,y,_ in blocks)
        v=sum(after(y,s) for x,y,_ in blocks)
        cap,limit=robust(mu,s)
        assert max(u-cap,v-limit)<1e-8
        rows.append(dict(mu=mu,strength=s,early=s*d,blank=u,phase=v,blank_bound=cap,phase_bound=limit))
    exact=rows[-1]
    # Direct block pinching and fully destructive number readout.
    D=sum(pos(x[1:,1:])+max(0,x[0,0]) for x,y,_ in blocks)
    V=sum(pos(y[1:,1:])+max(0,y[0,0]) for x,y,_ in blocks)
    N=sum(np.maximum(0,np.diag(x)).sum() for x,y,_ in blocks)
    assert max(abs(D-exact['blank']),abs(V-exact['phase']),
        abs(sum(pos(x) for x,y,_ in blocks)-2*d),
        abs(sum(pos(y) for x,y,_ in blocks)-eta/(1+2*mu)))<1e-8
    end.append(dict(mu=mu,early=d,free_blank=2*d,after_blank=D,number_blank=N,
                  free_phase=eta/(1+2*mu),after_phase=V,number_phase=0.,cut=cut))
    for m in (1,4,8,12,cut):
        h=blocks[:m+1]
        tail=2*nbinom.sf(m-1,3,1/(1+mu))
        r=sum(after(x,1) for x,y,_ in h)
        z=sum(after(y,1) for x,y,_ in h)
        assert max(abs(D-r),abs(V-z))<tail+1e-11
        checks.append(dict(mu=mu,cut=m,blank=r,phase=z,tail_bound=tail,max_rotation_error=max(q[2] for q in h)))
# Vacuum explicit two-outcome filters on a single photon sector.
for s in np.linspace(0,1,41):
    v=after(eta*np.array([[0.,1.],[1.,0.]]),s)
    u=after(eta*np.ones((2,2))/2,s)
    assert abs(v-eta*np.sqrt(1-s*s))<1e-8 and abs(u-eta)<1e-8
    rows.append(dict(mu=0.,strength=s,early=s*eta/2,blank=u,phase=v,blank_bound=eta,phase_bound=v))
end.append(dict(mu=0.,early=eta/2,free_blank=eta,after_blank=eta,number_blank=eta,
                free_phase=eta,after_phase=0.,number_phase=0.,cut=1))
save(name+'-data',rows); save(name+'-checks',checks);save(name+'-endpoints',end)
fig,(a,b)=figure(name,'The cost of keeping an early answer',(10.9,4.1))
for mu,col in [(0.,green),(.25,blue),(.60,orange)]:
    q=[r for r in rows if r['mu']==mu]
    for ax,tag in [(a,'blank'),(b,'phase')]:
        ax.plot([r['strength'] for r in q],[r[tag] for r in q],'-',color=col,label=f'Background {mu:g}')
        ax.plot(1,q[-1][tag],'o',color=col,clip_on=False)
        if mu==.25:
            f=np.linspace(.7,1,150)
            values=[robust(mu,x)[int(tag=='phase')] for x in f]
            ax.plot(f,values,':',color=col,label='Bound at 0.25')
for ax,title in [(a,'Late light versus blank'),(b,'Late phase comparison')]:
    ax.set(xlabel='Fraction of best early alarm contrast',ylabel='Late alarm contrast',title=title,
           xlim=(0,1.03),ylim=(-.03,.645))
    ax.legend(fontsize=8,loc='lower left')
finish(fig,name)
print(end)
