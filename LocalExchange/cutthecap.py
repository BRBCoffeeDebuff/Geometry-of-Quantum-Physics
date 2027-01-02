"""What a spherical mesh does and does not prove. Only the coordinate exchange is explicit."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
name='cutthecap'
def frame(x):
    u,t=x.T
    z=1-2*u;r=2*np.sqrt(u*(1-u))
    a=np.cos(2*np.pi*t);b=np.sin(2*np.pi*t)
    return np.stack([np.stack([z*a,z*b,-r],1),np.stack([-b,a,0*b],1),np.stack([r*a,r*b,z],1)],2)
def exchange(x):return np.array([1-x[:,1],x[:,0]]).T
def coords(y):return np.array([(1-y[:,2])/2,(np.arctan2(y[:,1],y[:,0])/(2*np.pi))%1]).T
def align(x):
    return frame(exchange(x))@frame(x).transpose((0,2,1))
def apply(R,y):return np.einsum('nij,nj->ni',R,y)
def register():
    rows=[]
    for w in product(range(3),repeat=4):
        wt=int(np.prod(np.array([1,2,3])[list(w)]))
        size=[1,2,3][w[0]];arc=int(np.prod(np.array([1,2,3])[list(w[1:])]))
        rot=w[1:]+w[:1]
        assert wt==size*arc==int(np.prod(np.array([1,2,3])[list(rot)]))
        rows.append(dict(word=''.join(str(i+1) for i in w),units=wt,first_sixths=size,
                         arc_216=arc,shifted=''.join(str(i+1) for i in rot)))
    assert len(set(r['shifted'] for r in rows))==81 and sum(r['units'] for r in rows)==6**4
    for i in range(1,4):assert sum(r['arc_216'] for r in rows if r['word'][0]==str(i))==216
    save(name+'-register',rows)
def main():
    register()
    rng=np.random.default_rng(8710);N=200000
    x=rng.random((N,2));y=exchange(x);z=exchange(y)
    assert np.max(abs(exchange(exchange(z))-x))<1.e-9
    l=x[:,0]<=.25;target=y[:,1]<=.25
    assert np.array_equal(l,target)
    cuts=[]
    for q in [.125,.25,.5,.63,.875]:
        got=np.mean(l&(y[:,0]<=q));later=np.mean(l&(z[:,0]<=q))
        assert abs(got-.25*q)<.006 and abs(later-max(0,q-.75))<.006
        cuts.append(dict(q=q,N=N,pair=got,independent=.25*q,third=later,third_target=max(0,q-.75),
                         longitude_match=np.mean(l==target)))
    save(name+'-trials',cuts)
    v=frame(x)[:,:,2]
    rows=[];exact=[]
    for m in [4,8,16,32,64,128]:
        u=(np.arange(m)+.5)/m
        a=np.array(np.meshgrid(u,u,indexing='ij')).reshape(2,-1).T
        R=align(a)
        assert np.max(abs(np.linalg.det(R)-1))<1.e-9
        mapped=apply(R,frame(a)[:,:,2])
        inv=np.max(abs(apply(R.transpose((0,2,1)),mapped)-frame(a)[:,:,2]))
        assert inv<1.e-9 and np.max(abs(coords(mapped)-exchange(a)))<1.e-9
        h=np.bincount((coords(mapped)*m).astype(int)@np.array([m,1]),minlength=m*m)
        assert np.all(h==1)
        exact.append(dict(m=m,centers=m*m,unique=len(h),inverse_error=inv))
        idx=(x*m).astype(int)@np.array([m,1])
        b=coords(apply(R[idx],v))
        miss=(b[:,1]<.25)!=l
        rows.append(dict(m=m,commands=m*m,wrong_sector=np.mean(miss),from_first_A=np.mean(l&miss),
                   outside_first_A=np.mean((~l)&miss),AA=np.mean(l&(b[:,0]<=.25)),N=N))
        if m==8:show=b[:3500]
    assert all(r['wrong_sector']>0 for r in rows)
    save(name+'-data',rows);save(name+'-centers',exact)
    fig,(p,q)=figure(name,'A perfect grid can hide a failed rearrangement',(11,4.2))
    for ax,A,title in [(p,y[:3500],'Exact exchange of square coordinates'),(q,show,'64 fixed rotations fitted at grid centers')]:
        for flag,col in [(False,gray),(True,blue)]:
            g=A[l[:3500]==flag]
            ax.scatter(g[:,1],g[:,0],s=3.2,alpha=.58,color=col,rasterized=True)
        ax.axvline(.25,ls='--',lw=1.8,color=orange)
        ax.set(xlabel='Final relative phase in turns',ylabel='Final power share',title=title,xlim=(0,1),ylim=(0,1))
    finish(fig,name)
if __name__=='__main__':main()
