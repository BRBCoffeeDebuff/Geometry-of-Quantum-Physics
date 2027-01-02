"""Compare complete Hamiltonian least squares to a graph construction."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import null_space
from scipy.integrate import solve_ivp,simpson
name='loopbudget'
def full(n,edges,z,dz):
    # Real orthonormal coordinates for tr(H^2)/2
    def unit(i,j):
        a=np.zeros((n,n),complex)
        a[i,j]=1
        return a
    basis=np.array([np.sqrt(2)*unit(i,i) for i in range(n)]+
                  [b for i,j in edges for b in
                   (unit(i,j)+unit(j,i),1j*(unit(i,j)-unit(j,i)))])
    v=-1j*(basis@z).T
    m=np.vstack((v.real,v.imag))
    y=np.r_[dz.real,dz.imag]
    x=np.linalg.lstsq(m,y,rcond=1.e-11)[0]
    ell=np.array([2*(z[i].conj()*basis[:,i,j]*z[j]).imag for i,j in edges])
    return ell@x,np.linalg.norm(ell@null_space(m,rcond=1.e-11),axis=1),np.linalg.norm(y-m@x)
def graph(n,edges,z,dz):
    b=np.stack([np.eye(n)[i]-np.eye(n)[j] for i,j in edges],axis=1)
    c=np.array([4*abs(z[i]*z[j])**2 for i,j in edges])
    g=np.linalg.pinv((b*c)@b.T,hermitian=True)
    v=c*(b.T@g@(2*(z.conj()*dz).real))
    rad=c*(1-c*np.diag(b.T@g@b))
    assert rad.min()>-1.e-12
    return v,np.sqrt(np.where(rad<1.e-12,0,rad))
def driver(t,k):
    s,c=np.sin(t),np.cos(t)
    l=.5+k*s*c
    return np.array([[0,-l*s,l-1],[l*s,0,-l*c],[1-l,l*c,0.]])
def run():
    edges=[(1,0),(2,1),(3,2),(4,3),(5,4)]
    rows=[]
    n=6
    z0=np.arange(1,n+1,dtype=float)
    dz0=np.array([-1.,3.,1.,-2.,-.3,2.])
    phase=np.exp(1j*np.arange(n)**2)
    z=z0/np.linalg.norm(z0)
    dz=(dz0-(dz0@z)*z+1j*np.sin(z0)*z)*phase
    z=z*phase
    for title,e in [('tree',edges),('ring+tail',edges+[(2,0)]),
                    ('multi',edges+[(2,0),(4,0),(4,2),(5,0)]),('broken',edges[:-1])]:
        x,r,err=full(n,e,z,dz)
        v,q=graph(n,e,z,dz)
        if title=='broken':
            assert err>.1
        else:
            assert max(np.max(abs(v-x)),np.max(abs(q-r)),err)<1.e-9
        for (i,j),a,b,c,d in zip(e,x,r,v,q):
            rows.append(dict(network=title,edge=f'{j} to {i}',residual=err,
               least_flow=a,laplace_flow=c,least_radius=b,laplace_radius=d,feasible=int(title!='broken')))
    save(name+'-data',rows)
    F=np.pi/2
    tests=[]
    fig,(a,b)=figure(name,'Which current fits the same wave?',(10.3,4.1))
    for k,col,txt in [(-np.sqrt(2),blue,'Lower'),(0.,green,'Minimum drive'),(np.sqrt(2),orange,'Upper')]:
        # Integral of sin^2 cos^2 is pi/16. Slack pi/4 requires |k| = sqrt(2).
        for count in [21,81,321]:
            ts=np.linspace(0,F,count)
            res=solve_ivp(lambda t,x:driver(t,k)@x,(0,F),np.array([1.,1.,0.])/np.sqrt(2),
                  method='DOP853',rtol=1.e-12,atol=1.e-14,t_eval=ts)
            assert res.success
            u=res.y.T
            path=np.stack([np.cos(ts),0*ts+1,np.sin(ts)],axis=1)/np.sqrt(2)
            mat=np.stack([driver(t,k) for t in ts])
            cost=simpson(.5*(mat**2).sum(axis=(1,2)),x=ts)
            rate=2*mat[:,2,1]*u[:,2]*u[:,1]
            total=simpson(rate,x=ts)
            err=abs(total-(.25+k*np.pi/16))
            delta=np.max(abs(u-path))
            assert max(delta,abs(cost-F/2-k*k*np.pi/8))<1.e-9
            if count==321:assert err<1.e-9
            tests.append(dict(curve=txt,k=k,points=count,integral=total,cost=cost,
                              integral_error=err,state_error=delta))
        a.plot(ts/F,rate,color=col,label=txt)
    save(name+'-trials',tests)
    a.axhline(0,color=gray,lw=.7)
    a.set(xlabel='Fraction of sweep',ylabel='Store to pad per radian',title='Positive and reverse flows')
    a.legend(fontsize=8)
    y=np.linspace(1,2.4,201)
    w=np.sqrt((y-1)*(F/2)*np.pi/32)
    b.fill_between(y,.25-w,.25+w,color=blue,alpha=.16)
    b.plot(y,.25+w,color=orange)
    b.plot(y,.25-w,color=blue)
    b.scatter([2,2],[0,.5],color=gray,label='Direct and replenished')
    b.axhline(0,color=gray,lw=.7)
    b.set(xlabel='Allowed cost / minimum cost',ylabel='Integrated store contribution',title='Sharp range at fixed trajectory')
    b.legend(loc='center',fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
