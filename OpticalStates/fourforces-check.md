# Challenges to the four-direction lemma

[Reader](fourforces.md) · [Proof](fourforces-proof.md) · [Protocol](fourforces-protocol.md) · [741 rows](fourforces-data.csv) · [Code](fourforces.py) · [Plot](fourforces_plot.py)

Run from OpticalStates in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fourforces.py
OPENBLAS_NUM_THREADS=1 python3 -B fourforces_plot.py
~~~

## The route that did not close the proof

At fixed weights one can differentiate the shadow cost with respect to the four site positions. The [57L edge formula](shadowmedian-proof.md) gives a sum of incident unit directions times edge coefficients. This follows also by differentiating the piecewise linear projected cost off its measure-zero order ties, then applying the surface divergence theorem to the cells. Equivalently, all angle derivatives in that formula multiply the edge lengths with the same coefficient $\min(\min_i a_i,1/2-\max_i a_i)$, so their sum vanishes by the Euclidean Schläfli identity.

In 120,000 draws, 60,202 had every weight below half. The smallest sampled maximum normalized gradient length was 0.87653. Local attempts approached 0.86615, with others stopping higher. Individual lengths as small as 0.0328 refute a tempting stronger pointwise bound for arbitrary sites and weights. Finite differences in five nonsymmetric examples using steps down to $10^{-5}$ agree with the computed directional derivatives within $10^{-6}$ at the last step. None of this supplies a global bound. The proof instead fixes the sites and varies only the weights, then uses a direction inequality under two strict geometric conditions.

## Two calculations and deliberately broken controls

Seed 55713. For four uniform sites on the sphere, compute $x_i\cdot G_i$ from the uniform edge formula by taking four times the directional component of each site gradient. Independently project from each pole, check that each perpendicular foot is interior, sum the six angular half-widths to $\pi$, and integrate each piece directly. For a piece of angular length $A$, height $h$ and $b=\sqrt{1+(h/\sin A)^2}$, the integral is $\operatorname{atan2}(b\sin A,\cos A)/b$.

* Use 71 nearly split triangles with tips $(\sqrt{1-t^2},0,\pm t)$ and $(-c,\pm\sqrt{1-c^2},0)$, $c=(1+t^2/4)/2$, $.002\le t\le.84$. At the closest spacing the two components are 0.866324 and 0.866393, both just above the predicted limit. For 80 other cases selected from 214 qualifying randomly balanced sets, the two integrals also agree within $10^{-7}$. Each balanced row stores the pole index in other, the direction in x,y,z and its balancing weight in tag.
* Directly sample 200,000 independent viewing directions for each of six selected good sets and two failed controls. Rank the four projections directly and average the signed vertical coordinates. Agreement is within six standard errors plus five samples. Breaking the angle constraint gives a component of 0.260. Breaking positive balance gives 0.022 despite all pairwise angles being small. The broken examples concern the intermediate lemma only.
* A mathematical sufficiency result for all finite analyzers supplies no separate statistical signal at or below the threshold. Above it use the [six-preparation score, all-gate rejection rule and calibration limits](sixtrine-check.md). The predicted ideal excess over the score ceiling at visibility $v$ is $v\sqrt3/6-1/4$. A finite test can reject a specified record. It cannot validate all possible readers at once. No optical data were taken.
