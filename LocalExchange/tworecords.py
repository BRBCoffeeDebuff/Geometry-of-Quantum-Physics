"""Two private preparations and all gate patterns. No threshold formula in trajectory generation."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
name='tworecords'
seed=88301
def ket(p,s):return np.array([np.sqrt(1-p),s*np.sqrt(p)])
def density(p,q,same=False):
    a=np.zeros((4,4))
    for s,t in product([-1,1],repeat=2):
        v=np.kron(ket(p,s),ket(q,s if same else t))
        a+=np.outer(v,v)/4
    return a
def transfer(h,d):
    # integer bits report port 0 then port 1. Index 3 counts two clicks at one site.
    T=np.zeros((4,2))
    for label,through,f,g in product(range(2),repeat=4):
        y=(through<<label)|f|(g<<1)
        T[y,label]+=(h if through else 1-h)*d**(f+g)*(1-d)**(2-f-g)
    assert abs(T.sum(0)-1).max()<1e-13
    return T
def risk(P):return P[1,2]+P[2,1]
def trials(rng,N,p,q,r,h,d,control):
    def click(port):
        signal=(rng.random(N)<h).astype(np.int8)<<port.astype(np.int8)
        dark=rng.random((2,N))<d
        return signal|dark[0].astype(np.int8)|(dark[1].astype(np.int8)<<1)
    x=rng.random(N)
    y=np.where(rng.random(N)<r,x,rng.random(N))
    a,b=(rng.random(N)<p,rng.random(N)<q) if control else (p,q)
    i=click(x<a);j=click(y<b)
    return np.bincount(4*i+j,minlength=16).reshape(4,4)/N
def study():
    rng=np.random.default_rng(seed)
    R=[];A=[];B=[]
    H=np.array([[1,1],[1,-1]])/np.sqrt(2);V=np.kron(H,H)
    for k,(p,q,r,h,d) in enumerate([(.7,.7,.1,.72,.0001),(.7,.7,1,.72,.0001),(.5,.5,1,1,0),
           (.19,.86,.63,.57,.002),(.0,.7,1,.72,.0001),(.42,.67,.73,0,.005),(.7,.7,0,.72,.0001)]):
        rho=density(p,q);pop=np.outer([1-p,p],[1-q,q])
        sigma=np.diag(pop.ravel())
        rel=np.max(abs(rho-sigma));assert rel<1.e-11
        # A joint analyzer with an entangling unitary, then classical correlated output patterns.
        z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        U=np.linalg.qr(z)[0];D=rng.dirichlet(np.ones(16),4)
        probs=lambda x:np.real(np.diag(U@x@U.conj().T))@D
        gap=max(abs(probs(rho)-probs(sigma)))
        assert gap<1e-11
        T=transfer(h,d);P=T@pop@T.T
        shared=np.array([[1-max(p,q),max(0,q-p)],[max(0,p-q),min(p,q)]])
        Q=T@((1-r)*pop+r*shared)@T.T
        theory=2*r*(min(p,q)-p*q)*(h*(1-d))**2
        assert abs(risk(P)-risk(Q)-theory)<1.e-12
        N=400000
        baseline=trials(rng,N,p,q,r,h,d,True)
        observed=trials(rng,N,p,q,r,h,d,False)
        for sim,goal in [(baseline,P),(observed,Q)]:
            se=np.sqrt(np.maximum(0,goal*(1-goal))/N)
            assert np.all(abs(sim-goal)<=6*se+1.e-5)
        r1=risk(P);r2=risk(Q)
        err=np.sqrt((r1*(1-r1)+r2*(1-r2))/N)
        delta=risk(baseline)-risk(observed)
        assert abs(delta-theory)<=6*err+1e-5
        R.append(dict(case=k,p=p,q=q,r=r,transmission=h,dark=d,independent=r1,shared=r2,contrast=theory,
            simulated=delta,se=err,per_arm=N,density_error=rel,joint_readout_error=gap))
        for i,j in product(range(4),repeat=2):
            A.append(dict(case=k,A=i,B=j,control=P[i,j],common=Q[i,j],
                     control_draw=baseline[i,j],common_draw=observed[i,j]))
        rho2=density(p,q,True)
        gap2=np.abs(np.linalg.eigvalsh(rho2-sigma)).sum()/2
        cross=np.diag(V@(sigma-rho2)@V.T)
        assert abs(gap2-cross[1]-cross[2])<1e-11
        B.append(dict(p=p,q=q,public_label=1.,same_sign_trace=gap2,wrong_in_X=cross[1]+cross[2],
                      two_photons_split=density(p,p,True)[1,1]*2,exact_source=rel))
    save(name+'-data',R);save(name+'-trials',A);save(name+'-broken',B)
    return R
def chart(rows):
    fig,(a,b)=figure(name,'Two records can test a shared choice without reading its cause',(11.1,4.1))
    for i,c,l in [(6,blue,'independent'),(0,green,'10% shared'),(1,orange,'always shared')]:
        u=rows[i]['r'];P=np.array([.09,.21,.21,.49])+u*.21*np.array([1,-1,-1,1])
        a.bar(np.arange(4)+{6:-.24,0:0,1:.24}[i],100*P,.22,color=c,label=l)
    a.set(xticks=range(4),xticklabels=['00','01','10','11'],xlabel='True pair of port labels',
          ylabel='Probability (%)',title='Two 70/30 inputs, before loss')
    a.legend(fontsize=8)
    y=np.linspace(0,1,301)
    for h,c in [(1,blue),(.72,green),(.4,orange)]:
        b.plot(100*y,42*y*(h*.9999)**2,color=c,label=f'transmission {h:.0%}')
    b.scatter(10,100*rows[0]['contrast'],color=green)
    b.annotate('2.18 points',xy=(10,2.18),xytext=(5,16),arrowprops={'arrowstyle':'->','color':gray})
    b.set(xlabel='Trials reusing a threshold (%)',ylabel='Drop in opposite clicks (points)',
          title='Every gate stays in the denominator')
    b.legend(fontsize=8)
    for ax in (a,b):ax.grid(axis='y',alpha=.2)
    finish(fig,name)
if __name__=='__main__':chart(study())
