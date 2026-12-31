"""44M. Refinements that preserve all rates, and a finite rearrangement audit."""
from math import cos,pi,log,sin,sqrt
import numpy as np
from scipy.integrate import quad
from common import save


def flags():
    data=[]
    for h in [0.,.001,.01,.05,.1,.25,.5,.75,.95,1.]:
        def xlog(x):return x*log(x) if x else 0.
        epsilon=(xlog(1+h)+xlog(1-h))/2
        direct=quad(lambda t:cos(t)*xlog(1+h*np.sign(t))/2,-pi/2,pi/2,points=[0])[0]
        tv=quad(lambda t:abs(h*np.sign(t))*cos(t)/4,-pi/2,pi/2,points=[0])[0]
        assert abs(direct-epsilon)+abs(tv-h/2)<1.e-10
        for mode in ("weak","rare"):
            e=epsilon if mode=="weak" else h*log(2)
            data.append(dict(mode=mode,h=h,nats=e,tv=tv,worst=tv if mode=="weak" else .5*int(h>0),
                         bound=min(1,(sqrt(pi)+1/sqrt(8))*sqrt(e))))
    save("lean-data",data)


def curves():
    rows=[]
    for n in (128,512,2048,8192,32768):
        t=2*pi*(np.arange(n)+.5)/n
        w=pi*np.maximum(0,np.cos(t))/n
        for d in (0.,.2,.8,1.):
            a=(1+d*np.sign(np.sin(t)))/2
            for x in (1.,.4,-.6,0.,-1.):
                yes=np.cos(t-np.arccos(x))>0.
                base=w@yes
                withbit=(w*a)@yes+(w*(1-a))@yes
                assert abs(withbit-base)<1.e-12
                rows.append(dict(n=n,d=d,x=x,p=base,refined=withbit,exact=(1+x)/2,
                                 integration=abs(base-(1+x)/2),change=abs(base-withbit)))
    save("lean-grid",rows)


def audit():
    # Exact finite ordering checks on a circle, without assuming smooth histograms.
    rng=np.random.default_rng(4413)
    rows=[]
    for n in (64,512,4096):
        t=np.arange(n)*2*pi/n
        z=np.cos(t)
        g=np.maximum(z,0.)
        c=1/g.mean()
        g*=c
        vec=np.stack([z,np.sin(t)],axis=1)
        for model in ("shape","flag","offset","scramble","spike"):
            for d in (.01,.1,.5,.95):
                r=(np.cos(t+1.e-6)>0).astype(float)
                if model=="shape":
                    f=g**(1+d)
                elif model=="flag":
                    f=g*(1+d*np.sign(np.sin(t)))
                elif model=="offset":
                    f=np.maximum(0.,np.cos(t+pi*d))
                elif model=="scramble":
                    f=rng.permutation(g)
                    r=(1-d)*r+d*rng.random(n)
                else:
                    f=(1-d)*g
                    f[0]+=d*n
                f=f/f.mean()
                axis=r@vec
                axis=axis/np.linalg.norm(axis)
                vz=vec@axis
                sorted_z=np.sort(z)
                fs=np.sort(f)
                moment=fs@sorted_z/n
                oriented=vz@f/n
                sn=np.minimum(fs,c)
                sq=((np.minimum(f,c)-c*np.maximum(vz,0.))**2).mean()
                radial=((sn-c*np.maximum(sorted_z,0.))**2).mean()
                # Control for the grid missing the recovered pole. Sort along that very axis.
                u=np.sort(vz)
                cost=fs@u/n-oriented
                base=((sn-c*np.maximum(u,0.))**2).mean()
                loss=sq-base
                assert cost>=-1e-10 and loss>=-1.e-9 and loss<=2*c*cost+1e-8
                rows.append(dict(model=model,n=n,d=d,nominal=moment,actual=oriented,
                             cost=cost,loss=loss,upper=2*c*cost,grid=abs(radial-base),
                             r_error=np.mean(abs(r-(vz>0.)))))
    save("lean-audit",rows)


def spectra():
    from scipy.special import eval_legendre
    rows=[]
    for j in range(1,36):
        val=quad(lambda z:eval_legendre(j,z),0,1,epsabs=1.e-12)[0]
        analytic=(eval_legendre(j-1,0.)-eval_legendre(j+1,0.))/(2*j+1)
        circle=quad(lambda x:cos(j*x)*np.sign(cos(x)),0,pi,points=[pi/2],
                    epsabs=1.e-12)[0]/pi
        assert abs(val-analytic)<1.e-10
        assert abs(circle-2*sin(j*pi/2)/(pi*j))<1.e-10
        rows.append(dict(order=j,circle=circle,sphere=val,formula=analytic))
    save("lean-harmonics",rows)


if __name__=="__main__":
    flags()
    curves()
    audit()
    spectra()
