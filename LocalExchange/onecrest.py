"""One interference analyzer. Compare alternating scores, a tube construction and an all-histories LP."""
from common import np,save,figure,finish,blue,green,orange,gray
from itertools import combinations,product
from scipy.optimize import linprog
from scipy.linalg import expm

name='onecrest'
rng=np.random.default_rng(75009)
pi=np.pi
G=np.array([[0.,-.5],[.5,0.]])
x=np.array([[0.,1.],[1.,0.]])
z=np.diag([1.,-1.])


def wave(path):
    out=[]
    v=np.array([1.,0.])
    last=0.
    for t in path:
        angle=2*np.arcsin(np.sqrt(t))
        v=expm(G*(angle-last))@v
        out.extend([(1-v@z@v)/2,v@x@v])
        last=angle
    return np.array(out).reshape(-1,2)


a=4/13
b=1-a
r=13/18
wanted=np.array([[a,12/13],[.5,2/3],[b,12/13]])
laws=[('early and middle',[0,1],[(r,[a,a]),(1-r,[a,1.])]),
      ('middle and late',[1,2],[(r,[b,b]),(1-r,[0.,b])]),
      ('early and late',[0,2],[(1.,[a,b])]),
      ('all, allowing reversals',[0,1,2],
       [(r/2,[a,a,b]),(r/2,[a,b,b]),((1-r)/2,[a,0.,b]),((1-r)/2,[a,1.,b])])]
pairdata=[]
for label,ids,paths in laws:
    val=sum(p*wave(path) for p,path in paths)
    assert np.linalg.norm(val-wanted[ids])<1.e-12
    for p,path in paths:
        pairdata.append(dict(law=label,weight=p,sequence=' '.join('%.10g'%v for v in path),
                             backward=int(any(np.diff(path)<0)),error=np.linalg.norm(val-wanted[ids])))
save(name+'-pairs',pairdata)


def rises(y):
    return np.maximum(0.,np.diff(np.r_[0.,y])).sum()


def alternating(y):
    score=0.
    ratio=0.
    order=0
    third=0.
    for n in range(1,len(y)+1,2):
        g=max(sum(v*(-1)**j for j,v in enumerate(t)) for t in combinations(y,n))
        score=max(g,score)
        if n==3:
            third=g
        if n>1 and 2*(g-1)/(n-1)>ratio:
            ratio=2*(g-1)/(n-1)
            order=n
    assert abs(score-rises(y))<1.e-10
    return ratio,order,third


def split(y,r):
    state=0.
    good=[]
    for v in y:
        state=np.clip(state,max(0.,v-r),min(1-r,v))
        good.append(state)
    g=np.array(good)
    # Layer intervals recover g with weights equal to the total upward variation.
    last=0.
    rebuilt=0*y
    weight=0.
    for t in sorted(set(g)):
        mask=g>=t
        blocks=sum(np.diff(np.r_[0,mask.astype(int)])==1)
        rebuilt+=(t-last)*mask
        weight+=(t-last)*blocks
        last=t
    assert abs(weight-rises(g))<1.e-10 and max(abs(rebuilt-g))<1.e-10
    excess=y-rebuilt
    assert min(excess)>-1.e-9 and max(excess)<r+1.e-9
    return weight-(1-r)


def LP(y):
    m=len(y)
    patterns=np.array(list(product((0.,1.),repeat=m)))
    switches=np.sum(np.diff(np.pad(patterns,((0,0),(1,0))),axis=1)>0,axis=1)
    ans=linprog((switches>1)*1.,A_eq=np.vstack((patterns.T,np.ones(len(patterns)))),
                b_eq=np.r_[y,1.],method='highs')
    assert ans.success
    return ans.fun


data=[]
for label,y in [('three',wanted[:,1]),('five',np.array([.6,.3,.6,.3,.6])),
                ('flat',np.ones(5)),('endpoints',np.zeros(5)),
                ('alternating',np.array([1.,0.,1.,0.,1.])),
                ('many peaks',np.tile([.61,.49],5)),
                ('two possible waves',np.array([.5,0.,.5]))]+[
                ('holdout %d'%j,rng.random(rng.integers(3,11))) for j in range(60)]:
    q,order,three=alternating(y)
    err=split(y,q)
    exact=LP(y)
    assert abs(q-exact)<1.e-8 and err<1.e-8
    if q>1.e-6:
        assert split(y,q-1.e-6)>0
    data.append(dict(law=label,stops=len(y),means=' '.join('%.9g'%v for v in y),
                     total_rise=rises(y),max_triple=three,active_length=order,exception=q,
                     lp=exact,unused_good=-err))
save(name+'-data',data)
trials=[]
n=8192
cut=1+.03+np.sqrt(6*np.log(1000)/n)
for law,y,bias in [('forward',np.array([.8,.6,.8]),0.),('forward adverse',np.array([.8,.6,.8]),.005),
                   ('three',wanted[:,1],0.),('three adverse',wanted[:,1],-.005),
                   ('opposite sign at middle',np.array([.8,-1.,.8]),0.)]:
    s=np.array([1,-1,1])
    rates=(1+y)/2+s*bias
    obs=(rng.binomial(n,rates,size=(20000,3))*2/n-1)@s
    trials.append(dict(case=law,n=n,score=obs.mean(),cut=cut,reject=(obs>cut).sum(),repeats=len(obs)))
save(name+'-trials',trials)

fig,(u,v)=figure(name,'All three pairs pass, but the whole sequence fails',(11.3,4.1))
theta=np.linspace(0,1,401)
u.fill_between(theta,0,2*np.sqrt(theta*(1-theta)),color='#eaf0f6')
u.plot(theta,2*np.sqrt(theta*(1-theta)),color=gray)
u.plot([a,b],[12/13]*2,color=green,lw=2,label='Minimum in between')
u.plot(wanted[:,0],wanted[:,1],ls='--',color=orange)
u.scatter(wanted[:,0],wanted[:,1],color=[blue,orange,blue],s=46,zorder=4)
u.set(xlabel='Mean arm population',ylabel='Mean X sign',title='Two calibrated axes',ylim=(-.04,1.08))
u.legend(loc='lower center',fontsize=8)
y=np.r_[0.,wanted[:,1],0.]
v.plot(range(5),y,color=gray,lw=2,zorder=1)
for j in (0,2):
    v.plot([j,j+1],y[j:j+2],color=orange,lw=3.1)
    v.text(j+.4,(y[j]+y[j+1])/2+.09,'+%.3f'%(y[j+1]-y[j]),ha='right',color=orange)
v.scatter(range(5),y,color=blue,zorder=3)
v.set_xticks(range(5),['Start','1','2','3','End'])
v.set(xlabel='Interruption on separate launches',ylabel='Mean X sign',
      title='Total rise 1.179 exceeds the limit of 1',ylim=(-.04,1.09))
finish(fig,name)
