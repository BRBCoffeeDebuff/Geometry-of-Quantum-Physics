"""Inversion of relative phase noise, with an independent partial-transpose check."""
from common import np,save,figure,finish,blue,orange,green
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

grid=2*np.pi
rows,tests=[],[]
cases={"weak":(.08,.8,.75,1e-4,1e-4),"bright":(1.,.95,.95,1e-4,1e-4),
       "held":(.37,.54,.93,.002,.0004),"ideal":(1.,1.,1.,0.,0.),"lost":(.3,.8,0.,.002,0.)}

def radii(case):
    mu,a,b,x,y=case
    D=np.sqrt(1+mu*(a+b-a*b))
    H=np.sqrt((1+mu*a)*(1+mu*b))
    return mu/(1+mu),(H-D)/(H+D),(1-x)*(1-y)/(D*H)

def signal(case,angles,weights,m):
    mu,a,b,x,y=case
    theta=grid*np.arange(m)/m
    ov=abs(1+np.exp(1j*(theta[:,None]+angles)) )**2/4
    silent=(1-x)*(1-y)/((1+mu*a)*(1+mu*b)-mu*(1+mu)*a*b*ov)
    return silent@weights

def moment(angles,weights,k):
    return np.exp(1j*np.outer(k,angles))@weights

def partial_transpose(z,angles,weights,cut):
    # Build all occupied matrix elements, exchange the two B labels,
    # discover connected components numerically and diagonalize them.
    out=[]
    for n in range(cut+1):
        m=n+1
        i,j=np.indices((m,m)).reshape(2,-1)
        v=np.exp(1j*np.outer(np.arange(m),angles))
        kernel=(v*weights)@v.conj().T
        M=coo_matrix((kernel.ravel(),(m*i+j,m*j+i)),shape=(m*m,m*m)).tocsr()
        count,labels=connected_components(abs(M),directed=False)
        dense=M.toarray()
        slices=[np.flatnonzero(labels==k) for k in range(count)]
        vals=np.concatenate([np.linalg.eigvalsh(dense[np.ix_(t,t)]) for t in slices])
        out.append(-np.minimum(vals,0.).sum()*(1-z)**2*z**n)
    return np.cumsum(out)

for name,case in cases.items():
    z,r,q=radii(case)
    assert 0<=r<z
    for k in range(1,17):
        angles=.38+grid*np.arange(k)/k
        direct=signal(case,angles,np.ones(k)/k,1024)
        b=q*r**k
        assert abs((np.fft.fft(direct)/1024)[k]-b*np.exp(.38j*k))<1e-12
        rows.append(dict(setting=name,phase_points=k,z=z,r=r,mean_silence=q,
                         harmonic=b,negativity=z**k/(1-z**k),max_change=2*b/(1-r**k),
                         exponent=np.log(z)/np.log(r) if r else 'undefined'))
    for law,angles,weights in [
        ("flip",[0.,np.pi],[.5,.5]),("held",[.37,1.1,4.87],[.17,.6,.23]),
        ("aligned",[0.],[1.]),("three",grid*np.arange(3)/3+.74,np.ones(3)/3)]:
        angles,weights=np.asarray(angles),np.asarray(weights)
        k=np.arange(1,121)
        exact=(z**k)@abs(moment(angles,weights,k))
        coeff=q*r**k[:4]*moment(angles,weights,k[:4])
        vals=partial_transpose(z,angles,weights,18)
        for n in (4,9,18):
            L=n+1
            bound=.5*z**L*((1-z)*L*(L+1)+(2*L+1)*z+z*(1+z)/(1-z))
            err=abs(exact-vals[n])
            assert err<bound+1e-9
            tests.append(dict(setting=name,law=law,check="partial transpose",size=n,
                              expected=exact,error=err,tail=bound))
        for m in (10,16,64,128):
            silent=signal(case,angles,weights,m)
            err=max(abs(np.fft.fft(silent)[1:5]/m-coeff))
            alias=q*(r**(m-4)+r**(m+4))/(1-r**m)
            assert err<alias+1e-12 and (m<64 or err<1e-9)
            tests.append(dict(setting=name,law=law,check="quadrature",size=m,
                              expected=abs(coeff[1]),error=err,tail=alias))
        if law=="flip" and name=="bright":
            print("flip, bright: second coefficient, negativity",coeff[1],exact)
save("fading-data",rows)
save("fading-tests",tests)
fig,(a,b)=figure("fading","A faint fringe can conceal stronger correlations")
for ax,name,title in [(a,"weak","Mean per mode 0.08"),(b,"bright","Mean per mode 1")]:
    data=[s for s in rows if s["setting"]==name and s["phase_points"]<=9]
    for key,label,col in [("negativity","Negativity",blue),("max_change","Largest change in probability",orange)]:
        ax.semilogy(range(1,10),[s[key] for s in data],"o-",label=label,color=col,ms=4)
    ax.set_title(title,fontsize=10)
    ax.set_xlabel("Equally likely, equally spaced phases")
    ax.set_xticks(range(1,10))
    ax.legend(fontsize=8)
a.set_ylabel("Size on a logarithmic scale")
finish(fig,"fading")
