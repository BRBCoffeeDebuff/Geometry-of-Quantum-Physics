"""66U. Uniform sharing of detector efficiency and the complete pattern law."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from math import factorial,exp
from fractions import Fraction as F
rng=np.random.default_rng(66021)


def nodes(m,n,style):
    u,w=np.polynomial.legendre.leggauss(n)
    u=(u+1)/2
    w=w/2
    if m==2:
        z=np.array([u,1-u]).T
        if style=='constant':
            return np.array([[.5,.5]]),np.ones(1)
        if style=='swap':
            return np.array([[.2,.8],[.8,.2]]),np.array([.5,.5])
        if style=='independent':
            return np.array(list(product(u,repeat=2))),np.kron(w,w)
    else:
        a,b=np.meshgrid(u,u,indexing='ij')
        z=np.array([a,(1-a)*b,(1-a)*(1-b)]).reshape(3,-1).T
        w=np.kron(w,w)*2*(1-a.ravel())
    if style=='two radii':
        return np.vstack([z,z/4]),np.tile(w,2)/2
    return z,w


def integrate(x,n=32,style='uniform'):
    m=len(x)
    z,w=nodes(m,n,style)
    blank=np.exp(-z*np.array(x))
    return np.array([w@np.prod(np.where(p,1-blank,blank),axis=1)
                     for p in product((0,1),repeat=m)])


def moments(x,radii):
    # Complete homogeneous polynomials by formal multiplication.
    m=len(x)
    def quiet(bits):
        h=[F(1)]+[F(0)]*35
        for y,include in zip(x,bits):
            if include:
                for j in range(1,len(h)):
                    h[j]+=h[j-1]*F(str(y))
        return sum((-r)**j*term*factorial(m-1)/factorial(m+j-1)
                for r in radii for j,term in enumerate(h))/len(radii)
    empty={p:quiet(p) for p in product((0,1),repeat=m)}
    return np.array([float(sum((-1)**(sum(s)+sum(p)-m)*v for s,v in empty.items()
                   if all(i+j for i,j in zip(p,s)))) for p in empty])


def fraction(v,m):
    a=np.array([v[2**(m-1-i)] for i in range(m)])
    return a/sum(a)


cases=[('primary',[.7,.3],'uniform'),('balanced',[.5,.5],'uniform'),
       ('three',[.2,.3,.5],'uniform'),('three random total',[.2,.3,.5],'two radii'),
       ('bright',[2.8,1.2],'uniform'),('separate',[.7,.3],'independent'),
       ('matched',[.7,.3],'constant'),('swap',[.7,.3],'swap')]
rows,checks=[],[]
for name,x,style in cases:
    m=len(x)
    v=integrate(x,32,style)
    assert abs(sum(v)-1)<1e-11
    for key,p in zip(product('01',repeat=m),v):
        rows.append(dict(case=name,pattern='p'+''.join(key),probability=p))
    for n in (2,4,8,16,32):
        u=integrate(x,n,style)
        checks.append(dict(case=name,order=n,change=max(abs(u-v)),A_fraction=fraction(u,m)[0],
                      max_ratio_error=max(abs(fraction(u,m)-np.array(x)/sum(x)))))
    if style in ('uniform','two radii'):
        r=moments(x,[F(1)] if style=='uniform' else [F(1),F(1,4)])
        err=max(abs(v-r))
        assert err<1e-10 and checks[-1]['max_ratio_error']<1e-10
        checks.append(dict(case=name,order='moments',change=err,A_fraction=fraction(r,m)[0],
                           max_ratio_error=max(abs(fraction(r,m)-np.array(x)/sum(x)))))
for key,p in zip(('00','01','10','11'),[.5,.15,.35,0]):
    rows.append(dict(case='one photon',pattern='p'+key,probability=p))
save('simplexloss-data',rows)
save('simplexloss-check',checks)
trials=[]
for name in ['primary','one photon']:
    c=np.zeros(4,dtype=int)
    for _ in range(20):
        a=rng.random(100000)
        if name=='primary':
            left=rng.poisson(.7*a)>0
            right=rng.poisson(.3*(1-a))>0
        else:
            via=rng.random(len(a))<.7
            left=via & (rng.random(len(a))<a)
            right=(~via) & (rng.random(len(a))<1-a)
        c+=np.bincount(2*left+right,minlength=4)
    trials.append(dict(case=name,neither=c[0],A=c[2],B=c[1],both=c[3],
                       fraction=c[2]/(c[2]+c[1]),coincidence=c[3]/sum(c)))
save('simplexloss-trials',trials)
fig,(a,b)=figure('simplexloss','The same fraction among single marks can hide a different light source')
values=[]
for label,style,c in [('Shared budget','uniform',blue),('Independent','independent',orange),
                      ('Fixed halves','constant',green)]:
    ps=np.arange(101)/100
    probs=[integrate([p,1-p],16,style) for p in ps]
    a.plot(ps,[fraction(v,2)[0] for v in probs],color=c,label=label)
    b.plot(ps,[v[3]*100 for v in probs],color=c,label=label)
    for p,v in zip(ps,probs):
        values.append(dict(model=label,p=p,neither=v[0],A=v[2],B=v[1],both=v[3],
                           conditional=fraction(v,2)[0]))
a.plot([0,1],[0,1],ls=':',c=gray,lw=2,label='One photon')
b.axhline(0,ls=':',c=gray,lw=2,label='One photon')
a.set(xlabel='Power fraction to A',ylabel='Fraction of sole marks at A')
b.set(xlabel='Power fraction to A',ylabel='Both lamps lit (%)')
a.legend(fontsize=8)
b.legend(fontsize=8,ncol=2,loc='upper center')
b.set_ylim(-.4,7.)
finish(fig,'simplexloss')
save('simplexloss-scan',values)
