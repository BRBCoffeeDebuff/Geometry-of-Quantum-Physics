# A cap bound and a one-sided test

[Reader](triadtrial.md) · [Screen](triadtrial-protocol.md) · [Checks](triadtrial-check.md)

## Source and timing

Use [50F](turncut-proof.md) with a hidden input label, the [ideal channel](phaseprice-proof.md) as comparator and separate local sign readouts. In a register implementation the trusted source prepares $(|0\rangle+e^{it}|1\rangle)/\sqrt2$ up to calibrated infidelity. Read each local Pauli quadrature $X\cos\theta+Y\sin\theta$ by basis rotation and a binary measurement. Angles are radians and all scores are dimensionless. No energy-to-click rule is involved.

A trusted isolated randomizer selects each row independently, using the exact weights below. Preparation and questions are deliberately correlated by the row. The instrument gets only the prepared state, before knowing any questions. Supply only the local angle to each reader after storage and distribution. Neither test identity, global orientation, sign to be scored nor timing variation may leak separately. The same local question has the same interface across all rows. Require the conditional nonsignalling response for a given classical message, including any memory from earlier trials. Audit settings, timestamps, all signs, misses and duplicates. Record every scheduled launch. Assign a fixed local sign on a missing response for the proof. Scoring every incomplete or invalid record as a hit dominates this completion. No fair sampling.

## Correcting the score

Let each actual preparation have fidelity $\langle\psi|\rho|\psi\rangle\ge1-\sin^2(\Delta/2)$ to its intended pure state, $\Delta=1^\circ$. Use the full three-dimensional hidden Bloch vector $h$, $|h|\le1$. The true Bloch vector lies in the unit ball cut by the plane $u\cdot r\ge\cos\Delta$, the convex hull of pure vectors in the angular cap about $u$.

In the [two-origin proof](turncut-proof.md) now let each $\kappa_a$ be the minimum of $1+h\cdot r$ over all reference tests at that origin. Reference directions from different origins were at least $30^\circ$ apart. For actual pure vectors the separation is at least $30^\circ-2\Delta$. Convexity extends the bound on the length of their sum to the two caps. Consequently $\kappa_0+\kappa_{\pi/6}\ge K'=2(1-\cos(\pi/12-\Delta))$, using radians in formulas.

Each mixed triple of input vectors still has mean of norm at most $2\sin(\Delta/2)$, since each vector moved at most that distance. Thus the conditional mixed cost satisfies $\ell_a\ge\eta(1-e)-2\sum b_i/3$ for $\eta=1-2\sin(\Delta/2)$. Using the same capped weights gives
$$\eta c\le\sum_a(L_a+U_a/K'),\qquad B=4+28/K'.$$
Here $c$ is the classical probability on the maximally mixed input, independent of the actual mixture used to probe the device. The test minimizes no fitted parameters. A direct uniform probability subtraction of $\sin(\Delta/2)$ from the old per-launch floor would leave a vacuous bound.

## Randomization and rejection

Draw rows with probabilities equal to their [50F coefficients](turncut-proof.md) divided by $B$, also dividing reference coefficients by $K'$. Use full precision in implementation. Then the per-launch conditional probability of a hit is at least
$$p_0=\eta/(16B)=0.0001291974512\ldots$$
under $c\ge1/16$ at each past history. Couple each conditional hit to a uniform variate. Its indicator dominates a fresh Bernoulli variable of probability $p_0$. Equivalently apply binomial recursion to the conditional tails. This remains valid for adaptive devices subject to the pointwise null. It would not justify a null constraining only the unconditional mean fraction across an arbitrary run.

Fix $n=250000$ and reject at 22 hits or fewer. The binomial lower tail there is 0.036434, below the reserved 0.04. At 23 it is 0.055118. No interim stopping or selection among alternatives. If the model assumptions and calibration hold, a rejection rules out that classical weight under the stated null. Failure to reject cannot certify the existence of the classical scheme.

## Independent calibration

One sufficient idealized audit assumes 24 stable, independently reproduced input states and an independent trusted projection onto each intended state, with no shared angular bias. For each state require zero failures in 102,202 calibration launches. Count a missing calibration as failure. If any infidelity exceeds $\sin^2(\Delta/2)$, the corresponding probability to pass is below $0.01/24$. A union bound costs at most 0.01, so the overall false rejection budget stays below 0.05. This assumes stability between calibration and production, exact trusted projections and no leakage into extra modes. Independently validate the phase reference, isolation and detector transfer functions. If these premises cannot be justified, the numerical error guarantee is unavailable. The zero-failure requirement can itself have very low yield. The powers quoted are for the production test with valid calibration.
