"""Price both paths. Treat a missing time origin separately from independent rotations."""
from math import pi,ceil,sqrt,log,exp
from itertools import product
import numpy as np
from scipy.special import zeta
from common import save

s,a = 2.5,.25
# Columns give the harmonic content (summed over both arms) of three branches.
occupations = np.array([[0,1,0],[0,1,0],[1,0,1]])
# Orthogonal mixer in a total energy three subspace. Compose two 50:50 rotations.
U = np.array([[1,1,0],[1,-1,0],[0,0,sqrt(2)]])/sqrt(2)
V = np.array([[sqrt(2),0,0],[0,1,1],[0,1,-1]])/sqrt(2)
T = V@U
assert np.allclose(T.T@T,np.eye(3))
assert np.all(np.arange(1,4)@occupations==3)


def rate(phi,offset):
    arm = np.diag([1,np.exp(1j*phi[0]),np.exp(1j*phi[1])])
    noise = np.diag(np.exp(1j*(offset@occupations)))
    y = T.T@arm@noise@T[:,0]
    assert abs(np.vdot(y,y)-1)<1e-12
    return sum(abs(y[1:])**2)


def exact_subsets(phases):
    m = len(phases)
    w = a*np.arange(1.,m+1)**(-s)
    chosen = 0.
    energy = 0.
    for bits in product([0,1],repeat=m):
        p = np.prod(np.where(bits,w,1-w))
        energy += p*(np.arange(1,m+1)@bits)
        passed = np.prod(np.cos(phases[np.array(bits,dtype=bool)]/2)**2)
        chosen += p*(1-passed)
    assert abs(energy-np.arange(1,m+1)@w)<1e-9
    return chosen


def main():
    rows = []
    b = a*3**(-s)
    for K in [3,12,37,64,512,2048]:
        j = np.arange(1.,K+1)
        w = a*j**(-s)
        cost = w@j
        assert abs(cost+a*zeta(s-1,K+1)-a*zeta(s-1))<1e-9
        rows.append(dict(K=K,independent=cost,shared=cost-b/2,through=cost/2,
                         idle=np.prod(1-w),peak_all=K*(K+1)//2,peak_exclusive=K,
                         probability_exclusive=sum(w),shared_active=sum(w)-b/2,
                         variance=((j*j)@(w*(1-w)))))
    save("bypass-data",rows)
    checks = []
    for K in [3,8,12]:
        for title,phi in [('two',np.arange(1,K+1)==2),('many',np.arange(1,K+1)*.37/pi),
                          ('all',np.ones(K)),('none',np.zeros(K))]:
            phi = phi*pi
            w = a*np.arange(1.,K+1)**(-s)
            direct = exact_subsets(phi)
            f = 1-np.prod(1-w*np.sin(phi/2)**2)
            assert abs(f-direct)<1e-9
            checks.append(dict(K=K,setting=title,formula=f,subsets=direct,
                               exclusive=w@(np.sin(phi/2)**2)))
    save("bypass-subsets",checks)
    twirl = []
    for m in [1,2,3,4,8,12]:
        angles = np.arange(m)*2*pi/m
        for name,phi in [('identity',[0,0]),('reverse_two',[pi,0]),
                         ('reverse_three',[0,pi]),('both',[pi,pi]),('held',[.37,-.81])]:
            time = np.mean([rate(phi,h*np.arange(1,4)) for h in angles])
            independent = np.mean([rate(phi,np.array(u)) for u in product(angles,repeat=3)])
            expected = 1-abs(.5+.25*np.exp(1j*phi[0])+.25*np.exp(1j*phi[1]))**2
            assert abs(time-expected)<1e-9
            if m>=2:
                assert abs(independent-(1-abs(.5+.25*np.exp(1j*phi[1]))**2-.25**2))<1e-9
            twirl.append(dict(angles=m,setting=name,time=time,independent=independent))
    save("bypass-twirl",twirl)
    grid = []
    for m in [12,48,192,768]:
        phi = 2*pi*np.arange(m)/m
        x = np.sin(phi/2)**2
        f = 1-abs(.5+.25*np.exp(1j*phi[:,None])+.25*np.exp(1j*phi[None,:]))**2
        rem = max(0,a*2**(-s)-b)*x[:,None]+1.5*b*f
        need = np.maximum(a*2**(-s)*x[:,None],b*x[None,:])
        assert np.min(rem-need)>-1e-9
        ratio = np.divide(f,x[:,None],where=x[:,None]>0,out=np.full_like(f,np.inf))
        assert np.min(ratio)>2/3-1e-9
        grid.append(dict(size=m,lowest_ratio=np.min(ratio),analytic_floor=2/3,
                         smallest_slack=np.min(rem-need)))
    save("bypass-grid",grid)
    rates_n = ceil(log(200)/(2*(.1875-.002)**2))
    margin = .375/2-2*.002
    L = ceil(log(100)/(margin*margin))
    save("bypass-test",[dict(time=.75,independent=.375,midpoint=.5625,half_contrast=.1875,
                             bias=.002,midpoint_N=rates_n,midpoint_family_risk=2*exp(-2*rates_n*(.1875-.002)**2),contrast_N=L,contrast_risk=exp(-L*margin**2),
                             separate_budget=a*zeta(s-1),shared_budget=a*zeta(s-1)-b/2)])


if __name__=="__main__":
    main()
