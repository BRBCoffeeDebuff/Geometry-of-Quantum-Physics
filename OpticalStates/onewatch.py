"""45U. Randomly route a pulse to one trusted monitor, with no strength budget."""
import numpy as np
from math import exp
from scipy.stats import poisson
from common import save
from onewatch_exact import verify


def sweep(x):
    i,j=np.triu_indices(22)
    f,h=[poisson.sf(np.arange(-1,21),v[:,None]) for v in (x,x/2)]
    r=(f[:,i]+f[:,j])/2
    c=h[:,i]*h[:,j]
    k=(r-c).argmax(axis=1)
    return r[np.arange(len(x)),k],c[np.arange(len(x)),k],i[k],j[k]


def trial(e,m,pair,d):
    r=1-(1-d)*(1-e)*(1-pair*e)
    c=1-2*(1-d)*(1-.5*e)*(1-.5*pair*e)+(1-d)**2*(1-e)*(1-pair*e)
    mon=1-(1-d)*(1-m)*(1-pair*m)
    return r,c,mon


def run():
    boxes=verify()
    save("onewatch-cells",boxes)
    rows=[]
    for z in (.5,.1,.025,.005):
        x=np.arange(z,27+z/2,z)
        r,c,i,j=sweep(x)
        for eta in (.09,.1,.11):
            v=(r-c-.5)/(-np.expm1(-eta*x))
            k=np.argmax(v)
            rows.append(dict(step=z,eta=eta,ratio=v[k],mu=x[k],left=i[k],right=j[k]))
    save("onewatch-grid",rows)
    rows=[]
    for x in (.01,1.,3.8,5.74,13.,27.,50.,100.):
        for n in (16,64,256):
            no=poisson.pmf(np.arange(n),x)@(.91**np.arange(n))
            exact=exp(-.09*x)
            rows.append(dict(mu=x,n=n,blank=no,exact=exact,error=abs(no-exact),tail=poisson.sf(n-1,x)))
            if n==256:
                assert abs(no-exact)<1.e-10
    save("onewatch-sum",rows)
    data=[]
    def add(case,r,c,m):
        data.append(dict(case=case,full=r,both=c,monitor=m,score=r-c-.55*m,
                         indirect=r-c-.733*m))
    for case,e,m,t in [("one",.8,.1,0.),("pairs",.8,.1,.01),("upper_eff",.8,.11,.01),
                        ("tap",.7,.1,.01)]:
        add(case,*trial(e,m,t,.0002))
    add("coherent_3.8",1-.9998*exp(-.8*3.8),(1-.9998*exp(-.4*3.8))**2,1-.9998*exp(-.1*3.8))
    for mu in (5.74,100.):
        if mu<27:
            r,c,*_=sweep(np.array([mu]))
            r,c=r[0],c[0]
        else:
            r,c=poisson.sf(74,mu),poisson.sf(74,mu/2)**2
        add("threshold_"+str(mu),r,c,1-exp(-.09*mu))
        add("bypass_"+str(mu),r,c,0.)
    add("setting_leaked",1.,0.,0.)
    save("onewatch-data",data)
    save("onewatch-test",[dict(n=n,total=4*n,cut=.618,
                     size=exp(-2*n*(.618-.502-.0051)**2/1.8025),
                     miss=exp(-2*n*(.737-.0051-.618)**2/1.8025))
                     for n in (300,325,350,400)])
    rows=[]
    for p in (0.,.01):
        f,c,h=trial(.8,.1,p,.0002)
        rows.append(dict(pair=p,strong=1-f,weak=1-h,limit=(1-f)**.125,
                         margin=1-h-(1-f)**.125))
    save("onewatch-control",rows)


if __name__=="__main__":
    run()
