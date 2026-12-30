"""Search used for 49Q. The rational and interval proof in extrasigns.py is independent.

The starting strategies have one transition. A primal simplex basis is
retained when adding new strategies produced by coordinate maximization.
Use the version of SciPy in the research environment for its native interface.
"""
from itertools import combinations_with_replacement as choose, permutations, product
import time
import numpy as np
from scipy import sparse
from scipy.optimize._highspy._core import _Highs
from tangentbox import mesh, tensor, diff
from neardark import incidence
from common import save


def orbit(words,idx,n):
 # rows of 3 words in switch coords. matrix 6 times corresponding monomial
 E=np.array(words)
 c=len(E)
 z=np.arange(c)
 rows=[z*0];cols=[z];vals=[np.full(c,6)]
 for axes in [(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]:
    k=len(axes)
    u=z
    v=z*0+1
    ids=[]
    for a in axes:
        r,l=np.nonzero(E[:,a][u])
        ids=[y[r] for y in ids]+[l]
        u=u[r];v=v[r]*E[u,a,l]
    i=np.sort(np.array(ids),axis=0)
    if k==1:h=v*2
    if k==2:h=v*(1+(i[0]==i[1]).astype(int))
    if k==3:h=v*(1+(i[0]==i[1]).astype(int)+(i[2]==i[1]).astype(int)+3*(i[0]==i[2]).astype(int))
    rows.append(idx[k][tuple(i)]);cols.append(u);vals.append(h)
 D=sparse.coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(idx[0],c)).tocsc()
 D.eliminate_zeros()
 return D

def setup(d,full=False):
 v,a=mesh(np.deg2rad(d))
 if full:
    size=len(v)//3
    ids=np.array([i for i in range(len(v)) for _ in range(1+int(i%size in [0,3]))])
    v=v[ids];a=a[ids];a[::size+2]=-1;a[5::size+2]=-1
 n=len(v)
 t=tensor(v,a)
 B,keys,cols=incidence(n)
 dd=diff(t)
 b=np.array([6*dd[len(i)-1][i] if i else 6. for i in keys])
 idx=[len(keys)]+[np.zeros((n,)*k,int) for k in range(1,4)]
 for j,i in enumerate(keys[1:],start=1):idx[len(i)][i]=j
 return v,a,n,B,keys,b,idx

def allowed(words,a):
 ds=np.cumsum(words,axis=-1)*2-words.sum(axis=-1)[:,:,None]
 r=np.stack([np.min(ds[:,:,a==k],axis=2)<0 for k in range(3)],axis=2)
 return ~np.any([r[:,0,i]&r[:,1,j]&r[:,2,k] for i,j,k in permutations(range(3))],axis=0)

def sym(idx,n):
 keys=[i for k in range(4) for i in choose(range(n),k)]
 lab=np.empty((n+1,)*3,int)
 factor=np.empty_like(lab,float)
 for i,k in enumerate(keys):
    p=set(permutations(tuple(y+1 for y in k)+(0,)*(3-len(k))))
    for q in p:lab[q]=i;factor[q]=6/len(p)
 return lab,factor

def convert(a):
 d=(a-np.roll(a,1,axis=-1))//2
 d[...,0]=(a[...,0]+a[...,-1])//2
 return d
def tagscoef(a,n):
 # allowed occupied combos encoded as integers
 mask=np.stack([(a==i).astype(int) for i in range(3)],axis=0)
 return mask

def high(b):
 h=_Highs()
 for k,v in [('output_flag',False),('threads',1),('simplex_strategy',4),('solver','simplex'),('presolve','off'),('primal_feasibility_tolerance',1.e-9),('dual_feasibility_tolerance',1.e-8),('time_limit',65.)]:
    h.setOptionValue(k,v)
 h.addRows(len(b),b,b,0,[],[],[])
 return h

