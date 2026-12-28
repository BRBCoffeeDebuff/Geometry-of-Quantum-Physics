"""Independent tensor amplitudes, no-signalling joint cells and missing-tag tests."""
from math import sqrt,ceil,log
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import linprog
from regions import save
from square import shape, TSTAR, SIGNS, nonlinear

SEED=262000
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]],dtype=complex)
Z=np.diag([1.,-1.])
I=np.eye(2)
FRAME=(I-1j*(X+Y+Z))/2
HALF=np.diag([1.,-1.,-1.])
BASES=np.array([[[1,1],[1,-1]],[[1,1j],[1,-1j]]])/sqrt(2)
TOL=1.e-10


def quantum(t,rotation):
    """Apply actual qubit amplitudes, then compute the normalized branch vectors."""
    h=sqrt(t)
    source=np.array([sqrt((1+h)/2),0.,0.,sqrt((1-h)/2)])
    x,y,z,w=rotation.as_quat()
    U=w*I-1j*(x*X+y*Y+z*Z)
    assert np.max(abs(U.conj().T@U-I))<TOL
    results=[]
    errors=[]
    for op,flip in ((I,np.eye(3)),(-1j*X,HALF)):
        goal=shape(t)@flip.T@rotation.as_matrix().T
        rows=[]
        for b,tag in enumerate(BASES):
            amp=(np.kron(tag,U@op@FRAME)@source).reshape(2,2)
            rows.append(abs(amp)**2)
            for i,state in enumerate(amp):
                state=state/np.linalg.norm(state)
                bloch=np.array([np.vdot(state,M@state).real for M in (X,Y,Z)])
                errors.append(max(abs(bloch-goal[2*b+i])))
        probs=np.array(rows)
        errors.append(np.max(abs(probs.sum(2)-.5)))
        errors.append(np.max(abs(probs[:,:,0].ravel()-(1+goal[:,2])/4)))
        errors.append(np.max(abs(probs[0].sum(0)-probs[1].sum(0))))
        results.append(probs)
    return np.array(results),max(errors)


def linear_program(f,miss):
    """Variables are p[orientation, basis, tag including miss, bit], 8 slacks, cost."""
    v=np.eye(33)
    p=v[:24].reshape(2,2,3,2,33)
    u=v[24:32].reshape(2,2,2,33)
    eq,lt,rhs=[],[],[]
    for i in range(2):
        for b in range(2):
            table=p[i,b]
            eq += [table.sum((0,1)),table[2].sum(0)]
            rhs += [1.,miss]
            for s in range(2):
                diff=table[s,0]-f[i,b,s]*table[s].sum(0)
                lt += [diff-u[i,b,s],-diff-u[i,b,s]]
            lt.append(u[i,b].sum(0)-v[-1])
        eq.append(p[i,0,:,0].sum(0)-p[i,1,:,0].sum(0))
        rhs.append(0.)
    for b in range(2):
        for s in range(2):
            eq.append(p[0,b,s].sum(0)-p[1,b,s].sum(0))
            rhs.append(0.)
    sol=linprog(v[-1],A_ub=lt,b_ub=np.zeros(len(lt)),A_eq=eq,b_eq=rhs,
                method="highs",options={"primal_feasibility_tolerance":1e-10,
                                         "dual_feasibility_tolerance":1e-10})
    assert sol.success
    return sol.fun


def checks():
    orientations=[Rotation.identity(),*Rotation.random(128,random_state=np.random.default_rng(SEED))]
    rows,extrema=[],[]
    for t in (TSTAR,1/3,0.):
        err=max(quantum(t,r)[1] for r in orientations)
        assert err<TOL
        for l in (5,4):
            gapmax=0.
            worst=0.
            for i,rot in enumerate(orientations):
                points=shape(t)@rot.as_matrix().T
                resp=nonlinear(points,l)
                d=abs(resp@SIGNS)
                gapmax=max(d,gapmax)
                f=np.array([resp,resp[[1,0,3,2]]]).reshape(2,2,2)
                crit=d/(1+d)
                if l==5:
                    assert d<=abs(1.25*sqrt(t)*(1-t)*(1-3*t))+TOL
                for m in sorted(set([0.,.05,.15,max(0.,crit-1.e-4),crit,crit+1.e-4])):
                    pred=max(0.,((1-m)*d-m)/2)
                    actual=linear_program(f,m)
                    diff=abs(pred-actual)
                    worst=max(diff,worst)
                    assert diff<1e-8
                    rows.append(dict(t=t,degree=l,rotation=i,seed=SEED,miss=m,
                        contrast=d,threshold=crit,lp=actual,formula=pred,error=diff))
            extrema.append(dict(t=t,degree=l,rotations=len(orientations),
                max_contrast=gapmax,critical_at_max=gapmax/(1+gapmax),
                max_lp_error=worst,amplitude_error=err))
    save("steering-lp",rows)
    save("steering-checks",extrema)
    print("LP tests",len(rows),"largest discrepancy",max(r['error'] for r in rows))


def failures():
    data=[]
    pts=shape(TSTAR)
    for i,flip in enumerate((np.eye(3),HALF)):
        p=(1+(pts@flip.T)[:,2])/2
        for b in range(2):
            q=p[2*b:2*b+2]**2
            w=(.25-q[1])/(q[0]-q[1]) if q[0]!=q[1] else .5
            assert abs(w*q[0]+(1-w)*q[1]-.25)<TOL
            for case,mass,left,right in (
                    ("ignore_tag",.5,.25,.25),
                    ("change_receiver",.5,*q),
                    ("change_tag",w,*q)):
                data.append(dict(case=case,half_turn=i,basis=b+1,tag_plus=mass,
                            pure_plus=q[0],pure_minus=q[1],
                            joint_plus_A=mass*left,joint_minus_A=(1-mass)*right,
                            total_A=mass*left+(1-mass)*right))
    save("steering-failures",data)


def counts():
    n=10000
    trials=[]
    rng=np.random.default_rng(SEED+1)
    table,err=quantum(TSTAR,Rotation.identity())
    assert err<TOL
    width=sqrt(log(4800)/(2*n))+.002
    for i in range(2):
        for b in range(2):
            joint=table[i,b]
            full=np.vstack((.95*joint,.05*joint.sum(axis=0)))
            counts=rng.multinomial(n,full.ravel()).reshape(3,2)
            for j,tag in enumerate(["+","-","miss"]):
                trials.append(dict(half_turn=i,basis=b+1,tag=tag,seed=SEED+1,n=n,
                    A=counts[j,0],B=counts[j,1],p_A=full[j,0],p_B=full[j,1],
                    tag_count=counts[j].sum(),receiver_A=counts[:,0].sum()))
            if (i,b)==(0,1):
                observed=(counts[0,0]-counts[1,0])/n
                pred=full[0,0]-full[1,0]
    save("steering-counts",trials)
    # Difference of joint rates is half the conditional contrast before erasure.
    assert abs(pred-.95*sqrt(1-TSTAR)/2)<TOL
    stats=dict(trials_per_setting=n,predicted=pred,independent=0.,observed=observed,
               radius=2*width,sufficient=ceil(log(4800)/(2*(pred/4-.002)**2)))
    save("steering-test",[stats])
    print(stats)


if __name__=="__main__":
    counts()
    failures()
    checks()
