"""Closed replacement of a train. Normalized entangled probe and exchange readout."""
from common import np,save,figure,finish,blue,orange,green,gray

name='roomforlabels'
rng=np.random.default_rng(76017)
eye=np.eye
def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*np.sign(np.diag(r).real)

def purity(a):
    return np.vdot(a,a).real

def marginal(t,keep):
    v=np.moveaxis(t,keep,range(len(keep))).reshape(np.prod([t.shape[i] for i in keep]),-1)
    return v@v.conj().T

def shift(n,k):
    # n sequential swaps with a k-cell circular buffer
    L,m=2**n,2**k
    u=np.zeros((L*m,L*m))
    for x in range(L):
        for c in range(m):
            z,y=c,0
            for i in range(n-1,-1,-1):
                y=y*2+(z>>(k-1))
                z=(z*2+(x>>i)%2)%m
            u[y*m+z,x*m+c]=1
    return u

def common_key(n):
    a=np.array([[0,1],[1,0]])
    b=np.diag([1,-1])
    out=0
    for i,p in enumerate([eye(2),a,b,a@b]):
        v=np.ones((1,1))
        for _ in range(n):
            v=np.kron(v,p)
        out+=np.kron(v,np.diag(eye(4)[i]))
    return out

def exchange(j,L):
    # Independent swap expectations from two explicit copies
    pair=np.kron(j,j).reshape([L]*8)
    def tr(order):
        return np.trace(pair.transpose(order).reshape(L**4,L**4)).real
    return np.array([tr([2,1,0,3,4,5,6,7]),tr([0,3,2,1,4,5,6,7]),
                     tr([2,3,0,1,4,5,6,7])])

def matrix(t):
    return t.reshape(t.shape[0],-1)@t.reshape(t.shape[0],-1).conj().T

data,controls,stats=[],[],{}
def test(label,U,B,L):
    m=B.shape[0]
    assert np.linalg.norm(U@U.conj().T-eye(L*m))<1e-9
    sigma=B@B.conj().T
    t=np.einsum('yzxc,ce->xyze',U.reshape(L,m,L,m),B)/np.sqrt(L)
    j,y,ze,yz,e=(marginal(t,ix) for ix in [[0,1],[1],[2,3],[1,2],[3]])
    pj,py,ps=map(purity,[j,y,sigma])
    a=purity(ze-np.kron(eye(m)/m,e))
    b=purity(yz-np.kron(y,eye(m)/m))
    loss=purity(j-np.kron(eye(L)/L,y))
    err=max(abs(pj-ps/m-a),abs(ps/L-py/m-b),abs(loss-pj+py/L))
    if L<=4:
        err=max(err,max(abs(exchange(j,L)-[1/L,py,pj])))
    assert err<1e-9 and pj+1e-9>=L*py/m**2
    pair=0
    for i in range(L):
        for k in range(i):
            dif=L*(j[i*L:(i+1)*L,i*L:(i+1)*L]-j[k*L:(k+1)*L,k*L:(k+1)*L])
            pair=max(pair,sum(abs(np.linalg.eigvalsh(dif)))/4)
    lower=.5*np.sqrt(max(0,L*(L*pj-py)/(L**2-1)))
    controls.append(dict(case=label,gap_ZE=a,gap_YZ=b,identity_error=err,
                         best_basis_sign=pair,guaranteed_sign=lower))
    data.append(dict(case=label,L=L,m=m,initial_purity=ps,output_purity=py,
                     joint_purity=pj,required_m=np.sqrt(L*py/pj),nonconstant=loss))
    stats[label]=(py,pj)
    return t

