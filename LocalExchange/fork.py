"""One source, one receiver, and a cap on each bare-energy change."""
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from common import np, save, figure, finish, blue, orange, green

times = np.linspace(0, np.pi, 129)
v = np.eye(5)[0].astype(complex)
rows = []
tests = []


def test(tag, low, high, weight, bias=0., gain=1.):
    center = weight*low+(1-weight)*high+bias
    levels = np.array([0,1,low,center,high])
    X = np.diag(levels)
    paths = []
    for fork in (False,True):
        H = np.zeros((5,5))
        H[0,1] = 1.
        if fork:
            H[1,2] = np.sqrt(weight)
            H[1,4] = np.sqrt(1-weight)
        else:
            H[1,3] = 1.
        H = (H+H.T)*gain/np.sqrt(2)
        # Fit no rates. Integrate and exponentiate the full five-dimensional block.
        state = np.array([expm(-1j*t*H)@v for t in times])
        errors = []
        for tol in (1.e-6,1.e-12):
            ode = solve_ivp(lambda t,y:-1j*H@y,(0,np.pi),v,t_eval=times,
                            method="DOP853",rtol=tol,atol=tol*.01)
            errors.append(abs(ode.y.T-state).max())
        prob = abs(state)**2
        mean = prob@levels
        var = prob@levels**2-mean**2
        power = np.einsum("ij,jk,ik->i",state.conj(),1j*(H@X-X@H),state).real
        up = np.sin(gain*times/2)**2
        expected = np.array([(1-up)**2,2*up*(1-up),up**2]).T
        cap = np.max(abs(levels[:,None]-levels)[abs(H)>0],initial=0.)
        residual = max(abs(prob.sum(axis=1)-1).max(),errors[1],
                       abs(np.c_[prob[:,:2],prob[:,2:].sum(axis=1)]-expected).max())
        assert residual < 1.e-9
        paths.append((state,mean,var,power,np.linalg.eigvalsh(H),cap))
        if tag=="primary":
            for t,p,m,w,f in zip(times,prob,mean,var,power):
                rows.append(dict(t=t,network="fork" if fork else "line",
                                 empty=p[0],middle=p[1],low=p[2],central=p[3],high=p[4],
                                 mean=m,variance=w,power=f))
        tests.append(dict(tag=tag,network="fork" if fork else "line",low=low,high=high,
                          center=center,weight=weight,cap=cap,coarse=errors[0],fine=errors[1],
                          identity=residual,final_mean=mean[-1],final_var=var[-1]))
    a,b = paths
    assert abs(a[0]@a[0].conj().T-b[0]@b[0].conj().T).max()<1.e-10
    assert abs(a[4]-b[4]).max()<1.e-10
    if bias==0:
        assert max(abs(a[1]-b[1]).max(),abs(a[3]-b[3]).max())<1.e-10
    else:
        assert abs(a[1][-1]-b[1][-1])>.09
    if tag=="over":
        assert b[-1]>1 and a[-1]==1
    elif gain:
        assert a[-1]==b[-1]==1.
    if gain:
        assert abs(b[2][-1]-weight*(1-weight)*(high-low)**2)<1.e-10


test("primary",1.25,2.,.5)
test("held",1.08,1.9,.7)
test("held2",1.16,1.84,.3)
test("biased",1.25,2.,.5,.1)
test("over",1.25,2.1,.5)
test("idle",1.25,2.,.5,gain=0.)
save("fork-data",rows)
save("fork-tests",tests)
print(len(rows),len(tests),max(r["coarse"] for r in tests),max(r["identity"] for r in tests))
fig,(a,b)=figure("fork","The same mean at every time, different receipts at the end")
for tag,col,style in [("line",blue,"-"),("fork",orange,"--")]:
    d=[r for r in rows if r["network"]==tag]
    a.plot(times/np.pi,[r["mean"] for r in d],style,color=col,label=tag.capitalize(),lw=2.3)
    b.bar([0,1,2],[d[-1][k] for k in ("low","central","high")],width=.6,color=col)
a.set_xlabel("Fraction of transfer time")
a.set_ylabel("Mean energy / maximum step")
a.legend()
b.set_xticks([0,1,2],["1.25","1.625","2"])
b.set_xlabel("Receipt / maximum step")
b.set_ylabel("Probability on one launch")
b.set_ylim(0,1.1)
for x,y,lab in [(0,.5,"Fork"),(1,1,"Line"),(2,.5,"Fork")]:
    b.text(x,y+.025,lab,ha="center")
finish(fig,"fork")
