"""52H. Construct the three-plate interferometer and check independent amplitudes."""
import numpy as np
from common import save
from pairplates_search import K,P,keep,root,F,fit,sequence
from math import pi

mix=[1,2,4]
omega=F.conj()
u=np.arccos(3/4)
beta=2*np.arcsin(np.sqrt(2/3))
tau=np.array([u,u,-2*u])/3


def lift(U):
    i,j=P.T
    a,b=i[:,None],j[:,None]
    return (U[a,i]*U[b,j]+U[b,i]*U[a,j])/np.sqrt((1.+(a==b))*(1.+(i==j)))


def phases():
    # Fix the phase for each equal pair in its momentum sector.
    b=np.sqrt([1.,2.])/np.sqrt(3)
    S=np.outer(b,b)
    front=np.eye(2)+(np.exp(1j*beta)-1)*S
    back=np.eye(2)-2*S
    mid=np.zeros(6,complex)
    for k,r in enumerate([4,2,1]):
        # k is the repeated momentum. r indexes the other pair in P.
        j=0 if k!=2 else 1
        y=front[:,j]
        z=back@(np.exp(-1j*np.array([2*tau[k],-tau[k]]))*b)
        assert np.max(abs(abs(y)-abs(z)))<1.e-12
        mid[[root[k],r]]=z/y
    # Three ordinary phases fit the three mixed-pair angles exactly.
    H=np.ones((3,3))-np.eye(3)
    delay=np.linalg.solve(H,np.angle(mid[[4,2,1]]))
    kerr=np.angle(mid[root]*np.exp(-2j*delay))
    return delay,kerr


def diagonal(t,g):
    a=np.exp(1j*t[P].sum(axis=1))
    a[root]*=np.exp(1j*g)
    return a


def circuit(scale=(1.,1.,1.),offset=0.,passive_only=False):
    delay,kerr=phases()
    U=lift(omega)
    phaseset=[np.ones(3)*beta,kerr,np.ones(3)*pi]
    plates=[diagonal(t,(0 if passive_only else s)*a) for t,s,a in
            zip([np.zeros(3),delay,np.zeros(3)],scale,phaseset)]
    plates[1][0]*=np.exp(1j*offset)
    V=U[:,keep]
    V=U.conj().T@(plates[0][:,None]*V)
    V=U@(plates[1][:,None]*V)
    V=U.conj().T@(plates[2][:,None]*V)
    V=U@(diagonal(tau,np.zeros(3))[:,None]*V)
    return V


def target():
    W=np.zeros((6,3),complex)
    W[root]=F.conj().T
    return W


def independent():
    # Propagate normalized symmetric two-index tensors on arbitrary states.
    rng=np.random.default_rng(5208)
    delay,kerr=phases()
    data=[]
    for trial in range(41):
        x=rng.normal(size=3)+1j*rng.normal(size=3)
        x/=np.linalg.norm(x)
        A=(K[keep].T@x).reshape(3,3)
        for R,(angle,single) in zip([omega,omega.conj().T]*2,[(np.full(3,beta),np.zeros(3)),(kerr,delay),
                             (np.full(3,pi),np.zeros(3)),(np.zeros(3),tau)]):
            A=R@A@R.T
            A*=np.exp(1j*(np.add.outer(single,single)+np.diag(angle)))
        A=omega@A@omega.T
        actual=K@A.ravel()
        e=max(abs(actual-target()@x))
        assert e<1.e-9
        data.append(dict(trial=trial,amplitude_error=e))
    return data


def scores(V):
    assert np.max(abs(V.conj().T@V-np.eye(3)))<1.e-9
    game=[]
    t=np.arange(6)*pi/3
    for setting in [0,1]:
        inp=np.array([3,np.sqrt(6)*(-1)**setting,1])[:,None]*np.exp(1j*np.outer(np.arange(3),t))/4
        ok=np.cos(t[None,:]-np.arange(3)[:,None]*2*pi/3-setting*pi)>0
        game.append(np.sum(abs(V[root]@inp)**2*ok)/6)
    return dict(fourier=np.trace(abs(V[root]@F)**2)/3,whole=np.mean(game),
                leakage=np.sum(abs(V[mix])**2)/3,
                isometry_error=abs(V-target()).max())


def main():
    delay,kerr=phases()
    assert scores(circuit())["isometry_error"]<1.e-9
    save("pairplates-data",[dict(mode=k,beta=beta,delay=delay[k],kerr=kerr[k],last=pi,
                               final=tau[k]) for k in range(3)])
    save("pairplates-probes",independent())
    controls=[]
    for key,s,p in [("three",[1,1,1],False),("no_first",[0,1,1],False),
                    ("no_middle",[1,0,1],False),("no_last",[1,1,0],False),
                    ("passive",[1,1,1],True)]:
        controls.append(dict(case=key,**scores(circuit(s,passive_only=p))))
    offsets=[dict(offset=t,**scores(circuit(offset=t))) for t in np.linspace(-pi,pi,121)]
    save("pairplates-offsets",offsets)
    rows=[]
    # Solutions agree in residual well beyond the test tolerance. Solver iteration
    # counts and nearly null Jacobian directions can vary across repeated runs.
    for j,x,n,e,s,t in fit(5208,280):
        rows.append(dict(trial=j,residual=round(float(e),8),passed=int(e<1.e-7)))
    best=min(r["residual"] for r in rows)
    save("pairplates-search",rows)
    # Recheck the best retained optical settings independently of solver tie breaks.
    arg=np.array([
        -9.829308942746, 0.9557867429897, 9.572489699976, 2.261773847653,
        -2.274571804591, 2.679044327698, -10.91563931269, -14.22623480532,
        9.565265624542, -3.564861893718, -0.4262886531584, 4.452917710868,
        0.5197717096266, 4.728202722371, 0.4214208235169, -3.435723850237,
        -1.978746195056, 3.086943258804, -0.0966861492937, -0.1861095465873,
        23.32097416341, 0.4756789576812, -3.089589489635, -0.3602714340956,
        -0.1530313619692,])
    W,D=sequence(arg)
    assert abs(np.sqrt(3.-np.sum(abs(W[root,np.arange(3)])**2))-best)<1.e-7
    h=W[root,np.arange(3)]
    W[root]*=(h.conj()/abs(h))[:,None]
    controls.append(dict(case="best_two",**scores(W@F.conj().T)))
    save("pairplates-controls",controls)
    save("pairplates-two",[dict(index=i,radians=v) for i,v in enumerate(arg)])
    print(controls[0],controls[-1],best)


if __name__=="__main__":
    main()
