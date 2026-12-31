"""38U. Direct light-rotor exchange. All frequencies in rotor units."""
from math import pi,ceil,exp,log
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from common import save


def angles(d):
    a=np.zeros(1)
    while len(a)<d:
        a=np.r_[a,a+2*pi/3,a]
    assert len(a)==d
    return a


def sector(n,g,area,phi,L=32,omega=1.,gain=1.,hand=1,refine=False):
    # k counts light units removed. Keep every positive k up to n and a
    # numerical cutoff only on the negative side. Drop common n*omega.
    k=np.arange(-L,n+1)
    tau=area/g
    c=g*gain*np.sqrt(n-k[:-1])
    w,U=eigh_tridiagonal(k*k-omega*k,-c)
    if refine:
        # Tiny near-resonant eigenfrequencies accumulate large phase errors.
        V=U.astype(np.longdouble)
        w=np.array(((k*k-omega*k)@(V*V)-2*c@(V[:-1]*V[1:]))/(V*V).sum(axis=0),float)
    A=(U*np.exp(-1j*tau*w))@U.T
    u=np.zeros(len(k),complex)
    u[L]=1
    work=absolute=0.
    old=0.
    boundary=0.
    def energy(theta):
        return -2*np.real(np.exp(1j*theta)*np.vdot(u[1:],c*u[:-1]))
    for theta in phi:
        change=energy(theta)-old
        work+=change
        absolute+=abs(change)
        f=np.exp(1j*theta*k)
        # Bound the integrated omitted link using the spectral expansion.
        boundary+=tau*g*abs(gain)*np.sqrt(n+L+1)*np.sum(abs(U[0]*(U.T@(u*f.conj()))))
        u=f*(A@(u*f.conj()))
        old=energy(theta)
    work-=old
    absolute+=abs(old)
    p=abs(u)**2
    assert abs(p.sum()-1)<1e-10
    kinetic=p@(k*k)
    light=p@(n-k)
    delta=kinetic+omega*(light-n)-work
    assert abs(delta)<1e-9
    hit=p[k==1].sum()
    return dict(plus=p[hand*k==1].sum(),minus=p[hand*k==-1].sum(),
                exchanged=hit,rest=p[L],created=p[:L].sum(),multi=p[L+2:].sum(),
                rotor=kinetic,output=light,mean_momentum=hand*(p@k),
                net_work=work,absolute_mean_switches=absolute,balance_delta=delta,
                edge_estimate=boundary,
                hit_phase=np.angle(u[L+1]) if hit>1e-12 else ''),u


def joint(n,g,area,phi,L,tol,hand=1):
    # Independent product space in free interaction picture, no sector labels.
    k=np.arange(-L,L+1)
    N=n+L+1
    u=np.zeros((len(k),N),complex)
    u[L,n]=1
    annihilation=np.sqrt(np.arange(1,N))
    left,right=(slice(None,-1),slice(1,None)) if hand==1 else (slice(1,None),slice(None,-1))
    gap=k[right]**2-k[left]**2-1
    tau=area/g
    steps=0
    for j,theta in enumerate(phi):
        def rhs(t,y):
            v=y.reshape(len(k),N)
            h=np.exp(1j*(theta+gap*t))[:,None]*annihilation
            z=np.zeros_like(v)
            z[right,:-1]=h*v[left,1:]
            z[left,1:]+=h.conj()*v[right,:-1]
            return 1j*g*z.ravel()
        sol=solve_ivp(rhs,(j*tau,(j+1)*tau),u.ravel(),method='DOP853',rtol=tol,atol=tol/20)
        assert sol.success
        steps+=len(sol.t)-1
        u=sol.y[:,-1].reshape(len(k),N)
    e=k[:,None]**2+np.arange(N)-n
    return steps,u*np.exp(-1j*e*tau*len(phi))


def audit(n,g,area,d,L=32,**kw):
    v,u=sector(n,g,area,angles(d),L,**kw)
    z=area*np.sqrt(n)
    projected=1-np.cos(z)**(2*d)
    Y=4*d*g*(np.sqrt(n+1)+d*g)
    err=2*d*g*(np.sqrt(n+1)+g)*np.sqrt(1+(n+1)*area**2)
    return dict(n=n,g=g,pieces=d,area=area,duration=d*area/g,projected=projected,
                distance_bound=err,net_bound=Y*Y/2,**v)


