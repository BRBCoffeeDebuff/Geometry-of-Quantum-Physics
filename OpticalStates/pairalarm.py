"""48L. Worst-case multiple alarms at a single delayed output."""
from math import pi,cos,sqrt
import numpy as np
from scipy.stats import binom
from common import save


def stream(m,phi):
    a=np.eye(m+1,m)/2
    b=np.eye(m+1,m,k=-1)*np.exp(1j*phi)/2
    return np.vstack((a+b,a-b))


def frame(m):
    return np.array([(np.eye(m*m)[m*i+j]+np.eye(m*m)[m*j+i])/sqrt(2+2*(i==j))
                     for i in range(m) for j in range(i+1)]).T


def dark(m,extra=False):
    l=m if extra or m%2 else m-1
    a=np.zeros((m,m))
    x=np.arange(l)
    a[x,l-x-1]=(-1.)**x*np.sin((x+1)*pi/(l+1))*sqrt(2/(l+1))
    return a


def floor(m,extra=False):
    l=m if extra or m%2 else m-1
    return .25-cos(pi/(l+1))/8


def propagate(m,angle,F):
    B=stream(m,angle)
    G=B@F@B.T
    assert abs(np.linalg.norm(G)-1)<1.e-10
    b=m+1
    # Amplitudes on the two labeled factors. Sum divided-port outcomes both ways.
    return np.array([np.linalg.norm(G[b:,b:])**2, np.linalg.norm(G[:b,b:])**2+
                     np.linalg.norm(G[b:,:b])**2, np.linalg.norm(G[:b,:b])**2])


def minimum(m,angles,weights=None):
    H=np.zeros((m*m,m*m),complex)
    if weights is None:weights=np.full(len(angles),1/len(angles))
    for angle,w in zip(angles,weights):
        C=stream(m,angle)[:m+1]
        T=C.conj().T@C
        H+=w*np.kron(T,T)
    F=frame(m)
    vals,v=np.linalg.eigh(F.T@H@F)
    y=(F@v[:,0]).reshape(m,m)
    worst=vals[0]
    full=np.linalg.eigvalsh(H)[0]
    actual=sum(w*propagate(m,a,y) for a,w in zip(angles,weights))
    assert abs(actual[-1]-worst)<1.e-8
    return worst,full,actual


def runs():
    tri=np.arange(3)*2*pi/3
    rows=[]
    scans=[]
    pert=tri.copy()
    pert[2]+=.25
    for m in [2,3,4,5,8,9,12]:
        for name,angles,w in [('one',[0],None),('opposite',[0,pi],None),('quarter',[0,pi/2],None),
                              ('triangle',tri,None),('drift',pert,None),('unequal',tri,[.4,.3,.3]),
                              ('uniform24',np.arange(24)*pi/12,None)]:
            val,full,observed=minimum(m,angles,w)
            if name in ('triangle','uniform24'):
                assert abs(val-floor(m))<1.e-8 and abs(full-floor(m,True))<1.e-8
            else:assert val<floor(m)-1.e-8
            rows.append(dict(M=m,rule=name,minimum=val,extra=full,derived=floor(m),
                             general=floor(m,True),blank=observed[0],single=observed[1]))
        for phi in np.linspace(0,2*pi,65):
            low=np.linalg.svd(stream(m,phi)[:m+1])[2][-1].conj()
            p=propagate(m,phi,dark(m))
            g=propagate(m,phi,dark(m,True))
            broken=propagate(m,phi,np.outer(low,low))[-1]
            assert abs(p[-1]-floor(m))<1.e-8 and abs(g[-1]-floor(m,True))<1.e-8
            scans.append(dict(M=m,phase=phi,both=p[2],single=p[1],none=p[0],with_label=g[2],
                              informed=broken))
    save("pairalarm-data",rows)
    save("pairalarm-scan",scans)


def design():
    rows=[]
    for label,h in [('one_label',floor(8)),('any_label',floor(8,True)),('all_lengths',.125)]:
        for name,f in [('number',1.),('two_counters',.5)]:
            lo=.002
            hi=h*.9**2*f-.002
            for n in range(1,2000):
                k=int(binom.ppf(.99,n,lo))+1
                a=binom.sf(k-1,n,lo)
                b=binom.cdf(k-1,n,hi)
                if max(a,b)<.01:break
            assert max(a,b)<.01
            rows.append(dict(model=label,meter=name,n=n,cut=k,alpha=a,beta=b,single=lo,multi=hi))
    save("pairalarm-test",rows)


if __name__=="__main__":
    runs()
    design()
    save("pairalarm-size",[dict(M=m,one=floor(m),extra=floor(m,True),
                         informed=((1-cos(pi/(m+1)))/2)**2) for m in range(2,65)])
