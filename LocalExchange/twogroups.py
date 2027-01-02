"""Two grouped port sums on independent runs. Uses 85W's validated star integrator."""
from common import np,save,figure,finish,blue,orange,green,gray
from manymeters import model,speed,propagate
from scipy.stats import qmc
from scipy.special import beta
from itertools import product
name='twogroups'
def peak(A,R,m):
    # A is a lower limit, R an upper limit
    if R>=A*A:return min(1.,np.sqrt(R))
    return (A+np.sqrt((m-1)*max(0.,m*R-A*A)))/m
def floor(m,K):
    d=2*m-2;rad=np.sqrt((d-1)/(2*m))
    if 1/K>np.pi*rad:return 0.
    return np.cos(1/(2*K*rad))**(d-1)/(4*K*rad*beta(.5,d/2))
def run():
    rng=np.random.default_rng(85024)
    rows=[];trials=[];curves=[]
    cases=[([.6,.3,.1],t,'wave') for t in (8,32,128)]
    cases+=[([.25]*4,32,'wave'),([.125]*8,32,'wave'),([.6,.3,.1],32,'one')]
    for idx,(pp,T,kind) in enumerate(cases):
        p=np.array(pp);m=len(p);g=np.ones(m)
        if kind=='one':g[1:]=0.
        v=qmc.Sobol(m-1,scramble=True,seed=85030+(6 if kind=='one' else idx)).random_base2(10)
        X=np.diff(np.sort(v,axis=1),axis=1,prepend=0.,append=1.)
        q=propagate(X,p,T,g,12*T+48)
        q=np.maximum(q,0);q/=q.sum(1)[:,None]
        a=q[:,1:].mean(0)
        K=speed(p)*T
        B=floor(m,K)
        ps=np.linspace(0,1,101)
        ys=np.array([model(m,t,K) for t in ps])
        assert max(np.diff(ys,n=2))<1.e-10
        assert min(ys-B*np.minimum(ps,1-ps))>-1.e-10
        if idx==0:
            for t,z in zip(ps,ys):
                curves.append(dict(mean=t,optimal=z,chord=B*min(t,1-t)))
        for lab,source,wt in [(kind,q,np.ones(len(q))/len(q)),('exclusive',np.eye(m+1),q.mean(0))]:
            x=source[:,1:]
            tot=x.sum(1)
            s=tot**2-(x*x).sum(1)
            A=wt@tot;S=wt@s;C=wt@(tot*(1-tot));R=a@a
            top=peak(A,R,m)
            M=np.array(list(product((-1.,1.),repeat=m)))
            zz=x@M.T
            assert abs((wt@(tot**2))-wt@(zz**2).mean(1)-S)<1.e-11
            assert abs(((wt@zz)**2).mean()-R)<1.e-11
            assert top>=a.max()-1.e-10
            direct=max(0.,sum(model(m,t,K) for t in a)-C)
            weak=max(0.,B*(A-R)-C)
            reduced=max(0.,B*(A-max(0.,2*top-1))-C)
            assert reduced<=direct+1.e-9
            if lab=='one':assert reduced==0.
            if lab!='exclusive':assert S>=reduced-1.e-9
            N=65536
            i,j=rng.choice(len(x),size=(2,N),p=wt)
            U,V=rng.integers(len(M),size=(2,N))
            u=zz[i,U];v=zz[j,U]
            for what,w in [('correct',u*v),('new_group',u*zz[j,V]),('repeat',u*u),('all_one_side',tot[i]*tot[j])]:
                maskscore=(tot[i]**2-u**2 if what!='all_one_side' else 0*u)
                trials.append(dict(m=m,T=T,source=kind,case=lab,test=what,N=N,
                        R_true=R,R_hat=w.mean(),SE=w.std(ddof=1)/np.sqrt(N),
                        S_true=S,S_hat=maskscore.mean(),S_SE=maskscore.std(ddof=1)/np.sqrt(N)))
            rows.append(dict(m=m,T=T,source=kind,case=lab,A=A,R=R,C=C,S=S,top=top,
                         true_max=a.max(),coefficient=B,individual=direct,coarse=weak,grouped=reduced))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-curve',curves)
    fig,(a,b)=figure(name,'Testing the whole array with two groups and the center',(10.8,3.75))
    t=[r['mean'] for r in curves]
    for key,col,l in [('optimal',blue,'One mean known'),('chord',orange,'Straight lower bound')]:
        a.plot(t,[r[key] for r in curves],color=col,label=l)
    a.set(xlabel='Mean in a single port',ylabel='Contribution before center correction',title='Three ports at duration eight')
    a.legend(fontsize=8)
    indices=np.arange(5)
    for i,key,col,lab in [(0,'individual',blue,'Every mean'),(1,'grouped',green,'Two groups')]:
        b.bar(indices+(.34*i-.17),[r[key] for r in rows[0:10:2]],.34,color=col,label=lab)
    b.set(xticks=indices,xticklabels=['3 / 8','3 / 32','3 / 128','4 / 32','8 / 32'],
           xlabel='Ports / duration',ylabel='Required sharing score',title='Cost of using fewer readings')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