def study():
    rows,grid=[],[]
    for setting,d,a,g,inputs in [('primary',9,pi/4,1/128,[0,1,2,3,4,5,9,16,17]),
                ('range3',9,pi/(2*np.sqrt(3)),3**-4,[0,1,2,3,12]),
                ('range9',81,pi/6,9**-4,[*range(10),36])]:
        for n in inputs:
            val=audit(n,g,a,d)
            assert abs(val['net_work'])<=val['net_bound']+1e-9
            assert np.sqrt(max(0.,1-val['exchanged']))<=np.sqrt(max(0.,1-val['projected']))+val['distance_bound']+1e-9
            flat=sector(n,g,a,np.zeros(d))[0]
            rows.append(dict(series=setting,flat=flat['exchanged'],**val))
            for L in [1,2,4,8,16,48]:
                x=audit(n,g,a,d,L)
                grid.append(dict(series=setting,n=n,L=L,
                                 hit_delta=abs(val['exchanged']-x['exchanged']),
                                 energy_delta=abs(val['rotor']-x['rotor']),
                                 work_delta=abs(val['net_work']-x['net_work'])))
                if L==48:
                    assert max(list(grid[-1].values())[3:])<1e-9
    save('debit-data',rows)
    save('debit-grid',grid)
    strength=[]
    for n in [0,1,4,16]:
        for d in [1,3,9,27]:
            for g in [1/8,1/32,1/128,1/512,1/2048]:
                strength.append(audit(n,g,pi/4,d))
    save('debit-strength',strength)


def controls():
    tests=[]
    for name,kw in [('on',{}),('flat',{}),('reversed',dict(hand=-1)),
                    ('strong',dict(gain=1.05)),('weak',dict(gain=.95)),
                    ('fast',dict(omega=1.01)),('slow',dict(omega=.99)),('off',dict(gain=0.))]:
        a=angles(9)
        v,_=sector(1,1/128,pi/4,0*a if name=='flat' else a,**kw)
        tests.append(dict(label=name,**v))
    save('debit-controls',tests)
    p,q=[v['plus'] for v in tests[:2]]
    t=(p-q)/2-.02
    assert t>0
    N=ceil(log(200)/(2*t*t))
    save('debit-test',[dict(shaped=p,flat=q,threshold=(p+q)/2,bias=.02,
                            trials_per_arm=N,total_risk=2*exp(-2*N*t*t))])
    check=[]
    for n,hand in [(0,1),(1,1),(2,-1)]:
        L=4
        g,a,b=1/128,pi/4,angles(9)
        _,u=sector(n,g,a,b,L,hand=hand)
        k=np.arange(-L,n+1)
        expected=np.zeros((2*L+1,n+L+1),complex)
        expected[L+hand*k,n-k]=u
        for tol in [1e-7,1e-10,1e-12]:
            steps,y=joint(n,g,a,b,L,tol,hand)
            check.append(dict(n=n,hand=hand,L=L,rtol=tol,steps=steps,
                         probability_delta=np.max(abs(abs(y)**2-abs(expected)**2)),
                         state_delta=np.linalg.norm(y-expected)))
        assert max(check[-1]['state_delta'],check[-1]['probability_delta'])<1e-9
    save('debit-rk',check)


def pair(n,K):
    a=pi*np.sqrt(n/K)/2
    U=np.array([[np.cos(a),1j*np.sin(a)],[1j*np.sin(a),np.cos(a)]])
    Z=np.diag([1,np.exp(2j*pi/3)])
    V=U.copy()
    depth=0
    while 3**depth<K*K:
        V=V@Z@V@Z.conj()@V
        # Construct the second column from unitarity to avoid recursive drift.
        x,y=V[:,0]/np.linalg.norm(V[:,0])
        V=np.array([[x,-y.conjugate()],[y,x.conjugate()]])
        depth+=1
    assert 3**depth==K*K
    if K<=81:
        s=np.array([1.,0.])
        for phi in angles(K*K):
            B=np.diag([1,np.exp(1j*phi)])
            s=B@U@B.conj()@s
        assert np.linalg.norm(s-V[:,0])<1e-9
    return V[1,0]


def phase_test():
    results,checks=[],[]
    for K in [3**s for s in range(2,11)]:
        for method in ['pair','rotor']:
            if method=='rotor' and K>27:
                continue
            def coefficient(n):
                if method=='pair':
                    return pair(n,K)
                for refine in [False,True]:
                    _,z=sector(n,K**-4,pi/(2*np.sqrt(K)),angles(K*K),refine=refine)
                    _,w=sector(n,K**-4,pi/(2*np.sqrt(K)),angles(K*K),L=10,refine=refine)
                    checks.append(dict(K=K,n=n,refined=int(refine),amplitude_delta=abs(z[33]-w[11]),
                                       hit_delta=abs(abs(z[33])**2-abs(w[11])**2)))
                assert abs(z[33]-w[11])<1e-9
                return z[33]
            x,y,z=[coefficient(n) for n in (1,3,9)]
            A=np.angle(y/x)
            B=np.angle(z/y)
            results.append(dict(K=K,method=method,p1=abs(x)**2,p3=abs(y)**2,p9=abs(z)**2,
                            first=A,second=B,invariant=np.angle(np.exp(1j*(B-3*A))),
                            joint13=abs(x-1j*y)**2/4,joint39=abs(y-1j*z)**2/4))
    save('debit-phase',results)
    save('debit-precision',checks)


if __name__=='__main__':
    study()
    phase_test()
    controls()
