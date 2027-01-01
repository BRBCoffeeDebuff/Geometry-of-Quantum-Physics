"""Clock flag, then an independent choice of final axis, then a second sign."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import binom
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import betaincinv
rng=np.random.default_rng(80023)
name='earlytilts'
def F(t):
    return 2/np.pi*(np.arcsin(t)+t*np.sqrt(1-t*t))
def wait(t):
    p=F(t)
    return .5*np.log(p*(1-t*t)/((1-p)*t*t))
def edges(d):
    return brentq(lambda t:wait(t)-d,1e-8,.64),brentq(lambda t:wait(t)-d,.64,1-1e-8)
def height_loss(p,a):
    # p is final squared height. Integrate over a uniformly random longitude.
    v=np.sqrt(p)
    return np.arccos(np.minimum(1,v/np.sqrt(1-p)/np.tan(a)))/np.pi
def integrate(d,a):
    lo,hi=map(F,edges(d))
    z=min(np.sin(a)**2,hi)
    loss=quad(lambda p:height_loss(p,a),lo,z,epsabs=1e-12)[0] if lo<z else 0.
    return hi-lo,loss
def q(a):
    return np.sin(a/2)**2
data=[]
for d in [.9,1.,1.02,1.3,1.8,2.5]:
    for a in [.41,.45,.46,.65,.85,1.1]:
        p,j=integrate(d,a)
        # Form actual projectors at two azimuths in the x-z plane.
        bs=np.array([[np.sin(a),0.,np.cos(a)],[-np.sin(a),0.,np.cos(a)]])
        pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
        effect=(np.eye(2)-np.einsum('ij,jkl->ikl',bs,pauli))/2
        eigen=np.linalg.eigvalsh(effect.mean(axis=0))
        single=np.linalg.eigvalsh(effect[0])[0]
        assert abs(single)<1e-14 and abs(eigen[0]-q(a))<1e-14
        data.append(dict(deadline=d,tilt=a,early=p,rank_early_mismatch=j,
                         rank_late_mismatch=q(a)-j,ideal_early_mismatch=p*q(a),
                         ideal_late_mismatch=(1-p)*q(a),qubit_min=eigen[0],
                         known_direction_min=single))
grid=[]
for k in [500,2500,12500,62500]:
    p=(np.arange(k)+.5)/k
    t=np.sqrt(betaincinv(.5,1.5,p))
    for d,a in [(1.,.45),(1.3,.85),(1.8,.41)]:
        m=height_loss(p,a)
        early=wait(t)<=d
        pe,pm=integrate(d,a)
        grid.append(dict(k=k,deadline=d,tilt=a,all_error=m.mean()-q(a),
                         early_error=early.mean()-pe,joint_error=(early*m).mean()-pm))
        if k==62500:
            assert max(abs(v) for v in list(grid[-1].values())[-3:])<3e-5
n=400000
az=rng.uniform(0,2*np.pi,n)
t=np.sqrt(rng.random(n))*np.cos(az)
y=np.where(t<0,-1,1)
dur=wait(abs(t))
# Evolve by the ODE solution, rotate around the pole, then toss the final coin.
v=abs(t)/np.hypot(t,np.exp(-dur)*np.sqrt(1-t*t))
phi=rng.uniform(0,2*np.pi,n)
x1=np.sqrt(1-v*v)*np.cos(phi)
x3=y*v
coin=rng.choice([-1,1],n)
shuf=rng.permutation(dur)
trial=[]
full=[]
for d,a in [(1.,.45),(1.,.41),(1.,.85),(1.8,.45)]:
    pe,pm=integrate(d,a)
    p=q(a)
    gap=(x1*coin*np.sin(a)+x3*np.cos(a))*y<0
    # A pure n eigenstate following the first outcome and the same time law.
    born=rng.random(n)<p
    for model,times,loss,ref in [('rank',dur,gap,pm),('projection',dur,born,pe*p),
                                  ('shuffle_flag',shuf,gap,pe*p)]:
        early=times<=d
        freqs=np.array([np.mean(early&loss),np.mean(early&~loss),
                        np.mean(~early&loss),np.mean(~early&~loss)])
        assert abs(freqs.sum()-1)<1e-12
        assert max(abs(freqs[0]-ref),abs(loss.mean()-p),abs(early.mean()-pe))<.004
        trial.append(dict(model=model,deadline=d,tilt=a,n=n,early=early.mean(),
                          total_loss=loss.mean(),early_loss=freqs[0],early_same=freqs[1],
                          late_loss=freqs[2],late_same=freqs[3],joint_prediction=ref))
        if d==1. and a==.45:
            for sy in [-1,1]:
                for c in [-1,1]:
                    for flag in [False,True]:
                        w=(y==sy)&(coin==c)&(early==flag)
                        full.append(dict(model=model,first=sy,coin=c,early=int(flag),
                                         agree=np.sum(w&~loss),disagree=np.sum(w&loss),
                                         missing=0,unresolved_sign=0))
# Conservative tests, without fitting the early probability.
assert max(wait(.25),wait(.9))<.98
pmin=F(.9)-F(.25)
N,C,L=1500,825,18
risks=[dict(n=N,early_gate=C,max_losses=L,early_floor=pmin,qubit_lower=q(.45)-.006,
            qubit_false=binom.cdf(L,C,q(.45)-.006),rank_false=binom.sf(L,N,.004),
            rank_low_flag=binom.cdf(C-1,N,pmin),
            ideal_low_flag=binom.cdf(C-1,N,integrate(1.,.45)[0]))]
for key,table in [('data',data),('grid',grid),('trials',trial),('records',full),('risk',risks)]:
    save(name+'-'+key,table)
fig,(a,b)=figure(name,'The same overall error can occur at different times',(11.3,4.3))
angles=np.linspace(.01,1.25,142)
pe=integrate(1.,.45)[0]
a.plot(angles,100*q(angles),label='all times, both',color=gray,ls='--')
a.plot(angles,100*pe*q(angles),label='early, projection',color=blue)
a.plot(angles,[100*integrate(1.,z)[1] for z in angles],label='early, rank stop',color=orange)
a.axvline(.45,ls=':',color=gray)
a.set(xlabel='Tilt of the second axis (radians)',ylabel='Disagreements per 100 launches')
a.legend(fontsize=8)
p=100*q(.45)
early=np.array([pe*p,0.])
b.bar([0,1],early,color=blue,label='early')
b.bar([0,1],p-early,bottom=early,color=orange,label='late')
b.set(xticks=[0,1],xticklabels=['Projection','Rank stop'],ylim=(0,6.6),
      ylabel='Disagreements per 100 launches',title='Tilt of 0.45 radians')
b.legend(ncol=2,loc='upper center',fontsize=8)
finish(fig,name)
print(risks,pe,p)