for n in range(1,5):
    L=2**n
    for k in range(1,n+1):
        m=2**k
        u=shift(n,k)
        h=np.diag([i.bit_count() for i in range(L*m)])
        assert np.all(u@h==h@u)
        for kind,B in [('cold',eye(m)[:,:1]),('mixed',eye(m)/np.sqrt(m))]:
            test(f'{kind} {n}/{k}',u,B,L)
            assert abs(data[-1]['required_m']-m)<1e-9
            assert (data[-1]['nonconstant']<1e-9)==(n==k)
    if n<=3:
        t=test('shared key '+str(n),common_key(n),eye(4)/2,L)
        binary=t.reshape([L]+[2]*n+[4,4])
        for i in range(n):
            assert np.linalg.norm(marginal(binary,[0,i+1])-eye(2*L)/(2*L))<1e-9
        assert abs(controls[-1]['best_basis_sign']-(0 if n==1 else .5))<1e-9
test('reversed',shift(2,2).T@shift(2,2),eye(4)/2,4)

# Independent projective 2-design cross-check of mean square pair contrast
for L in (2,3,4):
    for m in (2,3,5):
        for rank in (1,m):
            w=unit(m)[:,:rank]*np.sqrt(rng.dirichlet(np.ones(rank)))
            t=test(f'complex {L}/{m}/{rank}',unit(L*m),w,L)
            if L==4:
                continue
            bases=[eye(L)]
            x,y=np.indices((L,L))
            for k in range(L):
                bases.append(np.exp(2j*np.pi*(x*y/L+k*x*x/(4 if L==2 else L)))/np.sqrt(L))
            cs=[]
            for q in bases:
                outs=[matrix(np.einsum('x,xyze->yze',np.sqrt(L)*v,t)) for v in q.T]
                cs.extend(purity(a-b) for i,a in enumerate(outs) for b in outs[:i])
            py,pj=stats[data[-1]['case']]
            assert abs(np.mean(cs)-2*L*(L*pj-py)/(L**2-1))<1e-9
save(name+'-data',data)
save(name+'-controls',controls)

N=8000
threshold=.01+np.sqrt(8*np.log(1000)/N)
rows=[]
for case in ('mixed 2/1','cold 2/1','shared key 2','mixed 2/2','reversed'):
    py,pj=stats[case]
    s,t=np.array([[1,1,-1,-1],[1,-1,1,-1]])
    probs=(1+s/4+t*py+s*t*pj)/4
    counts=rng.multinomial(N,probs.clip(0),size=20000)
    values=t*(1-s)
    shift_bias=.01 if py<=pj+1e-12 else -.01
    estimates=counts@values/N+shift_bias
    biased=(counts@values+2*counts[:,3])/np.maximum(N-counts[:,3],1)
    rows.append(dict(case=case,trials=N,mean=probs@values,threshold=threshold,
                     bias=shift_bias,reject=np.mean(estimates>threshold),
                     discard_double_minus_reject=np.mean(biased>threshold)))
save(name+'-trials',rows)
fig,(a,b)=figure(name,'How much room does the old input need?',(10.5,3.95))
for k,c in zip(range(1,5),[blue,orange,green,gray]):
    group=[r for r in data if r['case'].startswith('mixed') and r['case'].endswith('/'+str(k))]
    a.plot([np.log2(r['L']) for r in group],[r['required_m'] for r in group],
           'o-',color=c,label='1 cell' if k==1 else f'{k} cells')
a.plot(range(1,5),[2,4,8,16],':',lw=2,color=gray)
a.set(xticks=range(1,5),yticks=[2,4,8,12,16],xlabel='Binary inputs in a train',
      ylabel='Dimension certified by two purities',title='A circular buffer fills up')
a.legend(loc='upper left',ncol=2,fontsize=9)
b.bar([0,1,2],[r['mean'] for r in [rows[0],rows[2],rows[3]]],color=[orange,blue,green],width=.58)
b.scatter([0,1],[0,0],s=50,color=[orange,blue])
b.axhline(threshold,ls=':',c=gray,label='Rejection threshold')
b.set(xticks=[0,1,2],xticklabels=['One cell','Shared key','Two cells'],
      title='Two inputs, three devices',ylabel='Mean exchange score',ylim=(-.02,.245))
b.legend(loc='upper left',fontsize=9)
finish(fig,name)
