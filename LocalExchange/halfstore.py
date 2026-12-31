"""Hidden energy residue test for precommitted optical fields."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.stats import binom
from math import exp,sqrt
rng=np.random.default_rng(68002)
eps=1e-9
U=np.array([np.eye(2),np.array([[1,1],[1,-1]])/sqrt(2)])
Z=np.vstack([U[0],U[1],np.array([[1,1j]])/sqrt(2)])
letters=['A0','B0','A1','B1','split']
# Each possible sequence of three physical aims, two initial locations and eight settings.
def tail(w):
    vals=[]
    for init in range(2):
        count=0
        for s in product(range(2),repeat=3):
            bank=np.eye(2)[init]*.5
            rec=[]
            for k,q in zip(w,s):
                bank+=abs(U[q]@Z[k])**2
                paid=bank>=1-eps
                assert paid.sum()==1
                bank-=paid
                rec.append(paid.argmax())
            count+=int(rec[0]!=rec[1]!=rec[2])
        vals.append(count/8)
    return vals
rows=[]
for w in product(range(5),repeat=3):
    x,y=tail(w)
    rows.append(dict(aims=" ".join(letters[i] for i in w),start_A=x,start_B=y,fair=(x+y)/2))
save('halfstore-data',rows)
assert min(r['fair'] for r in rows)==5/16

def masks(g):
    # Every nonempty set of possible pre-gate balances in [0,1/2].
    # The disk is exactly the two-setting set of allowed fractions.
    steps=[(i,j) for i,j in product(range(g+1),repeat=2)
           if (2*i-g)**2+(2*j-g)**2<=g*g]
    feasible=locked=dying=0
    for bits in range(1,1<<(g//2+1)):
        a=[k for k in range(g//2+1) if bits>>k&1]
        width=a[-1]-a[0]
        for i,j in steps:
            b={(x+s)%g for x in a for s in (i,j)}
            if max(b)>g//2:continue
            feasible+=1
            size=max(b)-min(b)
            diff=min(abs(i-j),g-abs(i-j))
            if width<g//2:
                assert size==width+diff
                if size==g//2 and len(b)==2:assert len(a)==1
                if size==g//2 and len(b)>2:dying+=1
            else:
                locked+=1
                assert len(a)==len(b)==2 and size==g//2
                assert (i==g//2 and j in (0,g//2,g)) or (j==g//2 and i in (0,g//2,g))
            assert max(i,j,g-i,g-j)/g<=(1+1/sqrt(2))/2+diff/(2*g)+eps
    return dict(grid=g,settings=len(steps),masks=(1<<(g//2+1))-1,valid=feasible,
                endpoints=locked,interior_no_continuation=dying)
save('halfstore-grid',[masks(g) for g in (4,8,12,16,20)])
r=5/16
p=binom.sf(2,64,1/8)
mean=r*p-.25
w=1+r
save('halfstore-risk',[dict(blocks=6000,length=259,threshold=.034,head=p,photon_mean=mean,
      false=exp(-12000*(.034/w)**2),miss=exp(-12000*((mean-.034)/w)**2))])

# Vectorized physical fields. The independent photon record is generated separately.
N=60000
runs=[]
def simulate(case):
    i=np.arange(N)
    bank=.5*np.eye(2)[rng.integers(2,size=N)]
    frozen=rng.integers(4,size=N)
    hist=np.empty((N,259),dtype=np.uint8)
    for t in range(259):
        if case=='photon':
            hist[:,t]=rng.integers(2,size=N)
            continue
        s=rng.integers(2,size=N)
        if case=='feedback':
            k=2*rng.integers(2,size=N)+bank.argmax(1)
        elif case=='constant aim':k=frozen
        elif case=='product':k=rng.integers(4,size=N)
        elif case=='leak':k=2*s+rng.integers(2,size=N)
        elif case=='split':k=np.full(N,4)
        else:raise ValueError
        q=abs(np.einsum('ijk,ik->ij',U[s],Z[k]))**2
        bank+=q
        heat=bank>=1-eps
        bank-=heat
        assert heat.sum(1).min()==heat.sum(1).max()==1
        assert bank.min()>-eps and abs(bank.sum(1)-.5).max()<eps
        hist[:,t]=heat.argmax(1)
    group=hist[:,:256].reshape(N,64,4)
    H=(group.min(axis=2)==group.max(axis=2)).sum(1)>=3
    L=(hist[:,-3]==hist[:,-1])&(hist[:,-2]!=hist[:,-1])
    Y=r*H-L
    se=Y.std(ddof=1)/sqrt(N)
    if case in ('photon','feedback','leak'):
        assert abs(Y.mean()-mean)<=5*se+eps
    else:
        assert Y.mean()<=5*se+eps
    if case in ('product','constant aim','split'):
        target={'product':3/8,'constant aim':5/16,'split':1}[case]
        assert abs(L.mean()-target)<=5*sqrt(target*(1-target)/N)+eps
    runs.append(dict(case=case,N=N,homogeneous=H.mean(),alternate=L.mean(),score=Y.mean(),se=se))
for case in ('photon','feedback','leak','product','constant aim','split'):simulate(case)
save('halfstore-trials',runs)
fig,(a,b)=figure('halfstore','Do repeated payments force a later alternation?',(10,3.8))
values=sorted({t['fair'] for t in rows})
a.bar(values,[sum(t['fair']==v for t in rows) for v in values],width=.038,color=blue)
a.axvline(.25,color=orange,ls='--',label='Photon probability')
a.set(xticks=values,xticklabels=['5/16','3/8','1/2','9/16','5/8','3/4','1'],title='125 three-gate programs',
      xlabel='Chance of ABA or BAB after separation',ylabel='Number of programs')
a.legend(fontsize=8)
a.tick_params(axis='x',labelsize=8)
x=np.linspace(0,1,201)
b.fill_between(x,r*x,1,color=blue,alpha=.13,label='Allowed by the bound')
b.plot(x,r*x,color=blue)
for case,color in [('photon',orange),('constant aim',gray),('product',green),('split',blue)]:
    row=next(z for z in runs if z['case']==case)
    b.scatter(row['homogeneous'],row['alternate'],label=case.capitalize(),color=color)
b.set(xlim=(-.03,1.05),ylim=(0,1.06),title='259 launches per block',
      xlabel='Chance of at least three uniform groups',ylabel='Chance of a final alternation')
b.legend(fontsize=8,loc='center left')
finish(fig,'halfstore')
print(values)
