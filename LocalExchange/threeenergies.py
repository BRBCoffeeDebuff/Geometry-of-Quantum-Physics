"""A ternary analog measurement of the first three powers of energy marks."""
from itertools import combinations, permutations, product
from common import np,save,figure,finish,blue,orange,green,gray

name='threeenergies'
rng=np.random.default_rng(73020)
omega=np.exp(2j*np.pi/3)
rays=omega**np.arange(3)
eps=1e-9
examples,subdivision,cloud,trials,power=[],[],[],[],[]
def observed(Y):
    M=Y.sum(axis=1)
    # Normalize first to avoid cubing a very large total.
    u=1/np.maximum(1,M)
    Z=(Y*u[:,None])@rays
    A=u*abs(Z)**2
    D=(Z**3).real
    centered=(Y-M[:,None]/3)*u[:,None]
    err=max(max(abs(A-1.5*u*(centered**2).sum(1))),
            max(abs(D-4.5*(centered**3).sum(1))))
    assert err<eps
    return np.array([M*u*u*u,A,D]).T

def allocation(jumps,dust=0.):
    J=np.asarray(jumps,float)
    n=len(J)
    Q=np.array(list(product(range(3),repeat=n)),int)
    return np.eye(3)[Q].transpose((0,2,1))@J+dust/3
def test(label,parts,freq=1.,fake=False):
    avg=np.zeros(3)
    exact=np.zeros(3)
    total=0.
    for p,w,d in parts:
        if fake:
            Y=np.array(list(permutations([1+1/np.sqrt(3),1-1/np.sqrt(3),0])))
        else:
            Y=allocation(w,d)
        if label in ('two_equal','three_unequal','forged'):
            for y in Y:
                z=y@rays
                cloud.append(dict(case=label,x=z.real,y=z.imag,E0=y[0],E1=y[1],E2=y[2]))
        R=observed(Y)
        avg+=p*R.mean(axis=0)
        total+=p
        J=np.array(w,float)
        M=J.sum()+d
        scale=max(1,M)
        a=J/scale
        exact+=p*np.array([M/scale/scale/scale,(a**2).sum()/scale,(a**3).sum()])
    err=max(abs(avg-exact))
    assert abs(total-1)<eps and (fake or err<eps)
    m,A,B=avg
    c=A/m if m>0 else 0
    score=B-2*A+m
    examples.append(dict(case=label,frequency=freq,M=m,A=A,B=B,fitted=c if m>0 else '',action=c/freq if m>0 else '',
                         residual=B-c*A,unit_score=score,error=err if not fake else ''))
    return avg
def run(label,J,d=0.,f=1.):
    return test(label,[(1.,J,d)],f)
two=run('two_equal',[1.,1.])
unequal=run('three_unequal',[4/3,1/3,1/3])
forged=test('forged',[(1.,[],2.)],fake=True)
assert max(abs(forged-two))<eps
run('unit_scale_2',[2,2,2],f=2.)
run('changed_scale',[2.1]*3,f=2.)
run('dust',[],2.)
run('vacuum',[])
run('both',[.45,.4],.55)
run('one_small',[.1])
test('large_totals',[(.3,[],0),(.2,[.8],0),(.5,[1.e125,2.e125],.1)])
test('random_count',[(.1,[],0),(.2,[.7],0),(.2,[.7,.7],0),(.5,[.7]*4,0)])
test('correlated',[(.35,[1.,.5],0),(.1,[.75]*3,.5),(.55,[1.5]*2,0)])
test('changing_unit',[(.5,[1.,1.],0),(.5,[2.],0)])

# Enumerate all ordered equal groupings, no replacement. The alternative
# expressions use only real centered group sums.
def balanced(W):
    n=len(W)
    idx=np.arange(n)
    a=n//3
    for i in combinations(idx,a):
        rem=sorted(set(idx)-set(i))
        x=W[list(i)].sum()
        for j in combinations(rem,a):
            y=W[list(j)].sum()
            yield [x,y,W.sum()-x-y]
