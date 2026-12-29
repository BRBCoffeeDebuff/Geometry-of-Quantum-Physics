# 36V · A real pair test and an impossible calibration

[Read first](latent.md) · [Theorem](latent-proof.md) · [Prior art and design](latent-protocol.md)

## A pair or two independent pulses?

Use measured effective transmission $a=.5$ on each arm. Generate opposite stretches with $\lambda=\tanh^2 r=1/16$, then mix equally. With gain-two stages, a rotation of 1.43265128 radians between two uses produces the required singular stretch $r=.25541281$. Realign the axes before combining the arms. Compare to independent thermal pulses with identical single-arm rates, such as circular Gaussian coherent mixtures. In each fixed window record both threshold bits, including two silences. No herald selection in this comparison.

For the paired source the latent occupancies are equal with probabilities $(1-\lambda)\lambda^n$. The measured probability of a single specified click is $p=a\lambda/[1-(1-a)\lambda]$. The two-click probability is
$$
1-\frac{2(1-\lambda)}{1-\lambda(1-a)}
+\frac{1-\lambda}{1-\lambda(1-a)^2}.
$$
For independent thermal arms it is $p^2$. [Direct records](latent-pairs.csv) predicted by both conventional optics and the reconstructed rule give 3.2258% singles on each arm, **1.6897%** paired coincidences versus **0.1041%** independent ones. The code also propagates the two-mode real covariance, obtains two quiet marginals and joint silence and takes inclusion–exclusion. Results agree with pair thinning within $10^{-12}$.

Use the [predeclared binary classification](latent-test.csv) above .00896883 for paired, otherwise independent. A per-probability bias of at most .001 and Hoeffding's one-sided bound give 47,970 independent launches for .01 directional risk, using $\log(100)/[2((.01689708-.00104058)/2-.001)^2]$ with unrounded probabilities. A wrong classification challenges the corresponding model as calibrated. Shared classical fluctuations could increase coincidences. This test does not certify entanglement. No statistical claim is based on the many simulated diagnostic settings.

Independently calibrate the effective gains and axes, transmission, temporal overlap, dark events, recovery, integration gate and accidental coincidences. Include the effects of unused modes, clipping, correlated pump noise and missed launches. [Sensitivity table](latent-loss.csv) shows the response to common transmission and independent dark probability per gate. At .5 transmission, 1% dark probability reduces the inferred pre-loss single fraction given a herald from .9082 to .7056. If propagated errors exceed the primary budget the nominal decision is withdrawn. The rate for a click on the other arm given a herald at ideal background is only .52381. The inferred pre-loss single fraction is a separate quantity.

## An adversarial table

Use the signed diagonal $h=(.7,-.1,.4)$ at occupations $0,1,2$. It has trace one and is impossible before loss. After power transmission $1/2$, ordinary binomial thinning gives $p=(.75,.15,.10)$, a valid table. See the [loss sweep](latent-prior.csv). The underlying signed table even has a nonnegative Wigner function. Relative to the vacuum Gaussian $2e^{-2|z|^2}$ in $d^2z/\pi$ its polynomial factor is
$$
1.2-3.6|z|^2+3.2|z|^4\ge .1875 .
$$
Thus all quadrature marginals are nonnegative. Such tests alone cannot prove table positivity.

Use a second preparation made by the pair experiment. Require one threshold click on its herald arm. Mix the partner and signed input equally, take the real difference and imaginary sum as in [step 2](latent-proof.md#2-a-joint-test-and-the-classical-endpoint), and physically amplify these components by $G$ while contracting their conjugates. On **both entire output modes** require silence at zero. This finite comparison never conditions on a real-valued coordinate being exactly zero.

### Independent calculations of the joint probability

1. Propagate the signed characteristic function and the unnormalized herald branch through the real four-dimensional matrix and integrate it over the Fourier variables at zero. In the convention of the proof a number-$n$ characteristic is $e^{-|k|^2/8}L_n(|k|^2/4)$, with $L_n$ the Laguerre polynomial. After taking out the vacuum Gaussian the signed factor is $\sum h_n L_n(x)$. A normalized thermal auxiliary of geometric parameter $u$ contributes $e^{-uy/(1-u)}$ by the generating function. Combine $u=\lambda$ and $u=(1-a)\lambda$ with multipliers $1,-(1-p)$ respectively. [Mesh](latent-mesh.csv) refines the normal quadrature from 2 to 24 nodes per coordinate.
2. Instead use a formal thermal signal with weights $(1-z)z^n$ and a normalized thermal partner $u$ of variance $v=(1+u)/(1-u)$. Propagate these Gaussian covariances. The centered double-quiet probability divided by $1-z$ is
   $$
   \frac{4}{D_x(1-z)+D_y(1+z)},\quad
   D_x=(2-a)^2+bv,\quad D_y=b+a^2v,\quad
   b=(2-a)a(G^2+G^{-2})/2.
   $$
   This follows by taking the determinant of the two real blocks of the output scan. Take the coefficients of orders 0, 1, 2 and weight by $h$. Perform the same herald subtraction. This independent power series calculation uses no numerical Fourier integration.

At $a=.5,\lambda=1/16,G=8$ the two calculations agree to within $10^{-12}$ on **$-8.41086\,10^{-6}$**. Even a single pattern with negative probability rejects the inverse table under the specified laws. With a vacuum signal the same joint rate is positive, $9.22021\,10^{-5}$. The negative entry is a contradiction and could never be counted in a laboratory. With $G=1,2,4$ the signed example passes this particular event.

### The limit and its cost

The double-quiet rate for two blanks before amplification is $C_G=4/[(2-a+aG^2)(2-a+a/G^2)]$. Divide the signed joint comparison by $p C_G>0$. At fixed $a>0$ the limit as $G\to\infty$ is $\sum h_n w_n$ with herald weights of [step 4](latent-proof.md#4-generate-the-missing-tests). Indeed after dividing the thermal expression by $C_G$, its generating function tends to $(1-u)/(1-uz)$. At the primary settings this signed limit is $-.0567626953$. The raw event magnitude decreases at large gain. Improving the inferred projection this way would cost more launches and pump energy.

## Reproducibility

Run [latent.py](latent.py) and [latent_plot.py](latent_plot.py) as in [Replay](README.md#replay). No sampling randomness. [Finite gains](latent-data.csv) include the same signed expression beyond the range where the incident table is physical even after loss. The counterexample used above is specifically at .5. [Zero endpoint](latent-zero.csv) checks two opposite labels against the residual Gaussian factor on split arms. The large-gain comparisons target $10^{-8}$ absolute, separately from quadrature errors. All figures and tables describe calculations.

The representation uses arbitrary independent probes, one scalar shared across modes, real calibration of displacements and the full joint action of repeated drives. Ordinary quantum optics posits the state before loss and needs fewer steps. The conditional deduction identifies which measurements supply the disputed positivity.
