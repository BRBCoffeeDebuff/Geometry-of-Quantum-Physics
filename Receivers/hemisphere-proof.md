# 32F · What the angular record determines

[Picture](hemisphere.md) · [Prior work, search log and test design](hemisphere-protocol.md)

## Cost and equality

The entire incident field has one known reference energy unit. Its classical Stokes vector $r$ lies in the unit ball as in [32E](axes-proof.md). The analyzer direction $u$ is drawn uniformly on the unit sphere, independently of the full pre-choice state $\lambda$, which includes $r$. The target is one record in one pad, total one, with label $Y\in\{-1,+1\}$. There is no escape or additional supply. Gross cross-transfer $W$ counts each movement once at its destination. Conservation at the two pads gives
$$
W\ge (1-Y u\cdot r)/2 .
$$
Equality means no unnecessary motion back and forth. For fixed $r$, $E_u|u\cdot r|=|r|/2$ by uniformity of the axial coordinate. Thus $EW\ge 1/4$, with equality exactly for unit-length $r$, sign choice $Y=\operatorname{sgn}(u\cdot r)$ almost surely and no excess movement. These three conditions follow separately by vanishing of nonnegative slacks. The tie great circle has zero area for each unit $r$. By Fubini the conditional sign law of any optimum is determined for almost every direction. A change at a finite set of settings need not change the cost. Claims for every direction below refer to a sign implementation, or to the observed angular law imposed separately.

For any unit vector $s$, the pure qubit target is $E[Y\mid u]=s\cdot u$. The [prior qubit construction](hemisphere-protocol.md) has density $(s\cdot r)_+/\pi$ relative to ordinary area $dA$ on $S^2$. It is normalized and is the projection of a uniformly sampled unit disk lifted onto the facing hemisphere. To see the angular law, let $d\sigma=dA/(4\pi)$ be probability area. Only the odd term of $4(s\cdot r)_+=2|s\cdot r|+2s\cdot r$ contributes to the sign integral. Use
$$
\int r\operatorname{sgn}(u\cdot r)\,d\sigma(r)=u/2 .
$$
It follows immediately that the expected label is $s\cdot u$.

## Why no other minimizing wave ensemble works for a pure target

This is a specialization of hemisphere inversion, stated for measures to cover atoms. Write $\mu$ for the distribution of $r$ and $\mu^-$ for its antipodal reflection. The sign transform sees only the odd part $(\mu-\mu^-)/2$. For normalized area the Funk–Hecke eigenvalue on spherical harmonics of degree $l$ is zero for even $l$. For odd $l$ it is
$$
\gamma_l=\int_0^1 P_l(t)\,dt
=\frac{P_{l-1}(0)-P_{l+1}(0)}{2l+1}\ne0,
$$
because $P_{2j}(0)=(-1)^j\binom{2j}{j}/4^j$. This also follows by rotation around one axis and the Legendre recurrence. Integrate the measured sign law against each spherical harmonic, interchanging the finite measure and area integrations. Equality almost everywhere fixes all odd harmonic moments, hence the entire odd measure by density of polynomial restrictions in continuous functions. This uses no assumption of axial symmetry or a smooth density. [Numerical multipliers](hemisphere-spectrum.csv).

The known solution gives the required odd part $\nu=2s\cdot r\,d\sigma$. The even part $\rho=(\mu+\mu^-)/2$ must dominate $|\nu|$ because $\rho\pm\nu$ are both positive. For $|s|=1$, $|\nu|(S^2)=1=\rho(S^2)$, forcing $\rho=|\nu|$. Thus $\mu$ equals the cosine law. All equators now have zero mass. The result determines the distribution of the normalized Stokes vector, not any other hidden degrees of freedom.

For a mixed target of Bloch length $h<1$ use $\nu=2s\cdot r\,d\sigma$ with $|s|=h$. Its variation has mass $h$. The missing even mass $1-h$ can be **any** antipodally symmetric measure. Fair random tie resolution gives the stated law at exceptional axes too. At $h=0$ uniform directions and a fixed pair of antipodes already suffice. With just three orthogonal settings and a north-pole target, the equally weighted four upward diagonals give the exact labels in all three means. At an axis 60 degrees from north in the $xz$ plane they give .5 instead of .75. A finite menu can be fitted by a discrete ensemble using the sign cells of its great circles, preserving the continuum minimum if the direction distribution is then tested uniformly. It does not identify the smooth density.

## A cost bound without inverting the transform

Define $v(\lambda)=2E[uY\mid\lambda]$, $a=E[s\cdot r]$ and $b=2E[(s\cdot u)Y]$ with $s$ the unit reference axis. For each unit $n$, $n\cdot v\le2E_u|n\cdot u|=1$. Thus $|v|\le1$ even for randomized choices depending on the entire analyzer. With the cost inequality,
$$
EW\ge\tfrac12-\tfrac14 E(r\cdot v)
\ge\tfrac12-\tfrac14\left[ab+\sqrt{(1-a^2)(1-b^2)}\right]
\ge\tfrac14+\tfrac18(a-b)^2.
$$
For the middle step subtract $as$ and $bs$ and apply Cauchy–Schwarz to the two random residuals. For the last step compare the chord of the unit vectors $(a,\sqrt{1-a^2})$ and $(b,\sqrt{1-b^2})$ with its first coordinate.

