"""91U. An integer lower certificate and rational three-record construction."""
from common import np, save, figure, finish, blue, green, orange, gray
from fractions import Fraction as Q
from scipy.optimize import minimize_scalar, minimize
from math import ceil,log
import sys
name="amountonly"
rng=np.random.default_rng(91021)


def witness(t,s):
    # Remove one row in each of two real two-dimensional spans.
    p=Q(3,8)/(1-t+t*t)
    q=(1-p*(1+t*t))/(1-p*t*t+2*p*t*s+(1-p)*s*s)
    l,h=1-p*t*t-q*s*s,1-p-q
    assert min(h,l)>0 and h*l==(p*t+q*s)**2
    j=1/(1+t*t)
    k=1/(1+s*s)
    a=(q+4*h)/(q*(1+s*s)+4*(h+l))
    assert 0<=a<=k<=1 and 0<=j<=1
    data=[]
    for i,(u,v,x,y) in enumerate([(p,p*t*t,j,j),(q,q*s*s,a,k),(h,l,a,a)]):
        R=(u*(1-x)**2+v*x*x)/2
        F=(u*(1-y)**2+v*y*y)/2
        data.append(dict(history=i,high=float(u),low=float(v),early=float(x),
                         final=float(y),R=float(R),F=float(F),wrong=float(min(u,v)/2)))
        if not i:
            J=0
        J+=R+3*F
    return data,J


# Negative signs on the small late amplitudes are physical phases.
t=Q(73684,10**6)
s=Q(-15661,10**6)
data,upper=witness(t,s)
assert upper<Q(264893,10**6)
save(name+'-paths',data)


def amplitude(z,check=False):
    x,y=z
    A=np.array([[1.,.5],[0,np.sqrt(.75)]])/np.sqrt(2)
    B=np.array([[1.,-.5],[0,np.sqrt(.75)]])/np.sqrt(2)
    def turn(w):
        return np.array([[np.cos(w),np.sin(w)],[-np.sin(w),np.cos(w)]])
    early=turn(x)@A
    late=np.vstack([early[1],B])
    U=np.linalg.qr(late,mode='complete')[0]
    U[:,:2]*=np.sign(np.diag(U.T@late))
    late_out=U.T@late
    a=early[0]
    b,c=turn(y)@late_out[:2]
    if check:
        assert max(abs(late_out[2]))<1e-8
        assert np.max(abs(np.stack([a,b,c]).T@np.stack([a,b,c])-np.eye(2)))<1e-8
        assert abs(b[1]/b[0]-float(s))<1e-8
        for row,d in zip([a,b,c],data):
            assert max(abs(row**2-[d['high'],d['low']]))<1e-8
    p,q,v=a*a,b*b,c*c
    first=p[0]/sum(p)
    pay=(q[0]+4*v[0])/sum(q+4*v)
    last=q[0]/sum(q)
    def loss(a,b):
        return a[0]*(1-b)**2+a[1]*b**2
    return (4*loss(p,first)+loss(q+4*v,pay)+3*loss(q,last))/2


x=np.arctan((float(t)-.5)/np.sqrt(.75))
r=data[0]['high']
y=np.arctan((float(s)*(1-r)+r*float(t))/np.sqrt(1-r*(1+float(t)**2)))
assert abs(amplitude([x,y],True)-float(upper))<1e-8
res=minimize(amplitude,[-.456,.026],method='Nelder-Mead',
             options=dict(xatol=1e-11,fatol=1e-14))
assert res.success and abs(res.fun-float(upper))<1.e-8


def angle(i,n):
    # An untrusted search. Every proposed direction is checked below.
    a=i/n
    b=np.arange(i,n+1)/n
    x=(1-a)**2+3*(1-b)**2+.02192
    z=a*a+3*b*b+.08595
    det=x*z-.2984**2
    def h(phi):
        u,v=np.cos(phi),np.sin(phi)
        return np.min(det[:,None]/(z[:,None]*u*u+.5968*u*v+x[:,None]*v*v),axis=0)*.5*(1-u*v)
    trial=np.linspace(0,np.pi,121,endpoint=False)
    c=trial[np.argmax(h(trial))]
    d=minimize_scalar(lambda p:-h(p)[0],bounds=(c-.04,c+.04),method='bounded',
                      options=dict(xatol=1e-14)).x
    return int(round(1e9*np.cos(d))),int(round(1e9*np.sin(d)))


