"""A limited setting alphabet, rank packing and controls that vary precision separately."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.integrate import quad
from math import ceil,acos,sqrt,pi
name='densecommands'
def gap(m,L,n):
    r=ceil((m-1)/L)
    return ceil(r/2)**(n-1)*ceil(m/2)
def best(c):
    mx=0
    for h in set(c):
        end=[i for i,b in enumerate(c,1) if b==h]
        intervals=[(a,b) for a,b in zip([0]+end,end)]
        # Independent interval scheduling with a one-step gap.
        count=0;last=-1
        for a,b in intervals:
            if a>last:count+=1;last=b
        mx=max(mx,count)
    return mx
def scalar(m,fold):
    # Exact integration: both boundaries and turning points are on this mesh.
    z=2*np.arange(fold*m)+1
    y=z%(4*m)
    y=np.minimum(y,4*m-y)
    xbin=z//(2*fold);ybin=y//2
    a=np.zeros((m,m),dtype=int)
    np.add.at(a,(xbin,ybin),1)
    cuts=np.arange(1,m)
    err=(a.cumsum(0).cumsum(1)[:-1,:-1]*m-np.outer(cuts,cuts)*fold)
    num=np.max(abs(err))
    if fold==m:assert not num
    return num/(fold*m*m),int((a==0).sum())
def sphere(p):
    # x,y,z tested in sequence on a uniform sphere. Integrate the azimuth at fixed z.
    t=1-2*p
    def func(z):
        r=sqrt(max(0,1-z*z))
        if r<=t:return 0.
        return max(0,2*acos(t/r)-pi/2)/(4*pi)
    zmax=sqrt(max(0,1-2*t*t))
    A=quad(func,t,1,epsabs=1e-13,points=[max(t,zmax)])[0]
    def other(phi):
        wall=min(np.sin(phi),np.cos(phi))
        if wall<=t:return 0.
        return max(0,sqrt(max(0,1-(t/wall)**2))-t)/(4*pi)
    lo=np.arcsin(t/sqrt(1-t*t)) if t<1/sqrt(2) else 0.
    B=2*quad(other,0,pi/4,epsabs=1.e-13,points=[min(lo,pi/4)])[0]
    assert abs(A-B)<1.e-9
    if p==.5:assert abs(A-.125)<1.e-9
    return dict(p=p,vertical=A,angular=B,product=p**3,gap=p**3-A)
def run():
    tests=[];rows=[];grid=[]
    for m in range(3,14):
        q=min(best(c) for c in product([0,1],repeat=m-1))
        assert q*ceil(m/2)==gap(m,2,2)
        tests.append(dict(m=m,codes=2**(m-1),fewest=q,line_boxes=q*ceil(m/2),line_limit=m))
    for m in range(3,257):
        for L in (1,2,4):
            line=gap(m,L,2);orb=gap(m,L,3)
            rows.append(dict(m=m,L=L,line=line,line_max=m,sphere=orb,sphere_max=4*m*m,
                             line_error=1/(4*m**2) if line>m else 0,sphere_error=1/(8*m**3) if orb>4*m*m else 0))
        if m in [4,9,16,33,64,97,128,255]:
            for f in [1,2,m-1,m]:
                error,empty=scalar(m,f)
                grid.append(dict(m=m,fold=f,error=error,empty=empty))
    a=[sphere(p) for p in [.1,.15,.2,.21,.22,.25,.3,.35,.4,.45,.5]]
    assert a[2]['vertical']==0
    save(name+'-data',rows);save(name+'-trials',tests);save(name+'-folds',grid);save(name+'-sphere',a)
    fig,(u,v)=figure(name,'A low-dimensional wave can pass a coarse test',(10.5,4.2))
    for c,L in zip([blue,orange,green],[1,2,4]):
        r=[t for t in rows if t['L']==L]
        u.plot([t['m'] for t in r],[t['sphere']/t['sphere_max'] for t in r],lw=1.7,color=c,
               label=f'{L} setting '+('message' if L==1 else 'messages'))
    u.axhline(1,color=gray,ls='--')
    u.set(title='Above one rules out the sphere model',ylabel='Required / possible separated points',
          xlabel='Number of bins',ylim=(0,3.3));u.legend()
    for col,c,label in [('product',gray,'Fresh'),('vertical',blue,'Three perpendicular tests')]:
        v.plot([t['p'] for t in a],[100*t[col] for t in a],marker='o',ms=4,color=c,label=label)
    v.set(xlabel='First-port probability per launch',ylabel='Three first-port readings (%)',
          title='A specific sphere with a fixed rotation');v.legend()
    finish(fig,name)
if __name__=='__main__':run()