def colsadd(h,C,f=False):
 C=C.tocsc()
 n=C.shape[1]
 lower=np.zeros(n);cost=lower.copy()
 if f:cost[0]=-1
 return h.addCols(n,cost,lower,np.full(n,np.inf),C.nnz,C.indptr,C.indices,C.data.astype(float))

def score(z,base,n,a,word,symmetry,rng,steps=2):
 lab,factor=symmetry
 T=z[lab]*factor
 M=np.zeros((n+1,n+1));M[0,0]=1
 M[1:,1:]=np.eye(n)*.5
 M[1:-1,2:]-=np.eye(n-1)*.5
 M[-1,1]+=.5
 T=np.einsum('ia,jb,kc,abc->ijk',M,M,M,T,optimize=True)
 E=np.ones((len(word),3,n+1),int);E[:,:,1:]=word
 result=[]
 def best(i):
    v=E[:,i-1];w=E[:,i-2]
    val=np.einsum('ijk,bj,bk->bi',T,v,w,optimize=True)
    ans=val[:,1:]
    m=(v[:,1:]<0).astype(int)@base.T>0
    l=(w[:,1:]<0).astype(int)@base.T>0
    for k in range(3):
        u=(m[:,k-1]&l[:,k-2])|(l[:,k-1]&m[:,k-2])
        ans[np.ix_(u,a==k)]=1.e9
    E[:,i,1:]=np.where(ans>1.e-9,1,np.where(ans< -1.e-9,-1,E[:,i,1:]))
    if i==0 or i==2:
        result.append(convert(E[:,:,1:]))
 for _ in range(steps):
    for i in range(3):best(i)
 raw=np.concatenate(result)
 return raw

def mirror(n,d,v,a,keys):
 # Map sign vectors to their reflected directions by the signed permutation.
 # first four inner labels reverse and the first exterior left coincides with last exterior right
 m=n//3
 full=v.shape[0]==3*(len(d)*2+4)
 turn=5 if full else 3
 reflect=2*m+turn-np.arange(n)
 signs=np.where(reflect>=0,1,-1)
 ind=reflect%n
 M=np.zeros((n,n),int);M[np.arange(n),ind]=signs
 assert np.max(abs(M@v-v*[1,-1]))<1.e-9
 q=2*np.cumsum(np.eye(n,dtype=int),axis=1)-1
 U=convert(q@M.T)
 assert all(np.sum(abs(U),axis=1)==1)
 k=np.argmax(abs(U),axis=1);sign=U.sum(axis=1)
 ids={j:i for i,j in enumerate(keys)}
 rows=[];cols=[];vals=[]
 count=0
 for l,y in enumerate(keys):
    yi=ids[tuple(sorted(k[j] for j in y))]
    val=int(np.prod([sign[j] for j in y]))
    if yi>l or (yi==l and val==1):
       rows.append(count);cols.append(l);vals.append(.5)
       rows.append(count);cols.append(yi);vals.append(val*.5)
       count+=1
 return M,sparse.coo_matrix((vals,(rows,cols)),shape=(count,len(keys))).tocsr()
