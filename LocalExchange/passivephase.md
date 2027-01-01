# 82P · The limit of fixed passive optics

[Index](README.md) · [Prior work and test design](passivephase-protocol.md) · [Program](passivephase.py) · [Data](passivephase-data.csv) · [Patterns](passivephase-patterns.csv) · [Noise](passivephase-noise.csv) · [Random](passivephase-random.csv) · [Reference](passivephase-reference.csv) · [Trials](passivephase-trials.csv) · [Replay](README.md#replay)

How close can ordinary optics come to the [best abstract meter](sharedtriple.md)? At mean signal photon number 0.25, the unrestricted optimum overlap is **0.711961**. With fixed passive mixing, coherent reference beams and photon counters, the best is **0.778801**. Lower is better. Adding more reference power cannot close this gap.

The best fixed design has a familiar physical interpretation. Divide the pulse equally among three outputs. Set the reference phase so a different input cancels at each output. A click tells us one phase the signal could not have had. This [phase elimination scheme is established](passivephase-protocol.md). Here we optimize what the *whole distribution of records* reveals about all three pairs, keeping even the trials with no clicks.

![Fixed passive optics has a higher overlap than unrestricted readout. Balancing available power is better than routing all the excess reference through the three-port device.](passivephase.png)

## Exact statement

The possible input amplitudes are $\sqrt\mu\,\omega^i$, $i=0,1,2$, $\omega=e^{2\pi i/3}$. Auxiliary coherent amplitudes independent of the label have total squared norm at most $R$. They share a stable relative phase with the signal. Here $\mu$ and $R$ are dimensionless mean photon numbers per pulse in the usual normalization. Use a passive network fixed before the trial. Detect each output by direct photon counting. Unobserved ports, losses and classical processing can be included by discarding information. The optima refer to ideal detection.

For this class the smallest mean and the smallest largest pair affinity both equal
$$
 \boxed{F_{\rm static}=\exp[-\min(\mu,R)] .}
$$
The result also applies if the resource caps are average budgets over a recorded random choice of fixed networks independent of the input label. It does not allow the next setting to depend on earlier counts.

## Three distances on a line

At output $k$ the three possible fields are $u_k\omega^i+v_k$ with $\sum_k|u_k|^2\le\mu$ and $\sum_k|v_k|^2\le R$. Here $u_k$ is the signal contribution and $v_k$ is the coherent sum of auxiliary contributions at that output. The norm bounds follow from passive propagation. For a lossless device monitoring every port the two columns are also orthogonal.

Write $x_i=|u_k\omega^i+v_k|$ for one port. The three numbers lie on a line of nonnegative radii. If their range is $L$, the sum over pairs of squared separations is at most $2L^2$. Indeed, the two adjacent gaps are nonnegative and add to $L$. By the reverse triangle inequality $L\le\sqrt3|u_k|$. Rotating the field for input $i$ by $\omega^{-i}$ before taking its magnitude gives the equally valid bound $L\le\sqrt3|v_k|$. Hence
$$
 \sum_{i<j}(x_i-x_j)^2\le6\min(|u_k|^2,|v_k|^2).
$$

A coherent state through a passive network gives independent Poisson counts of means $x_{ik}^2$. Equivalently start with classical output intensities and assume independent Poisson detection. Summing the square roots of the two Poisson laws by the exponential series and multiplying over ports gives
$$
 F_{ij}=\exp\left[-\tfrac12\sum_k(x_{ik}-x_{jk})^2\right].
$$
Thus the mean of the three exponents before the minus sign is at most $\min(\mu,R)$. Convexity of the exponential gives the bound on average overlap. The worst pair cannot be better than the average. If the network choice is recorded, its affinity is averaged with the choice probabilities. A further Jensen step gives the bound with average budgets, since the average of the minima is at most the minimum of the averages. Forgetting the choice only increases overlap.

## Construction and comparison

Use $m=\min(\mu,R)$ from each source and route any excess to separate ports, which carry no phase information under direct detection. Feed amplitudes $(\sqrt m\,\omega^i,-\sqrt m,0)$ to the unitary three-point Fourier matrix $\omega^{jk}/\sqrt3$. At output $k$ the intensity is zero for $k=i$ and $m$ otherwise. This uses a finite reference and respects both orthogonality and energy conservation. Any pair has two differing ports and one identical one, so all three affinities are $e^{-m}$. On/off detectors also attain the result because the distinct laws at each differing port have only the no-click record in common.

For every finite $\mu>0$ this is strictly worse than the unrestricted optimum even at unlimited reference power. For $\mu\ge2\log(2)/3$ the latter is $e^{-3\mu/2}$. For smaller positive $\mu$, the largest photon-number residue weight is $q_0$ in [82O](sharedtriple.md), since each term of residue zero dominates the following two. There $F_{\rm opt}=q_0-\sqrt{q_1q_2}$. After multiplication by $e^\mu$ the excess of the first term over one is at most $\mu^3 e^\mu/6$, while the subtracted term is at least $\mu^{3/2}/\sqrt2$. The latter is strictly larger for $0<\mu<1$. This proves the strict gap throughout. The separate-pair optimum assumes unrestricted measurements.

## The actual records

In a synchronized gate at ideal alignment the probabilities of zero, one, two or three **firing ports** are
$$
 e^{-2m},\quad 2e^{-m}(1-e^{-m}),\quad (1-e^{-m})^2,\quad 0.
$$
At $m=0.25$ these are 60.65%, 34.45%, 4.89% and zero after rounding. Multiple photons at a single port still give one firing port. This is ordinary coherent light, including vacuum and multiphoton components. Coincidences here are unrelated to antibunching from a heralded single-photon source.

Let the reference have phase error $\delta$, count efficiency $\eta$, and independent Poisson dark mean $d$ in each active gate. The mean at port $k$ is
$$
 \lambda_{ik}=d+\frac{\eta m}{3}|\omega^i-e^{i\delta}\omega^k|^2 .
$$
The no-click probability there is $e^{-\lambda_{ik}}$. Multiply the three corresponding Bernoulli probabilities for each pattern in the [eight-pattern table](passivephase-patterns.csv). With $\eta=0.90,d=0.001$ and zero phase error, count and on/off overlaps become 0.821245 and 0.822510. Using the first two ports alone in the otherwise ideal case gives 0.847932. Randomizing the common reference phase uniformly without keeping it makes the three laws identical by translation of the integration variable. A very strong unbalanced reference routed directly through the mixer also degrades the on/off readout. These failures matter for a physical comparison.

For a single predeclared calibration test randomize the commanded input and check whether its designated dark port fires. Keep every synchronized launch. The predicted rates are 0.0009995 for zero phase error and 0.0039821 at 0.20 radians. With at most 0.0005 absolute rate bias, reject the aligned calibration above 0.0024908, or at least 73 such events in 29,278 independent gates. The binomial Chernoff bound uses $N\ge\log(100)/\min D(c\Vert p)$ with $c$ the cutoff and $p$ either prediction shifted toward it by the bias allowance. Here $D$ is binary relative entropy in natural units. Exact adverse binomial risks are about 0.0000362 false rejection and 0.00109 miss. The finite test challenges alignment under this model. It cannot identify the sign of the phase error or prove receiver optimality.

Use independent power and efficiency calibrations, blocked-source dark runs and a swept reference to measure residual cancellation. Choose a common coincidence window covering the pulse and calibrated timing jitter. Separate launches by more than detector recovery time, and audit timestamps for afterpulsing, missing gates and phase drift. The on/off formula assumes no dependence between gates. An absent electronic record needs its own invalid category and a bound within the bias budget. It cannot be treated as a measured no-click.

## Reproduction and scope

Run `python3 LocalExchange/passivephase.py` in the [recorded environment](README.md#replay). The program propagates fields through the unitary, sums independent Poisson count tables through 119 at each port and enumerates all on/off patterns. Per-port omitted masses are below $10^{-22}$ in the tests. Numerical overlap checks meet $10^{-9}$ through mean 20. The random search uses 6,000 isometries for each port count, reused across powers. It tests the inequality and cannot certify an optimum. Uniform phase grids, three error controls and 50,000 trials per calibration use seed 82016 where randomization is needed. Exact binomial probabilities matter when no rejections appear in a finite simulation.

This result distinguishes apparatus classes within ordinary optics. The proof is elementary geometry once the Poisson law is supplied. A signal in a time history still needs a physical explanation of conversion into such counts. The next question is how much earlier clicks can help when they control the rest of the receiver.
