"""Late orthogonal questions, measured preloads, and two conditional qubit projectors."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(81007)
name='priceofchoice'
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
E=np.eye(2)
def problem(c):
    global h,l,g,u,v,P,Q,f,U,L
    h,l=(1+c)/2,(1-c)/2
    u,v=np.array([[t*np.sqrt(1-c*c),0,-c] for t in [1,-1]])
    P,Q=[(E+w[0]*X+w[2]*Z)/2 for w in (u,v)]
    f=(3-np.sqrt(5+4*(u@v)))/4
    g=(f-l)/c
    L,U=-g,1+h/c+g*c
def matrix(a,b):
    w,z=[1+max(h-r,0)/c for r in (a,b)]
    x,y=[max(l-r,0)/c for r in (b,a)]
    return ((w*P+x*(E-P)+z*Q+y*(E-Q))/2+
            g*(min(a,h)+min(b,h)-1)*E)
def val(a,b):
    w,z=[1+np.maximum(h-r,0)/c for r in (a,b)]
    x,y=[np.maximum(l-r,0)/c for r in (b,a)]
    return ((w+x+y+z-np.sqrt((w-x)**2+(z-y)**2+2*(u@v)*(w-x)*(z-y)))/4
            +g*(np.minimum(a,h)+np.minimum(b,h)-1))
def score(rare,a,b,j):
    wantsA=rare^(j==1)
    need=np.where(rare,h,l)
    debt=np.maximum(need-np.where(wantsA,a,b),0)
    return debt,rare+debt/c+g*(np.minimum(a,h)+np.minimum(b,h)-1)
def grid(N):
    # Direct pure spinor projection. Optimize in blocks over all pairs in a square.
    ang=np.arange(3*N)*np.pi/(3*N)
    wave=np.stack([np.cos(ang),np.sin(ang)])
    px,py=[np.sum((e@wave)**2,axis=0) for e in (P,Q)]
    z=np.linspace(0,1,N+1)
    def r(t):
        return np.maximum(t-z,0)[:,None]/c
    first=(px*(1+r(h))+(1-py)*r(l))/2+g*np.minimum(z,h)[:,None]
    second=(py*(1+r(h))+(1-px)*r(l))/2+g*np.minimum(z,h)[:,None]
    # Same spinor required. Each reserve enters a different summand.
    return min(first.min(axis=0)+second.min(axis=0))-g
rows=[]
trials=[]
grids=[]
risk=[]
for c in [.5,1/np.sqrt(2)]:
    problem(c)
    for a,b in product([0.,l,h],repeat=2):
        M=matrix(a,b)
        eig,vec=np.linalg.eigh(M)
        assert abs(eig[0]-val(a,b))<1e-10 and eig[0]>f-1e-10
        z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        W=np.linalg.qr(z)[0]
        assert np.max(abs(np.linalg.eigvalsh(W@M@W.conj().T)-eig))<1e-10
        t=vec[:,0]
        rows.append(dict(rare=l,A=a,B=b,minimum=eig[0],p1=t@P@t,p2=t@Q@t,target=f))
    for N in [32,64,128,256,512,1024]:
        found=grid(N)
        assert found>=f-1e-10
        grids.append(dict(rare=l,steps=N,angles=3*N,minimum=found,error=found-f))
    for a,b in rng.uniform(0,2,(2048,2)):
        z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        rho=z@z.conj().T
        rho/=np.trace(rho)
        assert np.trace(rho@matrix(a,b)).real>f-1e-10
    N=480000
    j=rng.integers(2,size=N)
    radius=np.sqrt(rng.random(N))
    angle=rng.uniform(0,2*np.pi,N)
    x=radius*np.cos(angle)
    y=radius*np.sin(angle)
    point=np.stack([x,y,np.sqrt(1-radius**2)],axis=1)
    a=(1+x/np.sqrt(1-y*y))/2
    b=1-a
    bit=np.where(j==0,point@u,point@v)>0
    def run(tag,win,A,B,target):
        d,Y=score(win,A,B,j)
        assert abs(Y.mean()-target)<.004 and Y.min()>=L-1e-10 and Y.max()<=U+1e-10
        trials.append(dict(rare=l,controller=tag,n=N,rate1=win[j==0].mean(),
            rate2=win[j==1].mean(),mean_store=np.mean(A+B),shortfall=d.mean(),
            observed=Y.mean(),theory=target,se=Y.std(ddof=1)/np.sqrt(N)))
    run('disk',bit,a,b,l-g*l*l)
    assert not np.any(score(bit,a,b,j)[0]>1e-10)
    # If the setting leaks, send its eigenstate according to the affordable sign.
    before=np.where(j==0,a>h,b>h)
    assert np.all(before==bit)
    run('advance_notice',before,a,b,l-g*l*l)
    run('classical_switch',np.where(j==0,a+l>1,b+l>1),a,b,l-g*l*l)
    win=rng.random(N)<l
    run('independent_pure',win,a,b,l+(l*h*h+h*l*l)/(2*c)-g*l*l)
    run('both_full',win,h,h,f)
    for A,B in [(h,l),(l,h)]:
        w=np.linalg.eigh(matrix(A,B))[1][:,0]
        win=rng.random(N)<np.where(j==0,w@P@w,w@Q@w)
        run('conditional_high_A' if A>B else 'conditional_high_B',win,A,B,f)
    # Perfect payment with one high store, nominal rates sacrificed.
    win=(j==0)&(rng.random(N)<np.trace(P@(E-Q)))
    run('flawless_payment',win,h,l,(1-u@v)/4)
    for n in [20000,50000,100000,200000]:
        t=(f+l)/2
        margin=(f-l)/2-.008
        risk.append(dict(rare=l,gamma=g,quantum=f,geometric=l-g*l*l,cut=t,
                 score_min=L,score_max=U,n=n,systematic=.008,
                 risk=np.exp(-2*n*(margin/(U-L))**2),
                 required=int(np.ceil(np.log(100)*(U-L)**2/(2*margin**2)))))
for key,data in [('data',rows),('grid',grids),('trials',trials),('risk',risk)]:
    save(name+'-'+key,data)
fig,(a,b)=figure(name,'What can the early energy reading tell us?',(11.35,4.5))
z=np.linspace(0,1,501)
x,y=np.meshgrid(z,z)
im=a.contourf(x,y,val(x,y),30,cmap='viridis')
fig.colorbar(im,ax=a,label='Least mean score')
a.plot(z,1-z,color='white',lw=1.4,ls='--')
a.scatter([l,h,h],[h,l,h],s=32,color='white')
a.set(aspect='equal',xlabel='First reserve',ylabel='Second reserve',
      title='Any qubit prepared given the stores')
sets=[r for r in trials if r['rare']==l]
for i,r in enumerate(sets):
    col=orange if i<3 else blue
    b.barh(i,r['observed'],color=col,height=.64)
    b.scatter(r['theory'],i,zorder=2,color='black',s=14)
b.axvline(f,ls='--',color=gray)
b.set(yticks=range(8),yticklabels=['Disk rule','Early setting','Classical switch','Independent qubit',
        'Two full stores','High A','High B','Perfect payment'],xlabel='Mean score with fair late choice',
      title='Simulation and exact means (dots)')
b.invert_yaxis()
finish(fig,name)
print(risk[-1],grids[-1])
