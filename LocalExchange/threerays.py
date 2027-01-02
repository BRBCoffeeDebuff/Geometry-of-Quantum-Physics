"""Two frames of three rays. Use their actual complex overlaps, not an assumed law, in the finite test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from itertools import product
name='threerays'
seed=88303
j=np.arange(3)
F=np.exp(2j*np.pi*np.outer(j,j)/3)/np.sqrt(3)
bases=[np.eye(3),F]
def pair(x):
    u=np.sqrt(x)
    c=np.clip((3*u.sum()**2-5)/4.,-1.,1.)
    z=c+1j*np.sqrt(1-c*c)
    return u,np.array([1.,z,z])/np.sqrt(3)
def proj(b,U):
    return abs(U.conj().T@b)**2
def born(b,U):
    # Alice receives the conjugate basis. Project bras on the full pair.
    wave=np.eye(3).ravel()/np.sqrt(3)
    return np.array([abs(np.kron(col,b.conj())@wave)**2 for col in U.T])
def triplets(n):
    return np.array([(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)])
def optical():
    rng=np.random.default_rng(seed);rows=[]
    for label,X in [('grid',triplets(30)/30),('imbalanced',rng.dirichlet([.04,.04,.04],size=2500)),
                     ('interior',rng.dirichlet(np.ones(3),size=2500))]:
        err=[]
        for x in X:
            u,w=pair(x)
            for U,V in [bases,bases[::-1]]:
                b=U@u;z=U@w
                v=U@(u*np.exp(2j*np.pi*rng.random(3)))
                err.append([abs(proj(b,U)-x).max(),abs(proj(z,U)-1/3).max(),
                    abs(proj(b,V)-proj(z,V)).max(),abs(proj(v,U)-proj(b,U)).max(),
                    max(abs(born(v,A)-proj(v,A)/3).max() for A in bases),
                    abs(born(v,U).sum()-born(v,V).sum())])
        top=np.max(err,axis=0);assert top.max()<1.e-11
        rows.append(dict(test=label,orientations=len(err),input=top[0],flat=top[1],
            matched=top[2],rephase=top[3],joint=top[4],marginal=top[5]))
    return rows
def optimize(n):
    # Each pair gets a free opposite-basis total. Do not identify totals from different pairs.
    T=triplets(n)
    cols=3*(n+1)
    size=cols+len(T)
    A=[];B=[]
    def add(indices,values,target=0):
        v=np.zeros(size);v[indices]=values;A.append(v);B.append(target)
    k=j*(n+1)
    for a in k:add([a],[1])
    add(k+n,np.ones(3),1)
    for i,t in enumerate(T):
        u,w=pair(t/n)
        assert abs(proj(u,F)-proj(w,F)).max()<1.e-11
        for b in (u,w):
            p=np.rint(proj(b,bases[0])*n).astype(int)
            assert abs(p/n-proj(b,bases[0])).max()<1e-11
            add(np.r_[k+p,cols+i],[1,1,1,-1])
    A=np.array(A);rank=np.linalg.matrix_rank(A)
    assert rank==size
    R=[];eq=csr_matrix(A)
    for l in range(cols):
        v=np.zeros(size);v[l]=1.
        bounds=[]
        for s in (1,-1):
            r=linprog(s*v,A_eq=eq,b_eq=B,bounds=(0.,1.))
            assert r.success
            bounds.append(s*r.fun)
        p=(l%(n+1))/n
        assert max(abs(np.array(bounds)-p/3))<1.e-8
        R.append(dict(denom=n,rows=len(B),rank=rank,variables=size,tag=l//(n+1),gain=p,
                      minimum=bounds[0],maximum=bounds[1],predicted=p/3))
    return R
def nonlinear(x):
    return x**2/(x**2+(1-x)**2)
def controls():
    R=[]
    for t in [0.,.01,.125,1/3,.5,.7,.9,1.]:
        x=np.array([t,(1-t)/2,(1-t)/2])
        u,w=pair(x)
        y=proj(u,F)
        a=nonlinear(x).mean()
        h=nonlinear(y).mean()
        c=nonlinear(proj(w,bases[0])).mean()
        s=np.sqrt(t*(1-t))
        loss=t*(1-t)*s/3
        q=np.array([t/3+loss,(1-t)/3-loss,0])
        assert q.min()>-1.e-12 and q.max()<=1/3+1.e-12 and abs(q.sum()-1/3)<1.e-11
        assert abs(nonlinear(t)+nonlinear(1-t)-1)<1.e-11
        R.append(dict(gain=t,Z_first=a,F_first=h,Z_second=c,F_second=nonlinear(proj(w,F)).mean(),
            two_path_marginal=(nonlinear(t)+nonlinear(1-t))/2,phase_control=loss,phase_control_total=q.sum()))
    return R
def chart():
    fig,(a,b)=figure(name,'A phase change connects a chosen intensity split to an equal one',(11.3,4.25))
    u,w=pair([.7,.25,.05])
    for i,(ax,U,ttl) in enumerate([(a,bases[0],'Path intensities change'),(b,F,'Fourier intensities agree')]):
        q=proj(u,U);r=proj(w,U)
        for v,d,c,label in [(q,-.18,blue,'chosen split'),(r,.18,orange,'equal split')]:
            bars=ax.bar(j+d,100*v,.34,color=c,label=label)
            ax.bar_label(bars,fmt='%.1f',padding=3,fontsize=9)
        ax.set(xticks=j,xticklabels=[str(v+1) for v in j],ylabel='Squared amplitude (%)',
            xlabel=('Path label' if not i else 'Fourier label'),title=ttl,ylim=(0,102))
        ax.legend(fontsize=8,loc='upper right');ax.grid(axis='y',alpha=.15)
    finish(fig,name)
if __name__=='__main__':
    save(name+'-data',optical())
    save(name+'-bounds',sum((optimize(n) for n in [3,6,12]),[]))
    save(name+'-trials',controls())
    chart()
