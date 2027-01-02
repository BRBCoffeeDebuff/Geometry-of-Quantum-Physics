"""Can three simultaneous meters hide split deposits? All 48 joint cells are retained."""
from itertools import product
from scipy.optimize import linprog
from scipy.linalg import logm,expm
from common import np, save, figure, finish, blue, green, orange, gray

name = 'positivemarks'
rng = np.random.default_rng(88306)
I = np.eye(3,dtype=complex)
F = np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
W = np.diag([1,1,np.exp(2j*np.pi/3)])@F
G = logm(W)
G = (G-G.conj().T)/2
bits = np.array(list(product([0,1],repeat=3)))
K = bits.sum(axis=1)
mask = np.eye(48).reshape(2,3,8,48)
one = (K==1)
two = (K==2)


def projection(B):
    # Propagate the two halves of a normalized pair in combined coordinates.
    pair = I.flatten()/np.sqrt(3)
    return np.array([3*abs((np.kron(A.T,B.conj().T)@pair).reshape(3,3))**2 for A in [I,F]])


def max_split(x,eff,constant):
    lhs,rhs = [],[]
    for a,j in product(range(2),range(3)):
        lhs.append(mask[a,j].sum(axis=0))
        rhs.append(1/3)
        for i in range(3):
            lhs.append(bits[:,i]@mask[a,j])
            rhs.append(eff[i]*x[a,j,i]/3)
    totals = mask.sum(axis=1)
    lhs.extend(totals[0]-totals[1])
    rhs.extend(np.zeros(8))
    if constant:
        lhs.append(totals[0,0])
        rhs.append(1-np.mean(eff))
    ans = linprog(-(K>=2).astype(float)@totals[0], A_eq=lhs,b_eq=rhs,method="highs",
                  options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    assert ans.success
    assert max(abs(np.array(lhs)@ans.x-rhs))<1e-9
    return -ans.fun


def alternative(B,eff,drop):
    A = np.array([abs(B.conj().T@U).T**2 for U in [I,F]])
    g = A*eff/3
    out = np.zeros((2,3,8))
    out[:,:,one] = g@bits[one].T
    out[:,:,0] = 1/3-g.sum(axis=2)
    if drop=='any rate':
        e = np.min(g)/2
        out[:,:,one] -= 2*e
        out[:,:,two] += e
        out[:,:,0] += 3*e
    if drop=='projection':
        # With positive overlap everywhere, replace all single hits by equal three-way splits.
        if np.min(A)>1e-13:
            out[:,:,7] = out[:,:,one].sum(axis=2)
            out[:,:,one] = 0
    assert out.min() > -1e-12
    assert abs(out.sum(axis=2)-1/3).max() < 1e-12
    assert abs(out.sum(axis=1)[0]-out.sum(axis=1)[1]).max() < 1e-12
    return out


rows, failures, scan = [],[],[]
for label, B in [('aligned',I),('Fourier',F),('flat in both',W)]+[
        ('random '+str(i),np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0])
        for i in range(12)]:
    x = projection(B)
    for eff in [np.zeros(3),np.ones(3),.72*np.ones(3),np.array([.89,.73,.54])]:
        for drop in ['none','any rate','projection']:
            law = alternative(B,eff,drop)
            gap = abs(law@bits-x*eff/3).max()
            p = law[0].sum(axis=0)
            if drop != 'projection':
                assert gap < 1e-12
                assert abs(p@(K-1).clip(0) - (p[0]-(1-eff.mean()))) < 1e-12
            if drop != 'any rate':
                assert abs(p[0]-(1-eff.mean())) < 1e-12
            failures.append(dict(frame=label,eff0=eff[0],removed=drop,
                blank=p[0],one=p[one].sum(),two=p[two].sum(),three=p[7],tagged_port_gap=gap))
        fixed = max_split(x,eff,True)
        free = max_split(x,eff,False)
        assert abs(fixed)<1e-9 and free<=eff.mean()/2+1e-9
        if label=='flat in both' and np.ptp(eff)==0:
            assert abs(free-eff.mean()/2)<1e-9
        rows.append(dict(frame=label,eff0=eff[0],eff1=eff[1],eff2=eff[2],
                         fixed_any_max_split=fixed,free_any_max_split=free))
save(name+'-data',rows)
save(name+'-trials',failures)
for s in np.linspace(0,1,161):
    B = expm(s*G)
    p = alternative(B,np.full(3,.72),'any rate')[0].sum(axis=0)
    scan.append(dict(turn=s,blank=p[0],one=p[one].sum(),two=p[two].sum(),expected_ports=p@K))
save(name+'-scan',scan)
fig,(a,b) = figure(name,'Three unchanged port rates can hide extra blanks and splits',(10.2,3.95))
for label,tag,color in [('No deposit','blank',gray),('One port','one',blue),('Two ports','two',orange)]:
    a.plot([v['turn'] for v in scan],[v[tag] for v in scan],lw=2,label=label,color=color)
a.axhline(.72,color=green,ls='--',label='Mean occupied ports')
a.set(xlabel='Analyzer turn from aligned to equally spread',ylabel='Probability or mean',ylim=(-.03,.92))
a.legend(fontsize=8.8,ncol=2,loc='upper center')
ix = np.arange(3)
for k,(lab,y,c) in enumerate([('One port or blank',[.28,.72,0],blue),
                             ('Same individual rates',[.64,0,.36],orange)]):
    b.bar(ix+(k-.5)*.36,y,.35,color=c,label=lab)
b.set(xticks=ix,xticklabels=['None','One port','Two ports'],ylim=(0,.98),
      ylabel='Probability at the final setting',xlabel='Number of positive deposits')
b.legend(fontsize=9)
finish(fig,name)
