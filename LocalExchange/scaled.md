# 63U · What changes when a light pulse speeds up?

[Index](README.md) · [Prior work and test design](scaled-protocol.md) · [Program](scaled.py) · [Data](scaled-data.csv) · [Quadrature](scaled-steps.csv) · [Bias scan](scaled-series.csv) · [Replay](README.md#replay)

Imagine speeding up a recording of light until all its frequencies double. In the chosen plane wave model its energy doubles too. Its action stays fixed. Yet **a tally of which half of the spectrum was reported cannot tell those two scaling laws apart by comparing before and after alone**. In this example an energy-weighted tally stays at 34%, an action-weighted one stays at 50%, and a detector with a preference for low frequencies can go from 67% to 80%. The last change depends on what happens to the detector.

![The response changes for a fixed bias on rescaled pulses. The difference shrinks for extreme biases](scaled.png)

## A free wave and a meter

Use angular frequency, one fixed polarization and one direction of travel. Absorb the Fourier and real-field factors into $I$ so that $\int I\,d\omega$ is energy. In [33Y](../ActionScale/boost-proof.md) a collinear boost sends $v(t)$ to $a v(at)$ for $a>0$, so $I_a(\omega)=I(\omega/a)$. For bands away from zero
$$
\int I_a\,d\omega=a\int I\,d\omega,\qquad
\int I_a\,d\omega/\omega=\int I\,d\omega/\omega.
$$
The second integral has units of action. It is the [least squared slope of a harmonic extension](../ActionScale/boundary-proof.md) of the time primitive, in matching Fourier conventions. Smooth spectra approximate the rectangular bands in this norm. Neither a quantum of action nor a travel time enters. Every $\omega^r I\,d\omega$ acquires a common multiplier $a^{r+1}$ **besides** the pushforward $\mathcal D_a$ under $\omega\mapsto a\omega$. Normalization cancels that multiplier for every real $r$. The invariant total and a covariant fraction answer different questions.

Take the normalized action profile $P$ as input. With the [classification premises](balancebias.md) or [transfer comparison](shuttle.md), the only candidate output laws are the normalized tilts $T_\beta P$. Direct substitution gives
$$
T_\beta(\mathcal D_a P)=\mathcal D_a T_{a\beta} P .
$$
If the same map with **no other transforming arguments** must give $\mathcal D_a T_\beta P$ for one $a\ne1$ on even one nonconstant frequency distribution, then $e^{-(a-1)\beta\omega}$ is constant $P$-almost surely, forcing $\beta=0$. This uses no second scale generator as in 33Y. The restricted family has done that work already.

**Counterexample.** A meter with unit timelike four-velocity $u$ can respond to $e^{-\beta_0 k\cdot u}$, using the angular wave four-vector $k$, speed of light one and signature $(+---)$. With $\beta_0$ a proper time parameter, the exponent is dimensionless. Transforming both vectors leaves the weight unchanged. For a collinear ray with frequency multiplied by $a$, the effective coordinate slope divides by $a$. All observers agree at any bias. Changing the source alone while the meter stays at rest is a different experiment. A scalar gain preference in the detector rest frame respects Lorentz covariance.

## What an instrument can test

Set $I=\omega$ on $[1,1.125]$ and $[2,2.125]$ in fixed units. Then the unscaled totals are $0.390625$ in energy units and $0.25$ in action units. A classical calorimeter gives lower fraction $0.34$ of energy. A single-excitation frequency measurement with this normalized action profile in standard quantum optics gives $0.5$. For equal action shapes $d$ apart and lower action fraction $p$, measured low probability $L_a$ at fixed apparatus obeys
$$
\log\frac{L_a}{1-L_a}=\log\frac{p}{1-p}+a\beta d .
$$
At $p=1/2$ and $\beta d=\log2$, doubling raises $2/3$ to $4/5$. Transform the apparatus as well and both are $2/3$. A real loss filter must also report failures. These predictions refer to a complete response law or to a biased source preparation as in [63T](erasetag.md).

A small change alone gives **no** upper bound on the slope. At $\beta d=12$, doubling changes the reading by only $6.15\times10^{-6}$. If both rates stay in $[\epsilon,1-\epsilon]$ and $p$ is unchanged then $|\beta d|\le |L_2-L_1|/[\epsilon(1-\epsilon)]$ by the derivative of the log odds. Include uncertainty on both rates and changes in prepared log odds when using this relation.

Run **python3 -B scaled.py**. [Midpoint integration](scaled-steps.csv) of the exponential total missed $10^{-8}$ relative tolerance at 4,096 cells for the steepest held-out case. At 16,384 the largest relative error is below $3.2\times10^{-9}$. The [full cases](scaled-data.csv) include reversal of the bias and held-out frequency multipliers $1/2$ and $3$. The [saturation scan](scaled-series.csv) is deterministic.

Use independent spectral energy calibration, the same fixed detector, measured passbands and 20,000 labeled trials per primary scale, counting every failure as zero for the low event. Include drift, spectral sensitivity, resolution, missed, dark and multiple counts in a 0.01 absolute bias allowance per rate. For a specified two-rate prediction, a discrepancy above 0.03 on either rate has family sampling bound $4e^{-16}$. A failure challenges the calibrated response and preparation together. No physical data were collected.

The identity is short once the response family and action measure are granted. The [older uniqueness proof](../ActionScale/boost-proof.md) assumed quadratic cost. Can time delays and empty paths explain that premise?
