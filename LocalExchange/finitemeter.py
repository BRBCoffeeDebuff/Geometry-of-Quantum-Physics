"""A smooth calibration lookalike for the 78Y delay apparatus. Times in picoseconds."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import ndtr, roots_legendre
from scipy.integrate import quad
from scipy.optimize import linprog
from pathlib import Path
import csv
name='finitemeter'
rng=np.random.default_rng(78026)
R=.025
norm=1-2*ndtr(-5)
def g(t):
    return np.exp(-(t/8)**2/2)/(8*np.sqrt(2*np.pi)*norm)
def bump(x):
    return np.exp(-1/np.maximum(1.-x*x,1e-100))
Z=quad(bump,-1,1,epsabs=1e-14,epsrel=1e-13)[0]
v=R**2*quad(lambda x:x*x*bump(x),-1,1,epsabs=1e-14,epsrel=1e-13)[0]/Z
cal=[]
def design(q):
    rows=[]
    for i in range(4):
        lo=i*10
        mu=np.array([quad(lambda t:g(t)*(t-lo)**k,lo,lo+10,epsabs=1e-16)[0] for k in range(3)])
        x=(np.arange(q)+.5)*10/q
        A=np.array([np.ones(q),x,x*x+v])
        result=linprog(np.r_[np.zeros(q),-1],A_ub=np.c_[-np.eye(q),np.ones(q)],
                         b_ub=np.zeros(q),A_eq=np.c_[A,np.zeros(3)],b_eq=mu/mu[0])
        cal.append(dict(count=q,bin_low=lo,success=int(result.success),
            target_mean=mu[1]/mu[0],target_second=mu[2]/mu[0],
            min_weight=result.x[-1] if result.success else 'none'))
        if not result.success:continue
        a=result.x[:q]*mu[0]
        assert min(a)>0
        for j in range(q):
            for sign in (-1,1):rows.append(dict(center=sign*(x[j]+lo),radius=R,mass=a[j]))
    return sorted(rows,key=lambda r:r['center']) if len(rows)==q*8 else None
for q in (4,7):
    rows=design(q)
    if rows:break
save(name+'-fit',cal)
assert rows
save(name+'-peaks',rows)
centers=np.array([r['center'] for r in rows])
weights=np.array([r['mass'] for r in rows])
assert abs(weights.sum()-1)<1e-13
checks=[]
xx,ww=roots_legendre(144)
nodes=centers[:,None]+R*xx
pm=weights[:,None]*bump(xx)*ww/Z
for lo in range(-40,40,10):
    t=lo+5+5*xx
    z=nodes[(centers>=lo)&(centers<lo+10)]
    p=pm[(centers>=lo)&(centers<lo+10)]
    for k in range(3):
        measured=(p*z**k).sum()/(p.sum() if k else 1)
        planned=(5*ww*g(t)*t**k).sum()/((5*ww*g(t)).sum() if k else 1)
        assert abs(measured-planned)<1e-9
        checks.append(dict(left=lo,power=k,planned=planned,measured=measured,error=abs(measured-planned)))
save(name+'-data',checks)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

E=sorted(ray)
L=np.array([s.split() for s in ['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']])
U=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
amp=U@psi
P=amp**2
assert np.max(abs(U@U.transpose(0,2,1)-np.eye(4)))<1e-14

addr=dict(zip(E,'ABCDCABDCB'))
allnames=E+list(guard)
probe=unit(np.sqrt([1,2,5,7]))
power=np.array([(unit((ray|guard)[e])@probe)**2 for e in allnames])
assert min(power)>0 and min(np.diff(np.sort(power)))>1e-8
# Read the actual photon probabilities from the prior independent calculation.
with Path(__file__).with_name('delaymenu-photon.csv').open() as f:
    ref={(row['setting'],row['path']):float(row['observed']) for row in csv.DictReader(f)}
prob=np.zeros((7,4))
for i,line in enumerate(L):
    for e in line:
        if e in E:prob[i,'ABCD'.index(addr[e])]=ref[V[i],e]
assert np.max(prob.sum(axis=1))<1.
lim=np.cumsum(prob,axis=1)
def displacement(t):
    step=10/q
    return abs((t+.5*step)%step-.5*step)
gap=[]
for i,e in enumerate(E):
    d=4-.4*i
    distance=np.min(abs((centers[:,None]+d-centers+5)%10-5))
    assert distance>2*R and abs(distance-displacement(d))<1e-12
    gap.append(dict(path=e,shift=d,center_clearance=distance,free_gap=distance-2*R,
                    safe_error_below=distance/2-R))
save(name+'-gap',gap)

# Uniformly propose points in each peak and accept by its actual smooth density.
def sample(n):
    modes=rng.choice(centers,n,p=weights)
    x=np.empty(n)
    take=np.arange(n)
    while len(take):
        y=rng.uniform(-1,1,len(take))
        yes=rng.random(len(take))<bump(y)*np.e
        x[take[yes]]=y[yes]
        take=take[~yes]
    return modes+R*x
def physical(n):
    S=5+10*rng.integers(0,100,n)+sample(n)
    T=1005+10*rng.integers(0,100,n)+sample(n)
    return S,T
def local(power_value,time,tape):
    # No access to the chosen setting. Identify the ray from the pulse energy.
    e=allnames[np.argmin(abs(power-power_value))]
    if e in guard:return np.zeros(len(time),bool),None
    a=time-5-5/q
    ix=np.where(displacement(a-.4*E.index(e))<displacement(a-4),V.index(e[0]),V.index(e[1]))
    j='ABCD'.index(addr[e])
    return (tape>=lim[ix,j]-prob[ix,j])&(tape<lim[ix,j]),ix
trials=[]
n=100000
for i,line in enumerate(L):
    S,T=physical(n)
    tape=rng.random(n)
    for error in (0,.02,.2):
        flags=np.zeros((n,4),int)
        wrong=0
        for j,e in enumerate(line):
            pwr=(U[i,j]@probe)**2
            t=(T if addr.get(e)=='A' else S).copy()
            if e in E:t+=.4*E.index(e) if V[i]==e[0] else 4
            mark,ix=local(pwr,t+rng.uniform(-error,error,n),tape)
            if e in E:
                flags[:,'ABCD'.index(addr[e])]=mark
                wrong+=np.sum(ix!=i)
            else:assert not mark.any()
        load=flags.sum(axis=1)
        observed=flags.mean(axis=0)
        blank=np.mean(load==0)
        dev=max(abs(observed-prob[i]).max(),abs(blank+sum(prob[i])-1))
        if error<=.02:assert wrong==0 and max(load)<=1 and dev<.007
        trials.append(dict(setting=V[i],trials=n,error_radius=error,wrong_occurrences=int(wrong),
            A=observed[0],B=observed[1],C=observed[2],D=observed[3],blank=blank,
            multiple=np.mean(load>=2),score=np.mean(abs(load-1)),max_difference=dev))
assert any(r['multiple']>0 for r in trials)
save(name+'-trials',trials)

# Extra calibration and a full-step difference. The peaks at notes +/-1.25
# are invisible to a finer central cell. The menu overlaps on 99 options.
fine=(2*ndtr(1/8)-1)/norm
assert np.min(abs(centers))>1+R
options=centers[:,None]+10*np.arange(100)
masses=weights[:,None]*np.ones(100)/100
groups={}
for dx,sgn in ((0,1),(10,-1)):
    for t,w in zip(options.flat,masses.flat):
        key=round(t+dx,10)
        groups[key]=groups.get(key,0)+sgn*w
tv=sum(abs(u) for u in groups.values())/2
assert tv<=.01+1e-12
save(name+'-controls',[dict(test='mass within 1 ps',target=fine,alternative=0),
       dict(test='10 ps translation TV',target='at most .01 by menu overlap',alternative=tv)])
fig,(a,b)=figure(name,'The same clock calibration can hide very different fine structure',(11.2,4.05))
pbin=np.array([r['planned'] for r in checks if r['power']==0])
mbin=np.array([r['measured'] for r in checks if r['power']==0])
left=np.arange(-40,40,10)
a.bar(left+5,pbin*100,width=8.9,color=blue,alpha=.65,label='Truncated Gaussian')
a.plot(left+5,mbin*100,'o',color=orange,label='32 narrow peaks')
a.set(title='Eight matching calibration bins',xlabel='Physical time adjustment (ps)',ylabel='Probability per bin (%)')
a.legend(fontsize=9)
t=np.linspace(0,5,5000)
for shift,y,col,label in [(0,.65,blue,'First occurrence'),(2.4,0,orange,'Second, shifted 2.4 ps')]:
    yval=bump(displacement(t-shift-5/q)/R)*np.e
    b.fill_between(t,y,y+.45*yval,color=col,label=label)
    b.hlines(y,0,5,colors=col,alpha=.5)
b.set(yticks=[],title='Time remainder reveals the setting',xlabel='Time modulo 5 ps after removing origin',xlim=(.93,1.5),ylim=(-.08,1.62))
b.legend(fontsize=9,loc='upper right')
b.set_xlabel('Time modulo 5 ps after removing origin (ps)')
finish(fig,name)
