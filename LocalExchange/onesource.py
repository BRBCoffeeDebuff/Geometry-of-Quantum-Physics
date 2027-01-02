"""Use one number-mixture source for repeated, fresh and matched-reference launches."""
from common import np,save,figure,finish,blue,green,gray,orange
from itertools import permutations
from pathlib import Path
from scipy.stats import poisson
name='onesource'
p=np.genfromtxt(Path(__file__).with_name('repeatgate-settings.csv'),delimiter=',',skip_header=1)[:,4:8]
p/=p.sum(axis=1)[:,None]
D=(p*p).sum()/len(p)-p.mean(axis=0)@p.mean(axis=0)
c=D*4/3
eff=np.array([.78,.75,.70,.80])
dark=np.array([1,2,1,3])*1e-4
gamma=np.mean(eff*(1-dark))**2
def independent(P):
    P=np.array(P)/sum(P)
    return np.outer(P,P)
plans={'nominal':independent([.06,.93,.01]),'rich':independent([.1,.2,.7]),
       'correlated':np.diag([.1,.6,.3]),'single':independent([0,1,0]),
       'three':independent([0,0,0,1]),'poisson12':independent(poisson.pmf(np.arange(13),1.))}
def response(k,t,p):
    out=sum(1-(1-d)*(1-t*e*p)**k for e,d in zip(eff,dark))/4
    return out-out.mean(axis=1,keepdims=True)
def compute(P,t):
    r=np.stack([response(j,t,p) for j in range(len(P))])
    v=np.stack([response(j,t,np.eye(4)[:1]) for j in range(len(P))])
    same=np.einsum('ikl,jkl,ij->',r,r,P)/len(p)
    fresh=np.einsum('il,jl,ij->',r.mean(axis=1),r.mean(axis=1),P)
    ref=np.einsum('ikl,jkl,ij->',v,v,P)
    return same,fresh,ref,same-fresh-c*ref
# Explicit enumeration of the first moment over assigned physical sockets.
for k in (0,1,2,3):
    x=p[:17]
    y=np.mean([1-(1-dark[list(a)])*(1-eff[list(a)]*x)**k for a in permutations(range(4))],axis=0)
    assert abs((y-y.mean(axis=1,keepdims=True))-response(k,1,x)).max()<1e-12
nodes=np.array([.25,.5,1.])
w=np.array([8/3,-2,1/3])/nodes**2
assert max(abs(w@np.stack([nodes**i for i in (2,3,4)],axis=1)-[1,0,0]))<1e-12
data,checks=[],[]
for key,P in plans.items():
    m=np.arange(len(P))
    nn=m@P@m
    mass=P[1:,1:].sum()-P[1,1]
    v=[]
    for t in nodes:
        a,b,r,f=compute(P,t)
        data.append(dict(case=key,t=t,same=a,fresh=b,reference=r,change=a-b,
                        forecast=c*r,discrepancy=f))
        v.append([a-b,r,f])
    change,ref,err=w@np.array(v)
    truth=D*gamma*nn
    checks.append(dict(case=key,weight=nn,onepair=P[1,1],extra=mass,bound=(2+c)*mass,
           full=v[-1][-1],estimated=change,actual=truth,bias=change-truth,estimated_ref=ref,
           residual=err))
    assert abs(v[-1][-1])<=(2+c)*mass+1e-9
    if len(P)<=3: assert max(abs(err),abs(change-truth),abs(ref-.75*gamma*nn))<1e-9
save(name+'-data',data)
save(name+'-checks',checks)
trials=[]
for key,coeff,bias in [('direct',np.array([1.]),(2+c)*.0187),('extrapolate',w,0.)]:
    V=2*np.log(40)*(2+c*c)*(coeff@coeff)
    for N in [4096,65536,1048576]:
        h=np.sqrt(V/N)
        trials.append(dict(method=key,per_arm_node=N,pairs=N*3*len(coeff),sampling=h,source=bias,
                per_node_allowance=.02,systematic=.02*abs(coeff).sum(),total=h+bias+.02*abs(coeff).sum(),
                for_sampling_0p1=int(np.ceil(V/.01))))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can the same imperfect source serve as a reference?',(11,4.2))
for j,key in enumerate(['single','nominal','rich','correlated','three','poisson12']):
    row=checks[j] if checks[j]['case']==key else next(t for t in checks if t['case']==key)
    a.scatter(row['full'],j,color=blue,label='Direct discrepancy' if j==0 else None)
    a.scatter(row['residual'],j,color=orange,marker='x',label='Extrapolated' if j==0 else None)
a.set_yticks(np.arange(6),['Single','Nominal','Two-rich','Correlated','Three','Poisson ≤12'])
a.axvline(0,color=gray,ls=':',lw=1)
a.set(xlabel='Observed minus reference prediction',title='An unmodeled third photon matters')
a.set_ylim(-1.55,5.6)
a.legend(loc='lower right',fontsize=8,ncol=2)
x=np.arange(2)
h=np.array([trials[0]['sampling'],trials[3]['sampling']])
b.bar(x,h,color=blue,width=.62)
for i in x: b.text(i,h[i]+.06,f'{h[i]:.3f}',ha='center')
b.set_xticks(x,['Direct','Three transmissions'])
b.set(title='4,096 pairs per arm and setting',ylabel='95% sampling allowance',ylim=(0,4.7))
finish(fig,name)
print(D,c,checks[-2:],trials[0])
