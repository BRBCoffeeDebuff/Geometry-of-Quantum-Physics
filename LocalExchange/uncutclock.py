"""Certify limits for arbitrary time differences. All bracket computations are rational."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.optimize import linear_sum_assignment
from math import isqrt
from fractions import Fraction as F
rng=np.random.default_rng(78021)
name='uncutclock'
P='457'
Q='1238'
links=['15','17','24','25','34','37','48','78']
options=('','13','28','1328')
def incidence(n,s):
    # Signed difference -> map from Q times to P times.
    end=np.full((4*n,2),-1,int)
    side=[0]*4
    loose=np.ones((3*n,3),bool)
    count=[0]*3
    for e,d in zip(links,s):
        v=next(t for t in e if t in P);u=e.replace(v,'')
        i=P.index(v);j=Q.index(u)
        x=np.arange(max(0,d),min(n,n+d))
        end[n*j+x,side[j]]=n*i+x-d
        loose[n*i+x-d,count[i]]=False
        count[i]+=1
        side[j]+=1
    loose[n:2*n,2]=False    # setting 5 has only two ports
    return end,loose.any(1)
def deficits(n,s,independent=False):
    if n==0:return (0,0,0,0)
    end,free=incidence(n,s)
    result=[]
    for off in options:
        uv=end[np.repeat([q not in off for q in Q],n)]
        two=(uv>=0).sum(1)==2
        a,b=uv[two].T
        single=uv[~two]
        released=free.copy()
        released[single[single>=0]]=True
        adj=coo_matrix((np.ones(len(a)),(a,b)),shape=(3*n,3*n))
        k,component=connected_components(adj,directed=False)
        excess=np.bincount(component[a],minlength=k)-np.bincount(component)
        opened=np.bincount(component[released],minlength=k)>0
        ans=int(np.maximum(0,excess).sum()+((excess<0)&~opened).sum())
        if independent:
            # Full two-sided assignment, no tree criterion or degree count.
            benefit=np.zeros((3*n,4*n),int)
            solo=np.ones(7*n,bool)
            for e,d in zip(links,s):
                v=next(t for t in e if t in P);u=e.replace(v,'')
                for t in range(n):
                    if not (0<=t+d<n):solo[P.index(v)*n+t]=False
                    if u in off or not (0<=t-d<n):solo[(Q.index(u)+3)*n+t]=False
            for e,d in zip(links,s):
                v=next(t for t in e if t in P);u=e.replace(v,'')
                if u in off:continue
                for t in range(n):
                    if 0<=t+d<n:
                        i=P.index(v)*n+t;j=Q.index(u)*n+t+d
                        benefit[i,j]=int(solo[i])+int(solo[3*n+j])
            i,j=linear_sum_assignment(benefit,maximize=True)
            assert ans==solo.sum()-benefit[i,j].sum()
        result.append(ans)
    return tuple(result)
def K(s,verify=False):
    h=max(1,sum(map(abs,s)))
    return h-min(deficits(h,s,verify))
def value(n,s):
    # Non-integer width in grid steps. A single private program for both lengths.
    m=int(n);f=n-m
    lo=deficits(m,s);hi=deficits(m+1,s)
    return min((1-f)*a+f*b for a,b in zip(lo,hi))
def test_grid():
    rows=[]
    for den in (3,7,11,17,29,37):
        for k in range(24):
            x=[int(z)*den for z in rng.integers(-2,3,8)]
            if k==0:x=[0]*8
            j=k%8
            x[j]+=int(rng.integers(-(den//2),den//2+1))
            y=[round(F(v,den)) for v in x]
            kx=F(K(x),den);ky=K(y,True)
            lag=F(sum(abs(v-den*w) for v,w in zip(x,y)),den)
            m=max(1,sum(map(abs,y))+1)
            while F(m)<sum(map(abs,x))/den:m+=1
            assert abs(kx-ky)<=m*lag
            for W in [F(17,5),F(78,11),F(13,7),F(m)]:
                exact=value(W*den,x)/den
                assert exact==max(0,W-kx)
            rows.append(dict(denominator=den,example=k,perturbed=links[j],fine_steps=' '.join(map(str,x)),
                ideal=str(kx),coarse=ky,lower=str(max(0,ky-m*lag)),upper=str(ky+m*lag),naive_difference=float(abs(kx-ky))))
    return rows
rows=test_grid()
assert any(t['naive_difference']>0 for t in rows)
save(name+'-rational',rows)

# Rational enclosures to 26 places for each irrational coefficient. Units ps.
def root(k):
    p=10**26
    j=isqrt(k*p*p)
    assert j*j<k*p*p<(j+1)**2
    return F(j,p),F(j+1,p)
def coeffs(two):
    return [root(2),root(3) if two else (F(-1),F(-1))]+[(F(x),F(x)) for x in (2,-2,1,0,1,-1)]
def rounded(two,q):
    return [round(a*q) for a,b in coeffs(two)]
def residual(two,q):
    return sum(max(abs(q*a-j),abs(q*b-j)) for j,(a,b) in zip(rounded(two,q),coeffs(two)))
def mesh_list(two):
    last=F(10)
    for q in range(1,2001 if two else 409):
        eps=residual(two,q)
        if eps<last:
            yield q
            last=eps
def calibration(two,unc=F(0)):
    # Width 28 ps is an exactly aligned upper bound on the sum of magnitudes.
    W=28
    low=F(0);high=F(W);table=[]
    for q in mesh_list(two):
        s=rounded(two,q)
        h=F(2,q)
        assert h*sum(map(abs,s))<=W and 2*sum(max(abs(a),abs(b)) for a,b in coeffs(two))+8*unc<=W
        B=K(s)*h
        err=W*(residual(two,q)+8*unc/h)
        low=max(low,B-err);high=min(high,B+err)
        assert low<=high
        table.append(dict(radicals=1+int(two),uncertainty_ps=float(unc),q=q,mesh_ps=float(h),B_coarse_ps=float(B),
            error_ps=float(err),lower_exact=str(low),upper_exact=str(high),lower_ps=float(low),upper_ps=float(high),
            width_ps=float(high-low),cost_low_at_ns=float((1-high/1000)/7),cost_high_at_ns=float((1-low/1000)/7)))
    return table
grid=calibration(False)+calibration(True)
assert min(row['width_ps'] for row in grid if row['radicals']==1)<.1
save(name+'-data',grid)
stress=[]
for e in [F(0),F(1,10**7),F(1,10**6),F(1,10**5),F(1,10**4),F(1,1000)]:
    t=calibration(False,e)
    stress.append(min(t,key=lambda z:z['width_ps']))
save(name+'-calibration',stress)
# Sharp interval disagreement and a fixed rule flipping on a vanishing step.
ctrl=[]
x=rng.random(100000)
for m in [4,32,4096,2**20]:
    h=1/m
    flag=lambda t:((t*m).astype(np.int64)%2)==0
    for r in [.125,.5,1]:
        obs=np.mean(flag(x)!=flag(x+r*h))
        assert abs(obs-r)<.01
        ctrl.append(dict(cells=m,shift=r*h,estimate=obs,exact=r))
save(name+'-controls',ctrl)
fig,(a,b)=figure(name,'A bound can converge while individual flags keep changing',(11,4.25))
for radicals,c in [(1,blue),(2,orange)]:
    r=[v for v in grid if v['radicals']==radicals]
    a.plot([v['mesh_ps'] for v in r],[v['width_ps'] for v in r],'.-',color=c,ms=8,
        label='One irrational shift' if radicals==1 else 'Two irrational shifts')
a.set(xscale='log',yscale='log',xlabel='Auxiliary cell size (ps)',ylabel='Remaining width of B interval (ps)',
      title='Exact input delays')
a.invert_xaxis()
a.legend(fontsize=9)
for i,r in enumerate(stress):
    b.plot([r['lower_ps'],r['upper_ps']],[i,i],lw=5,color=blue if i==0 else orange,solid_capstyle='round')
b.set(yticks=range(len(stress)),yticklabels=['Exact','0.0001','0.001','0.01','0.1','1'],
      xlabel='Enclosure of B (ps)',ylabel='Error per delay difference (fs)',title='One irrational shift with calibration error')
b.invert_yaxis()
finish(fig,name)
