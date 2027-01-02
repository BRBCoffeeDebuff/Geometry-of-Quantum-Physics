"""65Q. Controlled writing followed by reading or partial coherent reversal."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize
rng=np.random.default_rng(65017)
pi=np.pi


def record(t,leak=False,asym=False):
    # Rows are the two logical inputs. Keep the path, register and invisible tag.
    r=np.sqrt([[.625,.175,.175,.025],[.025,.175,.175,.625]]).astype(complex)
    r[0,3]*=np.exp(1j*t)
    if not asym:
        r[1,3]*=np.exp(1j*t)
    return (r[:,:,None]*(np.eye(4) if leak else np.ones((4,1)))).reshape(2,2,2,-1)


def maps(r):
    # The four subnormalized path maps are Schur multiplications by these matrices.
    return np.einsum('iabm,jabm->abij',r,r.conj())


def cut(r,access):
    axes=[j for j in (1,2,3) if j not in access]+access
    return r.transpose([0]+axes).reshape(2,-1,2**len(access))


def correction(AB):
    A,B=AB
    w,s,v=np.linalg.svd(A.conj().T@B)
    return v.conj().T@w.conj().T,s.sum()


def recombine(AB,V):
    # Excite four phases and project onto the two calibrated orientations.
    A,B=AB
    ps=[]
    for phase in [1,1j,-1,-1j]:
        y=np.array([A,phase*(B@V)])/np.sqrt(2)
        ref=np.array([[1,phase],[1,-phase]])/np.sqrt(2)
        p=(abs(np.einsum('ij,jkm->ikm',ref.conj(),y))**2).sum(axis=(1,2))
        assert abs(p.sum()-1)<1.e-10
        ps.append(p)
    return np.array(ps)


def angles(v):
    a,b=v
    return np.array([[np.cos(a),-np.sin(a)*np.exp(1j*b)],
                     [np.sin(a)*np.exp(-1j*b),np.cos(a)]])


def search(AB):
    A,B=AB
    def loss(v):
        return -np.vdot(A,B@angles(v)).real
    return max(-minimize(loss,[.5,t],method='BFGS',tol=1.e-10).fun for t in (0.,pi/2))


base=record(0.)
fixed,_=correction(cut(base,[1]))
rows=[]
data=[]
for case in ['closed','duplicate','asymmetric']:
    for t in np.linspace(0,pi,33):
        r=record(t,case=='duplicate',case=='asymmetric')
        err=abs(maps(r)-maps(base)).max()
        if case!='asymmetric':
            assert err<1.e-12
        elif t>.01:
            assert err>.001
        scores=[]
        for mask in [[],[1],[2],[1,2]]:
            AB=cut(r,mask)
            V,f=correction(AB)
            p=recombine(AB,V)
            assert abs(p.mean(axis=0)@[1.,-1.]-f)<1.e-10
            scores.append(f)
        AB=cut(r,[1])
        direct=recombine(AB,fixed)
        val=direct.mean(axis=0)@[1.,-1.]
        if case=='closed':
            q=search(AB)
            expected=np.sqrt(.36+.28*np.cos(t/2)**2)
            assert abs(q-scores[1])<1.e-7 and abs(expected-scores[1])<1.e-10
            assert abs(scores[1]-scores[2])<1.e-10
            assert abs(val-(.45+.35*np.cos(t/2)**2))<1.e-10
            if np.isclose(t,0.) or np.isclose(t,pi):
                draws=rng.multinomial(20000,(direct/4).ravel()).reshape(4,2)
                data.append(dict(phase=t,contrast=val,plus=int(draws[:,0].sum()),
                                 minus=int(draws[:,1].sum()),sample=draws.sum(axis=0)@[1.,-1.]/20000))
        else:
            q=''
        if case=='duplicate':
            assert abs(np.array(scores)-.6).max()<1.e-10
        rows.append(dict(case=case,phase=t,map_error=err,none=scores[0],first=scores[1],
                         second=scores[2],both=scores[3],fixed=val,search=q))
assert abs(data[0]['sample']-data[1]['sample'])>.1
save('hiddenphase-data',rows)
save('hiddenphase-trials',data)
fig,(a,b)=figure('hiddenphase','The same two records can hide a different reversible interaction')
x=np.linspace(0,1,33)
for key,col,label in [('both',green,'Both registers'),('first',blue,'One register'),('none',orange,'No registers')]:
    a.plot(x,[r[key] for r in rows[:33]],color=col,lw=2,label=label)
a.set(xlabel='Common phase on one string (half turns)',ylabel='Best restored contrast',ylim=(.52,1.06))
a.legend(fontsize=8,loc='upper right',bbox_to_anchor=(.99,.85))
b.plot(x,[r['fixed'] for r in rows[:33]],color=blue,lw=2,label='Fixed correction')
b.plot(x,[r['map_error'] for r in rows[:33]],color=green,lw=2,label='Change in direct maps')
b.scatter([0.,1.],[d['sample'] for d in data],s=26,color=orange,label='Simulated readings',zorder=4)
b.set(xlabel='Common phase on one string (half turns)',ylabel='Contrast or largest matrix change',ylim=(-.05,.9))
b.legend(fontsize=8)
finish(fig,'hiddenphase')
