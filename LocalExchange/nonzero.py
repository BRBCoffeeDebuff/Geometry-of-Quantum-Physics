"""A diagnostic in a complex parameter plane, plus a separate physical intensity table."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import expm
name='nonzero'
def setup(p,T,k,w,mode='sin'):
    p=np.array(p);m=len(p)
    x=p.astype(complex)
    x[k]=p[k]*w/(1-w);x[(k+1)%m]+=p[k]-x[k]
    det=x/(x+p);det[k]=w
    return make(det,T,k,T*np.imag(w),mode)
def make(det,T,k,L,mode):
    m=len(det)
    base=np.diag(np.r_[0.,-1j*T*det])-L*np.eye(m+1)
    def A(s):
        B=base.copy()
        B[0,0]+=-1j*T*(-.2+1.4*s*s*(3-2*s))
        B[1:,0]=B[0,1:]=-1j*T*.4/np.sqrt(m)*(1 if mode=='flat' else np.sin(np.pi*s)**2)
        if mode=='off':B[k+1,0]=B[0,k+1]=0.
        return B
    return A
def integrate(A,n=None,reverse=False,tol=5.e-12):
    v=np.eye(len(A(0)),dtype=complex)[0]
    if n:
        for j in range(n):
            t=(j+.5)/n
            v=expm(A(1-t if reverse else t)/n)@v
        return v
    sol=solve_ivp(lambda s,f:A(1-s if reverse else s)@f,(0.,1.),v,method='DOP853',
                  rtol=tol,atol=1.e-26,t_eval=[1])
    assert sol.success
    return sol.y[:,-1]
def complex_test():
    logs=[];slices=[];real=[]
    base=[.7,.3]
    for tag,p,T,k,mode in [('two',base,4,0,'sin'),('other',base,8,1,'sin'),
          ('three',[.6,.3,.1],4,1,'sin'),('weak',[.99,.01],8,1,'sin'),
          ('eight',[1/8]*8,4,3,'sin'),('off',base,4,0,'off'),('flat',base,4,0,'flat')]:
        for L in 2**np.arange(4,10):
            A=setup(p,T,k,1j*L/T,mode)
            a=integrate(A);u=integrate(A,reverse=True)
            b=integrate(A,tol=1.e-13)
            c=-1j*T*.4/np.sqrt(len(p))
            d=2*c*np.pi**2/L**3
            e=c/L if mode=='flat' else d
            dy=a[k+1]/e;db=u[k+1]/e;dc=a[0]/e**2
            if L==512 and mode!='off':
                assert max(abs(dy-1),abs(db-1),abs(dc-1))<.1,(tag,dy,db,dc)
            logs.append(dict(tag=tag,T=T,m=len(p),pole=k+1,L=L,center_re=dc.real,center_im=dc.imag,
                           leaf_re=dy.real,leaf_im=dy.imag,center_err=abs(dc-1),leaf_err=abs(dy-1),
                           reverse_err=abs(db-1),refine=max(abs((b[0]-a[0])/e**2),abs((b[k+1]-a[k+1])/e)),
                           wrong_flat=abs(a[0]/d**2)))
            if L==16 and tag in ['two','other','three','eight']:
                for n in [128,512,1024]:
                    z=integrate(A,n=n)
                    err=max(abs(z[0]/a[0]-1),abs(z[k+1]/a[k+1]-1))
                    slices.append(dict(tag=tag,n=n,relative=err))
                    if n==1024:assert err<.001,(tag,err)
        if tag in ['two','three']:
            for w in [4,8,16,32,64,128]:
                A=setup(p,T,k,float(w),mode)
                real.append(dict(tag=tag,w=w,forward=abs(integrate(A)[k+1]),reverse=abs(integrate(A,reverse=True)[k+1])))
    save(name+'-data',logs);save(name+'-trials',slices);save(name+'-real',real)
    return logs
def test():
    logs=complex_test();rows=[];p=np.array([.7,.3])
    fig,(a,b)=figure(name,'Is the remainder ever exactly zero for a whole interval?',(11.5,4.2))
    for tag,col,lab in [('two',blue,'Two branches'),('weak',orange,'Weak link gain'),('eight',green,'Eight branches')]:
        r=[i for i in logs if i['tag']==tag]
        a.loglog([i['L'] for i in r],[i['center_err'] for i in r],color=col,marker='o',label=lab)
    a.axhline(.1,color=gray,ls='--',lw=1)
    a.set(title='Proof check outside the physical domain',xlabel='Imaginary parameter λ',ylabel='Scaled central amplitude error')
    a.legend(fontsize=8)
    for T,col in [(4,blue),(8,orange),(32,green)]:
        xx=np.linspace(0,1,101);q=[]
        for x in xx:
            r=np.array([x,1-x])
            v=integrate(make(r/(p+r),T,0,0,'sin'))
            y=abs(v)**2
            assert abs(sum(y)-1)<1.e-9
            q.append(y[0])
            rows.append(dict(T=T,x=x,center=y[0],leaf1=y[1],leaf2=y[2]))
        b.semilogy(xx,q,color=col,label=f'T = {T}')
    b.set(title='Physical wave with gains 70/30',xlabel='Initial share X',ylabel='Central intensity / N')
    b.legend(fontsize=8,ncol=3,loc='lower left')
    save(name+'-grid',rows);finish(fig,name)
if __name__=='__main__':test()
