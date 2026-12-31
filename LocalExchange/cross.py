"""Three local clock states per side. Measure the missing corner on a different input."""
from scipy.linalg import expm,null_space
from common import np,save,figure,finish,blue,orange

times=np.linspace(0,np.pi,97)
s,r=np.indices((3,3)).reshape(2,-1)
rows,tests=[],[]


def run(tag,C,steps,valid=True):
    C=np.array(C,complex)/np.sqrt(2)
    a,b=steps
    S=np.array([0,b,b+a])[s]
    R=np.array([0,a,a+b])[r]
    F=np.zeros((9,9),complex)
    edges=[]
    for i,j in zip(*np.nonzero(C)):
        X=np.zeros((3,3))
        X[1-i,2-i]=1
        Y=np.zeros((3,3))
        Y[1+j,j]=1
        F+=C[i,j]*np.kron(X,Y)
        edges.append(np.eye(4)[i]-np.eye(4)[2+j])
    H=F+F.T.conj()
    err=np.linalg.norm(((S+R)[:,None]-(S+R))*F)
    assert (err<1e-10)==valid
    assert np.linalg.norm(((s+r)[:,None]-(s+r))*H)<1.e-12
    ns=null_space(edges)
    assert ns.shape[1]==(2 if C[0,1]==C[1,0]==0 else 1)
    V=np.array([expm(-1j*t*H)[:,[6,7]] for t in times])
    p=abs(V)**2
    direct=p[:,2,0]
    crossed=p[:,5,1]
    short=p[:,7,1]
    base=max(abs(direct-np.sin(times/2)**4))
    predicted=np.sin(abs(C[0,1])*times)**2
    test=max(abs(crossed-predicted))
    assert max(test,base,max(abs(short+crossed-1)))<1e-9
    ordinary=max(abs(p[:,:,0]@(S+R)-(S+R)[6]))
    extra=max(abs(p[:,:,1]@(S+R)-(S+R)[7]))
    assert ordinary<1e-9 and (extra<1e-9)==valid
    rank=np.linalg.matrix_rank(F.reshape(3,3,3,3).transpose(0,2,1,3).reshape(9,9))
    assert rank==np.linalg.matrix_rank(C)
    tests.append(dict(model=tag,first=a,second=b,schmidt=rank,degrees=ns.shape[1],
                      commutator=err,ordinary_drift=ordinary,preloaded_drift=extra,
                      ordinary_error=base,crossed_error=test,peak=max(crossed)))
    for t,x,y in zip(times,direct,crossed):
        rows.append(dict(model=tag,t_pi=t/np.pi,ordinary=x,preloaded=y))


run("product",[[1,1],[1,1]],(1,1))
run("connected",[[1,1],[0,1]],(1,1))
run("separate",np.eye(2),(1,.625))
run("equal_but_separate",np.eye(2),(1,1))
run("phase",[[1j,.4+.3j],[0,-1]],(.83,.83))
run("violate",[[1,1],[0,1]],(1,.625),False)
run("weak",[[1,1e-4],[0,1]],(1,1))
run("weak_violate",[[1,1e-4],[0,1]],(1,.625),False)
save("cross-data",rows)
save("cross-tests",tests)
print(tests[-1])
fig,(a,b)=figure("cross","One extra preparation reveals a missing transition")
for model,col,ls in [("connected",blue,"-"),("separate",orange,"--")]:
    d=[x for x in rows if x["model"]==model]
    for ax,key in ((a,"ordinary"),(b,"preloaded")):
        ax.plot(times/np.pi,[x[key] for x in d],ls,color=col,label=model.title(),lw=2.3)
for ax,title in ((a,"Receiver starts empty"),(b,"Receiver starts one step up")):
    ax.set_title(title,fontsize=10)
    ax.set_xlabel("Time / π")
    ax.legend(loc="upper left",fontsize=9)
    ax.set_ylim(-.05,1.26)
a.set_ylabel("Probability at the top clock level")
finish(fig,"cross")
