"""65C. Split, hold by nonnegative slot counts, combine all paths by a Fourier mixer."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eig_banded
from itertools import combinations

rng=np.random.default_rng(65003)
pi=np.pi


def best(n,L):
    j=np.arange(L+1)
    h=np.zeros((min(n,L+1),L+1))
    h[0]=(j%n==0)+1/n
    for d in range(1,len(h)):
        h[d,:-d]=(n-d)/n**2
    val,u=eig_banded(h,lower=True,select='i',select_range=(L,L))
    return val[0],abs(u[:,0])


def hardware(n,f,phase_error=0.):
    count=len(f)
    paths=np.arange(count)
    angles=2*pi*paths/count
    forward=np.zeros((n+count-1,count,n),complex)
    for j in range(n):
        # Time row j+d, path column d.
        forward[j+paths,paths,j]=f*np.exp(1j*phase_error*(paths%2))
    mixed=np.fft.fft(forward,axis=1,norm='ortho')
    for j in range(n):
        assert not np.any(mixed[:j,:,j]) and not np.any(mixed[j+count:,:,j])
    bank=mixed.reshape(-1,n)
    assert abs(bank.conj().T@bank-np.eye(n)).max()<1.e-10
    p=sum(np.sum(abs(mixed[j::n,:,j])**2) for j in range(n))/n
    return p,mixed,angles


def pairs(n,mixed,angles):
    cases=[]
    for i,j in combinations(range(n),2):
        for k in range(4):
            phi=k*pi/2
            u=(mixed[:,:,i]+np.exp(1j*phi)*mixed[:,:,j])/np.sqrt(2)
            prob=(abs(u)**2).sum(axis=0)
            assert abs(prob.sum()-1)<1.e-10
            weight=1/n+2*(1-1/n)*np.cos(phi+(j-i)*angles)
            cases.append((prob,weight))
    return cases


def phase(cases):
    return np.mean([p@w for p,w in cases])


def law(n):
    r=1/np.sqrt(n)
    return pi**2*(n*n-1)*(1+2*r)/(12*(2+2*r))


data,grid,trial=[],[],[]
for n in [2,3,4,5,8]:
    for L in sorted(set(list(range(17))+list(range(17,41) if n==4 else [])+[64,128,256,512,1024])):
        val,f=best(n,L)
        loss=1+1/np.sqrt(n)-val
        data.append(dict(n=n,deadline=L,total=val,loss=loss,scaled=L*L*loss,
                         limit=law(n),ratio=L*L*loss/law(n)))
        if L<=40:
            for kind,taps,e in [('optimal',f,0.),('uniform',np.ones_like(f)/np.sqrt(L+1),0.),
                                ('phase_error',f,.6)]:
                p,mixed,angles=hardware(n,taps,e)
                cases=pairs(n,mixed,angles)
                q=phase(cases)
                grid.append(dict(n=n,deadline=L,bank=kind,p=p,q=q,total=p+q,
                                 upper=val,gap=val-p-q))
                assert p+q<=val+1.e-9
                if kind=='optimal':
                    assert abs(p+q-val)<1.e-9
        if L==1024:
            assert abs(L*L*loss/law(n)-1)<.03
save('dialdeadline-data',data)
save('dialdeadline-network',grid)
n=4
L=8
val,v=best(n,L)
for name in ['optimal','uniform','phase_error','switch']:
    taps=np.ones_like(v)/3 if name=='uniform' else v
    p,u,angle=hardware(n,taps,.6 if name=='phase_error' else 0.)
    if name=='switch':
        # Direct arrival on singles, but align the dates and mix on pairs.
        p=1.
        angle=2*pi*np.arange(n)/n
        u=np.exp(1j*np.outer(angle,np.arange(n)))[None,:,:]/np.sqrt(n)
    cases=pairs(n,u,angle)
    runs=100000
    guess=rng.binomial(runs,p)
    k=rng.multinomial(runs,np.ones(len(cases))/len(cases))
    q=sum(rng.multinomial(m,prob)@weight for m,(prob,weight) in zip(k,cases))/runs
    total=guess/runs+q
    trial.append(dict(bank=name,expected=p+phase(cases),hits=guess,phase_mean=q,observed=total,
                      upper=val,reject=int(total>val+.06)))
assert [r['reject'] for r in trial]==[0,0,0,1]
save('dialdeadline-trials',trial)
rows=[]
for L in [8,16,25,26,28,32]:
    v=best(4,L)[1]
    rows.extend(dict(deadline=L,delay=j,amplitude=a,power=a*a) for j,a in enumerate(v))
save('dialdeadline-taps',rows)
fig,(a,b)=figure('dialdeadline','What can a clock do before its deadline?')
v=best(4,8)[1]
a.bar(np.arange(9),v*v,color=[blue if j%4==0 else green for j in range(9)],width=.7)
a.set(xlabel='Delay in slots',ylabel='Fraction of incident power',title='Nine paths, four dial positions')
for kind,title,c in [('optimal','Optimized',blue),('uniform','Equal split',gray)]:
    z=[r for r in grid if r['n']==4 and r['bank']==kind]
    b.plot([r['deadline'] for r in z],[1.5-r['total'] for r in z],lw=2,color=c,label=title)
b.axhline(.01,color=orange,ls='--',label='Target shortfall')
b.set(yscale='log',xlabel='Maximum added delay in slots',ylabel='Score shortfall')
b.legend(fontsize=8)
finish(fig,'dialdeadline')
