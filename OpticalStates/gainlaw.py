"""What can a calibration of mean power tell us about the gain noise?"""
from fractions import Fraction as F
import numpy as np
from common import save

tol = 1.e-9
rng = np.random.default_rng(5810)
G = [F(1,4),F(1),F(4)]
A = [F(1,2),F(33,100),F(17,100)]
B = [F(34,1000),F(65,100),F(316,1000)]


def rational(q):
    return [((1-q)*a+q*b)*q*l/(1-q+l*q)-q*b for l,a,b in zip(G,A,B)]


assert sum(A)==sum(B)==1
assert sum(rational(F(1,4)))==sum(rational(F(3,4)))==0
assert sum(rational(F(1,2)))==-F(9,1250)
assert rational(F(1,2))[1]==-F(2,25)


def meter(q,gains):
    # Inputs are genuine normalized two-component fields.
    v = np.sqrt(np.array([q,1-q]))
    pairs = np.column_stack((np.sqrt(gains),np.ones(len(gains))))*v
    W = np.linalg.qr(pairs[...,None])[0]
    return np.abs(W[:,0,0])**2


def check(q,g,a,b,weight=1.):
    pi = (1-q)*a+q*b
    if weight!=1.:
        pi = weight*pi+(1.-weight)*np.array([0.,1.,0.])
    local = meter(q,g)
    joint = pi*local-b*q
    shift = pi@local-q
    pred = q*(1-q)*(g*a-b)/(1+(g-1)*q)
    if weight==1.:
        assert np.max(abs(pred-joint))<tol
    return shift,joint


g,a,b = [np.array(z,float) for z in (G,A,B)]
a0 = np.array([.64,.20,.16])
b0 = g*a0
D = []
for q in np.linspace(0,1,201):
    drift,joint = check(q,g,a,b)
    assert np.max(abs(np.array(rational(F(round(q*200),200)),float)-joint)) < tol
    assert abs(check(q,g,a0,b0)[0])<tol
    weight = 1-3*q*(1-q)
    nf = check(q,g,a0,b0,weight)[0]
    assert abs(nf)<tol
    D.append(dict(q=q,drift=drift,jointlow=joint[0],jointunit=joint[1],
                  jointhigh=joint[2],nonaffine_drift=nf,neutral_frequency=1-.8*weight))
save("gainlaw-data",D)


def matrix(x,g):
    return (x*(1-x))[:,None]/(1+np.outer(x,g-1))


rows=[]
for gap in np.geomspace(.5,1.e-7,48):
    s=np.array([1.-gap,1.+gap])
    x=np.array([.25,.75])
    M=matrix(x,s)
    obs = lambda t: check(t,s,np.array([.5,.5]),np.array([.8,.2]))
    y = np.array([obs(t)[0] for t in x])
    fit = np.linalg.solve(M,y)
    shift,joint = obs(.5)
    rows.append(dict(gap=gap,cond=np.linalg.cond(M),mean=abs(shift),flag=max(abs(joint)),
                     endpoint_error=max(abs(fit-(s*.5-[.8,.2])))))
save("gainlaw-close",rows)
fits=[]
for k in range(2,7):
    s = np.geomspace(.1,10.,k)
    x = np.arange(1,k+1)/(k+1)
    M = matrix(x,s)
    a,b = rng.dirichlet(np.ones(k),size=2)
    fit = np.linalg.solve(M, np.array([check(t,s,a,b)[0] for t in x]))
    err = max(abs(fit-(s*a-b)))
    probe = rng.uniform(.05,.95,25)
    held = max(abs(matrix(probe,s)@fit-[check(t,s,a,b)[0] for t in probe]))
    assert err<tol and held<tol
    fits.append(dict(k=k,cond=np.linalg.cond(M),fit_error=err,heldout_error=held))
save("gainlaw-fit",fits)
print(fits[-1],rows[-1])
