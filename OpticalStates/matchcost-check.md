# Measuring a difference without sending two full pulses

[Guide](matchcost.md) · [Proof](matchcost-proof.md) · [Screen](matchcost-protocol.md) · [Code](matchcost.py) · [Plot](matchcost_plot.py)

From the root run in the [optical environment](README.md#replay), which includes the earlier [monitor reference calculation](onewatch.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/matchcost.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/matchcost_plot.py
~~~

## Numerical and logical checks

* [History comparison](matchcost-rim.csv). For random real periodic primitives with 8, 32 and 128 modes (seed 4519), compare the Fourier action with $2\pi$ times the mean squared divided difference $(f(t)-f(u))/(2\sin((t-u)/2))$ on the time circle, using the derivative at equal times. For a harmonic of order $k$ the squared quotient averages to $|k|$ by the finite geometric sum. Translation kills the cross terms. The $4n+1$ grid resolves every term of the squared divided difference for a degree $n$ polynomial. The two-arm ratio agrees within $10^{-9}$ with the analytic geometry.
* [Number expansion](matchcost-expansion.csv). Form the two full and two balanced coherent vectors from positive square roots of Poisson probabilities and phases $e^{in\theta}$. Compare the product of two inner products squared with the exponential of the wave cost. Include aligned and extreme splitting, a sign reversal, unequal arms and extra strengths up to 50. The omitted tail in either arm is at most the reported full tail. At cutoff 160 the absolute error is below $10^{-10}$. This numerical method uses photon numbers only as a check.
* [Receivers](matchcost-memory.csv). Evaluate actual bipartite click amplitudes using 1,600 randomized pure memory states, complex projectors and independent input overlaps (seed 4520). Each row tests a different mixture. Check the union inequality, the binary tradeoff and its averaged version with tolerance $10^{-10}$. Numerical draws do not prove the statement.
* [Controls](matchcost-data.csv). Reversing both balanced amplitudes relative to the full ones invalidates a monitor set from powers alone. At strength 2 let each station project perpendicular to the span of its balanced state and vacuum. This gives no doubles, no vacuum clicks and full rate .81954. The .18 monitor answers with probability .30232, violating the simple bound. The actual ratio is $3+2\sqrt2$. The full probability follows by subtracting the squared projections on vacuum and on the normalized balanced vector orthogonal to it. A setting leak allowing both stations to distinguish routes can also violate the bound. Neither example has the required probe geometry.
* As a separate logical control, coordinate balanced clicks by one fair bit so that exactly one station fires. Let each full local response be .7. The two observed local probability overlaps squared between .5 and .7 are about .958. Their product exceeds .81, yet $C=0$ with $M=.19$ and $r=.7$ violates even the simple line. The product of two average classical affinities cannot replace a conditional joint input guarantee.

## Instrument

Randomize the four routes independently of the source with 1,000 independent launches on each. Use external clock gates separated beyond recovery, keep the complete [two-port records for the reference](separate-record.csv) and all monitor bits. Check dark runs, effective efficiency across modes, waveform alignment including phase by a separate interference scan, control leakage, and unconditional local timing and loss under remote changes that keep the local field fixed. Establish $K$ coverage for all admissible inputs. Angle errors in a single mode do not bound leakage in a distinguishable orthogonal mode. Record actual routing losses. Do not subtract coincident dark events or condition on detection.

Assume effective monitor efficiency in $[.18,.19]$, dark probability .0002 for the reference and .8 efficiency in each main counter. Allow a source mixture of one and up to 1% two photons in the reference. This gives $r\ge.80004,C\le.00336,M\le.19174$. These bounds cover the endpoints by linearity. For unrestricted coherent inputs the monitor must obey the pointwise lower envelope in the proof, independently of the main detector responses. Each measured rate allows .002 additional absolute bias. The uncertainty in the probe geometry is covered by calibration of $K$, not by fitting the test data.

**Single decision.** Reject the specified coherent preparation and detector model only if all of
$$
 \widehat r\ge .765,\qquad \widehat C\le .0155,\qquad\widehat M\le .239
$$
hold. Use raw fractions. With $C<.033,M<.286$, the [angle bound](matchcost-proof.md) forces $r<.731$. Hence under the null at least one of $r\le.732,C\ge.033,M\ge.286$ holds. Including bias, use .734, .031, .284 for the adverse means and .79804, .00536, .19374 for the reference. The same Bernoulli relative-entropy tails as [45R](vacuumtest-check.md) apply with $2n,n,n$ observations. Use the maximum adverse tail under the null and the sum of three miss tails under the reference. [For 4,000 launches](matchcost-test.csv) the bounds are .00761 and .00520 respectively. At 900 per route the size guarantee exceeds .01. Neither the simple inequality nor phase offsets are additional decisions on the data.

This test needs more launches than [45U](onewatch.md) in these designs, but no independent phase modulation. It still needs a correctly calibrated monitor and the coherent distance law. The conventional [two-attenuation control](onewatch-check.md) is a shorter alternative for testing classical optical inputs with a more extensively trusted reference detector. No physical trial has been performed.
