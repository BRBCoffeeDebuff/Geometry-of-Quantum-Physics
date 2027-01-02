"""Finite delay menus. Two-order propagation, exact integer labels and independent LP."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog
from collections import Counter
from math import ceil
name='finitewait'
pi=np.pi
rng=np.random.default_rng(89002)


def menu(M,kind):
    # Integer phases in units of pi / den, with multiplicities after reflection.
    den=M+1
    if kind=='half':
        u=[(M+2*j)% (2*den) for j in range(den)]
    elif kind=='floor':
        den=2*ceil((M+1)/4)
        u=list(range(1,2*den,2))
    else:
        u=list(range(2,2*den,2))
    counts=Counter(min(k,2*den-k) for k in u)
    return den,list(sorted(counts)),np.array([counts[k]/len(u) for k in sorted(counts)])


def device(n,theta):
    # Arbitrary superposition over initial energies. Translate by one in
    # single-particle frequency units on every constituent. No wrap-around.
    if n==0:
        return 0.
    f=.025+np.arange(5)
    psi=rng.normal(size=len(f))+1j*rng.normal(size=len(f))
    psi/=np.linalg.norm(psi)
    after=np.pad(psi,(n,0))*np.exp(-1j*theta*(f[0]+np.arange(n+len(f))))
    before=np.pad(psi*np.exp(-1j*theta*f),(n,0))
    return np.linalg.norm(after-before)**2/4


def discrete_game(M):
    angles=np.arange(16*(M+1)+1)*pi/(16*(M+1))
    F=(1-np.cos(np.outer(np.arange(1,M+1),angles)))/2
    w=angles.size
    obj=np.r_[np.zeros(w),-1.]
    sol=linprog(obj,A_ub=np.column_stack([-F,np.ones(M)]),b_ub=np.zeros(M),
                A_eq=[np.r_[np.ones(w),0]],b_eq=[1.],method='highs')
    assert sol.success
    # Check exact calibration while excluding the final required node.
    L=16*M
    fit=[]
    for m in (L,L+1):
        eq=np.vstack((np.ones(m),F[:,:m]))
        t=linprog(np.ones(m),A_eq=eq,b_eq=np.r_[1,.5*np.ones(M)],method='highs')
        assert t.success or t.status==2
        fit.append(int(t.success))
    assert fit==[0,1]
    return -sol.fun,fit


rows,settings,checks,curve=[],[],[],[]
for M in [*range(1,17),20,24,32,48,64,101]:
    lp=np.nan
    if M<=24:
        lp,fit=discrete_game(M)
        assert abs(lp-(M+1)/(2*M))<1e-7
        checks.append(dict(cap=M,best_LP=lp,at_deadline=fit[1],one_step_short=fit[0]))
    for kind in ['half','floor','best']:
        den,nodes,p=menu(M,kind)
        th=np.array(nodes)*pi/den
        assert abs(p.sum()-1)<1e-12
        k={'half':ceil((M+1)/2),'floor':ceil((M+1)/4),'best':ceil(M/2)}[kind]
        assert len(nodes)==k
        for num,prob in zip(nodes,p):
            settings.append(dict(cap=M,design=kind,numerator=num,denominator=den,probability=prob))
        ns=np.arange(2*(M+1)+5)
        ref=(1-np.cos(np.outer(ns,th)))@p/2
        active=ref[1:M+1]
        if kind=='half':
            assert max(abs(active-.5))<1e-12 and abs(th[-1]/pi-M/(M+1))<1e-12
        if kind=='floor':
            assert min(active)>=.5-1e-12
        if kind=='best':
            assert max(abs(active-(M+1)/(2*M)))<1e-12
        err=0.
        for n in (ns if M<=16 else [0,1,M-1,M,M+1,2*M+2]):
            value=np.dot(p,[device(int(n),u) for u in th])
            err=max(err,abs(ref[n]-value))
            if M==7:
                curve.append(dict(design=kind,n=n,warning=value,cosine_model=ref[n]))
        assert err<1e-9
        zeros=ns[(ns>M)&(abs(ref)<1e-10)]
        rows.append(dict(cap=M,design=kind,settings=len(nodes),last_over_pi=th[-1]/pi,
                         worst=active.min(),largest=active.max(),next=ref[M+1],
                         first_blind=next(iter(zeros),''),direct_error=err))
save(name+'-data',rows)
save(name+'-settings',settings)
save(name+'-lp',checks)
save(name+'-scan',curve)
# Break choice independence while preserving the menu and a fair n=1/n=3 histogram.
den,nodes,p=menu(3,'half')
trials=[]
for setting,n in enumerate([1,3]):
    trials.append(dict(angle_over_pi=nodes[setting]/den,correlated_n=n,
                       correlated=device(n,nodes[setting]*pi/den),
                       independent=np.mean([device(j,nodes[setting]*pi/den) for j in [1,3]])))
assert max(abs(row['correlated']-(1-np.sqrt(.5))/2) for row in trials)<1e-12
save(name+'-trials',trials)
print('max direct error',max(t['direct_error'] for t in rows))
print('max LP error',max(abs(t['best_LP']-(t['cap']+1)/(2*t['cap'])) for t in checks))
fig,(a,b)=figure(name,'With seven possible positive counts, two delays can warn and four can calibrate',(11.3,4.05))
for kind,label,color,marker in [('floor','At least half',orange,'s'),('half','Exactly half',blue,'o'),
                                ('best','Best minimum',green,'^')]:
    q=[row for row in rows if row['design']==kind and row['cap']<=16]
    a.plot([v['cap'] for v in q],[v['settings'] for v in q],lw=.9,marker=marker,ms=9 if kind=='floor' else (6 if kind=='half' else 4),label=label,color=color,markerfacecolor='none' if kind!='best' else color)
    s=[row for row in curve if row['design']==kind and row['n']<=12]
    b.plot([v['n'] for v in s],[v['warning'] for v in s],color=color,ls='none',marker=marker,
           markersize=8 if kind=='floor' else 5,markerfacecolor='none' if kind=='floor' else color)
a.set(xlabel='Largest possible count',ylabel='Minimum distinct delays',xticks=[1,4,7,10,13,16],ylim=(.5,10.4))
a.legend(fontsize=8.6)
b.axvspan(7.5,12.5,color=gray,alpha=.09,zorder=-3)
b.text(10,.86,'Outside the cap',ha='center',fontsize=9)
b.set(xlabel='Actual count for a menu designed up to seven',ylabel='Warning probability',
      xlim=(-.5,12.5),ylim=(-.05,1.08),xticks=range(13))
finish(fig,name)
