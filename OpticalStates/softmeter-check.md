# Checking the noisy meter optimum

[Reader guide](softmeter.md) · [Proof](softmeter-proof.md) · [Protocol](softmeter-protocol.md)

Run `python3 -B softmeter.py` and `python3 -B softmeter_plot.py` here with Python 3.12.14 and the [pinned dependencies](README.md#replay). The [solver](softmeter.py) and [plot](softmeter_plot.py) use the [47P reference](wavecall.py). Five deterministic tables and the figure reproduced byte for byte.

* [Six cases](softmeter-data.csv). On $[0,7]$ solve for the ground wave and its slope with zero slope at the center and zero value at the outer cutoff. Two integral variables impose normalization and energy. Start with the squeezed density, solve jointly for the multiplier and eigenvalue by adaptive collocation at tolerance $10^{-9}$. Check the absence of nodes, monotonicity, integrals, and agreement with the dual objective to $10^{-8}$. [Density and penalty](softmeter-shape.csv) show the central region. The primary case gives $k=246.86616$.
* [Independent differential scheme](softmeter-grid.csv). Diagonalize a symmetric three-point mesh on the full interval, varying its multiplier by root finding. Vary cutoff from 3 to 7 at spacing $1/1024$ and spacing from $1/64$ to $1/1024$ at cutoff 7. Largest final absolute risk difference below $5\times10^{-8}$ including held-out cases. This is convergence evidence, without interval certification of the final digits.
* [Wrong noise](softmeter-noise.csv). Keep the primary preparation and integrate its risk at different actual noise. At .4 the shaped wave misses .025861 versus .024958 for squeezing. If redesigned using the true noise, the minimum is .024927. A gain of .000031 is unlikely to be useful under the assumed tolerances. At .05 the exact-edge wave wins against the fixed design. These checks do not count as extra confirmatory tests.

## One blind discrimination design

Use the [47P apparatus, calibrations and all-start scoring](wavecall-check.md). Choose a hidden preparation, either optimized or squeezed. Independently calibrate actual oscillator excitation and the full position density including tails, the additive independent normal response and displacement, then use fresh hidden fair signs. No fitting to scored data. The improvement .00071329 is smaller than the primary .002 bias allowance. [Design failure and exploratory alternative](softmeter-test.csv).

With the tighter .0001 absolute probability allowance including missed records and calibration, count wrong signs in 282000 independent attempts. At least 963 reject the specified optimized model toward squeezing, fewer reject the squeezed prediction against the optimized alternative. Worst binomial tails .00978 and .00970. These are model checks of a stipulated apparatus. A classical sampler drawing the same initial positions gives the same answer, though it needs a separate rule for the energy cost. No measurements have been made.
