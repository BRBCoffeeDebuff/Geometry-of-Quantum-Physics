"""Post-protocol check of classical field products. Unit energy per input."""
import csv
import numpy as np
from timing import SHAPES, TIMES, TOL, kernel, save
from pathlib import Path

with Path(__file__).with_name("timing-counts.csv").open() as f:
    particles={(r["shape"],r["polarization"]):r for r in csv.DictReader(f) if r["device"]=="ideal"}

rows=[]
for name,(a,b) in SHAPES.items():
    for n in (5,37):
        # Direct field propagation, no use of the overlap formula.
        left=np.zeros((4,2),complex)
        left[:,0]=a
        products={}
        for label,k in [("labeled",1),("parallel",0)]:
            right=np.zeros_like(left)
            right[:,k]=b
            accumulated=np.zeros((4,4))
            for theta in 2*np.pi*np.arange(n)/n:
                v=right*np.exp(1j*theta)
                u1,u2=(left+v)/np.sqrt(2),(left-v)/np.sqrt(2)
                I,J=(abs(u1)**2).sum(axis=1),(abs(u2)**2).sum(axis=1)
                assert abs(I.sum()+J.sum()-2)<TOL
                accumulated+=np.outer(I,J)
            products[label]=accumulated/n
        for score,W in zip(("two_clicks","hard","triangle"),(np.ones((4,4)),*kernel(TIMES))):
            labeled,parallel=[(products[k]*W).sum() for k in ("labeled","parallel")]
            measured=parallel-labeled
            expected=float(particles[name,"parallel"][score])-float(particles[name,"labeled"][score])
            assert abs(measured-expected)<TOL
            rows.append(dict(shape=name,phase_samples=n,gate=score,unit_product_labeled=labeled,
                             unit_product_parallel=parallel,wave_change=measured,photon_change=expected,
                             failed_half_prediction=expected/2))
save("timing-waves",rows)
assert max(abs(r["wave_change"]-r["failed_half_prediction"]) for r in rows)>.24
