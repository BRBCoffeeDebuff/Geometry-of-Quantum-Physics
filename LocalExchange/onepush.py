"""Clock differences and calorimetric work from separate ensembles."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import skellam
rng=np.random.default_rng(72023)
name='onepush'
b=np.log(2.)
c=np.log(9.)
step=np.sqrt(2.)
def kick(d,s):
    a=np.diag(np.sqrt(np.arange(1,d)),1)
    return expm(1j*s*(a+a.T)/np.sqrt(2))
def delta(x):
    return x[:,None]-x[None,:]
def weights(H):
    p=np.exp(-H)
    return p/p.sum()
def expect(p,x):
    return (p*x).sum()
def var(p,x):
    return max(0.,expect(p,x**2)-expect(p,x)**2)
def laws(U,E,K):
    w=weights(E)
    trans=abs(U)**2
    forward=trans*w[None,:]
    # Write the adjoint experiment back in forward order.
    reverse=abs(U.conj().T).T**2*w[:,None]
    work=delta(E)
    k=delta(K)
    assert abs(forward.sum()-1)+abs(reverse.sum()-1)<1.e-10
    assert np.max(abs(forward*np.exp(-work)-reverse))<1.e-10
    return forward,reverse,work,k
def check(F,R,w,k,f):
    G=expect(F,w-f)+expect(R,np.expm1(f))
    d=w-f
    pos=expect(F,d+np.expm1(-d))
    assert min(G,pos)>-1.e-10 and abs(G-pos)<1.e-9
    return G
def system(d,s,alt):
    n=np.arange(d)
    hidden=np.array([0,1])
    E=b*n[:,None]+c*(hidden[None,:]^(alt*n[:,None]%2))
    D=np.kron(kick(d,s),np.eye(2))
    return laws(D,E.flatten(),np.repeat(n,2))
def formula(s):
    l=s*s/2
    odd=-np.expm1(-6*l)/2
    return b*l,.8*c*odd,odd
def central(k,r):
    return np.where(abs(k)<=r,b*k,0.)
rows=[]
caps=[]
trialsets=[]
clock=[]
for d in [16,32,64,128]:
    for s in [0.,.5,1.,step]:
        prior=None
        for alt in [0,1]:
            F,R,w,k=system(d,s,alt)
            val=expect(F,w)
            G=check(F,R,w,k,b*k)
            wrong=check(F,R,w,k,.7*b*k)
            v=expect(F,k)
            odd=F[abs(k)%2==1].sum()
            ref,loss,oddlim=formula(s)
            assert abs(G-alt*.8*c*odd)<1.e-9
            assert abs(val-b*v-G)<1.e-9
            assert abs(expect(R,np.exp(b*k))-1)<1.e-9
            if d==128:
                assert abs(G-alt*loss)+abs(val-ref-alt*loss)+abs(odd-oddlim)<1.e-6
            rows.append(dict(d=d,s=s,hidden=alt,mean_clock=v,mean_work=val,
              from_formula=ref+alt*loss,odd=odd,gap=G,wrong_b=wrong,
              missed=F[abs(w-b*k)>=1].sum()))
            prob=np.bincount((k+d-1).flatten(),weights=F.flatten(),minlength=2*d-1)
            if alt:
                assert np.max(abs(prob-prior))<1.e-10
            prior=prob
            if d==128 and s==step:
                for z,p in enumerate(prob):
                    if abs(z-d+1)<=16:
                        clock.append(dict(hidden=alt,change=z-d+1,p=p,
                                          known=skellam.pmf(z-d+1,2,1)))
                for r in [0,1,2,3,4,5,6,8,10,12,16]:
                    f=central(k,r)
                    gap=check(F,R,w,k,f)
                    clip=np.clip(k,-r,r)*b
                    clipped=check(F,R,w,k,clip)
                    tail=F[abs(k)>r].sum()
                    bad=F[(abs(k)<=r)&(abs(w-b*k)>=1)].sum()
                    assert bad<=np.e*gap+1.e-10
                    V=var(F,w)+var(F,f)+var(R,np.expm1(f))
                    caps.append(dict(hidden=alt,r=r,zero_outside=gap,clipped=clipped,variance=V,
                                      actual_central=bad,tail=tail,upper_all=min(1,tail+np.e*gap)))
                    if r==4:
                        trialsets.append((gap,V,[(F,w),(F,-f),(R,np.expm1(f))]))
save(name+'-data',rows)
save(name+'-caps',caps)
save(name+'-clock',clock)
# Mix inside two-dimensional degeneracies of N + (0,1). Joint K,H
# eigenstates are rotated number states, even though the driven contact
# is unchanged in the original basis.
d=5
K=np.repeat(np.arange(d),2)+np.tile([0,1],d)
E=b*K+.8*np.tile([0,1],d)
Q=np.diag(E-b*K)
D=np.kron(kick(d,step),np.eye(2))
matrix=[]
for angle in [0.,.1,.4,.9]:
    rot=np.eye(2*d)
    for j in range(1,2*d-1,2):
        rot[j:j+2,j:j+2]=[[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]]
    H=rot@np.diag(E)@rot.T
    K0=np.diag(K)
    assert np.linalg.norm(H@K0-K0@H)<1.e-10
    F,R,w,k=laws(rot.T@D@rot,E,K)
    G=check(F,R,w,k,b*k)
    offset=rot@Q@rot.T
    error=np.linalg.norm(D@offset-offset@D)
    assert (angle==0 and abs(G)<1.e-10 and error<1.e-10) or (angle>0 and G>.001 and error>.01)
    matrix.append(dict(test='degenerate',angle=angle,gap=G,comm_D=error,comm_K=np.linalg.norm(H@K0-K0@H)))
a=np.diag(np.sqrt(np.arange(1,d)),1)
H0=(a+a.T)/np.sqrt(2)
U=kick(d,step)
N=np.diag(np.arange(d))
e0=np.linalg.norm(U@H0-H0@U)
e1=np.linalg.norm(N@H0-H0@N)
assert e0<1.e-10 and e1>1.
matrix.append(dict(test='nonstationary',angle=0.,gap='undefined',comm_D=e0,comm_K=e1))
save(name+'-matrix',matrix)
boundary=np.mean([row[0] for row in trialsets])
trials=[]
for count in [5000,500000]:
    for alt,(gap,V,items) in enumerate(trialsets):
        obs=0.
        for P,X in items:
            mask=P>0
            obs+=rng.choice(X[mask],size=count,p=P[mask]/P.sum()).mean()
        se=np.sqrt(V/count)
        risk=se**2/(abs(boundary-gap)-.02)**2
        assert abs(gap-obs)<5*se+.0001
        trials.append(dict(hidden=alt,n_per=count,gap=gap,obs=obs,se=se,threshold=boundary,
                      risk=risk,passed=int(risk<.001)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'The same clock can conceal different energy costs',(10.8,4.4))
for alt,col,lab in [(0,blue,'Fixed step'),(1,orange,'Hidden energy')]:
    sub=[r for r in clock if r['hidden']==alt and abs(r['change'])<=7]
    ax.plot([r['change'] for r in sub],[r['p'] for r in sub],
         color=col,ls='--' if alt else '-',marker='o',ms=4 if alt else 7,label=lab)
    sub=[r for r in caps if r['hidden']==alt]
    bx.plot([r['r'] for r in sub],[r['zero_outside'] for r in sub],color=col,
         marker='o',label=lab)
ax.set(title='Identical clock records',xlabel='Signed change in clock level',ylabel='Probability')
bx.set(title='An independent work reading separates them',
        xlabel='Largest scored change in either direction',ylabel='Residual in thermal units')
for x in (ax,bx):
    x.legend(fontsize=8)
finish(fig,name)
