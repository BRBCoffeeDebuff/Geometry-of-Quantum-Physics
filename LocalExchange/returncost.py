"""Return probability and displacement from paired arrows. No fitted data."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,linprog
from scipy.stats import binom
from scipy.spatial.transform import Rotation
name='returncost'
rng=np.random.default_rng(80012)
n=280000
pi=np.pi
def dot(a,b):
    return np.sum(a*b,axis=-1)
def unit():
    a=rng.normal(size=(n,3))
    return a/np.linalg.norm(a,axis=1)[:,None]
def tangent(a):
    b=unit()
    p=b-dot(a,b)[:,None]*a
    return p/np.linalg.norm(p,axis=1)[:,None]
def draw(a):
    h=rng.random((n,1))
    return np.sqrt(h)*a+np.sqrt(1-h)*tangent(a)
def turn(x,d):
    d=np.broadcast_to(d,(n,))[:,None]
    return np.cos(d)*x+np.sin(d)*tangent(x)
def north(x):
    return np.sign(x[:,2:3])*np.array([0.,0.,1.])
def tight(x):
    a=north(x)
    t=rng.uniform(0,2*pi,n)
    return np.cos(.1)*a+np.sin(.1)*np.column_stack((np.cos(t),np.sin(t),np.zeros(n)))
def spinor(s):
    u=np.sqrt((1+s[:,2])/2)
    return np.column_stack((u,(s[:,0]+1j*s[:,1])/(2*u)))
dstar=brentq(lambda d:np.tan(d/2)-d,1,3.1)
c=dstar/(1-np.cos(dstar))
p=2/3/(1-np.cos(dstar))
rows=[]
def check(label,s,x,z,expected=None,obeys=True):
    miss=(dot(s,z)<0).mean()
    chord=np.mean(np.sum((x-z)**2,axis=1))
    d=np.arctan2(np.linalg.norm(np.cross(x,z),axis=1),dot(x,z))
    row=dict(model=label,n=n,F=1-miss,expected=expected,ms_chord=chord,
             miss_less_chord_quarter=miss-chord/4,mean_rad=d.mean(),peak_rad=d.max(),
             p_wrong_hemisphere=np.mean(np.sign(x[:,2])!=np.sign(z[:,2])))
    if expected is not None:
        assert abs(row['F']-expected)<.006
    if obeys:
        assert abs(miss-chord/4)<.006
    else:
        assert abs(miss-chord/4)>.04
    rows.append(row)
s=unit()
x=draw(s)
check('passive',s,x,x,1)
z=draw(north(x))
check('projective',s,x,z,2/3)
check('fixed_turn',s,x,turn(x,np.arccos(1/3)),2/3)
check('two_angles',s,x,turn(x,dstar*(rng.random(n)<p)),2/3)
assert abs(rows[-1]['mean_rad']-c*2/3)<.01
axis=np.array([1,5,-2])/np.sqrt(30)
ang=1.21
check('tilted_rotation',s,x,Rotation.from_rotvec(ang*axis).apply(x),(2+np.cos(ang))/3)
check('north_cone',s,x,tight(x),.5+.25*np.cos(.1))
# Break preparation isolation. A small turn past the equator only on a chosen fraction.
height=dot(s,x)
u=x-height[:,None]*s
u/=np.linalg.norm(u,axis=1)[:,None]
forced=np.where((height**2<1/3)[:,None],np.cos(.01)*u-np.sin(.01)*s,x)
check('knows_label',s,x,forced,2/3,False)
v=spinor(s)
weights=abs(v)**2
assert abs(weights.sum(axis=1)-1).max()<1e-9
outcome=(rng.random(n)>=weights[:,0]).astype(int)
second=weights[np.arange(n),outcome]
obs=np.mean(rng.random(n)<second)
assert abs(obs-2/3)<.006
qm=[dict(n=n,spinor_mean=np.sum(weights**2,axis=1).mean(),two_shots=obs,ideal=2/3)]
six=np.vstack([np.eye(3),-np.eye(3)])
k=rng.integers(0,6,n)
s=six[k]
x=draw(s)
z=tight(x)
check('six_axes_north_cone',s,x,z,2/3,False)
menu=[]
for i in range(6):
    mask=k==i
    ideal=.5+.5*six[i,2]**2
    F=(dot(s[mask],z[mask])>=0).mean()
    assert abs(F-ideal)<.01
    menu.append(dict(direction=i,n=mask.sum(),survival=F,target=ideal,
                     mean_chord2=np.mean(np.sum((x[mask]-z[mask])**2,axis=1))))
tests=[]
for m in [12,48,192,768,3072]:
    t=np.linspace(0,pi,m+1)
    opt=linprog(t,A_eq=[np.ones(m+1),np.cos(t)],b_eq=[1.,1/3],
                method='highs',options={'dual_feasibility_tolerance':1e-9})
    assert opt.success
    tests.append(dict(intervals=m,mean=opt.fun,analytic=c*2/3,
                      difference=opt.fun-c*2/3,largest=t[opt.x>1e-7].max()))
assert abs(tests[-1]['difference'])<1e-4
p0=pi/4/(2*c)+.008
p1=1/3-.008
risk=[dict(n=15000,threshold=4640,p0=p0,p1=p1,false_reject=binom.sf(4639,15000,p0),
           miss=binom.cdf(4639,15000,p1),dstar=dstar,c=c,p=p,deg=120*c/pi)]
for key,data in [('data',rows),('trials',menu),('quantum',qm),('grid',tests),('risk',risk)]:
    save(name+'-'+key,data)
fig,(a,b)=figure(name,'What does returning to the preparation tell us?',(10.85,4.1))
a.plot([0,.43],[0,.43],lw=1,color=gray)
for r,label,col,offset in zip(rows,['rest','projection','constant','mixture','rotation','cone','label known','six axes'],
                        [blue,blue,blue,blue,blue,blue,orange,orange],
                        [(5,1),(-53,11),(0,0),(0,0),(-45,7),(6,-10),(-20,8),(-26,9)]):
    xx,yy=r['ms_chord']/4,1-r['F']
    a.scatter(xx,yy,color=col,s=24)
    if label not in ['constant','mixture']:
        a.annotate(label,(xx,yy),xytext=offset,textcoords='offset points',fontsize=8)
a.set(xlabel='Mean squared chord divided by four',ylabel='Probability of failing the return test',xlim=(-.015,.44),ylim=(-.015,.44))
r=rows[1:4]
b.bar(['new arrow','constant turn','two angles'],[np.degrees(v['mean_rad']) for v in r],
      width=.62,color=[blue,green,orange])
b.axhline(np.degrees(2*c/3),ls='--',color=gray)
b.set(ylabel='Mean movement (degrees)',xlabel='Three rules with the same return probability',ylim=(0,80))
for i,q in enumerate(r):
    b.text(i,np.degrees(q['mean_rad'])+2,f"{np.degrees(q['mean_rad']):.1f}°",ha='center')
finish(fig,name)
print(qm,risk)
