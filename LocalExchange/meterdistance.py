"""Two normalized unit-ball magnetic probes, positions and wave numbers."""
from common import np,save,figure,finish,blue,orange,green,gray
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma,jv,spherical_jn
rng=np.random.default_rng(71007)
name="meterdistance"

def position(n,d):
    t,w=leggauss(n)
    r=(1+t)/2
    p=w*r*r*(1-r*r)**3
    p/=p.sum()
    h=np.sqrt(r[:,None,None]**2+r[None,:,None]**2-2*np.outer(r,r)[:,:,None]*t)
    raw=1.5/(d**3*h)*(2*np.arctanh(h/d)+2*d*h/(d*d-h*h))
    return np.einsum('i,j,k,ijk',p,p,w/2,raw)/47.25

def momentum(step,N,d):
    q,w=leggauss(12)
    k=(np.arange(N)[:,None]+(1+q)/2)*step
    f=gamma(5.5)*(2/k)**4.5*jv(4.5,k)
    m=(k**3)*f**2*w*step/2
    rho=np.sum(3*spherical_jn(1,k*d)/(k*d)*m)/m.sum()
    return rho,m.sum()

rows=[]
tests=[]
fig,(a,b)=figure(name,"How far apart should two field meters be?",(10.9,3.95))
x=np.geomspace(2.04,10,121)
a.loglog(x,(2/x)**4,label="uniform field bound",color=blue)
dvals=[2.1,3.,4.,6.,10.]
vals=[]
for d in dvals:
    for n,step,N in [(12,.8,100),(36,.25,1200)]:
        pos=position(n,d)
        mom,var=momentum(step,N,d)
        if n==36:
            assert abs(pos-mom)<1e-8 and abs(var-47.25)<1e-6
            assert 0<pos<(2/d)**4
            vals.append(pos)
        rows.append(dict(distance=d,order=n,step=step,upper=N*step,variance_integral=var,
                         position=pos,momentum=mom,delta=abs(pos-mom),bound=(2/d)**4,
                         joint_error=.5*(2/d)**4,even_joint_error=.5*(2/d)**8))
    for n in [25000,250000]:
        u,t=rng.normal(size=(2,n))
        v=pos*u+np.sqrt(1-pos*pos)*t
        for kind,y,pred in [('sign',np.sign(u*v),2*np.arcsin(pos)/np.pi),
                            ('even',.5*(u**2-1)*(v**2-1),pos**2),
                            ('bad_shared',None,None)]:
            if kind=='bad_shared':
                drift=rng.normal(size=n)
                y=np.sign((u+drift)*(v+drift))
                pred=2*np.arcsin((1+pos)/2)/np.pi
            se=y.std(ddof=1)/np.sqrt(n)
            assert abs(y.mean()-pred)<5*se
            tests.append(dict(kind=kind,d=d,n=n,mean=y.mean(),exact=pred,se=se))
a.loglog(dvals,vals,'o-',color=green,label="unit-ball magnetic smear")
a.loglog(dvals,2*np.arcsin((1+np.array(vals))/2)/np.pi,'s--',color=orange,
         label="sign with shared electronics")
a.set(xlabel="Center distance / radius",ylabel="Normalized correlation",title="Shared noise can violate the assumptions")
a.legend(fontsize=8,loc='lower left')
b.loglog(x,.5*(2/x)**4,label="all local partitions",color=blue)
b.loglog(x,.5*(2/x)**8,label="even field sectors only",color=green)
b.axhline(.007,color=gray,ls='--',label="separation budget")
b.scatter([6],[.5*(2/6)**4],color=orange,zorder=5)
b.set(xlabel="Center distance / radius",ylabel="Operator norm of table error",title="Uniform upper bounds")
b.legend(fontsize=8)
for axis in [a,b]:
    axis.set_xticks([2.1,3,4,6,10],labels=['2.1','3','4','6','10'])
    axis.minorticks_off()
save(name+"-data",rows)
save(name+"-trials",tests)
finish(fig,name)
