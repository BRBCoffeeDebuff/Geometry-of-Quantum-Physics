# Sensitivity, controls and independent checks

[Reader](twomoments.md) · [Proof](twomoments-proof.md) · [Literature and protocol](twomoments-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twomoments.py
OPENBLAS_NUM_THREADS=1 python3 -B twomoments_plot.py
~~~

[247 rows](twomoments-data.csv) · [Code](twomoments.py) · [Plot](twomoments_plot.py)

The curve rows are analytic. The seven integral rows compare the formula with direct polar and azimuthal quadrature of the maximum of all three functions, splitting at ties. Maximum discrepancy was below $2\times10^{-14}$. The binary rows compare integrated entropy with the centered binary score plus log normalization, with $b$ in extra. The quadrupole rows store $h,c,w$. The bits rows give the additional information bound and the binary minimum, in bits, then the additional bound in nats. All calculations use double precision. The inequality and strict sign have analytic proofs. Digits quoted for designs are numerical.

With seed 55717 the simulation uses 300,000 trials per sample comparison. The maximum rows sample uniform poles. The binary and trine simulations sample conventional responses for uniform independent inputs and analyzer frames. Classical rows sample inputs by rejection against the posterior around a uniform pole, with a response computed solely from that pole in the trine frame. Sampling the joint law in this order is possible by symmetry. At γ=.90 the trine mean was .49849 against .5 and the classical mean .48936 against .49052. The binary mean was 1.67239 against 1.66931 with standard error .00700. This last calculation lacks even approximately the precision to detect the information excess. The checks passed the predeclared six standard errors plus five score ranges divided by sample size. The linear-only variant fails as predicted. Three other contrasts are diagnostics only.

### Prospective design and stopping decision

Use the source, phase reference, three-mode isometry, event accounting and independent checks of [57I](sixtrine-check.md), adding independent uniform input rotations and independent uniform rotations of each chosen analyzer. Verify the randomizer, detector recovery, dark background, leakage, source statistics and calibration of the input and analyzer by separate runs. Record all invalid launches at the score minimum. Engineered records must have a separately justified information budget. The candidate null is a common classical record with $I\le I_{.90}$. An untrusted preparation label or setting leak defeats the test. Controls on calibration must bound errors in the two means relative to the ideal randomized experiment, including errors of the sampling law. No such calibration has been made here.

Let $G=(2b/d)((1/2-U)/W)^2$, $\Delta=1/2-U$. Subtract the following two allowances from each measured mean before applying the boxed bound. Reserve simultaneous calibration failure probability .001 and require independently justified systematic errors below $G/8$ in the binary score and $\Delta/8$ in the trine score. Subtract also $R\sqrt{\ln(500)/(2n)}$ on each arm, with $R=K(1)$ or $W$. With fixed independent trial counts, Hoeffding and a union bound give false rejection probability at most .005 for the single primary design. Reject only when the resulting lower bound exceeds $I_{.90}$, all in nats. There is no scan over weights or visibilities on experimental data.

The design rows store the systematic allowance, range, sufficient sample count and actual sampling allowance. We set the latter below the respective systematic allowance using a 1% sample margin. At the two target means the residual excess is at least $G[(3/4)^2-1/4]>0$. This is a sensitivity calculation, not a power guarantee. For γ=.90, $G$ is about $5.21\times10^{-7}$ nats. The binary calibration allowance is $6.52\times10^{-8}$ in score units. The conservative sufficient counts are about $2.34\times10^{18}$ and $1.50\times10^8$. They are not necessary lower limits. Even one failed binary trial per million with worst-case score impact can exceed the design tolerance. A null result would leave the unbounded-record explanation open. This design is impractical compared with [57I](sixtrine.md), which tests a narrower premise. No further trials are justified by these calculations alone.
