# 27Z · Stop the clock without warning it

[Picture](winding.md) · [Conditional proof](winding-proof.md) · [Comparison](winding-protocol.md) · [Code](winding.py) · [Plot](winding_plot.py)

## One prospective test

Use the uniform four-level [circuit](edges-test.md). On each launch prepare a uniformly random label, encode it and allow one of the calibrated controls to begin its sign operation. Choose an independent uniform stop in $[0,\tau]$ with the same time distribution for both devices. Preserve the same control waveform up to that stop. Read out in a *fixed* lab frame by applying the original inverse encoder and recording whether either ancillary register is nonblank. No logical phase reference is needed for this binary readout. Register all inputs, stop times, outside, retained, invalid and missed events. In a coherent wave circuit one could instead measure the corresponding power fraction. The binary sampling calculation below concerns register trials.

A concrete setting is $\tau=1$ microsecond and a certified pairwise relative angular speed within each label of at most $3\pi$ radians per microsecond, equivalent to 1.5 MHz in cycles per second. Independently bound it from the programmed local frequencies and their uncertainty, including switching transients. Allow headroom for that uncertainty when setting rates. The sharp examples in [the table](winding-settings.csv) use saturated ideal ramps. The phase entries are final local phases divided by $\pi$, with irrelevant numerical residues near zero. Multiply by the ramp fraction. The ramp begins at $\tau/6$ and ends at $5\tau/6$.

Verify terminal phase within $\pi/12$ for every occupied component after a *single* common offset. Use separate interferometric probes, calibrated relative to a common reference. A gate acting as the identity on every input would also have zero leakage, so verifying a relative sign is essential. Test local cross-couplings independently. The joint comparator coherently uses the parity of the first two output symbols and never moves the state out of the code. Check the inverse circuit on known blank and nonblank preparations. Bound differential phase errors, timing jitter and trigger bias. A systematic timing shift $\Delta t$ can bias the loss by up to $B(1-\sum r_f^2)|\Delta t|$. At the example rate even a 1 ns error can contribute 0.0071. Do not use the proposed uncertainty budget without testing it. Sampling and calibration costs are separate.

For uniform weights and the specified speed, the exact mean floor is $1/6$. The [endpoint correction](winding-proof.md#terminal-error-and-sampling) lowers the certified floor to 0.16604069. With registration 0.92 and a symmetric binary misclassification probability 0.02 on registered runs, score a reported outside event as 1 and every other launch as 0. The expected score for ideal mean $p$ is $0.92(0.02+0.96p)$.

| Device | Ideal outside | Reported outside | Registered inside | Failed |
|---|---:|---:|---:|---:|
| Joint interaction | 0 | 0.0184 | 0.9016 | 0.08 |
| Independent, one against three | 0.25 | 0.2392 | 0.6808 | 0.08 |
| Independent, two against two | 0.16667 | 0.1656 | 0.7544 | 0.08 |

The [full calculation](winding-readout.csv) gives a minimum expected local minus joint score gap $g=0.14664714$ before extra systematic errors. Allow a mean bias at most 0.01 per arm. For $n$ independent launches per arm reject the bounded-speed independent model **below** $g-0.02-\sqrt{\log(100)/n}$. This one-sided 1% Hoeffding rule has power at least 95% against no gap even with the stated adverse biases for
$$
 n=\left\lceil \frac{(\sqrt{\log 100}+\sqrt{\log 20})^2}{(g-0.04)^2}\right\rceil=1322.
$$
The cutoff is about 0.06763. Fix one test waveform before observing the stops. All other paths are diagnostics. The claim is conditional on verified systematic and endpoint bounds, no selection or adaptive control, and the specified model. A low rate could also signal joint coupling, a moving decoder basis, a faster drive, or an inaccurate terminal gate. An above-floor result is consistent with ordinary unitary evolution. No apparatus has been run.

## Adverse tests and numerical limits

* [Integer enumeration](winding-integers.csv). Remove the common integer per row. Compare 369 possible rows of range at most four with all residue classes for 105 weight orderings. The layer argument in the proof removes the range cutoff.
* [63 physical paths](winding-stops.csv). Solve for 12 local settings by linear least squares independently of the character formula. Advance 64 physical modes and project onto all four encoded columns with fixed nonzero row phases. Compare to the explicit four-term formula. The largest discrepancy was below $5.2\times10^{-15}$, tolerance $10^{-9}$. Include a reversed pulse, three turns, a nonmonotone pulse, a shortened rotation with terminal error, an absent or very faint component, the wrong gate and joint control. The co-moving projector reports zero excursion by construction.
* [Time traces](winding-scan.csv). The first peak assertion failed. The fast pulse between $0.28\tau$ and $0.405\tau$ has its maximum at $0.3425\tau$. A 241-point grid reported 0.749671 rather than 0.75, and a five-point grid saw zero. The original grid maximum is preserved in the summary along with an augmented check at the explicit half-turn time for each programmed path. This extra time uses knowledge of the control and cannot certify an unknown path. It is excluded from the random-stop calculation.
* [Refinement](winding-grid.csv). Compare 64-node Gauss–Legendre integration split at all corners with uniform midpoint rules on 8 through 2,048 cells. Final largest absolute difference below $3.7\times10^{-9}$, tolerance $10^{-5}$. Analytical integrals agree on the extremizing paths. Values within floating-point rounding of zero can have either sign. No numerical quadrature was counted as independent trials.

~~~sh
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
python3 -B WaveHistory/winding.py
python3 -B WaveHistory/winding_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic with no random seeds. The experiment uses three independent weights, nine independent relative control functions, a fixed endpoint, a speed cap, a duration, two readout parameters and one binary observable per launch. Uniform weights and fixed controls remove the fits here. Direct propagation is shorter for one prescribed path. The geometric argument treats infinitely many paths using two scalar cut costs. It assumes a specific encoder and gives no underlying dynamical selection rule.
