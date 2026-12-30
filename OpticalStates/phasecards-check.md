# A phase scan with every launch accounted for

[Reader](phasecards.md) · [Proof](phasecards-proof.md) · [Screen](phasecards-protocol.md)

Run [phasecards.py](phasecards.py) and [phasecards_plot.py](phasecards_plot.py) with Python 3.12.14 per [Replay](README.md#replay). Five tables and one figure reproduced byte for byte.

* [Totals](phasecards-total.csv) compare direct rectangular two-particle propagation with a positive spectral law on angle grids of size $M+d$ and $2(M+d)+1$. Seed 4825, three packet lengths, delays 1, 2, 4, 8, three phases and two marker strengths. Each quadrature is exact for the finite trigonometric degrees. Full three-outcome agreement within $10^{-8}$. The common continuous law in the proof works for all delays, whereas these quadrature grids differ.
* [Timing labels](phasecards-parent.csv) test normalization and every one-particle matrix element at three delays and angles using five phase nodes. Above half overlap the algebraic inversion can remain exact with **negative** probabilities. This is a broken control.
* [Higher harmonics](phasecards-data.csv) sum over signs for an early/late group of one to seven, with overlap .5 to one. [Pair scan](phasecards-test.csv) compares independent opposite angles, an incoherent source and a shared parity decision. Only the latter mimics the full middle signal here. Exact operator and moment checks use $10^{-8}$. Grid points are not trials.

## Predeclared decision for two

Use the equal-amplitude pair with both early or both late, one-tick delay, phase zero between source alternatives. Require calibrated .90 path overlap in a fresh auxiliary channel and .90 independent detector efficiency on both beams. Randomly set the delayed phase to $j\pi/2$ with $j=0,1,2,3$ equally likely after preparation. Score zero unless exactly two photons register, both at the middle time. Otherwise use $(-1)^jY-1/2$ with $Y=1$ for same beam and $-1$ for opposite beams. Include every no-click and missed event. Uniform loss, independent of the exit, is part of the test.

The sinusoidal independent model has mean at most 0. The coherent prediction is .062775. With .001 residual absolute mean error per model, [9,975 independent launches](phasecards-sample.csv) and a threshold of .0313875 give worst one-sided Hoeffding risks below .01 because the score range is two. Larger means favor the coherent prediction. A low mean rejects only this calibrated state and measurement specification. The other cases are explanatory controls.

Measure vacuum background, pair contamination, losses in both outputs including same-bin doubles, path overlap, source coherence, phase bias, timing tails, dead times and false multiples independently. Use a fixed gate and a source-defined launch count. If these do not bound the total score error, do not apply the numerical decision. Phase-dependent failure to see an arrival can invalidate the model inequality. No data were taken. A high score is compatible with standard interference and also with a joint non-independent response. It is not a general classical exclusion.
