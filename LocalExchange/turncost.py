"""66J. Weight on a circle, frequency-resolved optimization and material interference."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.sparse import eye,hstack,csr_matrix,vstack
rng=np.random.default_rng(66010)


def linear(n,g,p):
    # Within each phase allow either decision on each of several separate
    # physical bands. Solve for the joint frequency and branch distribution.
    bands=int(np.ceil(g))+3
    freq=(np.arange(n*bands)+.5)/n
    x=np.tile(freq,2)
    flag=np.repeat([0.,1.],n*bands)
    allowed=x>=g*flag
    A=vstack([hstack([eye(n)]*(2*bands)),csr_matrix(flag)]).tocsr()[:,allowed]
    b=np.r_[np.ones(n)/n,p]
    results=[]
    for price in [x,(x-g)*flag,x+(x-g)*flag]:
        fit=linprog(price[allowed],A_eq=A,b_eq=b,method='highs')
        assert fit.success and abs(A@fit.x-b).max()<1.e-8
        results.append(fit.fun)
    return results


rows=[]
for n in (37,80,151,320):
    for d in (.25,1.,2.25,2.75):
        for p in (.15,.60,.90,1.):
            a,b,total=linear(n,d,p)
            goal=.5+p*np.floor(d)+max(0,p+d%1-1)
            assert abs(total-a-b)<1.e-8
            if n in [80,320]:
                assert max(abs(a-goal),abs(b-p*p/2))<1.e-8
            rows.append(dict(bins=n,gap=d,p=p,incident=a,remaining=b,joint=total,
                             input_error=a-goal,remainder_error=b-p*p/2))
save('turncost-check',rows)


def test(label,x,h):
    p=np.mean(h)
    e=np.mean(h*x)
    phase=np.exp(2j*np.pi*x)
    c=np.mean(h*phase)
    assert abs(np.mean(phase))<1.e-10
    # Send actual normalized sums of two translated arrays through
    # independent frequency-resolved 2 by 2 rotations.
    rate=[]
    for sign in [1.,-1.]:
        f=(1+sign*phase*np.exp(-.6j*np.pi))/np.sqrt(2*len(x))
        dark,bright=f*np.sqrt(1-h),f*np.sqrt(h)
        assert abs(np.linalg.norm(dark)**2+np.linalg.norm(bright)**2-1)<1.e-10
        energy=np.sum(abs(dark)**2*(2.25+x)+abs(bright)**2*x)+np.sum(abs(bright)**2)*2.25
        assert abs(energy-np.sum(abs(f)**2*(2.25+x)))<1.e-9
        rate.append(np.sum(abs(bright)**2))
    assert abs(rate[0]-rate[1]-2*np.real(c*np.exp(-.6j*np.pi)))<1.e-10
    return dict(case=label,mean=p,residual=e,plus=rate[0],minus=rate[1],contrast=rate[0]-rate[1],
                lag5=abs(np.mean(phase**5)),re=c.real,im=c.imag)

x=(np.arange(20000)+.5)/20000
h=(x<.60).astype(float)
control=(np.arange(4000)+.5)/200000.
finite=np.concatenate([j/5+control for j in range(5)])
data=[test('lowest',x,h),test('exchange',x,((x<.52)|((x>=.60)&(x<.68))).astype(float)),
      test('uniform',x,0*x+.60),test('raised',x+1,h),test('five shifts',finite,h)]
save('turncost-data',data)
trials=[]
for r in data:
    a,b=[rng.binomial(10000,r[key]) for key in ['plus','minus']]
    trials.append(dict(case=r['case'],plus=a,minus=b,delta=(a-b)/10000))
save('turncost-trials',trials)
scan=[]
for width in np.arange(41)/100:
    r=test('swap',x,((x<.6-width)|((x>=.6)&(x<.6+width))).astype(float))
    assert abs(r['residual']-.18-width**2)<1.e-9
    floor=2*np.sin(.60*np.pi)/np.pi-4*np.pi*width**2
    assert r['contrast']>=floor-1.e-8
    scan.append(dict(width=width,energy=r['residual'],contrast=r['contrast'],lower=floor))
save('turncost-scan',scan)
fig,(a,b)=figure('turncost','Low energy outside the mark predicts a large change on reversing phase')
for s,col,lab in [(0.,blue,'Lowest cost'),(.08,orange,'Exchange at edge')]:
    a.plot([0,.6-s,.6-s,.6,.6,.6+s,.6+s,1],[1,1,0,0,1,1,0,0],c=col,label=lab,lw=2)
a.set(xlabel='Frequency above the gap in cycles per step',ylabel='Acceptance',ylim=(-.08,1.46))
a.legend(fontsize=8)
part=scan[:23]
for key,col,lab in [('contrast',blue,'Edge exchange'),('lower',orange,'Necessary minimum')]:
    b.plot([r['energy'] for r in part],[r[key] for r in part],c=col,label=lab)
b.axvline(.19,ls='--',color=gray,lw=1.)
b.set(xlabel='Energy left on successes per launch',ylabel='Signed difference in mark rates',ylim=(-.03,.81))
b.legend(fontsize=8)
finish(fig,'turncost')
