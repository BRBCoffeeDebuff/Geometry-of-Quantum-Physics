"""Exponential reweighting, a remote frequency choice and every missing tag."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
def assignment(l):
    # Unknown joint low/high x plus/minus/missing. No sign marginals imposed.
    A=np.array([[1,1,1,0,0,0],[0,0,0,1,1,1],
                [1-l,0,0,-l,0,0],[0,1-l,0,0,-l,0]])
    fit=linprog([0,0,1,0,0,1],A_eq=A,b_eq=[.5,.5,0,0],method="highs")
    assert fit.success
    return fit.fun
def tables(b):
    # One mode label in each lab. Analyze the same joint amplitude for all choices.
    D=np.diag(np.exp(-b*np.arange(2)/2))
    pair=D@np.array([[0,1],[1,0]])@D
    pair/=np.linalg.norm(pair)
    X=np.array([[1,1],[1,-1]])/np.sqrt(2)
    low=(abs(D@X.T)**2)
    low=low[0]/low.sum(axis=0)
    Z=abs(pair)**2
    matched=abs(pair@X.T)**2
    # Choose largest complete two-row filter compatible with conditional rays.
    trans=np.diag(np.linalg.inv(D))
    trans=trans/max(trans)
    V=np.vstack((X@np.diag(trans),np.diag(np.sqrt(np.maximum(1-trans**2,0)))))
    assert np.max(abs(V.T@V-np.eye(2)))<1.e-12
    full=abs(pair@V.T)**2
    joint=np.column_stack([full[:,0],full[:,1],full[:,2:].sum(axis=1)])
    assert np.max(abs(joint.sum(axis=1)-Z.sum(axis=1)))<1.e-12
    assert np.max(abs(joint[0,:2]/joint[:,:2].sum(axis=0)-low))<1.e-11
    m=joint[:,2].sum()
    assert max(abs(assignment(low[0])-m),abs(m-(1-np.exp(-abs(b)))/2))<1.e-8
    return dict(b=b,plus=low[0],minus=low[1],lottery=.5,path=Z[0].sum(),naive=low.mean(),
                changed_input=matched[0].sum(),conditional=matched[0,0]/matched[:,0].sum(),
                valid_low=joint[0,:2].sum(),miss_low=joint[0,2],miss_high=joint[1,2],
                miss=m,all_low=joint[0].sum(),LP=assignment(low[0]))
rows=[tables(x*np.log(2)) for x in (-2,-1,-.5,0,.5,1,2)]
save("erasetag-data",rows)
steps=[]
for n in (4,16,64,256,1024,4096):
    b=np.log(2)
    w=.125
    t=(np.arange(n)+.5)*w/n
    a=np.exp(-b*(1+t))
    z=np.exp(-b*(2+t))
    p=a.sum()/(a.sum()+z.sum())
    # Distinct within-band offsets, summed independently.
    fractions=np.array([a.sum()*z.sum(),z.sum()*a.sum()])
    fractions/=fractions.sum()
    estimate=a.mean()
    true=np.exp(-b)*(-np.expm1(-b*w))/(b*w)
    steps.append(dict(n=n,direct=p,joint=fractions[0],relative_normalizer_error=abs(estimate/true-1)))
assert max(steps[-1]['relative_normalizer_error'],abs(steps[-1]['direct']-2/3))<1.e-8
save('erasetag-steps',steps)
data=[tables(b) for b in np.linspace(-2,2,201)]
save('erasetag-series',data)
fig,(A,B)=figure('erasetag','A missing tag can conceal a change in the conditional wave',size=(10.35,3.8))
x=[r['b'] for r in data]
A.plot(x,[r['plus'] for r in data],color=blue,label='Direct balanced pulse')
A.axhline(.5,ls='--',color=gray,label='All pairs, either setting')
A.scatter([np.log(2)],[2/3],color=orange,zorder=4)
A.set(ylabel='Low-band probability',xlabel='Bias × band separation',ylim=(0,1))
A.legend(fontsize=8)
B.plot(x,[r['miss'] for r in data],color=orange,label='Explicit local filter')
B.scatter(x[::10],[r['LP'] for r in data[::10]],s=14,color=blue,label='Smallest possible loss')
B.scatter([np.log(2)],[.25],color=green,zorder=5)
B.set(ylabel='Missing remote fraction',xlabel='Bias × band separation',ylim=(-.03,.57))
B.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,'erasetag')
print(rows[5],steps[-1])
