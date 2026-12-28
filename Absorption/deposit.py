"""30A. Absorb a two-tone clock into one sharp, exclusive meter.
All energies below in units of the frequency gap times the action calibration.
"""
import numpy as np
from math import sqrt,pi,cos
from scipy.stats import unitary_group
from common import save,trial_plan

NS=(1,2,3,5,4,7)
H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
TOL=1.e-9
SEED=3000101


def incidence(levels,r):
    # Each possible FINAL reference level defines at most two input columns.
    values=np.asarray(levels)
    return np.stack([np.isclose(values[:,None]+r,values[None,:]+j,rtol=0.,atol=1.e-12)
                     for j in (0,1)],axis=0).astype(float)


def allocate(w,M,criterion):
    # x[j,i] is accepted mass from frequency j and input reference index i.
    capacity=M@w
    if criterion=="exact":
        chosen=np.tile(np.min(capacity,axis=0),(2,1))
    elif criterion=="all":
        chosen=capacity
    elif criterion=="low":
        chosen=capacity.copy()
        chosen[1]=0.
    else:
        chosen=capacity*criterion
    x=np.einsum("jki,jk->ji",M,chosen)
    return x


def boundary(w,M,x):
    p=np.einsum("jki,ji->jk",M,x)
    assert np.max(x-w)<TOL and abs(p.sum()-x.sum())<TOL
    return .25*(np.sqrt(p).sum(axis=0)**2).sum(),.25*((np.sqrt(p[0])-np.sqrt(p[1]))**2).sum()


def energies(levels,E,r):
    # Order of the four blocks: low signal, high signal, deposited +, deposited -.
    return (np.array([E,E+1,E+r,E+r])[:,None]+levels).ravel()


def rotation(levels,r,w,x):
    n=len(w)
    U=np.eye(4*n)
    for j in (0,1):
        for i in range(n):
            if x[j,i]<=0:
                continue
            out=np.where(np.isclose(levels,levels[i]+j-r,rtol=0.,atol=1.e-12))[0]
            assert len(out)==1
            k=int(out[0])
            old=np.eye(4*n)[j*n+i]
            new=np.zeros(4*n)
            new[2*n+k]=H[j,0]
            new[3*n+k]=H[j,1]
            s=sqrt(min(1.,x[j,i]/w[i]))
            c=sqrt(max(0.,1-s*s))
            U+=(c-1)*(np.outer(old,old)+np.outer(new,new))+s*(np.outer(new,old)-np.outer(old,new))
    return U


def launch(U,levels,E,r,w,phase=0.,mix=False):
    n=len(w)
    energy=energies(levels,E,r)
    unit=np.max(abs(U.conj().T@U-np.eye(4*n)))
    comm=np.max(abs((energy[:,None]-energy)*U))
    amp=np.sqrt(w)*np.exp(1j*phase*levels)
    clock=np.diag(w) if mix else np.outer(amp,amp.conj())
    totals=[]
    accepted_fidelity=0.
    for j in (0,1):
        src=np.r_[H[j],[0.,0.]]
        rho=np.kron(np.outer(src,src),clock)
        result=U@rho@U.conj().T
        blocks=result.reshape(4,n,4,n)
        joint=np.diag(result).real.reshape(4,n)
        accepted_fidelity+=sum((amp.conj()@blocks[k,:,k,:]@amp).real for k in (2,3))/2
        p=joint.sum(axis=1)
        c=p[2+j]
        b=p[3-j]
        remain=p[:2].sum()
        meter=(E+r)*(c+b)
        reference=joint.sum(axis=0)@levels-w@levels
        residual=E*p[0]+(E+1)*p[1]
        totals.append([c,b,remain,meter,reference,residual,
                       abs(meter+reference+residual-E-.5)])
        assert abs(p.sum()-1)<TOL and np.min(joint)>-TOL
    c,b,remain,meter,ref,residual,_=np.mean(totals,axis=0)
    err=np.max(np.asarray(totals)[:,-1])
    assert max(err,comm,unit)<TOL
    fidelity=accepted_fidelity/(c+b) if c+b>1.e-13 and not mix else ""
    return dict(correct=c,wrong=b,blank=remain,plus_correct=totals[0][0],
                minus_correct=totals[1][0],meter=meter,clock_change=ref,
                returned_energy=residual,success_fidelity=fidelity,
                balance_error=err,unitarity=unit,commutator=comm)


