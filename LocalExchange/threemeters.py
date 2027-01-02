"""Several close frequencies. The auxiliary complex contour is only a solver."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import qmc
from itertools import permutations
from sharingpair import pulse
name='threemeters'
n=4
def rotated(Z,steps=240,L=3.6,beta=np.pi/20):
    # Remove the bright scalar phase. Traverse y=r exp(-i beta) inwards.
    W=Z-Z.mean(axis=1,keepdims=True)
    e=np.exp(-1j*beta)
    t=np.linspace(L,0.,steps+1)
    free=np.exp(-1j*(e*L/steps)*W)
    damp=np.exp(1j*e**(n+1)*np.diff(t**(n+1))/(n+1))
    u=np.sqrt(free)
    for j,d in enumerate(damp):
        b=u.mean(axis=1,keepdims=True)
        u=d*u+(1-d)*b
        if j+1<steps: u*=free
    u*=np.sqrt(free)
    q=abs(u)**2
    return q/q.sum(axis=1,keepdims=True)
def real(z,L):
    k=len(z)
    d=z-np.mean(z)
    def rhs(t,u): return 1j*(d*u+t**n*(u-u.mean()))
    start=np.ones(k,dtype=complex)/np.sqrt(k)
    sol=solve_ivp(rhs,(L,0),start,rtol=2e-10,atol=1e-12,method='DOP853')
    assert sol.success
    return abs(sol.y[:,-1])**2

if __name__=='__main__':
    cases=[[0,1.3715],[0,0,0],[0,.5,1],[0,.1,1.6],[0,0,1.4],[0,4,6],[0,.1,.5,1.2]]
    checks=[]
    for z in cases:
        x=np.asarray(z)[None,:]
        a=rotated(x)[0]
        b=rotated(x,480)[0]
        c=rotated(x,960,4.2,np.pi/24)[0]
        for L in (4,6,8):
            actual=real(x[0],L)
            checks.append(dict(case=' '.join(map(str,z)),cut=L,step=max(abs(a-b)),
                ray=max(abs(b-c)),real=max(abs(c-actual)),least=min(c),realmin=min(actual),
                norm=abs(actual.sum()-1)))
    save(name+'-checks',checks)
    cross=brentq(lambda v:rotated(np.array([[0.,v]]),960)[0,1]-.25,.7,2.)
    print('profile',cross,max(z['real'] for z in checks if z['cut']==8),flush=True)
    def vol(R,M,steps):
        # By permutation symmetry integrate the ordered half-square.
        t=(np.arange(M)+.5)*(R/M)
        a,b=np.triu_indices(M)
        Z=np.array([np.zeros(len(a)),t[a],t[b]]).T.copy()
        w=rotated(Z,steps).min(axis=1)
        ok=w>=.2
        area=((a!=b)+.5*(a==b))[ok].sum()*(R/M)**2
        return dict(radius=R,intervals=M,steps=steps,volume=area,largest=t[b[ok]].max(),
                    root=cross),t,a,b,w
    rows=[]
    for R,M,steps in [(4,96,160),(4,192,160),(4,192,320),(4,384,320),(8,192,160),(12,288,160)]:
        res,t,i,j,w=vol(R,M,steps)
        rows.append(res)
        if M==384:
            field=np.full((M,M),np.nan)
            field[j,i]=w
    save(name+'-data',rows)
    vol3=rows[3]['volume']
    print(rows,flush=True)
    def sample(p,T,R,h):
        # Six disjoint order regions in score coordinates, constant Jacobian per region.
        B=(.16*np.pi**n/.7)**(1/(n+1))
        stretch=4*B*T**(-n/(n+1))
        a,b=qmc.Sobol(2,scramble=True,seed=8412).random_base2(h).T
        v=R*a*a
        Z=stretch*np.array([np.zeros_like(a),v*b,v]).T
        X=[]
        for order in permutations(range(3)):
            gaps=Z[:,np.argsort(order)]
            X.append((1-(gaps@p)[:,None]+gaps)*p)
        X=np.vstack(X)
        weights=np.tile(2*R**2*a**3,6)
        use=(X>=0.).all(axis=1)
        qs=np.zeros((len(X),4))
        qs[use]=pulse(X[use],p,T,2,1.25)
        keep=(qs[:,1:]>=.20).all(axis=1)
        J=2*np.prod(p)*stretch**2
        coef=12*np.prod(p)*(4*B)**2*vol3
        ans=[]
        for k in [h-1,h]:
            take=np.arange(len(X))%(2**h)<2**k
            mass=J*weights[take&keep].sum()/2**k
            ans.append(dict(p1=p[0],T=T,radius=R,per_order=2**k,valid=sum(use&take),
                kept=sum(keep&take),mass=mass,scaled=mass*T**1.6,limit=coef,
                leading=coef*T**(-1.6),farthest=np.tile(v,6)[take&keep].max(),
                max_center=qs[take&keep,0].max(),norm=max(abs(qs[use&take].sum(axis=1)-1))))
        return ans
    trials=[]
    for T in [128,512,2048]:
        trials+=sample(np.array([.6,.3,.1]),T,4,11)
        trials+=sample(np.array([.6,.3,.1]),T,8,9)
        print(trials[-3],flush=True)
    trials+=sample(np.array([.5,.3,.2]),512,4,11)
    save(name+'-trials',trials)
    fig,(a,b)=figure(name,'A third large deposit costs a second near tie',(10.7,4.3))
    f=a.imshow(field,origin='lower',extent=[0,4,0,4],cmap='viridis',vmin=0,vmax=1/3)
    axis=(np.arange(len(field))+.5)*4/len(field)
    a.contour(axis,axis,field,levels=[.2],colors=['white'],linewidths=1.7)
    a.set(xlim=(0,2.55),ylim=(0,2.55),xlabel='Second scaled spacing',ylabel='Third scaled spacing',title='Smallest of the three shares')
    a.text(1.13,.36,'Ordered gaps\nabove diagonal',fontsize=9,color=gray)
    fig.colorbar(f,ax=a,shrink=.8)
    use=[z for z in trials if z['p1']==.6 and z['per_order']==2048]
    T=np.array([z['T'] for z in use])
    b.loglog(T,[z['leading'] for z in use],color=gray,ls='--',label='Leading power')
    b.loglog(T,[z['mass'] for z in use],color=blue,marker='o',label='Full sweep in sampled region')
    b.set_xticks(T,[str(z) for z in T])
    b.minorticks_off()
    b.set(xlabel='Sweep duration',ylabel='Probability mass',title='All three receive at least 20%')
    b.legend(fontsize=9)
    finish(fig,name)