for n in (3,6,9,12):
    for label,weights in [('even',np.full(n,1/n)),('two',np.r_[1.,1.,np.zeros(n-2)]),
                          ('general',rng.dirichlet(np.ones(n))*2)]:
        Y=np.array(list(balanced(weights)))
        M=weights.sum()
        A,B=(observed(Y).mean(0)*max(1,M)**3)[1:]
        q2=((n-1)*A+M*M)/n
        q3=((n-1)*(n-2)*B+3*n*M*q2-2*M**3)/(n*n)
        err=max(abs(q2-sum(weights**2)),abs(q3-sum(weights**3)))
        assert err<eps
        subdivision.append(dict(case=label,cells=n,assignments=len(Y),total=M,
                          quadratic=A,cubic=B,q2=q2,q3=q3,defect=q3-2*q2+M,error=err))
def radius(n):
    return 5*np.sqrt(np.log(1000)/(2*n))
for n in (5000,250000):
    for label,w in [('two_equal',[1.,1.]),('three_unequal',[4/3,1/3,1/3]),('forged',[])]:
        if label=='forged':
            Y=np.array(list(permutations([1+1/np.sqrt(3),1-1/np.sqrt(3),0])))
        else:
            Y=allocation(w)
        true=observed(Y)@np.array([1.,-2.,1.])
        # Sample individual assignments instead of the score law.
        if len(w):
            read=np.zeros((n,3))
            for x in w:
                read[np.arange(n),rng.integers(3,size=n)]+=x
        else:
            read=Y[rng.integers(len(Y),size=n)]
        R=observed(read)
        u=R@np.array([1.,-2.,1.])
        se=true.std()/np.sqrt(n)
        assert abs(u.mean()-true.mean())<5*se+.0001
        trials.append(dict(case=label,n=n,mean=u.mean(),expected=true.mean(),standard_error=se,
                           fitted=R[:,1].mean()/R[:,0].mean(),threshold=radius(n)+.003,
                           reject=int(u.mean()>radius(n)+.003)))
for n in [5000,10000,50000,100000,150000,200000,250000]:
    t=radius(n)+.003
    power.append(dict(n=n,threshold=t,alternative=1/18,min_power=.999 if 2*t<1/18 else 0))
for key,rows in zip(('data','subdivision','triangle','trials','power'),(examples,subdivision,cloud,trials,power)):
    save(name+'-'+key,rows)

fig,(ax,bx)=figure(name,'Can three energy readings identify the size of a transfer?',(10.7,4.25))
for panel,key,title,col in [(ax,'two_equal','Two transfers of 1',blue),
                             (bx,'three_unequal','Transfers of 4/3, 1/3 and 1/3',orange)]:
    tri=2*np.r_[rays,rays[:1]]
    panel.plot(tri.real,tri.imag,color=gray,lw=.9)
    for z in tri[:3]:
        panel.plot([0,z.real],[0,z.imag],ls=':',color=gray,lw=.8)
    a=np.round([[r['x'],r['y']] for r in cloud if r['case']==key],8)
    pts,N=np.unique(a,axis=0,return_counts=True)
    panel.scatter(*pts.T,s=1300*N/N.sum(),color=col,edgecolor='white',zorder=4)
    panel.scatter([0],[0],c=gray,s=14,marker='+',zorder=5)
    panel.set_title(title,fontsize=11)
    panel.set(xlim=(-1.26,2.25),ylim=(-2.27,1.99),aspect='equal')
    panel.axis('off')
    val=two if key=='two_equal' else unequal
    panel.text(.5,.018,f'Mean square {val[1]*8:.2f}    Mean real cube {val[2]*8:.2f}',
               ha='center',transform=panel.transAxes,fontsize=9)
finish(fig,name)
