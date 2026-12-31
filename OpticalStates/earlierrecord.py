"""Early records and later signs. The first operation is performed before routing."""
import numpy as np
from common import save

rng = np.random.default_rng(5813)
tol = 1.e-10
# Outcomes none, prompt and delayed in the early gate. Columns are empty or full.
K = np.array([[.96,.12],[.03,.22],[.01,.66]])
a,b = np.array([.2,.8]),np.array([.8,.2])
ops = np.sqrt(np.array([[.2,.8,.2],[.8,.2,.8]]))
rows,joint = [],[]
err = 0.
for x in (0.,.15,.35,.5,.73,.97,1.):
    for r in np.linspace(0,1,51):
        phase = rng.uniform(0,2*np.pi)
        v = np.array([np.sqrt(x),0.,np.sqrt(1-x)*np.exp(1j*phase)])
        c,s = np.sqrt(1-r),np.sqrt(r)
        U = np.array([[1.,0.,0.],[0.,c,s],[0.,-s,c]])
        modes = U@v
        # Apply the two calibrated amplitude gains, then normalize each branch.
        W = np.tile(modes,(2,1))
        W[:,1] *= [2.,.5]
        weights = a*np.linalg.norm(W,axis=1)**2
        W /= np.linalg.norm(W,axis=1)[:,None]
        u = abs(W[:,0])**2
        p = abs(modes[1])**2
        # Direct ordered quantum instrument. The initial mode can only trigger
        # the second column of K if it is the occupied early mode.
        law = np.empty((3,2))
        for k,(dark,active) in enumerate(K):
            post = np.sqrt([active,dark,dark])*v
            law[k] = (abs(ops*(U@post))**2).sum(axis=1)
        # Conditional calculation from the late-only branch.
        blend = K@np.vstack((1-u,u))*weights
        # Causal latent-occupation comparator with positive probabilities.
        classical = x*np.outer(K[:,1],a)+np.outer(K[:,0],p*b+(1-x-p)*a)
        delta = max(np.max(abs(blend-law)),np.max(abs(law-classical)),
                    np.max(abs(law.sum(axis=1)-K@[1-x,x])),
                    abs(weights.sum()-1),abs(weights@u-x))
        spread = weights@((u-x)**2)
        expected = x*x*p*p*np.sum((b-a)**2/weights)
        err = max(err,delta,abs(spread-expected))
        assert min(law.flat)>-tol
        rows.append(dict(x=x,r=r,phase=phase,p=p,plus=weights[0],early_plus=u[0],
                         early_minus=u[1],mean=weights@u,physical_score=spread,
                         causal_score=(abs(v[0])**2-x)**2,counter_score=x*(1-x),
                         missed=law[0].sum(),prompt=law[1].sum(),delayed=law[2].sum()))
        if x==.5 and any(abs(r-z)<tol for z in (0,.5,1)):
            for y,label in enumerate(("up","down")):
                joint.append(dict(r=r,report=label,conditional_share=u[y],
                                  no_early=law[0,y],prompt=law[1,y],delayed=law[2,y],
                                  ideal_early=x*a[y],ideal_no_early=weights[y]-x*a[y]))
assert err<tol
assert abs(joint[-2]["conditional_share"]-.2)<tol
assert max(r["physical_score"] for r in rows)>.09-1.e-10
save("earlierrecord-data",rows)
save("earlierrecord-joint",joint)
print(len(rows),len(joint),err,joint[-2:])
