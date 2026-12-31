"""38W. Two signed rotor momenta fed by one circular mode. Dimensionless."""
from itertools import product
from math import pi, sqrt, exp, log, ceil
import numpy as np
from scipy.linalg import eigh,expm
from scipy.special import jv
from scipy.integrate import solve_ivp
from common import save


def transfer(n,p,eta,g,L=8,area=pi/2,v=1.,phase=0.,gain=1.):
    # Fixed incident sector. Never discard a negative angular momentum.
    states=[z for z in product(range(-L,L+1),repeat=2) if sum(z)<=n]
    k=np.array(states)
    ix={z:i for i,z in enumerate(states)}
    J=k.sum(axis=1)
    photon=n-J
    E=(1-eta)*(k*k).sum(axis=1)+eta*J**2
    H=np.diag(E-v*J)
    for i,(x,y) in enumerate(states):
        if photon[i]:
            for z,u in [((x+1,y),sqrt(p)),((x,y+1),sqrt(1-p))]:
                if z in ix:
                    H[i,ix[z]]=H[ix[z],i]=-g*gain*u*sqrt(photon[i])
    w,U=eigh(H,driver="evd")
    b=U@(np.exp(-1j*w*area/g)*U[ix[(0,0)]])
    mass=abs(b)**2
    net=mass@(E-v*J)
    switch=-np.vdot(b,(H@b)-(E-v*J)*b).real
    assert abs(mass.sum()-1)<1e-10 and abs(net-switch)<1e-9
    b*=np.exp(1j*k[:,1]*phase)
    def val(z):
        return mass[ix[z]] if z in ix else 0.
    x,y=val((1,0)),val((0,1))
    abnormal=np.any((k!=0)&(k!=1),axis=1)
    data=dict(blank=val((0,0)),first=x,second=y,both=val((1,1)),
              other=mass[abnormal].sum(),total_one=mass[J==1].sum(),
              single=x+y,share=x/(x+y) if x+y>1e-12 else '',
              remaining=mass@photon,kinetic=mass@E,net_work=net,
              switch_residual=net-switch,boundary=mass[np.max(abs(k),axis=1)==L].sum())
    return data,dict(zip(states,b))


def resonant(n,weights,block):
    # Atomic comparator with independent spin saturation or shared blockade.
    m=len(weights)
    states=[k for k in product((0,1),repeat=m) if sum(k)<=n and (not block or sum(k)<=1)]
    B=np.zeros((len(states),len(states)))
    for i,a in enumerate(states):
        for j,b in enumerate(states):
            diff=np.subtract(b,a)
            if sum(diff)==1 and min(diff)>=0:
                B[j,i]=sqrt((n-sum(a))*np.dot(diff,weights))
    z=expm(.5j*pi*(B+B.T))[:,0]
    return {r:sum(abs(c)**2 for c,b in zip(z,states) if sum(b)==r) for r in range(m+1)}


def reference(n,eta,area=pi/2):
    if n==0:
        return 1.,0.,0.
    if eta==1:
        x=np.sqrt(2*n)*area
        return jv(0,x)**2,2*jv(1,x)**2,0.
    if eta==0 and n>=2:
        f=np.sqrt(2*n-1)
        return (((n-1)+n*np.cos(f*area))/(2*n-1))**2, n*np.sin(f*area)**2/(2*n-1), (
               n*(n-1)*(1-np.cos(f*area))**2/(2*n-1)**2)
    return np.cos(np.sqrt(n)*area)**2,np.sin(np.sqrt(n)*area)**2,0.


def evolution():
    rows=[]
    for eta in [0.,.5,1.]:
        for n in [0,1,2,3]:
            for g in [1/8,1/16,1/32,1/64,1/128]:
                y,_=transfer(n,.5,eta,g,L=11 if eta==1 else 8)
                a,b,c=reference(n,eta)
                rows.append(dict(eta=eta,n=n,g=g,**y,limit_blank=a,limit_single=b,
                                 limit_both=c,limit_other=1-a-b-c))
                if eta!=1:
                    m=resonant(n,[.5,.5],eta>0)
                    assert max(abs(m[j]-t) for j,t in enumerate([a,b,c]))<1e-10
    save('rings-data',rows)
    meta=[]
    for eta in [0.,.5]:
        for n in [0,1,2,3]:
            for weights in [[.5,.5],[.7,.3],[.9,.1],[.6,.3,.1],[1/3]*3]:
                out=resonant(n,weights,eta>0)
                meta.append(dict(eta=eta,n=n,m=len(weights),first_gain=weights[0],
                                 blank=out[0],single=out[1],double=out[2],triple=out.get(3,0.)))
    save('rings-atom',meta)
    p,q=[next(v['both'] for v in rows if v['g']==1/64 and v['n']==2 and v['eta']==eta)
         for eta in (0.,.5)]
    delta=(p-q)/2-.02
    assert delta>0
    size=ceil(log(200)/(2*delta**2))
    save('rings-test',[dict(additive=p,shared=q,threshold=(p+q)/2,adverse=.02,
                     launches_per_arm=size,family_bound=2*exp(-2*size*delta**2))])


