"""Geometry only. Compare independent sphere draws with integrated face volumes."""
from common import np,save,figure,finish,blue,green,gray,orange
from scipy.integrate import quad
from scipy.optimize import brentq
from itertools import combinations
name='twolow'
rng=np.random.default_rng(8410)
epsilons=np.array([.04,.015,.005,.0015,.0005])
trials=2**20
def exact(r,e):
    m=len(r)
    W=sum(r)
    b=lambda a:e*(1+a)**2/(1-e*(1+a))
    def avoid(B):
        if B<1e-12: return 1/W
        end=brentq(lambda a:1-W*a-B*b(a),0.,1/W)
        val,err=quad(lambda a:(m-1)*(1-W*a-B*b(a))**(m-2),0,end,epsabs=1e-13,epsrel=1e-13)
        assert err<1e-9
        return val
    mat=np.zeros((m,m))
    triple=0.
    for i in range(m):
        c=W-r[i]
        none=avoid(c)
        mat[i]=r[i]*r/c*(1/W-none)
        mat[i,i]=0
        one=sum(avoid(c-r[j])-none for j in range(m) if j!=i)
        triple+=r[i]*(1/W-none-one)
    return mat,triple
def simulate(p):
    n=len(p)
    counts=np.zeros((2,len(epsilons),n,n),int)
    three=np.zeros((2,len(epsilons)),int)
    for _ in range(trials//2**15):
        z=rng.normal(size=(2,2**15,n))
        X=(z*z).sum(axis=0)
        X/=X.sum(axis=1)[:,None]
        for a in [0,1]:
            freq=X/(X+p**(a+1))
            idx=np.argsort(freq,axis=1)
            ordered=np.take_along_axis(freq,idx,axis=1)
            for u,e in enumerate(epsilons):
                mask=ordered[:,1]-ordered[:,0]<=e
                k=idx[mask,0]*n+idx[mask,1]
                counts[a,u]+=np.bincount(k,minlength=n*n).reshape(n,n)
                three[a,u]+=np.count_nonzero(ordered[:,2]-ordered[:,0]<=e)
    return counts,three
data,ordered,checks=[],[],[]
def zscore(k,v): return (k-trials*v)/np.sqrt(trials*v*(1-v))
for p in [np.array([.6,.3,.1]),np.array([.5,.25,.15,.1])]:
    m=len(p)
    counts,three=simulate(p)
    for a in [1,2]:
        r=p**a
        W=sum(r)
        scale=(m-1)/W*(1+2/((m-1)*W)+2/(m*(m-1)*W**2))
        for u,e in enumerate(epsilons):
            mat,trip=exact(r,e)
            tab=counts[a-1,u]
            maxerr=0
            for i,j in combinations(range(m),2):
                pair=mat[i,j]+mat[j,i]
                base=2*r[i]*r[j]
                prod=base/(W**2-r@r)
                top=r[i]*r[j]/W*(1/(W-r[i])+1/(W-r[j]))
                data.append(dict(m=m,power=a,window=e,pair=10*(i+1)+j+1,mass=pair,
                    frequency=(tab[i,j]+tab[j,i])/trials,fraction=pair/mat.sum(),limit=prod,
                    unrestricted=top,linear=e*scale*base))
                for f,s in ((i,j),(j,i)):
                    z=zscore(tab[f,s],mat[f,s])
                    maxerr=max(maxerr,abs(z))
                    ordered.append(dict(m=m,power=a,window=e,first=f+1,second=s+1,
                        volume=mat[f,s],events=tab[f,s],trials=trials,z=z))
            error=zscore(three[a-1,u],trip)
            checks.append(dict(m=m,power=a,window=e,mass=mat.sum(),linear=e*scale*(W**2-r@r),
                        triple=trip,over_square=trip/e**2,events=three[a-1,u],trials=trials,
                        z=error,max_ordered_z=maxerr))
            assert max(abs(error),maxerr)<6.
save(name+'-data',data)
save(name+'-ordered',ordered)
save(name+'-trials',checks)
fig,(a,b)=figure(name,'The two lowest frequencies in a 60 / 30 / 10 draw',(10.25,4.05))
for pair,c in [(12,blue),(13,green),(23,orange)]:
    path=[z for z in data if z['m']==3 and z['power']==1 and z['pair']==pair]
    a.semilogx(epsilons,[z['fraction'] for z in path],color=c,marker='.',label=str(pair)[0]+' and '+str(pair)[1])
    a.scatter(.085,path[0]['unrestricted'],color=c,marker='x',s=60)
a.set(xlabel='Gap ceiling     (× means no ceiling)',ylabel='Fraction of close pairs',ylim=(0,.82),title='Which pair?')
a.legend(ncol=3,loc='upper center',fontsize=9)
rows=[z for z in checks if z['m']==3 and z['power']==1]
for k,label,c in [('mass','At least two',blue),('triple','All three',orange)]:
    b.loglog(epsilons,[z[k] for z in rows],'.-',color=c,label=label)
b.set(xlabel='Gap ceiling',ylabel='Unconditional probability',title='How many fit in the gap?')
b.legend()
finish(fig,name)
print(max(abs(z['z']) for z in ordered),max(abs(z['z']) for z in checks))
