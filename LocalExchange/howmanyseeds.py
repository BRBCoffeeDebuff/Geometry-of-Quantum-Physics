"""Closed threshold reservoir. Exhaustive two-cut feedback search and independent block tests."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import permutations,product
from collections import Counter
name='howmanyseeds'
def cycle(b,n):
    # Euler circuit on (n-1)-letter words
    graph={s:list(range(b)) for s in product(range(b),repeat=n-1)}
    stack=[(0,)*(n-1)];end=[]
    while stack:
        s=stack[-1]
        if graph[s]:
            stack.append(s[1:]+(graph[s].pop(),))
        else:end.append(stack.pop()[-1])
    return np.array(end[:-1][::-1])
def count_blocks(s,n):
    return Counter(tuple(s[(i+np.arange(n))%len(s)]) for i in range(len(s)))
def feedback():
    l=np.array([0,0,0,1,1,2,2,2])
    w=np.array([1,1,1,1,2,1,1,1])
    choices=[]
    for t in [1,2]:
        for order in permutations(range(len(w))):
            b=l[list(order)]
            table=np.bincount((l<t)*3+b,weights=w,minlength=6).reshape(2,3)
            if np.array_equal(table,np.repeat([[3-t],[t]],3,axis=1)):
                choices.append(np.array(order))
                break
        else:raise AssertionError('no permutation works')
    save(name+'-feedback',[dict(state=i,weight_units=w[i],bin=l[i]+1,after_low=choices[0][i],
          after_high=choices[1][i]) for i in range(len(l))])
    return l,np.array(choices),w/w.sum()
def sample(mode,n,rng,dyn):
    slots={}
    d=cycle(3,2)
    for i,j in product(range(1,3),repeat=2):
        if mode=='fresh':
            a=rng.random(n)<i/3;b=rng.random(n)<j/3
        elif mode=='feedback':
            l,P,w=dyn;k=rng.choice(8,size=n,p=w)
            a=l[k]<i;b=l[P[i-1,k]]<j
        elif mode=='continuous':
            x=rng.random(n)
            a=x<i/3;b=(3*x)%1<j/3
        else:
            c=d[:-1] if mode=='missing' else d
            k=rng.integers(len(c),size=n)
            a=c[k]<i;b=c[(k+1)%len(c)]<j
        slots[i,j]=np.bincount(2*a+b,minlength=4)
    return slots
def reconstruct(slots,n):
    F=np.zeros((4,4));E=np.zeros_like(F);F[3,3]=1
    for (i,j),v in slots.items():
        F[i,j]=v[3]/n
        if j==1:F[i,3]=v[2:].sum()/n
        if i==1:F[3,j]=(v[1]+v[3])/n
    E[1:,1:]=.001+np.sqrt(np.log(16/.01)/(2*n));E[3,3]=0
    p=np.diff(np.diff(F,axis=0),axis=1)
    w=E[:-1,:-1]+E[:-1,1:]+E[1:,:-1]+E[1:,1:]
    return p,p-w
def run():
    rng=np.random.default_rng(8701)
    dyn=feedback();n=40000;rows=[];tests=[];cells=[];checks=[];show=[]
    for m in ['fresh','cycle','missing','feedback','continuous']:
        slots=sample(m,n,rng,dyn)
        p,lo=reconstruct(slots,n)
        show.append(lo)
        for (i,j),v in slots.items():
            rows.append(dict(model=m,cut1=i,cut2=j,N=n,BB=v[0],BA=v[1],AB=v[2],AA=v[3]))
        for i,j in product(range(3),repeat=2):
            cells.append(dict(model=m,i=i+1,j=j+1,estimate=p[i,j],lower=lo[i,j]))
        tests.append(dict(model=m,N=n,smallest=p.min(),minimum_lower=lo.min(),positive=int((lo>0).sum())))
    for d,n in [(2,3),(3,2),(3,3),(2,5),(4,5)]:
        s=cycle(d,n)
        a=count_blocks(s,n);b=count_blocks(s,n+1)
        assert len(a)==len(s)==d**n and max(a.values())==1
        checks.append(dict(bins=d,n=n,states=len(s),all_blocks=len(a),longer_blocks=len(b),longer_target=d**(n+1),
                      longer_TV=1-len(b)/d**(n+1),bits=n*np.log2(d)))
    law=np.array([.13,.24,.63])
    for n in [2,3,5]:
        W=np.array(list(product(range(3),repeat=n)))
        probs=law[W].prod(axis=1)
        assert max(abs(np.array([np.sum(probs[W[:,0]==j]) for j in range(3)])-law))<1.e-9
        # Cyclic shift preserves the product weights.
        assert max(abs(law[np.roll(W,1,axis=1)].prod(axis=1)-probs))<1.e-9
        checks.append(dict(bins='unequal 3',n=n,states=len(W),all_blocks=len(W),longer_blocks=len(W),
                longer_target=3**(n+1),longer_TV=1-law@law,bits=-np.log2(probs)@probs))
    save(name+'-data',rows);save(name+'-trials',tests);save(name+'-cells',cells);save(name+'-blocks',checks)
    fig,(l,r)=figure(name,'Nine possible pairs are visible in four binary experiments',(10.6,4.2))
    for ax,A,title in [(l,show[0],'Fresh draws'),(r,show[3],'Eight states with gain feedback')]:
        ax.imshow(A,vmin=0,vmax=.12,cmap='Blues')
        for i,j in product(range(3),repeat=2):
            ax.text(j,i,f'{A[i,j]:.3f}',color='white',ha='center',va='center',fontsize=12)
        ax.set(xticks=range(3),xticklabels=[1,2,3],yticks=range(3),yticklabels=[1,2,3],
               xlabel='Second bin inferred under fixed evolution',ylabel='First bin',title=title)
    finish(fig,name)
if __name__=='__main__': run()