def controls():
    rows,refine,scan=[],[],[]
    for eta in [0.,.5,1.]:
        for n in [1,2]:
            for p,tag,kw in [(.7,'base',{}),(.3,'swap',{}),(.9,'high',{}),(1.,'one_link',{}),
                        (.7,'rotate',dict(phase=1.23)),(.7,'detune',dict(v=1.02)),
                        (.7,'uncoupled',dict(gain=0.))]:
                y,z=transfer(n,p,eta,1/64,L=11 if eta==1 else 8,**kw)
                rows.append(dict(n=n,eta=eta,p=p,tag=tag,**y))
            assert abs(rows[-7]['first']-rows[-6]['second'])<1e-9
            assert abs(rows[-7]['first']-rows[-3]['first'])<1e-9
        for n in [1,2,3]:
            ref,_=transfer(n,.5,eta,1/64,L=14)
            for L in [1,2,3,4,6,8,11]:
                y,_=transfer(n,.5,eta,1/64,L=L)
                diff=max(abs(y[l]-ref[l]) for l in ('first','second','blank','both','other','total_one'))
                refine.append(dict(n=n,eta=eta,cut=L,probability_change=diff,
                                   work_change=abs(ref['net_work']-y['net_work']),edge=y['boundary']))
                if L==(11 if eta==1 else 8):
                    assert diff<1e-9
    save('rings-controls',rows)
    save('rings-grid',refine)
    for g in [1/16,1/64]:
        for eta in np.unique(np.r_[0,np.geomspace(1e-4,.4,35),.5,.7,.9,.99,1.]):
            val,_=transfer(2,.5,eta,g,L=10)
            scan.append(dict(g=g,eta=eta,**val))
    save('rings-scan',scan)


def tensor(n,p,eta,g,L,phase,tol):
    # Evolve unconstrained photon and rotor indices in the free interaction picture.
    k=np.arange(-L,L+1)
    num=np.arange(n+2*L+1)
    phot=np.sqrt(num[1:])
    x,y=np.meshgrid(k,k,indexing='ij')
    E=x*x+y*y+2*eta*x*y
    A=np.zeros((len(k),len(k),len(num)),complex)
    A[L,L,n]=1.
    shifts=[(np.s_[:-1,:,:],np.s_[1:,:,:],sqrt(p)),
            (np.s_[:,:-1,:],np.s_[:,1:,:],sqrt(1-p)*np.exp(1j*phase))]
    gaps=[np.diff(E,axis=j)[:,:,None]-1 for j in range(2)]
    def rhs(t,state):
        a=state.reshape(A.shape)
        b=np.zeros_like(a)
        for j,(lower,upper,u) in enumerate(shifts):
            v=u*np.exp(1j*t*gaps[j])
            b[upper][:,:,:-1]+=v*(a[lower][:,:,1:]*phot)
            b[lower][:,:,1:]+=v.conj()*(a[upper][:,:,:-1]*phot)
        return 1j*g*b.ravel()
    T=pi/(2*g)
    sol=solve_ivp(rhs,(0,T),A.ravel(),method='DOP853',rtol=tol,atol=tol/25)
    assert sol.success
    v=sol.y[:,-1].reshape(A.shape)*np.exp(-1j*T*(E[:,:,None]+num-n))
    return len(sol.t)-1,v


def checks():
    rows=[]
    for n,p,eta,phase in [(2,.5,0.,0.),(2,.5,.5,0.),(1,.7,.5,.6),(2,.5,1.,0.)]:
        g=1/64
        L=3
        _,b=transfer(n,p,eta,g,L,phase=phase)
        for tol in [1e-7,1e-10,1e-12]:
            steps,u=tensor(n,p,eta,g,L,phase,tol)
            v=np.zeros_like(u)
            for (x,y),a in b.items():
                v[x+L,y+L,n-x-y]=a
            rows.append(dict(n=n,p=p,eta=eta,phase=phase,cut=L,tolerance=tol,steps=steps,
                             probability_change=np.max(abs(abs(u)**2-abs(v)**2)),
                             amplitude_change=np.linalg.norm(u-v)))
        assert max(rows[-1]['probability_change'],rows[-1]['amplitude_change'])<1e-9
    save('rings-rk',rows)


if __name__=='__main__':
    evolution()
    controls()
    checks()