def ladder(N,r,kind):
    low=max(0,r-1)
    high=min(N,N+r)
    n=high-low+1
    assert n>=1
    w=np.zeros(N+1)
    if kind=="exact":
        w[low:high+1]=1/n
        pred=1-1/n
    else:
        p=np.sin(2*pi*np.arange(1,n+1)/(2*n+1))**2
        w[low:high+1]=(p if r<=0 else p[::-1])/sum(p)
        pred=cos(pi/(2*n+1))**2
    return w,pred


def grid():
    rows=[]
    for N in NS:
        levels=np.arange(N+1,dtype=float)
        for r in range(-N,N+2):
            M=incidence(levels,r)
            spectral=np.linalg.svd(M.sum(axis=0),compute_uv=False)[0]**2/4
            for kind in ("exact","all"):
                w,limit=ladder(N,r,kind)
                x=allocate(w,M,kind)
                C,B=boundary(w,M,x)
                U=rotation(levels,r,w,x)
                if kind=="all":
                    assert abs(limit-spectral)<TOL
                else:
                    assert abs(B)<TOL
                for E in (5,11):
                    if E+r<=0:
                        continue
                    row=launch(U,levels,E,r,w)
                    assert max(abs(C-limit),abs(row["correct"]-C),abs(row["wrong"]-B))<TOL
                    rows.append(dict(N=N,E=E,r=r,Q=E+r,criterion=kind,
                                     analytic=limit,spectral=spectral,**row))
    return rows


def controls():
    rows=[]
    for name,spec,r,occupied in (
            ("low",range(4),0,range(4)),("high",range(4),1,range(4)),
            ("detuned",range(4),.5,range(4)),("holes",(0,1,3,4),0,(0,1,3,4)),
            ("interleaved",np.arange(0,3.1,.5),.5,range(4)),
            ("wide",np.arange(0,3.1,.25),.25,range(4))):
        levels=np.asarray(spec,float)
        w=np.isin(levels,list(occupied)).astype(float)
        w/=w.sum()
        M=incidence(levels,r)
        for title,mode,phi,random in (
                ("aligned","exact",0.,False),("phase_reversed","exact",pi,False),
                ("phase_erased","exact",0.,True),("low_only","low",0.,False)):
            x=allocate(w,M,mode)
            row=launch(rotation(levels,r,w,x),levels,5,r,w,phi,random)
            if random:
                assert abs(row["wrong"]-row["correct"])<TOL
            if mode=="low" and r==0:
                assert abs(row["success_fidelity"]-1)<TOL
            rows.append(dict(spectrum=name,r=r,Q=5+r,case=title,**row))
    return rows


def random_tests():
    rng=np.random.default_rng(SEED)
    for N in NS:
        levels=np.arange(N+1,dtype=float)
        for i in range(24):
            E=11.
            r=int(rng.integers(-N,N+2))
            w=rng.dirichlet(np.ones(N+1))
            M=incidence(levels,r)
            energies_all=energies(levels,E,r)
            U=np.zeros((len(energies_all),)*2,complex)
            for value in np.unique(energies_all):
                active=np.where(energies_all==value)[0]
                U[np.ix_(active,active)]=(unitary_group.rvs(len(active),random_state=rng)
                       if len(active)>1 else np.exp(2j*pi*rng.random()))
            n=N+1
            # Infer each absorption probability on the energy columns.
            x=(abs(U[2*n:,:2*n])**2).sum(axis=0).reshape(2,n)*w
            C,B=boundary(w,M,x)
            row=launch(U,levels,E,r,w)
            opt=launch(rotation(levels,r,w,x),levels,E,r,w)
            assert max(row["correct"]-C,B-row["wrong"],abs(opt["correct"]-C),
                       abs(opt["wrong"]-B))<TOL
            yield dict(N=N,r=r,trial=i,limit=C,attained=opt["correct"],
                       wrong_floor=B,**row)


if __name__=="__main__":
    save("deposit-data",grid())
    save("deposit-control",controls())
    save("deposit-check",list(random_tests()))
    save("deposit-cost",trial_plan("energy_and_label",cos(pi/5)**2,
                                   cos(pi/7)**2,.003,SEED+1))