The middle bound is sharp given these **two moments alone**. Take a common uniform transverse unit vector $e$, put $r=as+\sqrt{1-a^2}\,e$, $v=bs+\sqrt{1-b^2}\,e$, and use $Y=\operatorname{sgn}(v\cdot u)$. These choices meet the moment definitions by the integral above. They need not have the entire target curve. Exact minimum requires $a=b$. For the complete pure target $b=2E[(s\cdot u)^2]=2/3$. The cosine law indeed gives $a=2\int_0^1t^2dt=2/3$. Perfect incoming alignment $a=1$ forces $r=s$ almost surely. Then the full target costs $1/3$ if the needed motion is made directly, regardless of how the label is drawn. In the code it is generated by a fresh uniform threshold on $(1+s\cdot u)/2$. This last rule imports the probability. If the observed plus probability differs from that target by at most $\epsilon$ uniformly, then $|b-2/3|\le 4\epsilon E|s\cdot u|=2\epsilon$. Minimize the bound over the permitted interval by taking $b$ closest to $a$. [Cost curve](hemisphere-curve.csv).

## What the test assumes

Use an independent random switch on a source of fixed total energy with a calibrated preparation axis. On a polarimetry sample measure the actual energy difference along $s$ before any movement, normalized by that total. This could use calibrated passive sampling on a classical source and independent meters with audited supplies and transfer. Its readings lie in $[-1,1]$. On another sample choose a direction with uniform azimuth and uniform axial cosine $t$. Record both pad gains and the winning label. Use $2tY\in[-2,2]$. Keep all launches, including both local timestamps and all anomalous records. The model requires one unit and an exclusive payment in the winner sample. A missing or split record already challenges that idealization. For a finite error budget give such a launch a predetermined zero label, record its rate and charge up to twice the fraction to moment bias. Do not condition it away.

A conventional pure photon measured along its preparation gives the positive result with certainty. At direction $u$ its mean outcome is $t$ by the squared overlap. The two sample means consequently predict 1 and $2/3$. A calorimeter that moves energy between arms on the polarimetry sample would measure a different quantity from the incident classical imbalance. If the only claimed arrow is an unobservable auxiliary vector, it need not coincide with the measured field. These are genuine restrictions on the interpretation.

For $n=16,384$ independent trials per sample and absolute bias $\le.020$ on the difference, reject exact minimum if $|\widehat a-\widehat b|>.080$. Hoeffding bounds the false rejection probability by $2\exp(-2n(.060)^2/20)<.00549$. The one-sided miss bound at difference $1/3$ is $\exp[-2n(1/3-.080-.020)^2/20]<1.83\,10^{-39}$. In the reference simulation the difference .333232 gives a one-sided 99% lower limit .260215 including bias for the positive direction. The quadratic bound alone then requires at least .25846 average transfer within this classical model. The cost of $1/3$ uses exact alignment and the complete nominal probabilities. These are simulated design comparisons, not hardware performance.

Calibrate angle settings, synchronization, work and losses, orientation and readout bias, and independence of source and random controls. If a finite menu is used, continuous uniformity is a substantive premise. On a coupling to a uniform direction with Euclidean discrepancy at most $\delta$, a sign response can flip only in a band $|u\cdot r|\le\delta$ of probability at most $\delta$ for a fixed unit $r$. The factor $2t$ changes by at most $2\delta$. Thus a fixed hemisphere model changes its moment by at most $6\delta$ even with unfavorable ties. This argument is specific to the sign rule. Mere almost-everywhere equality for a continuum optimum places no restriction at the finitely many tested points. Include any such calibration bounds in the budget or report only the narrower claim.

[Code](hemisphere.py) checks cosine and uniform sphere integration with a latitude midpoint mesh up to 4096, and adaptive integration of the azimuthal arc for the cosine case to $10^{-9}$. [Mesh](hemisphere-mesh.csv) · [Disk draws](hemisphere-disk.csv) · [Spectrum](hemisphere-spectrum.csv). Independent samples of the flat disk, including oblique held-out directions, pass 99% simultaneous binomial prediction checks. All 15 estimates in the separate [trial simulation](hemisphere-test.csv) pass simultaneous bounded-mean checks. The recorded flux is internal to each simulation. The primary decision uses the two measured averages only. [Precision](hemisphere-design.csv). Seeds 3206000–1.

**Decision.** A flat disk is a simple illustration of a qubit rule under a selected measure. The conventional calculation needs just one squared overlap. Requiring an energy-bearing wave to play the role of the hidden direction adds a polarization prediction. This gain in testability does not supply the disk measure from minimization, and it leaves the one-unit premise untouched.
