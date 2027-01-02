"""Generalized moment curve for two readings on one pulse, and a failed test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.integrate import quad
from decimal import Decimal,localcontext
def H(t,B,W):
    return .5*(np.exp(-t)+np.exp(-B*t))*(-np.expm1(-W*t))/(W*t)
def points(j,B,W,s,r):
    return np.stack((np.ones_like(j),H(s*j,B,W),H(r*s*j,B,W)))
def derivative(t,B,W):
    return -sum(quad(lambda w:w*np.exp(-t*w),a,a+W)[0] for a in [1.,B])/(2*W)
def precise(j,r):
    t=Decimal(str(j))*Decimal('.12')*Decimal(r)
    return (t.copy_negate().exp()+(-20*t).exp())*(1-(-t/100).exp())*50/t
def det2(x,y):return x[0]*y[1]-x[1]*y[0]
def diff(a,b):return tuple(i-j for i,j in zip(a,b))
def barycentric(vect):
    a,b,c,d=[tuple(precise(z,r) for r in [1,2]) for z in vect]
    u,v,w=[diff(x,c) for x in (a,b,d)]
    t=det2(u,v)
    return [det2(w,v)/t,det2(u,w)/t,1-det2(w,v)/t-det2(u,w)/t]
with localcontext() as ctx:
    ctx.prec=60
    weights=np.array(barycentric(['.05','.50','40','1']),float)
nodes=np.array([.05,.50,40.])
assert min(weights)>.09
cases=[('primary',3.,.25,.25,4.),('wide',20.,.01,.12,2.),('repair',20.,.01,.12,21.)]
grid=np.r_[np.arange(0,76)/100,np.arange(125,4001)/100]
matches=[];data=[];curve=[]
for name,B,W,s,r in cases:
    mat=np.column_stack([np.ones(3),points(grid[1:],B,W,s,r)])
    # At zero action the pair is exactly (1,1).
    target=points(1.,B,W,s,r)
    opt=linprog(np.zeros(len(grid)),A_eq=mat,b_eq=target)
    assert opt.success==(name=='wide')
    if opt.success:assert np.max(abs(mat@opt.x-target))<1.e-9
    k=r*derivative(s*r,B,W)/derivative(s,B,W)
    v=np.geomspace(.001,40,1200)
    def gap(x):return x[2]-target[2]-k*(x[1]-target[1])
    m=min(gap(points(a,B,W,s,r)) for a in (.5,1.5))
    for j,u in zip(v,points(v,B,W,s,r).T):
        curve.append(dict(case=name,j=j,x=u[1],y=u[2],gap=gap(u)))
    matches.append(dict(case=name,matched=int(opt.success),slope=k,gap_edge=m))
    for label,j,p,drift in [('fixed',[1],[1],0.),('random',[.25,1.75],[.5,.5],0.),
                            ('drift',[1],[1],.25),('triangle',nodes,weights,0.)]:
        M=points(np.array(j),B,W,s,r)@p
        Q=np.exp(-1-drift*np.array([s,s*r]))
        R=np.exp(M[1:])*Q
        err=max(abs(M-target))
        data.append(dict(case=name,model=label,mean=np.dot(p,j),x=M[1],y=M[2],
                     first=R[0],quiet1=Q[0],second=R[1],quiet2=Q[1],gap=gap(M),mismatch=err))
        if name=='wide' and label=='triangle':assert err<1.e-12
    print(name,m,k)
save('twoprices-data',data);save('twoprices-tests',matches);save('twoprices-series',curve)
fig,(a,b)=figure('twoprices','When can a mixture imitate one amount?',size=(10,3.75))
for ax,(lab,B,W,s,r) in zip([a,b],[cases[1],cases[2]]):
    xx=points(v,B,W,s,r)
    P=points(nodes,B,W,s,r)
    T=points(1.,B,W,s,r)
    ax.fill(P[1],P[2],color=gray,alpha=.16)
    ax.plot(P[1,[0,1,2,0]],P[2,[0,1,2,0]],color=gray,lw=.9)
    ax.plot(xx[1],xx[2],c=blue,lw=1.5,label='Fixed amount, varied size')
    ax.scatter([T[1]],[T[2]],s=68,facecolor='none',edgecolor=orange,zorder=6,lw=2,label='Unit payment')
    Z=P@weights
    ax.scatter([Z[1]],[Z[2]],marker='x',s=40,color=green,zorder=7,label='Three amounts')
    ax.set(xlabel='First transform per mark',ylabel='Second transform per mark',title=f'Score ratio {int(r)}')
    if ax==a:ax.set(xlim=(.32,.65),ylim=(.24,.57))
    else:ax.set(xlim=(.32,.65),ylim=(0,.25))
a.legend(loc='upper left',fontsize=8)
finish(fig,'twoprices')
