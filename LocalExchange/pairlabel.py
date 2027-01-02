"""Two-setting test of a joint label and beam, with no signal detector calibration."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta,binom
from scipy.linalg import expm
from scipy.optimize import brentq
name="pairlabel"
rng=np.random.default_rng(8318)
f=1e-5
settings=(.25,.1,.5,2/3)
b0,b1=1.,.28
n=100000


def witness(u,p00,p01):
    return b0*u/2+p00/(2*b0*(1-f))+b1*(1-u)/2+p01/(2*b1*(1-f))


def model(x,y,z,t,noise=f):
    # y is effective direct reference sensitivity and z the signal setting.
    u=(1-noise)*(1-x)/(1-x*(1-z))
    r=(1-noise)*(1-x)/(1-x*(1-y))
    joint=(1-noise)**2*(1-x)/(1-x*(1-y)*(1-z))
    clear=(1-noise)**2/(1+t*(1+x)/(1-x))
    return np.array([u,joint,r-joint,clear])


def summation(x,y,z,t,last):
    a=np.arange(last+1)
    w=(1-x)*x**a
    R=(1-f)*(1-y)**a
    A=(1-f)*(1-z)**a
    b=(1+x)/2
    return [w@A,w@(R*A),w@(R*(1-A)),(1-b)*b**a@((1-f)**2*(1-t)**a)]


def comparison(x,y,z,t,noise=f):
    u,p00,p01,T=model(x,y,z,t,noise)
    c=np.sqrt(u*p00/(1-f))+np.sqrt(max(0,(1-u)*p01/(1-f)))
    return dict(x=x,ref=y,signal=z,tap=t,false_click=noise,label_quiet=u,
                joint_no=p00,R_no_A_yes=p01,clear=T,conditional=c,ideal_margin=T-c,
                score=witness(u,p00,p01),margin=T-witness(u,p00,p01))


def tap(x,z):
    return 1-np.sqrt(1-x*z/(1+x))


def random_case(x,y,d,product,quiet):
    # Generate a joint label with subnormalized pure vectors for each branch.
    def rnd(d):
        a=rng.normal(size=d)+1j*rng.normal(size=d)
        return a/np.linalg.norm(a)
    w=rng.dirichlet(np.ones(2))
    prob=np.zeros(2)
    true=T=0.
    s=1/(1+x)
    for i in range(2):
        if product:
            psi=np.outer(rnd(d),rnd(d))
        else:
            psi=rnd((d,d))
        if quiet:
            psi[:]=0.
            psi[0]=rnd(d)
        for k in range(2*d-1):
            j=np.arange(k+1)
            ids=j[(j<d)&(k-j<d)]
            off=np.sqrt(j[1:]*j[1:][::-1])
            A=np.diag(off,-1)
            U=expm(np.arctan(np.sqrt(x))*(A-A.T))
            if quiet and k<d:
                psi[ids,k-ids]=psi[0,k]*U[:,0]
            v=np.zeros(k+1,complex)
            v[ids]=psi[ids,k-ids]
            out=abs(U.T@v)**2
            prob[i]+=w[i]*(1-f)*((1-y)**j@abs(v)**2)
            true+=w[i]*sum(out[1:])
            T+=w[i]*(1-tap(x,y))**k*out[0]
    c=np.sqrt(w@np.ones(2))*np.sqrt(w*prob/(1-f)).sum()
    assert T<=c+np.sqrt(true)+1e-8
    return dict(x=x,ref=y,d=d,kind='dark' if quiet else ('product' if product else 'joint'),
                weighted=T,conditional=c,slack=c+np.sqrt(true)-T,lit=true)


# Design: compare a difference of two bounded sample means.
width=max(b0/2+1/(2*b0*(1-f)),b1/2+1/(2*b1*(1-f)))-min(b0,b1)/2
radius=np.sqrt((1+width**2)*np.log(200)/(2*n))
e=beta.isf(.005,6,n-5)/.9
threshold=radius+np.sqrt(e)+.1*e
assert threshold<.024 and .096>tap(.25,.91)
power=[]
for y,z,t,noise in [(.9,.9,.096,f),(.9,.9,.106,f),(.9,.8,.096,f),(.9,.5,.096,f),
                    (.9,.0,.096,f),(.9,.9,.096,5e-5),(.9,.9,.096,1e-4),
                    (.9,.9,.096,0.),(.91,.9,.096,f)]:
    row=comparison(.25,y,z,t,noise)
    tail=np.exp(-2*n*max(0,row['margin']-.024)**2/(1+width**2))
    dark=binom.sf(5,n,noise)
    power.append(dict(**row,difference_tail=tail,dark_tail=dark,
                      pass_lower=max(0,1-tail-dark)))
save(name+"-trials",power)
assert power[0]["pass_lower"]>.99
save(name+"-data",[dict(n=n,width=width,tap_min=tap(.25,.91),eps=e,
                        path_term=np.sqrt(e)+.1*e,radius=radius,threshold=threshold,
                        adopted=.024,expected=power[0]["margin"],power=power[0]["pass_lower"])])

checks,grid,controls,roots=[],[],[],[]
for x in settings:
    for y in (.4,.7,.9,1.):
        for z in (0.,.25,.5,.7,.9,1.):
            t=tap(x,y)
            ref=model(x,y,z,t)
            for cutoff in (12,48,128,256):
                diff=np.max(abs(summation(x,y,z,t,cutoff)-ref))
                assert cutoff<256 or diff<1.e-8
                checks.append(dict(x=x,ref=y,signal=z,tap=t,cutoff=cutoff,max_error=diff))
            grid.append(comparison(x,y,z,t))
        for d in [2,5,9]:
            for product,quiet in [(True,False),(False,False),(False,True)]:
                controls.extend(random_case(x,y,d,product,quiet) for _ in range(3))
    # Locate sign changes for the ideal square-root test only.
    def margin(y,z):
        return comparison(x,y,z,tap(x,y),0.)['ideal_margin']
    for key,gfun in [('same',lambda z:margin(z,z)),('fixed_ref_90',lambda z:margin(.9,z))]:
        pts=np.linspace(.01,1,200)
        vals=[gfun(t) for t in pts]
        for l,r,m,k in zip(pts,pts[1:],vals,vals[1:]):
            if m*k<0:
                roots.append(dict(x=x,kind=key,left=l,right=r,root=brentq(gfun,l,r)))
save(name+'-cutoff',checks)
save(name+'-joint',controls)
save(name+'-grid',grid)
save(name+'-roots',roots)
# Pure dark label components in fixed total sectors saturate the inequality.
attain=[]
for y in [.4,.9,1.]:
    for l,r in [(0,2),(1,12),(3,50)]:
        alpha=.2
        v=(1-y*alpha)**np.array([l,r])
        p=np.array([.75,.25])
        a=p@np.sqrt(v)
        proj=0
        for k,q in zip([l,r],p):
            j=np.arange(k+1)
            proj+=q*np.sqrt(binom.pmf(j,k,alpha)@((1-y)**j))
        assert abs(a-proj)<1e-9
        attain.append(dict(ref=y,first=l,second=r,both=a,conditional=proj))
save(name+'-sharp',attain)

fig,(a,b)=figure(name,"Could a single apparatus have produced both records?",(10.6,4.25))
z=np.linspace(.01,1,231)
for y,c,label in [(.9,blue,'Reference at 90%'),(1.,green,'Ideal reference'),(.7,orange,'Reference at 70%')]:
    line=[comparison(.25,y,q,tap(.25,y),0.)['ideal_margin'] for q in z]
    a.plot(z,line,c=c,label=label)
a.axhline(0,ls=':',c=gray)
a.set(xlabel='Signal sensitivity used to predict the data',ylabel='Excess double silence',
      title='Matched taps and perfect cancellation')
a.legend(fontsize=8,loc='upper left')
line=np.array([comparison(.25,.9,q,.096)['margin'] for q in z])
b.plot(z,line,c=blue,label='Predicted difference')
b.axhline(.024,c=orange,ls='--',label='Required difference')
b.plot([.9],[power[0]['margin']],'o',c=green,label='Primary example')
b.set(xlabel='Signal sensitivity used to predict the data',ylabel='Excess over the fixed score',
      title='The preselected test at 100,000 per setting')
b.legend(fontsize=8,loc='upper left')
for ax in a,b:
    ax.grid(alpha=.19)
finish(fig,name)
