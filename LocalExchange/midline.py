"""A mirror pair of old arrows certifies the least roughness of the mean update."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment
from scipy.integrate import quad
from scipy.optimize import brentq
name='midline'
pi=np.pi
rng=np.random.default_rng(80020)
def F(t):
    return 2/pi*(np.arcsin(t)+t*np.sqrt(1-t*t))
def f(t):
    return 4/pi*np.sqrt(1-t*t)
def root(t):
    return np.sqrt(F(t))
bound=np.sqrt(8/pi)
rows=[]
for t in 10.**np.arange(-1,-12,-1,dtype=float):
    m=F(t)
    cost=2*m**1.5/3
    exact=quad(lambda v:f(v)*root(v),0,t,epsabs=1e-26,epsrel=1e-12)[0]
    assert abs(exact-cost)<2e-10*cost
    for a in [.35,.5,.7,1.]:
        amount=quad(lambda v:.5*f(v)*(2*v)**a,0,t,epsabs=1e-30,epsrel=1e-12)[0]
        rows.append(dict(halfwidth=t,prob=m,exponent=a,min_constant=cost/amount,
                         mirror_ratio=2*root(t)/(2*t)**a,area=exact))
assert abs(rows[-3]['min_constant']-bound)<1e-7
# Independent discrete transport over equally weighted probability cells.
grid=[]
for N in [32,128,512,1024]:
    h=(np.arange(N)+.5)/N
    y=np.sqrt(rng.permutation(h))
    chosen=h<.25
    charge=chosen[:,None]*y[None,:]
    ix,iy=linear_sum_assignment(charge)
    ans=np.mean(charge[ix,iy])
    grid.append(dict(n=N,assignment=ans,exact=1/12,excess=ans-1/12))
assert abs(grid[-1]['excess'])<1e-5
# Project a disk about s=east onto its facing hemisphere.
n=320000
rad=np.sqrt(rng.random(n))
a=rng.uniform(0,2*pi,n)
x=np.column_stack((np.sqrt(1-rad*rad),rad*np.cos(a),rad*np.sin(a)))
t=abs(x[:,2])
y=np.sign(x[:,2])
az=rng.uniform(0,2*pi,n)
v=root(t)
red=np.sqrt(rng.random(n))
tests=[[0.,0.,1.],[1.,0.,0.],[.3,.4,np.sqrt(.75)],[-.6,.6,-np.sqrt(.28)]]
tests+=[[np.sin(u),0.,np.cos(u)] for u in [.12,.25,.50,.85]]
trials=[]
for model,w in [('rank',v),('redraw',red),('unchanged_height',t),('limited',np.minimum(2*t,v))]:
    out=np.column_stack((np.sqrt(1-w*w)*np.cos(az),np.sqrt(1-w*w)*np.sin(az),y*w))
    for k,b in enumerate(tests):
        z=np.sign(out@b)
        table=np.array([np.mean((y==i)&(z==j)) for i in [1,-1] for j in [1,-1]])
        ideal=(1+np.array([1,-1,-1,1])*b[2])/4
        if model in ['rank','redraw']:
            assert abs(table-ideal).max()<.005
        trials.append(dict(model=model,index=k,n=n,bx=b[0],by=b[1],bz=b[2],
                           pp=table[0],pn=table[1],np=table[2],nn=table[3],
                           max_joint_error=max(abs(table-ideal)),disagree=np.mean(y!=z),
                           ideal_disagree=(1-b[2])/2))
assert max(a['max_joint_error'] for a in trials if a['model']=='limited')>.005
# Aligned preparation: same antenna twice and no reset preserve the desired law.
h=np.sqrt(rng.random(n))
same=np.column_stack((np.sqrt(1-h*h)*np.cos(az),np.sqrt(1-h*h)*np.sin(az),h))
controls=[]
for k,b in enumerate(tests):
    p=np.mean(same@b>0)
    assert abs(p-(1+b[2])/2)<.005
    controls.append(dict(setting=k,n=n,plus=p,ideal=(1+b[2])/2))
# Diagnose the slope-capped alternatives without treating a grid as trials.
limits=[]
for K in [1,2,4,8,16,32]:
    z=brentq(lambda z:K*z-root(z),1e-10,1.)
    limits.append(dict(K=K,crossing=z,affected=F(z),
                       signed_height_mean=2/3-quad(lambda a:f(a)*(root(a)-K*a),0,z)[0]))
for key,vals in [('data',rows),('grid',grid),('trials',trials),('control',controls),('limited',limits)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'The expected response has to change quickly near a tie',(11.1,4.2))
r=np.linspace(-1,1,2501)
target=np.sign(r)*root(abs(r))
a.plot(r,target,color=blue,label='continuous square root')
a.plot(r,np.sign(r)*np.minimum(2*abs(r),abs(target)),ls='--',color=orange,label='slope limited to 2')
for i in [1,-1]:
    a.plot(i*np.array([0.,1.]),[i*2/3]*2,color=gray,ls=':',label='independent redraw' if i>0 else None)
a.set(xlabel='Signed incoming height',ylabel='Expected outgoing height')
a.legend(fontsize=8)
for a0,col in [(.5,blue),(.7,green),(1.,orange)]:
    g=[v for v in rows if v['exponent']==a0]
    b.loglog([v['halfwidth'] for v in g],[v['min_constant'] for v in g],color=col,label=f'exponent {a0:g}')
b.set(xlabel='Half-width of the incoming strip',ylabel='Required response constant')
b.legend(fontsize=8)
finish(fig,name)
print(grid[-1],rows[-3])
