"""Unconditional joint record with no observed time and a single later probe."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.special import roots_legendre
from itertools import product
name='aftermark'
rng=np.random.default_rng(8502)
N=2**18
w=.997/(.997+.74)
eff=.82
dark=.001
h=.75
alpha=.24
G=.5-np.pi**2/32
bound=alpha*(2*h*(1-G)-1)
gap=w*bound-(1-w)*.001
ideal=eff*(1-dark)*gap
low=ideal-.004
up=.004
cut=(low+up)/2
n=int(np.ceil(8*np.log(1000)/(low-up)**2))
quadrows=[]
for k in (16,32,64,128):
    r,a=roots_legendre(k)
    r=(r+1)*np.pi/4
    a=a*np.pi/4*np.sin(2*r)
    g=a@np.sin(r[:,None]-r[None,:])**2@a
    assert abs(g-G)<1e-10
    quadrows.append(dict(nodes=k,angular=g,exact=G,first_gap=bound,balanced=gap,ideal=ideal,
                      low=low,upper_null=up,threshold=cut,n=n))
# Integrate in score variables on a triangle as a distinct check.
x=quad(lambda r:2*quad(lambda t: (np.sqrt(t*(1-r))-np.sqrt(r*(1-t)))**2,
             r,1.,epsrel=1e-10,epsabs=1e-10)[0],0.,1.,epsrel=1e-9,epsabs=1e-9)[0]
assert abs(x-G)<1e-7
save(name+'-bounds',quadrows)
setting=np.array([[[.24,.75,.01],[.001,.001,.998]],[[.24,.01,.75],[.001,.998,.001]]])
def rho(p):
    u=np.array(list(product([-1.,1.],repeat=3)))*np.sqrt(p)
    return u.T@u/len(u)
rhos=[w*rho(u)+(1-w)*rho(v) for u,v in setting]
assert np.max(abs(rhos[0]-rhos[1]))<1e-14
# A fixed unsharp joint event with no exact label constraint.
B=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
E=B@B.conj().T
E/=np.linalg.norm(E,2)
common=[np.trace(r@E).real for r in rhos]
assert abs(common[0]-common[1])<1e-14
rows=[]
def rotation(X,p,r):
    # Work in local phase coordinates. Form the two amplitude contributions.
    taking=X<p
    b=(X*(~taking)).sum(axis=1)
    loss=np.maximum(p-X,0.)
    C=np.sqrt(X*loss).sum(axis=1)/b
    D=np.sqrt(np.maximum(0.,(1-loss.sum(axis=1))/b-C**2))
    out=np.where(taking,-np.sqrt(loss),(C+1j*D)[:,None]*np.sqrt(X))
    return abs(np.sqrt((1-r[:,None])*X)+np.sqrt(r[:,None])*out)**2
for i in range(2):
    first=rng.random(N)<w
    p=setting[i,1-first.astype(int)]
    X=rng.dirichlet([1.,1.,1.],size=N)
    scores=X/p
    W=scores.argmin(axis=1)
    r=scores.min(axis=1)
    tag=W==0
    plan=(X-r[:,None]*p)/(1-r[:,None])
    actual=rotation(X,p,r)
    assert np.max(abs(actual.sum(axis=1)-1))<1e-10
    # Upper angle cap for the high-gain eligible arm on a main launch.
    j=i+1
    use=tag&first&(scores[:,j]<1)
    cap=np.sin(np.arcsin(np.sqrt(scores[use,j]))-np.arcsin(np.sqrt(r[use])))**2
    assert np.all(actual[use,j]<cap+1e-10)
    for mode,rem in [('scheduled',actual),('planner',plan)]:
        power=rem[:,1]
        assert np.max(abs(rem[tag,0]))<1e-12
        chance=dark+(1-dark)*eff*power
        # One ideal photon test on the residual, then loss and dark marks.
        port=rng.random(N)<power
        hit=(port & (rng.random(N)<eff)) | (rng.random(N)<dark)
        obs=np.mean(tag&hit)
        predicted=np.mean(tag*chance)
        se=np.sqrt(predicted*(1-predicted)/N)
        assert abs(obs-predicted)<6*se
        if mode=='planner':
            goal=rhos[i][0,0]*(dark+(1-dark)*eff/2)
            assert abs(obs-goal)<6*se
        rows.append(dict(lottery=i,mode=mode,N=N,rho11=rhos[i][0,0],rho22=rhos[i][1,1],
                     rho33=rhos[i][2,2],common_effect=common[i],primary=sum(first),
                     tag=sum(tag),tag_yes=sum(tag&hit),tag_no=sum(tag&~hit),
                     other_yes=sum(~tag&hit),other_no=sum(~tag&~hit),joint=obs,mean=predicted,se=se,
                     conditional_power=power[first&tag].mean(),cap=cap.mean()))
save(name+'-data',rows)
trials=[]
for tag,a,b in [('quantum',.5-up/2,.5+up/2),('lower_limit',.5-low/2,.5+low/2),
       ('scheduled',rows[0]['mean'],rows[2]['mean']),('planner',rows[1]['mean'],rows[3]['mean'])]:
    reps=20000
    q=(rng.binomial(n,b,reps)-rng.binomial(n,a,reps))/n
    trials.append(dict(model=tag,pA=a,pB=b,n_per=n,cut=cut,repetitions=reps,exceeded=sum(q>cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'One later probe, with no clock in the record',(10.6,4.))
t=np.linspace(0,1,401)
s=np.linspace(0,1,401)
for y,color in ((.15,blue),(.5,orange),(.8,green)):
    f=np.arcsin(np.sqrt(y+(1-y)*s))-np.arcsin(np.sqrt(y))
    a.plot(s,np.sin(f)**2,color=color,label=f'First score {y:g}')
a.set(title='How much could a rival still hold?',xlabel='Position along the eligible interval',
       ylabel='Largest allowed share')
a.legend(loc='upper left',fontsize=9)
for j,col in enumerate((blue,orange)):
    zz=rows[2*j:2*j+2]
    b.bar(np.arange(2)+.32*(j-.5),[100*z['joint'] for z in zz],width=.30,color=col,
        yerr=[196*z['se'] for z in zz],capsize=4,label='Lottery '+('A' if not j else 'B'))
b.set_xticks([0,1],['All dark times','Winner only'])
b.set(title='Same mixed input in both lotteries',ylabel='Label 1 and yes per 100 launches')
b.set_ylim(0,max(z['joint'] for z in rows)*139)
b.legend(loc='upper right',ncol=2,fontsize=9)
finish(fig,name)
print('integral',x,G,'n',n)
