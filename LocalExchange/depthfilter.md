# 63X · Is the depth of a harmonic surface a travel time?

[Index](README.md) · [Prior work and test design](depthfilter-protocol.md) · [Program](depthfilter.py) · [Data](depthfilter-data.csv) · [Refinement](depthfilter-steps.csv) · [Transfer scan](depthfilter-series.csv) · [Replay](README.md#replay)

There is a simple picture for a frequency bias. Draw the wave along the bottom of a sheet and let the rest of the sheet settle to its smoothest shape. Read across it a little above the boundary. Fine ripples have faded more than broad ones. If we normalize what remains, this is **exactly** the [one-parameter preference](balancebias.md) for lower frequencies.

Can a physical device deliver that waveform? In the passive, stationary, causal model examined here, even an arbitrary finite waiting time cannot give the exact result. But on any bounded frequency band a device can deliver the correct intensities if we allow the phase to change. A frequency histogram alone misses this distinction.

![Three causal filters agree in the test band on how much passes. Their phases bend away from a straight line](depthfilter.png)

## One picture, two interpretations

Use the [harmonic extension](../ActionScale/boundary-proof.md) of the time primitive of the field. A mode satisfies $F_{yy}=\omega^2 F$. Finite integrated squared slope keeps the decaying solution. Differentiating along time shows the same attenuation for the field itself,
$$
 f_y(\omega)=e^{-y|\omega|} f(\omega).
$$
The depth $y$ has units of time. On positive frequencies the ratio of the action left at depth $y$ to the original action is $\int e^{-2y\omega}P(d\omega)$ with $P$ the initial normalized action profile. Renormalizing gives $T_{2y}P$ exactly. The sign $\beta<0$ in [63R](balancebias.md) would instead amplify fine ripples and is not forward harmonic smoothing.

A geometric slice uses the entire boundary history. Its time kernel for $y>0$ is $y/[\pi(t^2+y^2)]$ by elementary inverse transformation. It uses both earlier and later data. A finite translation never removes the negative-time tail. This is a property of reconstructing a mathematical surface from its boundary. It does not permit a receiver to read the future.

## What can a causal filter do?

Use the $e^{-i\omega t}$ convention. Model a scalar linear passive channel, invariant under time shifts and initially at rest, by a transfer $H$ bounded by one and analytic for $\operatorname{Im}z<0$ with boundary values on the real axis. This is the energy-contraction model of a causal filter. It allows arbitrarily long memory and loss. It does not describe a preprogrammed source or a general nonlinear detector.

1. **Exponential magnitude everywhere fails.** For a nonzero bounded analytic function, $\int \log |H(\omega)|\,d\omega/(1+\omega^2)>-\infty$ in fixed units. Map the half-plane to the disk sending an interior nonzero point to the center, apply Jensen's inequality for the subharmonic log modulus on interior circles, then Fatou to $-\log|H|$. The resulting Poisson weight is comparable to the displayed weight. An exponential on just the entire positive axis already violates it when $y>0$. For $y<0$ unbounded gain would violate passivity. This is the [standard logarithmic obstruction](depthfilter-protocol.md).
2. **Even on an interval, exponential amplitude with undistorted phase fails.** Suppose $H(\omega)=c e^{-y\omega-iD\omega}$ almost everywhere there for fixed nonzero complex $c$, finite delay $D$ and $y\ne0$. On a lower half-disk with diameter inside the interval the difference from the entire function $c e^{-yz-iDz}$ is bounded and analytic. By boundary uniqueness it vanishes there. One can map the half-disk to a disk, where the interior of the diameter maps to an arc, and apply the preceding log argument. Analytic continuation forces equality throughout the lower half-plane. The proposed function is unbounded along one horizontal direction. This contradiction also applies to complex signal channels with unconstrained negative-frequency response. The claim needs a continuum. Finite probes do not suffice.
3. **Magnitude alone on a finite band works.** Choose $B>0$ above the tested band and set $s=\min(yB,0)$. The following explicit transfer has magnitude $\exp(s-y\min(|\omega|,B))$,
$$
 H(z)=\exp\left[s-yB+\frac{i y}{\pi}
 \int_{-B}^{B}\frac{B-|x|}{x-z}\,dx\right],\qquad \operatorname{Im}z<0.
$$
The real part of the exponent is the Poisson average of the prescribed nonpositive log magnitude, hence $|H|\le1$. The boundary values have real-field symmetry. For $0<\omega<B$, evaluating the principal value gives phase
$$
 \phi(\omega)=\frac{y}{\pi}\big[(B-\omega)\log(B-\omega)
 -(B+\omega)\log(B+\omega)+2\omega\log\omega\big].
$$
Frequencies inside the logarithms are expressed in common units whose scale cancels. This is one ideal causal completion. Additional all-pass factors can change the phase further. An exactly specified modulus need not represent a finite circuit.

For any fixed filter whose conditional distribution agrees with $T_{2y}$ for all input densities on an interval, $|H|^2$ must be proportional to $e^{-2y\omega}$ there. Apply the equality just to a density positive throughout the interval. The proportionality constant disappears on conditioning. A deterministic transfer with unit survival on every input would have $|H|=1$ almost everywhere, eliminating the tilt. The [alternative source assignment](erasetag.md) lies outside this filter argument.

## What a meter would report

Take $y=\log(2)/2$, $B=3$, with equal action densities on $[1,1.125]$ and $[2,2.125]$. The conventional one-excitation prediction for this ordinary filter is the integral of incident spectral norm density times power transmission. A classical spectral action measurement gives the same fractions. A calorimeter weights each frequency by its energy per action.

| Record per launch | Ideal channel with no filter | Causal completion | Hypothetical full-record tilted source |
|---|---:|---:|---:|
| Lower | 0.50000 | 0.23948 | 0.66667 |
| Higher | 0.50000 | 0.11974 | 0.33333 |
| Missing | 0 | 0.64079 | 0 |
| Lower among successes | 0.50000 | 0.66667 | 0.66667 |

The last row alone hides a large difference. At probes $0.5,1.5,2.5$ use a coherent phase reference. The second difference $\phi_0-2\phi_1+\phi_2$ modulo $2\pi$ cancels any common phase and delay. This completion gives **0.21613 radian**. A linear phase gives zero. With at most 0.01 radian error per probe, the 0.05 cutoff resolves this case. It does not exclude every possible completion.

Run **python3 -B depthfilter.py**. [Direct principal value quadrature](depthfilter-data.csv) checks the phase expression. [Refinement](depthfilter-steps.csv) checks midpoint transmission against integration of the exponential to $10^{-8}$. [The scan](depthfilter-series.csv) includes the held-out caps. The zero slope gives identity and the negative control uses extra broadband attenuation for passivity.

In 20,000 independent launches, keep misses, dark and multiple events as separately tagged outcomes with a fixed convention for invalids. Calibrate incident normalization, spectral boundaries, false and missed reads, temporal tails and recovery independently. With total absolute bias at most 0.01 per primary rate, reject a specified row on low or missing fraction discrepant by more than 0.03, with family sampling risk at most $4e^{-16}$. No data were collected. The geometry makes the preference easy to picture but supplies no reason for a particular depth. Its exact causal failure leaves the question of finite precision.