def verify(i,n,u,v):
    # All integer arithmetic. K has denominator 100000.
    den=100000*n*n
    y=29840*n*n
    w=u*u-u*v+v*v
    assert w>0
    best=10**14
    for j in range(i,n+1):
        x=100000*((n-i)**2+3*(n-j)**2)+2192*n*n
        z=100000*(i*i+3*j*j)+8595*n*n
        det=x*z-y*y
        assert x>0 and det>0
        denom=2*den*(z*u*u+2*y*u*v+x*v*v)
        assert denom>0
        best=min(best,10**12*det*w//denom)
    return best


rows=[]
dirs=[]
for n in [16,32,64,128,256,512,1024]:
    h=[]
    for i in range(n+1):
        u,v=angle(i,n)
        val=verify(i,n,u,v)
        h.append(val)
        if n==1024:
            dirs.append(dict(i=i,u=u,v=v,price_trillionths=val))
    lower=(Q(min(h),10**12)-Q(10787,100000))/2-Q(1,n*n)
    assert lower<=upper
    rows.append(dict(n=n,low=float(lower),high=float(upper),width=float(upper-lower),
                     low_n=lower.numerator,low_d=lower.denominator,
                     high_n=upper.numerator,high_d=upper.denominator,
                     min_price=min(h),active=h.index(min(h))))
assert lower>Q(264888,10**6)
save(name+'-data',rows)
save(name+'-certificate',dirs)
gap=float(Q(10,37)-upper)
N=ceil(128*log(200)/gap**2)
crit=10/37-gap/4-4*np.sqrt(log(200)/(2*N))
powers=[]
p=np.array([[row['high']/2,row['low']/2] for row in data]).ravel()
cost=np.array([[(1-row['early'])**2+3*(1-row['final'])**2,
                row['early']**2+3*row['final']**2] for row in data]).ravel()
assert abs(p@cost-float(upper))<1.e-8
for q in [0,.0005,.00072,.001,.005]:
    vals=rng.multinomial(N,np.r_[(1-q)*p,q],size=20000)@np.r_[cost,4]/N
    test=vals<crit
    powers.append(dict(corrupt=q,N=N,limit=crit,mean=(1-q)*(p@cost)+4*q,power=test.mean(),
                       mc_se=test.std()/np.sqrt(len(test))))
save(name+'-power',powers)

fig,(ax,bx)=figure(name,'Three possible histories of the same load',(10.7,4.1))
for row,col in zip(data,[blue,orange,green]):
    ax.plot([0,1,2],[0,row['early'],row['final']],color=col,marker='o',
            label='History '+str(row['history']+1))
ax.set(xticks=range(3),xticklabels=['Start','Halfway','End'],ylabel='Fraction deposited',
       title='Only upward corrections',ylim=(-.04,1.05))
ax.legend(fontsize=8,loc='center left')
n=np.arange(len(rows))
bx.semilogy(n,[r['width'] for r in rows],marker='o',color=blue,label='Unresolved width')
bx.axhline(gap,ls='--',color=orange,label='Gain over perfect label')
bx.set(xticks=n,xticklabels=[str(r['n']) for r in rows],ylabel='Weighted error difference',
       xlabel='Subdivisions of the amount interval',title='Verification with integer arithmetic')
bx.legend(fontsize=8)
finish(fig,name)

# Optional discovery pass. No price depends on the solver at verification time.
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def eig(X):
    z=X[...,0]-X[...,2]
    r=np.hypot(z,2*X[...,1])
    return (X[...,0]+X[...,2]-r)/2


def search(n,show=False,tol=1e-8):
    # triples of entries HH, HL and LL, with all variables real.
    G=np.array([.5,.5,.5])
    D=np.array([.5,-.5,.5])
    obj=np.r_[-G,-1,np.zeros(3*n+3)]
    I=[]; J=[]; V=[]; cost=[]; tags=[]
    def add(i,kind,x,y,j=0):
        # kind 0 lower for early, 1 upper, 2 vacuum.
        v=np.array([x*x,2*x*y,y*y])
        w=v if kind==1 else (-v if kind==0 else -D)
        row=len(cost)
        tags.append((i,kind,j,x,y))
        for k in range(3):
            I.append(row);J.append(4+i*3+k);V.append(w[k])
            if kind==0:
                I.append(row);J.append(k);V.append(v[k])
        if kind==2:
            I.append(row);J.append(3);V.append(1)
        cost.append((x*x*((n-i)**2+3*(n-j)**2)+y*y*(i*i+3*j*j))/(n*n) if kind==1 else 0)

    for i in range(n+1):
        add(i,2,0,0)
        for x,y in [(1,0),(0,1)]:
            add(i,0,x,y)
            add(i,1,x,y,j=(i if y else n))
    a=np.arange(n+1)[:,None]/n
    b=a.T
    H=(1-a)**2+3*(1-b)**2
    L=a*a+3*b*b
    for it in range(20):
        A=coo_matrix((V,(I,J)),shape=(len(cost),len(obj))).tocsr()
        opt=linprog(obj,A_ub=A,b_ub=cost,bounds=(-3,3),options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-10})
        assert opt.success,opt.message
        Y=opt.x[4:].reshape(n+1,3)
        M=Y-opt.x[:3]
        d=eig(M)
        rr=H-Y[:,0,None]; ll=L-Y[:,2,None]
        vals=(rr+ll-np.hypot(rr-ll,2*Y[:,1,None]))/2
        vals[b<a]=np.inf
        loc=np.argmin(vals,axis=1)
        v=vals[np.arange(n+1),loc]
        if min(d.min(),v.min())>=-tol:
            break
        def cut(i,h,l,j=0):
            x,y,z=h
            q=np.linalg.eigh([[x,y],[y,z]])[1][:,0]
            add(i,l,*q,j=j)
        for i in np.where(d < -tol)[0]:
            cut(i,M[i],0)
        for i in np.where(v < -tol)[0]:
            j=loc[i]
            cut(i,[rr[i,j],-Y[i,1],ll[i,j]],1,j)
    if show:
        print(n,it,-opt.fun/2,len(cost),d.min(),v.min(),opt.x[:4])
        for value,tag in zip(-opt.ineqlin.marginals,tags):
            if value>1e-4:
                print(round(value,5),tag[0],tag[1],tag[2],round(float(tag[3]),5),round(float(tag[4]),5))
    return opt.x, it, len(cost)

if '--explore' in sys.argv:
    for n in [32,128,256]:
        search(n,True)
    print('Optical angles and candidate cost',res.x,res.fun)
