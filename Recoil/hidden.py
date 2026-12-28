"""28I. Search for pair cancellation, then check three-register states directly."""
from math import atan2, sin, cos, pi, sqrt
import numpy as np
from scipy.optimize import brentq
from check import save
from train import marginal, PAIRS, temporal
from robust import state, score, scalar_score, trials, FLAGS, AREAS

ALPHA,BETA=sqrt(1.5),sqrt(2)


def balance(b):
    return cos(ALPHA*b)*cos(b), cos(ALPHA*b)*sin(b), sin(b)*sin(ALPHA*b)


def fringe(b,c):
    u,_,v=balance(b)
    return u*np.cos(ALPHA*c)*np.sin(c)+v*np.sin(ALPHA*c)*np.cos(BETA*c)


def harmonic(b,c):
    u,w,v=balance(b)
    den=u*u+2*w*w+v*v
    x,y,a,z=w*cos(ALPHA*c),w*sin(ALPHA*c),u*sin(c),v*cos(BETA*c)
    base=(-.5*((u*cos(c))**2+(v*sin(BETA*c))**2)-x*x-y*y-.25*(a*a+z*z))/den
    return base, sqrt(3)*(x*a-y*z)/den


def search():
    grid=np.linspace(0,2*pi,4097)
    rows=[]
    for j in range(1,65):
        # Exclude the trivial exact zeros of sin B.
        if j%32==0:
            continue
        b=j*pi/32
        a=atan2(sin(b),cos(ALPHA*b))%pi
        vals=fringe(b,grid)
        for i in np.where(vals[1:]*vals[:-1]<0)[0]:
            c=brentq(lambda t:fringe(b,t),grid[i],grid[i+1],xtol=1.e-15)
            base,h=harmonic(b,c)
            rows.append(dict(j=j,cell=i,A=a,B=b,C=c,area=a+b+c,baseline=base,cosine=h,
                             peak=base+abs(h)))
    return sorted(rows,key=lambda row:row["area"])

def change(r,angle=0.,visibility=1.):
    diff=FLAGS[:,None,2]-FLAGS[None,:,2]
    return r*np.where(diff,visibility*np.exp(1j*angle*diff),1.)


def distance(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def exchange():
    # Move a transfer between 1 and 3, keep 2 in place. Outcome sign depends on 2.
    op=np.zeros((27,27))
    for i in (1,2):
        for j in (0,1,2):
            op[9*i+3*j,3*j+i]=1 if j==0 else -1
    return op+op.T,1j*(op.T-op)


X,Y=exchange()


def compare(name,coherent,r):
    assert np.linalg.eigvalsh(r)[0]>-1.e-10 and abs(np.trace(r)-1)<1.e-10
    pairs=[distance(marginal(coherent,3,p),marginal(r,3,p)) for p in PAIRS]
    out=dict(case=name,score=score(r),contrast=np.trace(X@r).real,sine=np.trace(Y@r).real,
             pair12=pairs[0],pair13=pairs[1],pair23=pairs[2],max_pair=max(pairs),
             joint=distance(coherent,r),max_diagonal_change=max(abs(np.diag(coherent-r))))
    return out


def run():
    roots=search()
    fine=[]
    for row in roots:
        tau,_=temporal(2,0,[row[k] for k in "ABC"])
        assert abs(scalar_score(tau)-row["baseline"]-row["cosine"])<1.e-10
        if row["peak"]>.05:
            fine.append(row)
    save("hidden-search",roots)
    design=max(fine,key=lambda r:r["peak"])
    assert design["j"]==58 and design["cell"]==2792
    areas=tuple(design[k] for k in "ABC")
    from hidden_bounds import LO,HI
    assert float(LO)<areas[2]/pi<float(HI)
    r,err=state(areas)
    assert err<1.e-10
    base,h=harmonic(*areas[1:])
    c=2*h/sqrt(3)
    scan=[]
    for angle in np.linspace(0,2*pi,97):
        row=compare("phase",r,change(r,angle))
        row["angle"]=angle
        assert row["max_pair"]<1.e-9 and row["max_diagonal_change"]<1.e-9
        assert abs(row["score"]-base-h*cos(angle))<1.e-9
        assert abs(row["contrast"]+1j*row["sine"]-c*np.exp(1j*angle))<1.e-9
        assert abs(row["joint"]-sqrt(2)*c*abs(sin(angle/2)))<1.e-9
        scan.append(row)
    save("hidden-phase",scan)
    mixed=change(r,visibility=0.)
    assert np.max(abs(mixed-(r+change(r,pi))/2))<1.e-12
    data=[compare("original",r,r),compare("random_sign",r,mixed),
          compare("quarter_turn",r,change(r,pi/2)),compare("inverted",r,change(r,pi)),
          compare("all_times_recorded",r,state(areas,logged=True)[0])]
    assert abs(data[1]["score"]-base)<1.e-10 and data[1]["max_pair"]<1.e-9
    assert data[-1]["score"]<0 and data[-1]["max_pair"]>.1
    for label,p,k,ratio in [("old_28G",AREAS,0,1.),("short",(pi/6,)*3,0,1.),
                            ("unbalanced",areas,0,.98),("extra_seed",areas,1,1.),
                            ("near_rational_C",(*areas[:2],15*pi/11),0,1.)]:
        control,_=state(p,k=k,ratio=ratio)
        test=compare(label,control,change(control,visibility=0.))
        assert test["max_pair"]>1.e-8
        data.extend([compare(label+"_coherent",control,control),test])
    save("hidden-data",data)
    sensitivity=[]
    for e in (1.e-6,1.e-5,1.e-4,.001,.003,.01,.03,.1):
        for j,key in enumerate("ABC"):
            for sign in (-1,1):
                p=list(areas)
                p[j]+=e*sign
                perturbed,_=state(tuple(p))
                out=compare(key,perturbed,change(perturbed,visibility=0.))
                out.update(error=sign*e,coherent=score(perturbed))
                sensitivity.append(out)
    save("hidden-errors",sensitivity)
    print(len(roots),"roots,",len(fine),"above .05. Full versus lifted error",err)
    print("Nominal score",score(r),"designs",trials(score(r)),trials(score(r),True))


if __name__=="__main__":
    run()