def run(d,full=False,N=35,W=0.,tau=0.,savename='extrasigns',reflect=False,fraction=0.):
 st=time.time()
 v,a,n,B,keys,b,idx=setup(d,full)
 base=np.vstack([np.eye(n,dtype=int),-np.eye(n,dtype=int)])
 cols=np.array(list(choose(range(2*n),3)))
 ok=allowed(base[cols],a)
 B=B[:,ok];book=base[cols[ok]]
 if W:
    # each target category assigned to one party, all proper subsets
    sp=convert(np.array([[1-2*((a==i)*bit) for i,bit in enumerate(sel)] for sel in list(product([0,1],repeat=3))[:-1]]))
    b-=6*W*(1-fraction)*np.asarray(orbit(sp,idx,n).sum(axis=1)).ravel()
    if fraction:
        assert not full and n==18
        flags=list(product([0,1],repeat=3))[:-1]
        signs=np.array([[1-2*((a==i)*bit) for i,bit in enumerate(sel)] for sel in flags])
        signs[:,0,-1]=-1
        b-=6*W*fraction*np.asarray(orbit(convert(signs),idx,n).sum(axis=1)).ravel()
 if tau:
    # one reserve on each allowable sparse deterministic plan, orbit weighting
    sm=np.vstack([np.ones(n,int),1-2*np.eye(n,dtype=int)])
    A=np.array(list(choose(range(n+1),3)))
    pp=convert(sm[A]);ok=allowed(pp,a)
    multi=np.array([len(set(permutations(h))) for h in A])
    b-=tau*(orbit(pp[ok],idx,n)@multi[ok])
 weight=b[0]/6
 ref=weight*np.array(B.mean(axis=1)).ravel()
 rng=np.random.default_rng(4920)
 symmetry=sym(idx,n);tag=tagscoef(a,n)
 print('start',n,len(book),time.time()-st,flush=True)
 if reflect:M,P=mirror(n,d,v,a,keys)
 else:M=None;P=sparse.eye(len(keys),format='csr')
 h=high(P@ref)
 h.setOptionValue("time_limit",600.)
 C0=sparse.hstack([(ref-b)[:,None],B])
 colsadd(h,P@C0 if reflect else C0,True)
 orig=len(book)
 for step in range(N):
    h.run();ans=h.getSolution()
    alpha=ans.col_value[0]
    print('lp',step,round(time.time()-st,2),alpha,h.getNumCol(),h.getInfo().simplex_iteration_count,h.getModelStatus(),flush=True)
    if alpha>=1+1.e-9 and h.getInfo().max_primal_infeasibility<1.e-8:
        wt=np.array(ans.col_value[1:])/alpha
        wt[:orig]+=(1-1/alpha)*weight/orig
        if reflect:
            rev=convert((2*np.cumsum(book,axis=-1)-book.sum(axis=-1,keepdims=True))@M.T)
            book=np.concatenate([book,rev]);wt=np.tile(wt/2,2)
        rawgap=orbit(book,idx,n)@wt-b
        # The projected reserve is a fair mixture with its angular reflection.
        # Only the projected right side was constrained in this option.
        print("projected residual",np.max(abs(P@rawgap)),flush=True)
        assert np.max(abs(P@rawgap))<1.e-8
        signs=2*np.cumsum(book,axis=2)-book.sum(axis=2,keepdims=True)
        rows=[]
        for triplet,w in zip(signs,wt):
            charge=round(w*10**14)
            if charge>0:
                a,b,c=["".join("+" if u==1 else "-" for u in v) for v in triplet]
                rows.append(dict(A=a,B=b,C=c,charge=charge))
        save(savename+"-cards",rows)
        return
    z=P.T@np.array(ans.row_dual)
    s0=book[rng.integers(orig,size=2000)]
    s0=2*np.cumsum(s0,axis=-1)-s0.sum(axis=-1,keepdims=True)
    random=rng.choice([-1,1],size=(220,3,n))
    word=score(z,tag,n,a,np.concatenate([s0,random]),symmetry,rng)
    word=np.unique(word.reshape(len(word),-1),axis=0).reshape(-1,3,n)
    C=orbit(word,idx,n)
    scores=C.T@z
    use=np.flatnonzero(scores>1.e-7)
    if len(use)==0:print('NO COLUMNS',scores.max());break
    ii=use[np.argsort(-scores[use]/C.getnnz(axis=0)[use]**(1.4 if reflect else 1.0))[:50 if reflect else 90]]
    print('gain',len(use),scores.max(),np.average((word[ii]!=0).sum(axis=(1,2))),flush=True)
    book=np.concatenate([book,word[ii]])
    colsadd(h,P@C[:,ii] if reflect else C[:,ii])

 raise RuntimeError("No certified support yet")


if __name__=="__main__":
    run([6,30],tau=2.e-9)
