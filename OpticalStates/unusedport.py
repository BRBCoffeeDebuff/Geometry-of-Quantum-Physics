"""Calibrated positive report channels and one unused output test."""
from itertools import combinations
from math import comb
import numpy as np
from scipy.linalg import helmert
from common import save


def masks(m,k):
    ops = []
    for S in combinations(range(m),k):
        a = np.zeros(m)
        a[list(S)] = 1/np.sqrt(comb(m-1,k-1))
        ops.append(a)
    return np.array(ops)


def reveal(m,c):
    return np.vstack([np.full(m,np.sqrt(c)),np.eye(m)*np.sqrt(1-c)])


def soft(m,c):
    d = np.sqrt(1-c)
    b = (np.sqrt(d*d+m*c)-d)/m
    return b+d*np.eye(m)


def check(ops,mode,parameter):
    m = ops.shape[1]
    gram = ops.T@ops
    c = gram[0,1]
    assert abs(gram-(np.eye(m)*(1-c)+c)).max()<1.e-10
    a = ops[(ops**2).sum(axis=1)>0]/np.sqrt(m)
    w = (a*a).sum(axis=1)
    x = a*a/w[:,None]
    d = np.empty_like(x)
    H = helmert(m-1,full=True)
    for j in range(m):
        out = np.delete(a,j,axis=1)@H.T
        assert np.max(abs((out**2).sum(axis=1)+a[:,j]**2-w)) < 1.e-11
        d[:,j] = (out[:,1:]**2).sum(axis=1)
    # d is joint mass of report and leakage given fixed reference.
    score = (x*d).sum()
    fixed = d.sum(axis=0)
    v = np.sqrt(x)
    pair = 0.
    for i,j in combinations(range(m),2):
        pair += w@((1-x[:,i]-x[:,j])*(v[:,i]-v[:,j])**2)/(m-1)
    Q = w@((x-1/m)**2).sum(axis=1)
    saving = (1-1/m)*(1-c)-Q
    slack = 2/m*(w@(v.sum(axis=1)*(v**3).sum(axis=1))-1)
    err = max(abs(score-pair),abs((m-1)/m*score-saving-slack),
              abs(fixed-(m-2)*(1-c)/m).max(),abs(w.sum()-1))
    assert slack>=-1.e-10 and err<1.e-9
    return dict(m=m,device=mode,setting=parameter,C=c,raw_unused=fixed.mean(),
                conditional=score,saved=saving,bound=score*(m-1)/m,
                nonuniform_slack=slack,price=Q,error=err)


rows = []
for m in (2,3,4,5,8):
    for k in range(1,m+1):
        rows.append(check(masks(m,k),"mask",k))
    for c in np.linspace(0,1,41):
        for f in (reveal,soft):
            rows.append(check(f(m,c),f.__name__,c))
    if m==2:
        continue
    k = (m+1)//2
    c = (k-1)/(m-1)
    for u in np.linspace(0,1,51):
        z = np.vstack([np.sqrt(u)*masks(m,k),np.sqrt(1-u)*reveal(m,c)])
        rows.append(check(z,"mixture",u))
        assert abs(rows[-1]["nonuniform_slack"]) < 1.e-10
    # Deliberate violation. Randomly flip phases, no share change.
    ops = np.array([[(-1.)**((j>>i)&1) for i in range(m)] for j in range(2**m)])
    ops = np.vstack([np.full(m,np.sqrt(c)),np.sqrt((1-c)/len(ops))*ops])
    # The nonnegative-amplitude identity is inapplicable to these rows.
    a = ops/np.sqrt(m)
    assert abs(ops.T@ops-(c+(1-c)*np.eye(m))).max()<1.e-10
    score = sum(np.sum((np.delete(a,j,axis=1)@helmert(m-1).T)**2) for j in range(m))/m
    assert (m-1)/m*score < (1-1/m)*(1-c)-1.e-10
    rows.append(dict(m=m,device="phase",setting=c,C=c,raw_unused=score,
                     conditional=score,saved=(1-1/m)*(1-c),bound=score*(m-1)/m,
                     nonuniform_slack="",price=0.,error=""))
save("unusedport-data",rows)
print(len(rows),max(r["error"] for r in rows if r["error"]!=""))
for r in rows:
    if r["m"]==3 and abs(r["C"]-.5)<1.e-10 and r["device"]!="mixture":
        print(r)
