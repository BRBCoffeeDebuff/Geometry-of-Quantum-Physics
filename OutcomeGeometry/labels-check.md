# 35X · Where the label argument breaks

[Reader's version](labels.md) · [Proof](labels-proof.md) · [Code](labels.py) · [Frozen design](labels-protocol.md)

## Four false passes

1. **Only the diagonal of the comparison.** For one mode let $H(t)=e^{-2t}I_0(2t)$, the probability predicted for equal intensities. For small $t$ with $H\ge1/2$ a binary device can report its two outputs with probabilities $(1\pm\sqrt{2H-1})/2$. Its probability of agreement is exactly $H$. At $t=.25$ the comparison with vacuum misses by [.00951](labels-binary.csv). A continuum of equal-intensity agreement rates alone therefore fails without the shared geometry in version B.
2. **Only a range away from zero.** Keep Poisson record probabilities above level two and rotate the first three by angle .005 radians about the all-ones direction. This preserves the sum and all pairwise dot products. On $[.125,2]$ the first three probabilities divided by $e^{-t}$ are $(1,t,t^2/2)$. The rotation generator is the cross product with $(1,1,1)/\sqrt3$. In the rotated third component, the possible first-order decrease is at most $.005/\sqrt3$ on that interval and the remainder at most $(.005)^2\cdot3/2$ in norm by the integrated second derivative. Both together are smaller than $.125^2/2$. The first two components have a margin of at least .125 and a total change at most $.005\cdot3$. All probabilities therefore stay positive, while the [vacuum extrapolation](labels-away.csv) becomes negative. An initial trial angle .05 already made the third component negative at .125, so it was discarded. This counterexample is for version A on a restricted set. It does not furnish an extension to a shared wave and record geometry with positive readouts down to zero.
3. **Only equal powers.** With two modes mix just the one-unit records $(1,0)$ and $(0,1)$ by a 45-degree rotation of their two quantum basis vectors. Leave the other sectors alone. This is a mathematical alternative measurement, requiring a number-dependent device. The phase-averaged input is diagonal in the unrotated basis. Its two affected probabilities $p,r$ become $(p+r)/2$ each. The loss in the sum of squared probabilities is $(p-r)^2/2$. At every equal pair $p=r$, so all tests on that path, including cross-brightness agreement, pass. Yet even an exact one-unit input of a known mode then produces a 50/50 report. This is a valid quantum model with a shared positive kernel. A related one-mode control at just $t=2$ mixes levels 1 and 2, whose probabilities coincide there. Distinct exponents in the theorem prevent the equal-power ambiguity.
4. **High levels.** Mixing adjacent readings $k,k+1$ by the same rule produces a loss
$$
 \frac{e^{-2t}t^{2k}}{2(k!)^2}\left(1-\frac{t}{k+1}\right)^2.
$$
At $t=.125$ and $k=10$ it is below $10^{-30}$. The response to a sharp level-ten input has still changed by 50 percentage points. No fixed accuracy on a bounded brightness range can rule out every high-level rotation. A mathematical limit can separate all labels even when an instrument cannot.

A coarse merger of two **classical** labels instead increases agreement by $2pr$. A dark flag recorded as an independent additional bit of probability .01 multiplies the agreement rate by $.99^2+.01^2$. See [small signals and controls](labels-low.csv). Perfectly distinguishing matched tests and normalized unmodified records matter. Independently prepared records and wave comparisons must use the same loss convention.

## Fixed paired comparison

At calibrated mean actions $(.25,1.25)$ use a coherent two-mode input with new independent phases on each mode at each launch. The standard comparator is a pair of ideal, mode-resolved number measurements. The alternative is the specific rotated one-unit measurement above. Independently measure the source powers, phase distribution, reference action, and if testing the theorem itself, the wave match probability using a separate matched receiver. For example the ideal coherent projection displaces the probe by a negative reference amplitude and tests for vacuum. Such a receiver is an assumption.

Group independent launches into disjoint pairs. Score one when the entire output record is identical and zero otherwise. Declare a rule for unreadable records beforehand and charge any affected pair to the error allowance. Keep every trigger. The ordinary mean is $H(.25)H(1.25)=.17418948$. The alternative gives $.14929595$, smaller by $e^{-3}/2$. Above the [midpoint](labels-test.csv) .16174271 choose the ordinary comparator, otherwise the specified alternative. With .002 total adverse bias per mean and .01 directional risk, Hoeffding requires
$$
 \left\lceil\frac{\log(100)}{2(e^{-3}/4-.002)^2}\right\rceil
 =21{,}099\ \text{pairs},\quad42{,}198\ \text{launches}.
$$
Bound the combined effects of gain, preparation, phase leakage, imperfect mode sorting, dead time, dark events, saturation and missed energy. A bound on individual record corruption contributes at most twice that probability per pair. Withdraw the guarantee if these independent budgets fail. This sample count distinguishes the two fixed models. It neither includes a separate match calibration nor verifies the infinite equality conditions. A calibrated sharp input in the first mode would provide the simpler direct test of the rotated detector, if available.

## Numerical checks

Use labels.py and labels_plot.py in [the standard replay](README.md#replay). Three independent calculations give the [one-mode comparison](labels-data.csv). They use normalized vacuum displacement by a finite matrix exponential, quadrature of a Gaussian in the difference of phase arrows and the modified Bessel function. [Number truncation](labels-cutoff.csv) varies from 6 to 48, and [phase quadrature](labels-angles.csv) from 4 to 64 directions. The final analytic checks use absolute tolerance $10^{-9}$.

The [two-mode table](labels-rotation.csv) computes the wave kernel directly in three independent angles after removing a common phase. It separately propagates every input and output number configuration through a balanced or 70/30 splitter by the [35U creation recurrence](reverse.py). The truncated sum ends at total 20 without renormalizing the omitted sectors. The two approximations refine separately and agree at final resolution within $10^{-9}$. [Record comparisons](labels-mix.csv) include vacuum, the equal-power family, $t,t^{\sqrt2}$ and held-out .73. A finite angle grid for the Gaussian is an approximation, unlike the exact finite quadrature at fixed number in 35V. No laboratory trials or pseudorandom samples.
