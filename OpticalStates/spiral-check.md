# 37Z · Same oriented comparison, different times

[Reader version](spiral.md) · [Derivation](spiral-proof.md) · [Frozen tests](spiral-protocol.md) · [Environment](README.md#replay)

Run the following in the replay environment. The first command regenerates the comparison data of 37W.

~~~sh
python3 -B OpticalStates/deadline.py
python3 -B OpticalStates/spiral.py
python3 -B OpticalStates/spiral_plot.py
~~~

**Time integration versus two other formulas.** Use the tent $f$ of width two, and $g(t)=f(t-d)$. [Direct integration](spiral-data.csv) evaluates the causal convolution using its primitive at the three switches with coefficients $(1,-2,1)$. At late times use the central second difference series through order 16 to avoid cancellation. Integrate both output products adaptively to infinity, breaking at every switch. No area or norm target is used to drive the convolution. Independently, integrating the signed triangle slopes gives $\sigma=.625$ at $d=.5$. Fourier transformation of the tents gives
$$
B=\frac1{2\pi}\sum_{j,k=0}^2 a_j a_k (d+j-k)^2\log|d+j-k|,
\qquad a=(1,-2,1),
$$
using zero at a zero argument. To check, the cosine transform of $\omega^{-3}$ on positive frequencies after subtracting the divergent polynomial has second derivative $\log|x|$ up to a constant, by the damped cosine difference integral. The polynomial terms cancel in the finite differences. This gives .42070286 at half delay and $4\log2/\pi$ at zero. Agreement within $10^{-9}$, including both winding signs. Zero turn gives zero oriented term even for the delayed partner.

**Sampling and truncation.** [Log-age quadrature](spiral-grid.csv) integrates the original complex kernel on the first lobe with the variable $u=-\log(\mathrm{age}/t)$. The endpoint tail after 56 contributes at most $2e^{-28}/\sqrt\pi$ at unit time. The early fraction error falls from .0246 at 32 panels to $5.78\times10^{-6}$ at 2,048. Extrapolating two still finer meshes (65,536 and 131,072 with upper limit 64) checks the complex endpoint to $10^{-9}$. Stretch by .5 and 3 with field amplitude inversely proportional to duration. The endpoint angle changes by $\eta\log a$ but the fraction is fixed. Changing reference age alone rotates both axes. [Age truncation](spiral-age.csv) is a different effect. At the primary setting, discarding ages older than 4 gives action .93329 instead of .88254. Removing the youngest .01 gives .96716. Cutting off samples can increase the result by suppressing cancellations. These errors are deterministic. No grid point is an experimental trial.

**Primary comparison.** Select the score .9922176314284 of the 1,024-stage reference from [the prior computation](deadline-data.csv), set $\eta=\operatorname{atanh}(c)/\pi=.88253691$, and fix $1/c$ independently. Recompute the cascade first fraction by its gamma integral sum. [Matched results](spiral-match.csv) give .17527641 against .01963706. The 8.93-fold ratio is specific to this comparison and input. The cascade means 1,024 stages **at each rate** in a continuous range. Neither device has a finite exact state description here.

Use identical phase-referenced signed drives, separately calibrated gains, an independent action normalization and synchronized time stamps. Measure both axes of the rotating filter. For the cascade sum squares over final outputs, including quadrature weights. Divide the first-lobe integral by the **known complete input** action. Calibrate orientation on separate pairs. A simple analog measurement of the difference .15564 suffices. Ordinary processing predicts these same results. A coherent-mode detector measuring a completed pulse has no unique early fraction without specifying its temporal coupling.

[Optional indicator design](spiral-test.csv). For independent binary readings with these means, .09745673 is the midpoint, higher favoring the rotating memory. Leave equality undecided. One-sided Hoeffding risk at most .01 per fixed law requires 435 launches allowing .005 total probability bias each. Check absolute agreement independently before attribution. Monitor missing records, residual state, saturation, launch shape, drift, truncation at both ends of the memory, clock error, discretization and calibration uncertainty. Bracket missing values both ways. Withhold the nominal comparison if the combined bias budget is not met. Randomization cannot repair a biased analog response. The rest of the stage sweep is diagnostic.
