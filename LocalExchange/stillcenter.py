"""Short constant star versus the original sweep. No winner enters the ODE."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp

name = 'stillcenter'
rng = np.random.default_rng(74016)


def binary(x,p):
    return np.column_stack((x/(x+p),(1-x)/(2-p-x)))


def mid(n):
    return (np.arange(n)+.5)/n


def eigen(d,T=1,center=-.2,strength=.4,tilt=0.):
    n,m = d.shape
    H = np.zeros((n,m+1,m+1))
    H[:,0,0] = center
    b = np.full(m,strength/np.sqrt(m))
    b[0] *= 1+tilt
    H[:,0,1:] = H[:,1:,0] = b
    j = np.arange(1,m+1)
    H[:,j,j] = d
    f,U = np.linalg.eigh(H)
    y = np.einsum('nij,nj->ni',U,U[:,0]*np.exp(-1j*T*f))
    assert abs((abs(y)**2).sum(1)-1).max()<1e-10
    return abs(y[:,1:])**2


def direct(d,T=1,moving=False,tol=1e-10):
    n,m = d.shape
    z = np.zeros((m+1,n),complex)
    z[0] = 1
    def ode(t,z):
        s = t/T
        a = -.2+1.4*s*s*(3-2*s) if moving else -.2
        b = .4/np.sqrt(m)*(np.sin(np.pi*s)**2 if moving else 1)
        y = z.reshape(m+1,n)
        out = np.empty_like(y)
        out[0] = a*y[0]+b*y[1:].sum(0)
        out[1:] = d.T*y[1:]+b*y[0]
        return -1j*out.ravel()
    sol = solve_ivp(ode,(0,T),z.ravel(),method='DOP853',rtol=tol,
                    atol=tol*.005,t_eval=[T])
    assert sol.success
    y = sol.y[:,-1].reshape(m+1,n)
    assert np.max(abs((abs(y)**2).sum(0)-1))<1e-7
    return abs(y[1:].T)**2


def margins(left,right,m=2):
    # For left < right, bounds on q(left)-q(right).
    b2 = .16/m
    return (.84*b2/6*(np.cos(.2+left)-np.cos(.2+right)),
            b2/6*(right-left)*((right+left)/2+11/35))


def summarize(d,q):
    m = d.shape[1]
    i = np.argsort(d,axis=1)
    v = np.take_along_axis(d,i,axis=1)
    y = np.take_along_axis(q,i,axis=1)
    diff = -np.diff(y,axis=1)
    low,hi = margins(v[:,:-1],v[:,1:],m)
    return dict(wrong=np.mean((diff< -1e-13).any(1)),left_label=np.mean(q[:,0]>q[:,1]),
                max_low_violation=np.max(low-diff),max_high_violation=np.max(diff-hi),
                min_margin=diff.min(),center=1-q.sum(1).mean(),
                top=y[:,0].mean(),all_transfer=q.sum(1).mean())


rows = []
for p in [.7,.02]:
    for n in [512,2048,8192]:
        x = mid(n)
        d = binary(x,p)
        q = eigen(d)
        r = summarize(d,q)
        assert r['wrong']==0 and max(r['max_low_violation'],r['max_high_violation'])<1e-10
        rows.append(dict(type='static',p=p,T=1,n=n,**r))
        for T in [1,8,16,32,128]:
            # Use smaller grids to monitor the longer moving controls.
            if T>=16 and n>2048:
                continue
            z = direct(d,T,True)
            data = summarize(d,z)
            # Margin columns are only meaningful for the nominal static pulse.
            data['max_low_violation'] = data['max_high_violation'] = ''
            rows.append(dict(type='sweep',p=p,T=T,n=n,**data))
            if p==.7 and n==8192 and T==1:
                old,new,xx = z,q,x
save(name+'-data',rows)

checks = []
for m in [2,3,4,8,16]:
    d = rng.uniform(size=(2048,m))
    d[0,:2] = [.5,.5]
    d[1,:2] = [.5,.50000001]
    d[2,:2] = [0.,1.]
    q = eigen(d)
    ode = direct(d[:51])
    err = abs(q[:51]-ode).max()
    s = summarize(d,q)
    assert err<1e-8 and abs(q[0,0]-q[0,1])<1e-10
    assert abs(q[1,0]-q[1,1])>0 and s['wrong']==0
    assert max(s['max_low_violation'],s['max_high_violation'])<1e-10
    s.pop('left_label')
    checks.append(dict(m=m,rows=len(d),max_solver_error=err,
                       tie=abs(q[0,0]-q[0,1]),close=q[1,0]-q[1,1],**s))
save(name+'-checks',checks)

control = []
d = binary(mid(8192),.7)
for label,args in [('zero',{'strength':0}),('above',{'center':1.2}),
                   ('imbalance',{'tilt':.01}),('long',{'T':16}),
                   ('very long',{'T':32}),('static',{})]:
    q = eigen(d,**args)
    wrong = (q[:,0]-q[:,1])*(d[:,1]-d[:,0])<0
    control.append(dict(case=label,n=len(d),wrong=wrong.mean(),blank=(q.sum(1)==0).mean(),
                        left=(q[:,0]>q[:,1]).mean(),mean_center=1-q.sum(1).mean()))
save(name+'-controls',control)
points = []
for p in [.7,.02]:
    d = binary(np.r_[np.linspace(0,1,41),.1,.35,.9,p],p)
    for T in [1,8,16,32,128]:
        v = direct(d,T,True)
        ref = direct(d,T,True,tol=2e-12)
        err = abs(v-ref).max()
        assert err<1e-8
        for i,x in enumerate([.1,.35,.9,p]):
            a,b = ref[-4+i]
            points.append(dict(p=p,x=x,T=T,left=a,right=b,contrast=a-b,
                               solver_error=err,wrong=int((p-x)*(a-b)<0)))
save(name+'-sweep',points)

resolution = []
# Bound unresolved fraction by the inequalities at each x, with a quadrature
# grid independent of the T=1 moving pulse scan.
for n in [8192,65536]:
    x = mid(n)
    d = binary(x,.7)
    q = eigen(d)
    low,hi = margins(d.min(1),d.max(1))
    delta = q[:,0]-q[:,1]
    for err in [0.,1e-6,1e-5,.0001,.0005,.001,.002,.005,.01]:
        res = np.mean(abs(delta)<=2*err)
        resolution.append(dict(n=n,error_per_arm=err,unresolved=res,
                               unresolved_at_least=(hi<=2*err).mean(),
                               unresolved_at_most=(low<=2*err).mean(),
                               left_certain=(delta>2*err).mean(),
                               right_certain=(delta< -2*err).mean()))
save(name+'-resolution',resolution)

# Prospective calibrated mean test. X is fixed, so no input sampling uncertainty.
d = binary(np.array([.35]),.7)
q = eigen(d)[0]
gap = q[0]-q[1]
fmin, fmax = margins(*d[0])
assert fmin<gap<fmax and fmin>2e-4
bias = .0001
cut = fmin/2
n0 = int(np.ceil(2*np.log(1000)/(cut-bias)**2))
trials = []
for n in [100000,1000000,n0]:
    for label,mu in [('zero',bias),('minimum',fmin-bias),('nominal',gap-bias)]:
        data = 2*rng.binomial(n,(1+mu)/2,20000)/n-1
        trials.append(dict(case=label,n=n,bias=bias,left=q[0],right=q[1],
                           delta=gap,lower=fmin,upper=fmax,cut=cut,
                           width=np.sqrt(2*np.log(1000)/n),above=(data>cut).sum(),
                           repeats=len(data)))
save(name+'-trials',trials)
fig,(a,b) = figure(name,'A short fixed tone orders the ports while most of the action stays home',(11.4,4.2))
for ax,q,col,title in [(a,old,orange,'Original sweep, duration 1'),
                       (b,new,blue,'Fixed center, duration 1')]:
    y = 1e3*(q[:,0]-q[:,1])
    ax.axhline(0,color=gray,lw=.9)
    ax.axvline(.7,color=gray,lw=1,ls=':')
    ax.plot(xx,y,color=col,lw=2.2)
    ax.fill_between(xx,0,y,where=y*(.7-xx)<0,color=orange,alpha=.21)
    ax.set(xlim=(0,1),xlabel='Residual share x',ylabel='First minus second (× 0.001)',title=title)
    ax.text(.03,.95,'First expected',transform=ax.transAxes,color=gray,va='top',fontsize=9)
    ax.text(.97,.95,'Second expected',transform=ax.transAxes,color=gray,va='top',ha='right',fontsize=9)
    ax.set_ylim(ax.get_ylim()[0],ax.get_ylim()[1]*1.35)
finish(fig,name)
