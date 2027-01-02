"""Many ports. No label or gap enters the evolution or output classifier."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.integrate import quad,solve_ivp
from scipy.stats import qmc
from itertools import combinations
name='sharingpair'
def simplex(m,power,seed):
    # Uniform spacings between independent uniform cuts.
    a=qmc.Sobol(m-1,scramble=True,seed=seed).random_base2(power)
    return np.diff(np.sort(a,axis=1),axis=1,prepend=0.,append=1.)
def pulse(X,p,T,r,dt,broken=False):
    # Fourth order five-fold symmetric composition. Clock advances in diagonal flow.
    n,m=X.shape
    d=(X/(X+p)).T.copy()
    u=np.ones(m)/np.sqrt(m)
    if broken: u[-1]=0.
    amp=np.linalg.norm(u)
    u=u/amp
    u=u[:,None]
    w=1/(4-4**(1/3))
    coeff=np.array([w,w,1-4*w,w,w])
    steps=int(np.ceil(T/dt))
    dx=T/steps
    # rotation times for coupling flow, including nonmonotone substeps
    t=(np.arange(steps)[:,None]+np.cumsum(coeff)-coeff/2).ravel()/steps
    phi=(.4*amp*dx*np.sin(np.pi*t)**r).reshape(-1,5)*coeff
    a,b=np.cos(phi.ravel()),-1j*np.sin(phi.ravel())
    primitive=-.2*t+1.4*(t**3-.5*t**4)
    phase=np.exp(-1j*T*np.diff(primitive,prepend=0.))
    half=np.exp(-1j*dx*d*w/2)
    stages=[np.exp(-1j*dx*d*(coeff[j-1]+coeff[j])/2) for j in range(5)]
    x=np.zeros_like(d,dtype=complex)
    y=np.ones(n,dtype=complex)
    for i in range(len(t)):
        y*=phase[i]
        x*=stages[i%5] if i else half
        bright=x[0]*u[0]
        for k in range(1,m):
            bright+=x[k]*u[k]
        # exact rotation of the symmetric mode and the central mode
        x+=u*((a[i]-1)*bright+b[i]*y)
        y=a[i]*y+b[i]*bright
    # last diagonal half-flow leaves every reported population unchanged
    q=np.column_stack((abs(y)**2,abs(x.T)**2))
    assert abs(q.sum(axis=1)-1).max()<1e-9
    return q
def ode(x,p,T,r,broken):
    m=len(p)
    d=np.diag(np.r_[0.,x/(x+p)])
    def f(t,v):
        s=t/T
        d[0,0]=-.2+1.4*s*s*(3-2*s)
        d[0,1:]=d[1:,0]=.4*np.sin(np.pi*s)**r/np.sqrt(m)
        if broken: d[-1,0]=d[0,-1]=0.
        return -1j*(d@v)
    sol=solve_ivp(f,(0,T),np.eye(m+1,dtype=complex)[0],method='DOP853',rtol=2e-11,atol=1e-13)
    assert sol.success
    return abs(sol.y[:,-1])**2
def coeff(p,r):
    n=2*r
    m=len(p)
    k=1.3715 if r==2 else .83335
    def integrand(a):
        A=.32*np.pi**n/(m*(1.2-a/(1+a)))
        return (m-1)*(m-2)*(1-a)**(m-3)*(1+a)**2*A**(1/(n+1))
    v,err=quad(integrand,0.,1.,epsrel=1e-12,epsabs=1e-12)
    assert err<1e-9
    return k,v
def labels(q):
    # Require two readings, with any additional sharing kept separate in the table.
    leaves=q[:,1:]
    pair=np.sort(np.argsort(leaves,axis=1)[:,-2:],axis=1)+1
    cap=(leaves.max(axis=1)<=.75)
    num=(leaves>=.20).sum(axis=1)
    return np.where(cap & (num>=2),10*pair[:,0]+pair[:,1],0),cap,num

if __name__=='__main__':
    nom=np.array([.6,.3,.1])
    hold=np.array([.5,.25,.15,.10])
    design=[(nom,t,2,False) for t in (128,512,2048)]+[(hold,512,2,False),(nom,512,1,False),(nom,512,2,True)]
    data,checks,parts,probes=[],[],[],[]
    for p,T,r,broken in design:
        m=len(p)
        base=dict(m=m,T=T,taper=r,last_off=int(broken))
        X=simplex(m,14,8411+m)
        Y=np.vstack((p,X[:31],(1-1/T)*p+np.eye(m)/T))
        c=pulse(Y,p,T,r,1.25,broken)
        f=pulse(Y,p,T,r,.625,broken)
        # sample exact tie and an off-tie case independently
        for j in (0,1,len(Y)-1):
            o=ode(Y[j],p,T,r,broken)
            checks.append(dict(**base,index=j,coarse=max(abs(o-c[j])),fine=max(abs(o-f[j])),
                            mesh=abs(c-f).max(),mass=abs(f.sum(axis=1)-1).max()))
        print(checks[-1],flush=True)
        q=pulse(X,p,T,r,1.25,broken)
        k,v=coeff(p,r)
        scale=T**(-2*r/(2*r+1))
        id0,cap,num=labels(q)
        # Discretization control for rows closest to the two decision thresholds.
        margin=np.minimum(abs(q[:,1:].max(axis=1)-.75),abs(np.sort(q[:,1:],axis=1)[:,-2]-.20))
        near=np.argsort(margin)[:96]
        fine=pulse(X[near],p,T,r,.625,broken)
        id2,cap2,_=labels(fine)
        probes.append(dict(**base,rows=len(near),max_change=abs(fine-q[near]).max(),
            pair_changes=sum(id0[near]!=id2),cap_changes=sum(cap[near]!=cap2),norm=abs(q.sum(axis=1)-1).max()))
        for N in (4096,8192,16384):
            inc=id0[:N]>0
            C=cap[:N]
            count=inc.sum()
            common=dict(**base,points=N)
            estimate=(1-p@p)*k*v*scale
            data.append(dict(**common,cap=C.mean(),two=inc.mean(),three=np.mean(C & (num[:N]>=3)),
                          incomplete=np.mean(C & ~inc),q0=q[:N,0].mean(),
                          center_over_2pct=np.mean(q[:N,0]>.02),max_q0=q[:N,0].max(),
                          nominal=estimate,low=estimate*(1-.00025/k),high=estimate*(1+.00025/k),
                          scaled=C.mean()/scale,constant=estimate/scale))
            for i,j in combinations(range(m),2):
                code=(i+1)*10+j+1
                n=sum(id0[:N]==code)
                frac=2*p[i]*p[j]/(1-p@p)
                parts.append(dict(**common,pair=code,events=n,mass=n/N,fraction=n/count if count else 0.,
                                  nominal=estimate*frac,ratio_target=frac))
    save(name+'-data',data)
    save(name+'-trials',parts)
    save(name+'-ode',checks)
    save(name+'-mesh',probes)
    fig,(a,b)=figure(name,'Which two meters share the transfer?',(10.45,4.1))
    keep=lambda z:z['points']==16384 and z['m']==3 and z['taper']==2 and z['last_off']==0
    nominal=[z for z in data if keep(z)]
    t=[z['T'] for z in nominal]
    a.loglog(t,[z['nominal'] for z in nominal],ls='--',color=gray,label='Leading prediction')
    a.loglog(t,[z['two'] for z in nominal],'o',color=blue,ms=6,label='Two meters ≥ 20%, max ≤ 75%')
    a.set_xticks(t,[str(z) for z in t],minor=False)
    a.set_yticks([.01,.02,.04,.08,.16],['1%','2%','4%','8%','16%'])
    a.minorticks_off()
    a.set(xlabel='Sweep duration',ylabel='Fraction of all inputs',title='60 / 30 / 10 preparation')
    a.legend(fontsize=9)
    for i,code,c in [(0,12,blue),(1,13,green),(2,23,orange)]:
        rows=[z for z in parts if keep(z) and z['pair']==code]
        b.plot(t,[z['fraction'] for z in rows],'o-',color=c,label=f'{code//10} and {code%10}')
        b.axhline(rows[0]['ratio_target'],ls=':',color=c)
    b.set_xscale('log')
    b.set_xticks(t,[str(z) for z in t])
    b.minorticks_off()
    b.set(ylim=(0,.85),xlabel='Sweep duration',ylabel='Fraction of sharing records',title='Dotted lines give the limiting ratios')
    b.legend(ncol=3,fontsize=9,loc='upper center')
    finish(fig,name)
    print(max(z['coarse'] for z in checks),max(z['max_change'] for z in probes))
