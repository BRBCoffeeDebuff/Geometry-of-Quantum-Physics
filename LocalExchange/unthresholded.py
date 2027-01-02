"""No sharing threshold. Integrate the whole simplex in ordered score coordinates."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.stats import qmc
from itertools import permutations
from sharingpair import pulse
from threemeters import rotated
name='unthresholded'
p=np.array([.60,.30,.10])
B=(.16*np.pi**4/.7)**.2
def integral(L,M,S):
    t=(np.arange(M)+.5)*(L/M)
    i,j=np.triu_indices(M)
    Z=np.array([0*t[i],t[i],t[j]]).T.copy()
    w=np.prod(rotated(Z,S),axis=1)
    v=sum(w*np.where(i==j,.5,1))*(L/M)**2
    return dict(radius=L,points=M,steps=S,volume=v,constant=6*12*np.prod(p)*(4*B)**2*v,
           last_row=sum(w[j==M-1])*(L/M)**2)
rows=[]
for R,N,S in [(4,80,160),(8,160,160),(12,240,160),(8,160,320),(8,320,320)]:
    rows.append(integral(R,N,S))
save(name+'-profile',rows)
C=rows[-1]['constant']
print('profile',rows,flush=True)
def full(T,seed,M):
    s,x=qmc.Sobol(2,scramble=True,seed=seed).random_base2(M).T
    stretch=4*B*T**(-.8)
    cases=[]
    for a,b,c in permutations(range(3)):
        # v_2=s*v_3, v_3=stretch*t/(1-t), exactly 0<=v_3<=1/(p_b*s+p_c).
        end=1/(1+stretch*(p[b]*s+p[c]))
        t=end*x
        r=stretch*t/(1-t)
        v=np.zeros((len(t),3))
        v[:,b]=r*s
        v[:,c]=r
        X=p*(v+1-(v@p)[:,None])
        assert X.min()>=-1e-13 and max(abs(X.sum(axis=1)-1))<1e-12
        w=2*np.prod(p)*r*stretch*end/(1-t)**2
        cases.append((X,w,r/stretch))
    return [np.concatenate(z) for z in zip(*cases)]
data=[]
for T in [128,512,2048]:
    for seed in (84141,84142):
        M=10
        X,w,r=full(T,seed,M)
        q=pulse(X,p,T,2,1.25)
        assert max(abs(q.sum(axis=1)-1))<1e-9
        prod=6*np.prod(q[:,1:],axis=1)
        two=q[:,1:].sum(axis=1)**2-(q[:,1:]**2).sum(axis=1)
        for m in (M-1,M):
            take=(np.arange(len(w))%2**M)<2**m
            def avg(f): return (w[take]*f[take]).sum()/2**m
            val=avg(prod)
            data.append(dict(T=T,seed=seed,per_order=2**m,constant_check=avg(np.ones_like(w)),
                triple=val,over4=avg(prod*(r>4)),over8=avg(prod*(r>8)),two=avg(two),
                independent=6*np.prod(p),estimate=C*T**(-1.6),scaled=val*T**1.6,
                norm=max(abs(q.sum(axis=1)-1))))
        print(data[-1],flush=True)
save(name+'-data',data)
# The first map missed some ordinary configurations. Add a uniform and a pair stratum.
def mixture(T,seed,M):
    l=4*B*T**(-.8)
    cases=[]
    for a,b,c in permutations(range(3)):
        U=1/(p[b]+p[c])
        def focus(t,L):
            r=L/(l+L)*t
            return l*r/(1-r)
        def pdf(t,L): return l*(1+l/L)/(l+t)**2
        for k in range(3):
            s,x=qmc.Sobol(2,scramble=True,seed=seed+10*k).random_base2(M).T
            v=U*(1-np.sqrt(1-s)) if k==0 else focus(s,U)
            L=(1-v/U)/p[c]
            z=L*x if k<2 else focus(x,L)
            f=2*p[c]/U+pdf(v,U)*(1/L+pdf(z,L))
            gap=np.zeros((len(s),3))
            gap[:,b]=v
            gap[:,c]=v+z
            X=p*(1+gap-(gap@p)[:,None])
            cases.append((X,2*np.prod(p)/f))
    X,w=[np.concatenate(z) for z in zip(*cases)]
    q=pulse(X,p,T,2,1.25)
    assert max(abs(q.sum(axis=1)-1))<1e-9 and X.min()>=-1e-13
    for h in (M-1,M):
        weight=w*((np.arange(len(w))%2**M)<2**h)/2**h
        two=weight@(q[:,1:].sum(axis=1)**2-(q[:,1:]**2).sum(axis=1))
        three=weight@(6*np.prod(q[:,1:],axis=1))
        yield dict(T=T,seed=seed,per_chart=2**h,total=weight.sum(),two=two,three=three,scaled=three*T**1.6,
                   independent=6*np.prod(weight@q[:,1:]),norm=max(abs(q.sum(axis=1)-1)))
mixed=[x for T in [128,512,2048] for seed in [84151,84152] for x in mixture(T,seed,9)]
save(name+'-mixed',mixed)
print(mixed[-1],flush=True)
# Track a fourth leaf despite tiny gaps between the first three.
checks=[]
for T in (128,512,2048):
    p4=np.array([.50,.25,.15,.10])
    for near in (0.,.01,.2):
        v=np.array([[0.,near*T**(-.8),2*near*T**(-.8),w] for w in (.02,.06,.2,.6,1.5,4.)])
        X=p4*(1+v-(v@p4)[:,None])
        d=X/(X+p4)
        q=pulse(X,p4,T,2,1.25)
        for i in range(len(v)):
            z=(d[i,3]-d[i,0])*T**.8
            f=q[i,4]+q[i,0]
            checks.append(dict(T=T,near=near,score=v[i,-1],spacing=z,fourth=q[i,4],center=q[i,0],
                weighted=f*(1+z)**2.5))
save(name+'-trials',checks)
fig,(a,b)=figure(name,'Three distinct readings from three launches',(10.65,4.1))
t=np.array([128,512,2048])
a.loglog(t,0*t+6*np.prod(p),color=orange,label='Fresh ideal labels')
a.loglog(t,C*t**(-1.6),color=gray,ls='--',label='Leading common-setting law')
for seed,marker in [(84151,'o'),(84152,'x')]:
    y=[d['three'] for d in mixed if d['seed']==seed and d['per_chart']==512]
    a.loglog(t,y,marker,color=blue if marker=='o' else green,label='Common setting' if marker=='o' else None)
a.set_ylim(1e-6,.45)
a.set_xticks(t,[str(z) for z in t])
a.minorticks_off()
a.set(title='60 / 30 / 10 preparation',xlabel='Sweep duration',ylabel='Probability')
a.legend(fontsize=8.5)
for T,c in zip(t,[green,blue,orange]):
    use=[z for z in checks if z['T']==T and z['near']==.01]
    b.loglog([z['spacing'] for z in use],[z['fourth']+z['center'] for z in use],'.-',color=c,label=f'{T}')
b.set(title='Three near ties and a fourth port',xlabel='Scaled gap above first',ylabel='Fourth fraction plus center')
b.legend(title='Duration',fontsize=8.5)
finish(fig,name)
