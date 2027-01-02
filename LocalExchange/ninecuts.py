"""Finite splitter menu, no efficiency fit. Probabilities and counts include missed gates."""
from common import np,save,figure,finish,blue,orange,green,gray
name="ninecuts"
def margins(w,x,y):
    return x@w,y@w,(x*y)@w
def checks(A,B,C,K,eps=0.):
    h=max(0.,np.max(1-A-B)+2*eps)
    d=max(A[0]+eps,np.max(np.diff(A))+2*eps,1-h-A[-1]+eps)
    peak=K*max(0.,max(0.,1/K-h)**2-d*d)/4
    U=min(1.,max(C)+eps)
    da=np.diff(np.r_[0,A,1])+eps*np.r_[1,np.full(len(A)-1,2),1]
    cup=np.r_[0,np.minimum(1,C+eps),0]
    total=da@((cup[:-1]+cup[1:])/2)
    floor=max(0.,max(0.,1-K*h)**3/(6*K)-K*max(da)**2/6)
    return dict(h=h,step=d,peak=peak,upper=U,gap=peak-U,area=floor,area_upper=total)
def source(p,eta=.95,r=.001,bg=.0001):
    # Each photoelectron ends in A, B or loss. Inclusion-exclusion for empty gates.
    empty=lambda z:(1-r)*(1-z)+r*(1-z)**2
    A=1-(1-bg)*empty(p*eta)
    B=1-(1-bg)*empty((1-p)*eta)
    C=A+B-1+(1-bg)**2*empty(eta)
    return A,B,C
def ordered(p,w,ea=.95,eb=.95):
    l=w.cumsum()-w
    return margins(w,np.clip((p[:,None]*ea-l)/w,0,1),
                   np.clip(((1-p[:,None])*eb-1+l+w)/w,0,1))
def power(n):
    e=.001+np.sqrt(np.log(5400)/(2*n))
    # Allow an additional error e between data and nominal model in each field.
    h=max(0.,max(1-X-Y)+4*e)
    d=max(X[0]+2*e,np.max(np.diff(X))+4*e,1-h-X[-1]+2*e)
    return max(0.,.25-h)**2-d*d-(max(Z)+2*e)
p=np.arange(1,10)/10
X,Y,Z=source(p)
def run():
    rng=np.random.default_rng(8615)
    w=np.full(4,.25)
    n=80000
    e=.001+np.sqrt(np.log(5400)/(2*n))
    trials=[];data=[];cases=[]
    for model,(A,B,C) in [('one_plus_pairs',(X,Y,Z)),('four_bins',ordered(p,w)),
                         ('continuous',(.95*p,.95*(1-p),0*p)),('poor',source(p,.75))]:
        pi=np.array([1-A-B+C,A-C,B-C,C]).T
        cells=np.array([rng.multinomial(n,np.maximum(0,row)) for row in pi])
        a,b,c=(cells[:,1]+cells[:,3])/n,(cells[:,2]+cells[:,3])/n,cells[:,3]/n
        cases.append((model,a,b,c))
        for i,t in enumerate(p):
            data.append(dict(model=model,p=t,N=n,A=A[i],B=B[i],C=C[i],
                neither=cells[i,0],onlyA=cells[i,1],onlyB=cells[i,2],both=cells[i,3]))
        trials.append(dict(model=model,N=n,radius=e,**checks(a,b,c,4,e)))
    save(name+'-data',data)
    save(name+'-trials',trials)
    sizes=[1000,10000,n,120000,200000,300000,500000]
    save(name+'-power',[dict(per_setting=t,guaranteed_gap=power(t)) for t in sizes])
    audit=[]
    for k in [1,2,3,4,7,11]:
        for mode in ['bins','asymmetric','irregular','arbitrary_B','stress']:
            gaps=[]
            for rep in range(400):
                size=2+rng.integers(32)
                z=np.sort(rng.uniform(size=size))
                if rep%2:z[-1]=z[-2]
                w=rng.dirichlet(np.ones(k)*.65)
                if mode=='arbitrary_B':
                    a=np.sort(rng.random((size,k)),axis=0)
                    b=rng.uniform(size=a.shape)
                    A,B,C=margins(w,a,b)
                elif mode=='stress':
                    a=np.sort((rng.random((size,k))<.5)*1.,axis=0)
                    b=(1-a)*rng.uniform(.8,1,size=a.shape)
                    A,B,C=margins(w,a,b)
                else:
                    if mode=='bins':
                        z=np.arange(1,size+1)/(size+1)
                        w=np.ones(k)/k
                    A,B,C=ordered(z,w,.96,.89 if mode=='asymmetric' else .96)
                q=checks(A,B,C,k)
                gaps.append((q['upper']-q['peak'],q['area_upper']-q['area'],q['peak'],q['area']))
            g=np.array(gaps)
            assert g[:,:2].min()>=-1.e-10
            audit.append(dict(labels=k,mode=mode,N=len(g),peak_slack=g[:,0].min(),area_slack=g[:,1].min(),
                        positive_peak=int((g[:,2]>1.e-10).sum()),positive_area=int((g[:,3]>1.e-10).sum())))
    save(name+'-checks',audit)
    # Equal calibrated marginal grids. Non-monotone binary digits and ordered bins.
    digits=((np.arange(1,7)[:,None]>>np.arange(3))&1)
    r=checks(*margins(np.array([1.,2.,4.])/7,digits,1-digits),3)
    assert r['gap']>.06
    coarse=checks(*ordered(np.arange(1,4)/4,np.full(4,.25),1,1),4)
    assert abs(coarse['gap'])<1.e-10
    print('nonmonotone',r,'coarse',coarse,'power',[(t,power(t)) for t in sizes])
    fig,(l,r)=figure(name,'A finite comparison using all gates',(10.6,4.05))
    for t,col,label in [(0,blue,'Photon benchmark'),(1,orange,'Four common bins')]:
        _,a,b,c=cases[t]
        l.plot(p,c,'o-',color=col,label=label)
    l.legend(fontsize=9)
    l.set(title='Double reports at nine power splits',xlabel='Fraction sent to A',ylabel='Fraction of gates',ylim=(-.003,.061))
    h=np.arange(4)
    r.barh(h+.16,[t['upper'] for t in trials],height=.32,label='Upper limit from doubles',color=blue)
    r.barh(h-.16,[t['peak'] for t in trials],height=.32,label='Floor from marginals',color=orange)
    r.set(yticks=h,yticklabels=['Photon benchmark','Four common bins','Shared continuum','75% efficient'],
          title='Could four labels produce this maximum?',xlabel='Maximum double probability',xlim=(0,.064))
    r.invert_yaxis()
    r.legend(fontsize=8,loc='lower right')
    finish(fig,name)
if __name__=='__main__':run()
