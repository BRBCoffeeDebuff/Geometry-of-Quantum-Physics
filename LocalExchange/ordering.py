"""Recover every allowed assignment from one fixed min-of-maxima gate."""
from itertools import product
from common import np,save,figure,finish,blue,orange,green
from numpy.linalg import eigh
I=np.eye(2)
X,Y,Z=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ports=(I+np.array([X,-X,Y,-Y,Z,-Z]))/2
U=(I+1j*(X+2*Y+3*Z))/np.sqrt(15)
assert np.allclose(U.conj().T@U,I)
tol=1.e-9

def positive(M):
    return (np.trace(M,axis1=-2,axis2=-1).real>=-tol)&(np.linalg.det(M).real>=-tol)

def patterns(H):
    m=len(H)
    assert positive(H).all() and positive(I-H).all()
    order=positive(H[None,:]-H[:,None])
    allbits=np.array(list(product([0,1],repeat=m)),int)
    i,j=np.where(order)
    return allbits,allbits[(allbits[:,i]<=allbits[:,j]).all(axis=1)]

def pulse(H,out):
    # Row j restricts a quiet setting, column i serves a firing setting.
    m=len(H)
    Q=H*(1-out[:,None,None])
    _,V=eigh(H[None,:]-Q[:,None])
    ray=V[:,:,:,-1]
    def energy(M):
        return np.einsum('...i,...ij,...j->...',ray.conj(),M,ray).real
    a,b=energy(H[None,:]),energy(Q[:,None])
    ok=out.astype(bool)
    assert (a[:,ok]>b[:,ok]+tol).all()
    return ray*np.sqrt(2*out[None,:]/np.maximum(1.e-15,a+b))[:,:,None]

def recover(H,F):
    # Direct scalar product in all time bins after a choice of optics.
    amp=F.reshape(-1,2).T
    power=np.sum(amp.conj()*(H@amp),axis=1).real.reshape(len(H),len(H),len(H))
    assert power.min()>=-tol
    return power.max(axis=2).min(axis=1),power.sum(axis=(1,2))

def extremum(bits):
    # Larsson Eq. 42 or twelve times 60Y. Include every sign.
    if bits.shape[1]==3:
        W=np.array([[1,1,-1],[1,-1,0],[-1,0,0]])
    else:
        eye=np.eye(6,dtype=int)
        flip=eye[np.arange(6)^1]
        W=np.block([[2*eye,np.zeros_like(eye)],[-2*flip,-flip]])
    a=(bits@W).astype(float)
    return max((q@bits.T).max() for q in np.array_split(a,1+len(bits)//128))

def verify(name,H):
    H=np.array(H)
    allbits,B=patterns(H)
    G=U@H@U.conj().T
    assert np.array_equal(B,patterns(G)[1])
    margin,total,miss=1.,0.,0
    for b in B:
        F=pulse(H,b)
        r,s=recover(H,F)
        rot,_=recover(G,F@U.T)
        assert np.max(abs(rot-r))<tol
        assert np.array_equal(r>1,b)
        margin=min(margin,np.min(abs(1-r)))
        total=max(total,np.sum(abs(F)**2))
        if b.any() and not b.all() and s[b==1].min()<=s[b==0].max()+tol:
            miss+=1
    assert margin>tol
    lo,hi=("","") if len(H) not in (3,12) else (extremum(B),extremum(allbits))
    tests.append(dict(model=name,all=len(allbits),allowed=len(B),min_margin=margin,
                      max_energy=total,replay_integral_failures=miss,ordered_max=lo,free_max=hi))
    return len(B)

tests,rows=[],[]
assert verify("six directions, dim and full",np.concatenate([.16*ports,ports]))==3**6
assert tests[0]["replay_integral_failures"]>0
assert verify("open",[ports[0],ports[4],I])==5
assert verify("open at 99 percent",[ports[0],ports[4],.99*I])==8
verify("repeated axes, full rank mixtures",[ports[2],ports[2],.5*ports[2],.4*I,
                                         .6*I+.2*ports[0],.7*I+.2*ports[4],I])
for q in [1.,.99,.95,.90]:
    for w in np.arange(80,101)/100:
        H=np.array([w*ports[0],w*ports[4],q*I])
        _,B=patterns(H)
        rows.append(dict(throughput_open=q,throughput_analyzer=w,patterns=len(B),
                         CH=extremum(B)))
        assert extremum(B)==(2 if w>q else 0)
for row in tests: print(row)
save('ordering-tests',tests)
save('ordering-data',rows)
fig,(a,b)=figure("ordering","What changes when the open path loses light?")
for q,c in [(.90,orange),(.99,green),(1.,blue)]:
    keep=[r for r in rows if r["throughput_open"]==q]
    a.step([r["throughput_analyzer"] for r in keep],[r["patterns"] for r in keep],
           label=f"Open path {q:.0%}",color=c,where="pre",lw=2)
    a.scatter([q],[5],s=32,color=c,zorder=5)
    if q<1: a.scatter([q],[8],s=32,color="white",edgecolors=c,zorder=5)
a.set(xlabel="Analyzed path transmission",ylabel="Allowed local click patterns",yticks=[5,6,7,8],ylim=(4.7,8.4))
a.legend(fontsize=8,loc="upper left")
H=np.array([ports[0],ports[4],.99*I])
F=pulse(H,np.array([1,1,0]))
for j,(c,name) in enumerate([(blue,"First"),(green,"Second"),(orange,"Open")]):
    E=(F.conj()*(F@H[j].T)).sum(axis=2).real
    b.bar(np.arange(3)+.24*(j-1),E.max(axis=1),width=.23,color=c,label=name)
b.text(1.99,1.22,"1.005 each",ha="center",fontsize=9)
b.text(2.24,.51,"0.995",ha="center",fontsize=9,rotation=90,color="white")
b.axhline(1,color="black",ls="--",lw=1)
b.set(xlabel="Time group",ylabel="Largest slot energy",xticks=[0,1,2],xticklabels=["1","2","3"],ylim=(0,2.6))
b.legend(fontsize=8,ncol=3,loc="upper center")
finish(fig,"ordering")
