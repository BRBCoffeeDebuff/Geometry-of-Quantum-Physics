# 37R · Distinguishing a preparation test from a mode-insensitive response

[Explanation](orthogonal.md) · [Derivation](orthogonal-proof.md) · [Protocol and screen](orthogonal-protocol.md) · [Solver](orthogonal.py) · [Plot](orthogonal_plot.py)

## One predeclared geometric rejection rule

Use the [37Q preparation](herald-check.md) with incident strength $t=.1$, uniform common phase and known two-mode direction $v=(\sqrt{.7},\sqrt{.3})$. Set the second probe direction to $w=(-\sqrt{.3},\sqrt{.7})$. Use a calibrated passive mixer and phase control. Set $s=1$. After the prior flag is recorded, independently choose displacement with probability $e^s/(1+e^s)$ and no displacement otherwise. When displacing, choose a shape uniformly and a phase uniformly from the four quarter turns. Record the match by the no-excitation event in the full tested output after applying the negative displacement. Use the same detector and mode acceptance in all settings. Keep the full pair of records and timestamps on every launch.

Let $F$ indicate flag success, $C$ the subsequent match and $D=+1$ for a displaced test, $-1$ otherwise. The statistic is

$$
X=F[(1+e^s)D C-b_s],\qquad b_s=\sinh s/\sqrt2.
$$

Independent randomization gives mean $p[e^s(\bar h_v+\bar h_w)/2-h(0)-b_s]$, at most zero under [the common geometry](orthogonal-proof.md#3-a-nine-setting-version). This uses **unconditional** records and no estimated division by a small success rate. The ideal prepared pulse gives $-.03269385$, the unresolved alternative $+.01369171$. Ordinary quantum states and random mixtures of ordinary wave labels satisfy the geometric upper bound with correct matched tests. The rival is itself a realizable quantum effect on the probe if the apparatus is allowed to ignore the source.

Use [3,726,182 independent launches](orthogonal-test.csv). Reject the joint model if the sample mean exceeds .00684585667. The score width is $2(1+e^s)=7.43656$. Include invalid gates by their whole possible score interval, rejecting only if the lower end passes. For adverse mean bias at most .001 and directional risk .01 the count is

$$
\left\lceil 2^2(1+e^s)^2\log(100)/(2(\Delta/2-.001)^2)\right\rceil
$$

where $\Delta=.01369171334868$ is the predicted violation. This also bounds the probability of missing that particular departure under the same error model with complete observations. Other variants are diagnostics. Failure to reject says little about untested settings.

Independently calibrate strength, modal overlap and phase, reader timing, complete collection after displacement, relative efficiency, detector saturation and false blank rate, and isolation from the herald. A classifier or switch affecting fraction $a$ of launches can shift the mean by up to the score width times $a$. Include the effect of mode and kernel errors on the ceiling, multiplied by the flag probability. Check for common electronic memory, failed triggers, gate overlap, recovery and conditional responses. Without a supported combined allowance the quoted risk is unavailable. For the separately assumed two-copy histogram calibration in [36K](parity-proof.md), the sources must reset independently even after selecting by their earlier flags.

## A cheaper check for just the observed failure mode

Keep the orthogonal wave at strength one and one phase. Count launches with both a flag and a subsequent match. The ideal prediction is zero, the specified rival .03412859. A separate prospective design using the same midpoint bound with width one, .001 bias and .01 risk would take **8,923 launches** and threshold .01706430. The two simple laws are phase independent. A positive frequency could instead come from an actual preparation in the orthogonal mode. This is an apparatus check, not a rejection rule for the entire geometry. It has no part in the primary decision. Simultaneous confirmatory tests would require a new joint risk allocation.

## Independent calculations

* [Projection data](orthogonal-data.csv). Build a nine-by-nine Gaussian matrix from the two real path amplitudes and four phases. Solve for the minimum squared norm and independently contract the preselected linear coefficients. For equal nonzero responses on both quartets the squared linear bound is exact. For the aligned source it gives only half the full projection bound. At held-out strengths .25 and .5 the rival gives 1.79323 and 1.70685 respectively. At strength .05 the raw violation .001164 is below twice the primary bias.
* [Number calculation](orthogonal-grid.csv). Sum the product Poisson probabilities on the two coherent modes against either the aligned number weights with the other mode empty or the total-count effect. Compare with the Bessel series. At the primary the unresolved response error falls from .008843 at count cutoff 1 to below $10^{-9}$ at 8. All cutoff-32 checks pass this tolerance. Trace, maximum eigenvalue and squared Hilbert–Schmidt length are reported separately.
* [Mode overlap](orthogonal-angle.csv). Evaluate the norm of the combined direction directly from the matrix and from the analytic cross term. Real overlap .5 raises the ceiling from .83099 to .90902 at $s=1$, leaving violation .00626635. At .9 the rival no longer violates the inequality. Complex phases change the quartet cross term. The declared primary assumes controlled orthogonality.
* [Wrong two-copy control](orthogonal-copies.csv). Choose opposite ordinary waves of strength one with equal probabilities. Independent draws agree in sign half the time. When opposite, the difference port has Poisson mean two, giving signed parity $e^{-4}$. Total expected parity .509158 equals the kernel average. Copy one random sign into both arms and the two marginal clouds remain unchanged while parity is always one. This test of independence is already anticipated by [36Q](copies.md). The table refines the count cutoff through 96.

Run orthogonal.py and orthogonal_plot.py following [Replay](README.md#replay). These are deterministic calculations, no experimental observations. The tests compare probability assignments and detector assumptions. They do not establish a new quantum effect.
