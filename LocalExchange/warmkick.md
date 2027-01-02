# 85D · Losing the address on a quantum lattice

[Index](README.md) · [Prior work and test design](warmkick-protocol.md) · [Program](warmkick.py) · [Data](warmkick-data.csv) · [Checks](warmkick-checks.csv) · [Replay](README.md#replay)

A warm quantum detector can lose the evidence of one local hit even when a reader can measure **all of it at once**. Imagine one finger tapping an unknown point on a sheet of tiny interacting magnets. At fixed positive temperature, as the number of plausible contact points grows without bound, the best alarm probability after that tap approaches its false-alarm probability. This conclusion concerns a tap that leaves, with no address, outgoing probe, previous copy or other trace available. A prepared detector can work very differently.

The simple cancellation in [the classical argument](oneflip.md) breaks already on four magnets. We can replace it by a bound on how far one local operation reaches in a short time. The short time used in the proof is a mathematical averaging parameter. The detector is free to run for as long as it likes after the tap.

![Best alarm contrast and a diagnostic of imperfect cancellation on small quantum rings](warmkick.png)

## Result and scope

Consider finite spin systems on boxes or tori of a fixed-dimensional lattice, with bounded local dimension, bounded finite-range interactions and uniformly bounded sum of interaction norms touching each site. Let $\rho=e^{-\beta H}/Z$ at fixed $0<\beta<\infty$. Set $\hbar=1$ for time evolution. The pulse applies one unitary $U_i$ with support in a ball of bounded radius about site $i$ and leaves. An independent unobserved classical draw picks $i$ with probability $w_i$. A coherent superposition of contact alternatives is a different input. Write

$$
 Q=\sum_i w_i U_i\rho U_i^\dagger,\qquad M=(\sum_i w_i^2)^{-1},\qquad
 D_*=\tfrac12\|Q-\rho\|_1.
$$

The difference of the two probabilities of any event after any common channel is bounded by $D_*$, attained by projecting onto the positive eigenspace of $Q-\rho$. In particular the best equal-prior success probability is $(1+D_*)/2$.

**Conditional theorem.** No translation symmetry, clustering of the thermal state, dynamics of relaxation or spectral gap is required. For every time width $s>0$,

$$
 D_* \le K s^2+\frac12\sqrt{\frac{8c B}{M}
 \exp\!\left(v^2s^2+\frac{\beta^2}{4s^2}\right)}.
$$

Here $K=\sup_i\|[H,[H,U_i]]\|$ is uniformly bounded since only interactions meeting the first neighborhood can survive in the second commutator. Use constants $c\ge2,\mu,v>0$ for the real-time [Lieb–Robinson bound](warmkick-protocol.md)

$$
 \|[U_i(t),U_j(u)]\|\le c e^{v|t-u|-\mu d(i,j)},
 \qquad U_i(t)=e^{itH}U_i e^{-itH},
$$

also for adjoints. Enlarge $c$ for overlapping supports and their bounded radii. The distance is between centers. $B=\sup_i\sum_j e^{-\mu d(i,j)}$ is finite uniformly in volume. $K$ has units of energy squared, $v$ here is an inverse time, and the exponents are dimensionless. Taking $s^2=\beta^2/(2\log M)$ for $M>1$ gives $O(1/\log M)+O(M^{-1/4})$. This conservative rate suffices to prove vanishing contrast. It is too loose for small-system design.

## Why a smooth comparison works

The problem is the inverse thermal weight. Direct imaginary-time evolution of a local pulse need not have uniformly bounded norm in higher dimensions. Diósi's [spatial averaging question](warmkick-protocol.md) motivated the test. We use only ordinary real-time propagation to control the following auxiliary matrices.

**1. Keep the cancellation of the trace.** With $g_s$ the centered normal density of variance $s^2$, let $V_i=\int g_s(t)U_i(t)\,dt$. Its norm is at most one. Taylor's integral remainder and symmetry give $\|U_i-V_i\|\le Ks^2/2$. Define

$$
 Y_i=V_i\rho V_i^\dagger-\tfrac12\{V_i^\dagger V_i,\rho\},\qquad
 Y=\sum_i w_iY_i .
$$

These are traceless Hermitian differences. Replacing $V_i$ by $U_i$ recovers the actual difference for contact $i$. Expanding both products bounds the trace-norm error by $4\|U_i-V_i\|$. Therefore $D_*\le Ks^2+\|Y\|_1/2$. Dropping the anticommutator would destroy the next cancellation.

**2. Control the inverse weights.** Write $A_i=\rho^{-1/2}V_i\rho^{1/2}$, $C_i=\rho^{1/2}V_i\rho^{-1/2}$. For $A_i$ replace $g_s(t)$ in the integral by

$$
 g_s(t)\exp\left(\frac{\beta^2}{8s^2}-\frac{i\beta t}{2s^2}\right).
$$

For $C_i$ reverse the imaginary sign. Indeed the matrix element at energy difference $\omega$ acquires the factor $\exp(-s^2\omega^2/2\pm\beta\omega/2)$ by the ordinary Gaussian Fourier integral. Both kernels have absolute integral $b=\exp(\beta^2/8s^2)$. Then

$$
 R_i=\rho^{-1/2}Y_i\rho^{-1/2}
 =A_iA_i^\dagger-\tfrac12(C_i^\dagger A_i+A_i^\dagger C_i).
$$

**3. Bound each cross term by a commutator.** Cyclicity gives

$$
 \operatorname{tr}Y_i R_j=
 \tfrac12\operatorname{tr}\rho
 (V_i^\dagger[R_j,V_i]+[V_i^\dagger,R_j]V_i).
$$

For each product in $R_j$, expand the commutator into two terms. The untouched factor has norm at most $b$. Commuting $V_i$ with a filtered factor or its adjoint costs at most $cb e^{-\mu d(i,j)}E e^{v|t-u|}$ with $t,u$ independent normal variables of variance $s^2$. The expectation is at most $2e^{v^2s^2}$ by summing both exponential signs. Hence

$$
 |\operatorname{tr}Y_i R_j|\le 8c b^2 e^{v^2s^2-\mu d(i,j)} .
$$

**4. Convert to an alarm.** Put $R=\sum_i w_iR_i$. Hilbert–Schmidt Cauchy–Schwarz on $\rho^{1/4}R\rho^{1/4}$ and $\rho^{1/4}\operatorname{sign}(Y)\rho^{1/4}$ gives $\|Y\|_1^2\le\operatorname{tr}YR$. The second squared norm is at most one by Schatten Hölder. Now sum the cross terms using $2w_iw_j\le w_i^2+w_j^2$ to get the stated bound. It is the spatial sum of a commutator estimate, independent of the decay of ordinary spin correlations.

## Checks and attempted failures

Run **warmkick.py** under the indexed Python 3.12 environment. Deterministic diagonalization, no sampling. In bond units $H=-\sum_i(Z_i Z_{i-1}+g_i X_i)$ on a ring. Use $U_i=X_i$ at $g=0,.7$ and $U_i=.8X_i+.6Z_i$ at $g_i=.7+.32\cos(1.93i)$. [Checks](warmkick-checks.csv) include direct matrix exponentiation through six sites, explicit classical pushes at zero field, positive-eigenspace alarm, both finite error bounds using the actual Gram matrix and independent Hermite quadrature of the shifted kernel. Tolerance $10^{-8}$. The independent exponential column is zero by default for larger noncommuting rings where that check is skipped. The pure blank control first failed an exact floating-point equality at six sites, then passed with absolute tolerance $10^{-14}$.

* At $\beta=.45$ on four sites with $g=.7$ the unsmoothed opposite-site inner product is **.00472411**, against zero for the commuting model. Exact nonneighbor cancellation is untenable. This inner product is a proof diagnostic, not a meter reading.
* On eight sites at the same settings the optimal event has probabilities .40054 on blanks and .68068 after an unknown pulse. The exact gap .28013 is below the directly computed smoothed bound .56133. The cold six-site system at $\beta=1.2$ has gap .76903. These finite checks establish no asymptotic exponent.
* A pure array of up spins flipped in the same basis has contrast one for every size. It can be the zero-temperature ground state in a polarizing field. Temperature and volume limits cannot be interchanged freely. Giving the address in both arms also removes the dilution.

For a single preselected eight-spin test, calibrate state preparation, fields, isolated pulses and measurement independently. Implement the fixed positive-space projector computed at nominal settings. Standard quantum mechanics predicts the two probabilities above. With 100,000 independent shots per arm Hoeffding gives a two-sided .001 allowance $\sqrt{\log(2000)/100000}<.00872$ for their difference. Reject this implementation only outside that tolerance plus independently bounded shifts in both probabilities, including temperature and leaked information. Other sizes are numerical controls. A positive contrast at finite size is expected. No experiment was performed.

The proof uses ordinary quantum mechanics throughout. Trace distance controls all event probabilities. Entropy continuity in a growing Hilbert space requires another argument.
