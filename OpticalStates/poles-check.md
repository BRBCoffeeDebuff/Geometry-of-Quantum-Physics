# 37Y · A square as a calibrated test of memory

[Explanation](poles.md) · [Proof](poles-proof.md) · [Protocol](poles-protocol.md) · [Versions](README.md#replay)

~~~sh
python3 -B OpticalStates/poles.py
python3 -B OpticalStates/poles_plot.py
~~~

## Three checks

**A unit square.** Set the speed to $1/d$ on each leg of duration $d$ and insert gaps of duration $G$. Use the first-order leaky integrator of the proof on both fields. For two orthogonal legs with start times separated by $j(d+G)$ the magnitude of their contribution is
$$
\tfrac12\left(\frac{1-e^{-\lambda d}}{\lambda d}\right)^2
e^{-\lambda[j(d+G)-d]} .
$$
Integrate the decaying response of the first leg over the second. Parallel legs give zero. Three adjacent pairs contribute positively and the first and fourth pair negatively, giving
$$
Z=\tfrac12\left(\frac{1-e^{-\lambda d}}{\lambda d}\right)^2
(3e^{-\lambda G}-e^{-\lambda(2d+3G)}).
$$
The ratio in parentheses tends to one at zero leak. Residual relaxation after the final leg has no signed area, since the remaining motion is radial. This is an independent solution for piecewise constant inputs.

[Direct dynamics](poles-data.csv) integrates both leaky positions and the measured triangle rate with DOP853, restarting at each switch. No use of the predicted area in evolution. Test widths .01 through 30, rates 0, .1, 1, gaps of 0, .5, 1 and 5 times the width. Reversal negates the area and disconnecting the second input yields zero. Unit time and unit leak with gap 1 gives .21914775, falling to .00403848 at gap 5. [Independent RK4](poles-grid.csv) with fixed panels per segment reduces the gap-5 error from .00132 at 4 to below $3\times10^{-11}$ at 256. All refined identities agree to $10^{-9}$.

**Limited range.** [Turn a sinusoid pair](poles-band.csv) with unit decay rate from rest. After 34 decay times accumulate a single full period. The ideal pair traces the unit circle with signed area $\pi$. The ratio at angular frequency 10 is .990099, whereas at .1 it is .009901. Compare to §4 of the proof. This is a steady-response comparison with a small residual transient. It is separate from the zero-start square.

**What a cancellation hides.** [Delayed gate](poles-tail.csv). Translate the unit-integral test profile $30u^2(1-u)^2$ on the unit interval to $[-R-1,-R]$. Integrate the output kernel against the same gate profile on $[0,1]$, choosing a second primitive equal to one there. Gauss quadrature compares decay, constant memory, double pole, oscillation, growth and cancellation. The tests use piecewise smooth profiles. The proof permits smooth tests. A doubled integrator gives $1+R$ by symmetry. Two copies of $e^{t/4}$ cancel exactly in algebra, leaving the decaying response. With a $10^{-4}$ mismatch the reading at wait 48 is 20.94. In double precision the exact-cancellation circuit loses the tiny decaying residual at large waits. That is a rounding failure in relative terms even though its absolute discrepancy is below tolerance. The nonzero mismatch is a physical sensitivity. Neither is evidence of an optical anomaly. All tables are deterministic.

## Instrument

Drive two calibrated voltage integrators with signed rectangular fields. Set the amplitude so that a perfect integrator moves one position unit per leg. Sample both positions and both drives synchronously, form the wedge and sum in action units. Compare a running origin against one independently measured exponential decay time per leg. Ordinary filtering predicts the formulas above. A quantum displacement loop would depend on the path actually traversed and a separate conversion of area to phase. If the endpoint has not returned, verify closure and residual contrast. No photon-count conversion is used.

[Primary design](poles-test.csv). The analog predictions differ by .78085 area units. The optional randomized indicator has probabilities 1 and .60957388. With bias at most .005 under each fixed law, a midpoint of .80478694 gives one-sided Hoeffding risk at most .01 in 64 independent launches. Higher favors the perfect origin and lower favors the specified leak. Leave equality undecided and check absolute fit before attribution. Never clip a meter outside its encoding range. Measure decay on independent step tests. Bound saturation, offsets, amplifier drift, gain, gap timing, switch rounding and residual initial states. Propagate both ways for missing launches and withhold the nominal decision if ambiguous or outside budget. Other widths, signs, rates and tones are diagnostics. Passing one comparison tests only these devices and this pulse.
