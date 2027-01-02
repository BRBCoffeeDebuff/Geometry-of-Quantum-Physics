"""A fixed encoder of the setting. Direct construction, all binary codes, independent real-mass fit."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import bmat,eye,csr_matrix
name='wiresize'
def partition(m,c):
    for h in sorted(set(c)):
        borders=[0]+[i for i,bit in enumerate(c,1) if bit==h]+[m]
        yield h,list(zip(borders,borders[1:]))
def ceilings(m,c):
    d=np.full(m,m)
    for _,intervals in partition(m,c):
        for a,b in intervals:d[a:b]=np.minimum(d[a:b],b-a)
    return d
def build(m,L,coarse=False):
    R=1<<(int(L).bit_length()-1)
    c=[int(i>m//2) if coarse else i%R for i in range(1,m)]
    d=ceilings(m,c);first=[];w=[]
    for k,r in enumerate(d,1):
        left=m
        while left:
            size=min(left,int(r))
            if not coarse:size=1<<(size.bit_length()-1)
            w.append(size);first.append(k);left-=size
    first=np.array(first);w=np.array(w);paths={}
    for h,intervals in partition(m,c):
        out=np.zeros(len(w),dtype=int)
        for a,b in intervals:
            space=np.full(m,b-a)
            for idx in sorted(np.flatnonzero((first>a)&(first<=b)),key=lambda i:-w[i]):
                j=space.argmax()
                space[j]-=w[idx];out[idx]=j+1
                assert space[j]>=0
            assert not space.any()
        paths[h]=out
    return c,first,w,paths
def verify(m,c,k,w,paths):
    err=0
    for i,h in enumerate(c,1):
        H=np.zeros((2,m),dtype=int)
        np.add.at(H,((k<=i).astype(int),paths[h]-1),w)
        assert np.all(H.sum(axis=1)==np.array([m-i,i])*m)
        for row,total in zip(H,[m-i,i]):
            err=max(err,max(abs(np.cumsum(row)-np.arange(1,m+1)*total)))
    return err
def fit(m,c):
    n=1+2*len(set(c))
    # Each seed can specify separate future ranks for each message and outcome.
    T=np.array(list(product(range(1,m+1),repeat=n)))
    K=len(T);A=[];b=[]
    for i,h in enumerate(c,1):
        aa=T[:,0]<=i
        nxt=T[np.arange(K),1+2*h+aa.astype(int)]
        for j in range(1,m+1):
            for a in [0,1]:
                A.append((aa==a)&(nxt==j));b.append(i if a else m-i)
    I=eye(K);B=bmat([[csr_matrix(A,dtype=float),None],[I,-m*m*I]],format='csr')
    result=milp(np.r_[np.zeros(K),np.ones(K)],integrality=np.r_[np.zeros(K),np.ones(K)],
         bounds=Bounds(np.zeros(2*K),np.r_[np.full(K,m*m),np.ones(K)]),
         constraints=LinearConstraint(B,np.r_[b,np.full(K,-np.inf)],np.r_[b,np.zeros(K)]),
         options={'mip_rel_gap':0,'time_limit':90})
    assert result.success and result.mip_gap==0
    w=result.x[:K];e=max(abs(np.array(A)@w-b))
    assert e<1.e-8 and min(w)>-1.e-8 and abs(sum(w>1.e-8)-result.fun)<1.e-8
    return dict(m=m,code=''.join(map(str,c)),responses=K,best=int(round(result.fun)),gap=result.mip_gap,residual=e)
def run():
    rows=[];tests=[];broken=[];small=[]
    for m in range(3,5):
        for tail in product([0,1],repeat=m-2):
            c=(0,)+tail
            res=fit(m,c);d=ceilings(m,c)
            assert res['best']>=sum((m-1)//d+1)
            small.append(res)
    for m in range(3,13):
        allcodes=[]
        for tail in product([0,1],repeat=m-2):
            d=ceilings(m,(0,)+tail)
            allcodes.append(sum((m-1)//d+1))
        assert min(allcodes)==2*m+(m-2)*((m+1)//2)
        tests.append(dict(m=m,codes=len(allcodes),smallest_bound=min(allcodes),tied=allcodes.count(min(allcodes))))
    for m in [*range(2,25),31,64,97]:
        for L in (range(1,m) if m<=24 else [1,2,3,4,8,15,m-1]):
            c,k,w,D=build(m,L)
            e=verify(m,c,k,w,D);assert not e
            prob=w/m**2
            assert len(w)*L>=m**2 and -prob@np.log2(prob)>=2*np.log2(m)-np.log2(L)-1e-10
            if L==2:assert len(w)==2*m+(m-2)*((m+1)//2)
            rows.append(dict(m=m,L=L,used=len(D),states=len(w),bits=-prob@np.log2(prob),error=e))
        if m>=3:
            coarse,k,w,D=build(m,2,True)
            assert verify(m,coarse,k,w,D)==0 and len(w)==m*(m-1)+(m-1)//((m+1)//2)+1
            c,f,v,P=build(m,2)
            e=min(verify(m,coarse,f,v,perm) for perm in (P,{0:P[1],1:P[0]}))
            broken.append(dict(m=m,coarse=len(w),alternating=len(v),fixed=m*m,swapped_code_error=e/m**2))
    c,k,w,D=build(8,2)
    save(name+'-signal',[dict(first=i,second=j,correct=c[i-1],sent=h,AA_units=int(w[(k<=i)&(D[h]<=j)].sum()),target=i*j)
                     for i,j,h in product(range(1,8),range(1,8),range(2))])
    save(name+'-data',rows);save(name+'-trials',tests);save(name+'-control',broken);save(name+'-fit',small)
    fig,(a,b)=figure(name,'One bit about the first setting can have very different value',(11,4.15))
    x=np.arange(1,8)
    for line,y,label in [(x%2,1,'Alternating'),(x>4,0,'Coarse')]:
        for j in [0,1]:
            a.scatter(x[line==j],np.full(sum(line==j),y),s=270,color=(blue,orange)[j])
            for xx in x[line==j]:a.text(xx,y,str(j),color='white',ha='center',va='center')
    a.set(xticks=x,yticks=[0,1],yticklabels=['Coarse','Alternating'],ylim=(-.65,1.65),xlim=(.5,7.5),
          title='Message sent, eight bins',xlabel='Setting in eighths')
    for col,color,label in [('fixed',gray,'Click alone'),('coarse',orange,'Coarse bit'),('alternating',blue,'Alternating bit')]:
        b.plot([r['m'] for r in broken],[r[col]/r['fixed'] for r in broken],color=color,label=label,lw=2)
    b.set(xlabel='Number of bins',ylabel='Fraction of fixed-motion count',title='Fewest starting positions',ylim=(.48,1.03))
    b.legend(loc='center right')
    finish(fig,name)
if __name__=='__main__':run()
