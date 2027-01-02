"""Two reads with delayed settings. Check a packing, then optimize over all policies."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import bmat,eye,csr_matrix
name='feedbackcost'
def build(m):
    first=[];weights=[]
    for k in range(1,m+1):
        limit=min(k,m+1-k)
        for start in range(0,m,limit):
            first.append(k);weights.append(min(m-start,limit))
    first=np.array(first);w=np.array(weights,dtype=int)
    choices=[]
    for cut in range(1,m):
        out=np.zeros(len(w),dtype=int)
        for n,mask in [(cut,first<=cut),(m-cut,first>cut)]:
            remaining=np.full(m,n,dtype=int)
            for a in sorted(np.flatnonzero(mask),key=lambda i:-w[i]):
                idx=remaining.argmax()
                remaining[idx]-=w[a];out[a]=1+idx
                assert remaining[idx]>=0
            assert not remaining.any()
        choices.append(out)
    return first,w,np.array(choices)
def check(m,first,w,choices):
    worst=0;record=None
    for i,second in enumerate(choices,1):
        for mask,u in [(first<=i,i),(first>i,m-i)]:
            masses=np.zeros(m,dtype=int)
            np.add.at(masses,second[mask]-1,w[mask])
            errors=abs(np.cumsum(masses)[:-1]-u*np.arange(1,m))
            assert masses.sum()==u*m
            if max(errors)>worst:
                worst=int(max(errors));record=(i,int(errors.argmax()+1))
    return worst,record
def solve(m):
    # Unknown mass per full deterministic response, paired with on/off variables.
    profiles=np.array(list(product(range(1,m+1),repeat=m)))
    K=len(profiles)
    A=[];b=[]
    for i,j in product(range(1,m),repeat=2):
        for left,right in product([0,1],repeat=2):
            A.append(((profiles[:,0]<=i)==left)&((profiles[:,i]<=j)==right))
            b.append((i if left else m-i)*(j if right else m-j))
    C=csr_matrix(A,dtype=float);I=eye(K,format='csr')
    block=bmat([[C,None],[I,-m*m*I]],format='csr')
    r=milp(np.r_[np.zeros(K),np.ones(K)],integrality=np.r_[np.zeros(K),np.ones(K)],
           constraints=LinearConstraint(block,np.r_[b,np.full(K,-np.inf)],np.r_[b,np.zeros(K)]),
           bounds=Bounds(np.zeros(2*K),np.r_[np.full(K,m*m),np.ones(K)]),
           options={'mip_rel_gap':0,'time_limit':60})
    assert r.success and r.mip_gap==0,r.message
    x=r.x[:K]
    assert max(abs(C@x-b))<1e-8 and min(x)>-1e-8
    assert abs(sum(x>1e-8)-r.fun)<1e-8
    return dict(m=m,policies=K,optimum=int(round(r.fun)),gap=r.mip_gap,residual=max(abs(C@x-b)))
def run():
    trials=[solve(m) for m in (2,3,4)]
    rows=[];cascade=[]
    for m in [*range(2,41),61,97,128]:
        first,w,choices=build(m)
        err,_=check(m,first,w,choices)
        assert err==0
        assert len(w)==sum((m-1)//min(i,m+1-i)+1 for i in range(1,m+1))
        if m<=4:assert trials[m-2]['optimum']==len(w)
        bad,case=check(m,first,w,np.repeat(choices[:1],m-1,axis=0))
        if m>2:assert bad>0
        if m==4:
            for a in range(len(w)):
                cascade.append(dict(state=a,units=w[a],bin=first[a],**{f'after_{i}':choices[i-1,a] for i in range(1,m)}))
        prob=w/m**2
        rows.append(dict(m=m,states=len(w),unchanged=m*m,entropy=-prob@np.log2(prob),unchanged_bits=2*np.log2(m),
                         one_read_bits=np.log2(m),error_units=err,frozen_error=bad/m**2,example=str(case)))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-example',cascade)
    fig,(a,b)=figure(name,'Two readings, with the second setting chosen late',(10.2,4.1))
    for ax,col,ref,title in [(a,'states','unchanged','Initial states'),(b,'entropy','unchanged_bits','Initial entropy in bits')]:
        x=[r['m'] for r in rows]
        for key,color,label in [(ref,gray,'Fixed motion'),(col,blue,'Gain feedback')]:
            ax.plot(x,[r[key] for r in rows],color=color,label=label,lw=2)
        ax.set(xscale='log',xticks=[2,4,8,16,32,64,128],xticklabels=['2','4','8','16','32','64','128'],
               title=title,xlabel='Number of rank bins')
        if ax is a:ax.set_yscale('log')
        else:ax.plot(x,np.log2(x),ls='--',label='One reading',color=orange,lw=1.5)
        ax.legend(loc='upper left',frameon=False)
    finish(fig,name)
if __name__=='__main__':run()
