# 30X · Two angular bounds uniform in the state

[Picture](grid.md) · [Literature and frozen plan](grid-protocol.md) · [Solver](grid.py)

## From a continuous angle to a finite menu

Keep the matched modes of [30W](bracket-proof.md). For either mode measure $X_\theta=Q\cos\theta+P\sin\theta$ with $[Q,P]=ia$. Both scores are even in the reading. Select uniformly from M common directions spaced by $\pi/M$, with arbitrary overall rotation. Allow an angular deviation of at most $\epsilon$ from each nominal position. Require independence of the input from the choice. Random controller errors are allowed as mixtures of fixed menus with this bound, with no extra access to the underlying outcome. The two axes must implement the same common rotation on a fixed pair of modes. No other knob may change the input state with the selected angle.

For a π-periodic function of bounded variation V, the absolute difference between the menu average and the uniform integral is at most

$$
V D_M,\qquad D_M=\frac{1}{2M}+\frac{\epsilon}{\pi}.
$$

Choose the origin halfway between two nominal positions. For errors smaller than half a cell each cumulative probability differs from the uniform one by at most $D_M$, checking just before and after each point. Integrating this difference against the variation measure proves the claim for the continuous scores here. An overall rotation costs nothing. The proof below only needs the small-error regime. This is [one-dimensional discrepancy](grid-protocol.md).

## A positive measure for the bound

Use the positive Husimi distribution of the candidate state in physical coordinates. Its projection onto any axis has the measured quadrature law convolved with a centered Gaussian of variance $a/2$. One derivation is to measure a commuting pair, adding the Q of an auxiliary vacuum and subtracting its P. The commutators cancel. Each projected component is a true quadrature plus independent vacuum noise and the joint law is a probability measure. This argument is a mathematical representation. No spare calibrated ground state is supplied to the actual apparatus. It uses the oscillator law being tested.

For the lower test take $A=.70$ and $L=.76>A$. Averaging over the auxiliary Gaussian at fixed quadrature x gives exactly

$$
f_L(x)=\mathbb E_\xi\left[\frac{L}{L-a} f_{L-a}(x+\xi)\right],\qquad
\xi\sim N(0,a/2),\quad 0<a\le A.
$$

This follows immediately by multiplying the cosine integrand in [30W](bracket-proof.md#one-lower-comparison-covers-a-continuum) by $\exp(-ak^2/4)$. A finite bound requires $L-A>0$. At the zero-scale classical limit use the actual field measure with no blur.

For any fixed point in the positive plane, the argument is a sinusoidal projection. Its magnitude goes from zero to its radius and back over one period, up to a shift of origin. The function $f_1(z)=2D'(z)$, with D Dawson's integral, has at most one interior turning point for $z>0$. Indeed $D'=1-2zD$ implies $D''=-2D-2zD'$. At any zero of $D''$ with $z>0$, $D'=-D/z<0$ and $D'''=-4D'>0$. Every zero would be an upward crossing, so at most one exists. The integral formula gives $|f_1|\le2$ and the limit at infinity is zero by Fourier decay. Going from 2 to a minimum no lower than −2 and then toward zero costs at most 6 in total variation. Scaling the argument leaves this bound intact. Thus the angular variation is at most 12 before multiplying by $L/(L-a)$, independent of radius. Apply the menu inequality to each point and integrate against the positive measure. The continuous-angle mean is nonnegative by 30W, so for every $a\le A$ in this model

$$
\mathbb E_{\rm menu} f_L\ge -12\frac{L}{L-A}D_M .
$$

This uses bounded variation of a response along a rotation. A bound based on its peak angular speed would diverge with radius.

## Bounding large candidate scales

Let $B=1.25$ and $s=.5$. It suffices to bound $g_s(x)=\exp(-s x^2)$ at B. In the same dimensionless Fock representation the quadratures at $a\ge B$ are $\sqrt{a/B}$ times those at B. For any fixed density matrix, direction by direction the score can only decrease. The endpoint bound is uniform over density matrices.

At scale B the same auxiliary construction yields

$$
g_s(x)=\mathbb E_\xi\left[
(1-sB)^{-1/2} g_{s/(1-sB)}(x+\xi)
\right],\qquad \xi\sim N(0,B/2).
$$

Complete the square. This time a finite adjustment needs $sB<1$. The unscaled Gaussian score goes down and up once per angular period, with variation at most 2. Use the continuous-angle upper bound of 30W and integrate as before to get

$$
\mathbb E_{\rm menu} g_s\le (1+sB)^{-1/2}+
2(1-sB)^{-1/2}D_M .
$$

These arguments control the **two expectations**, with no assertion of complete tomography or convergence of all measurement probabilities. Positivity was used after smoothing. Directly averaging a pointwise bound against a possibly negative Wigner function would be invalid.

## Numbers and failure conditions

At $M=8192,\epsilon=.000020$ radians, the two angular allowances are .01024501 and .00022014. The lower bound is −.01024501, the upper .78468468. The [table](grid-data.csv) includes trivial range clipping for coarse menus. At .95 one-photon occupation and action unit one the state is rotation invariant, so the means are the continuous values −.06869835 and .81649658. With absolute bias .005 per mean, reject the lower class below −.035 and the upper class above .800. Hoeffding bounds with ranges 4 and 1 on 131,072 trials give [combined false rejection](grid-test.csv) below .001672 and joint power above .999998. The calibration risk is separate. This is an alternative design to 30W. Combining both statistical designs with 30V would use less than .00172 in nominal family size. A simultaneous calibration failure probability under .008 would keep that new family's size below .01.

Choose independent angles at the stated probabilities after state preparation. Verify both phase encoders against an independent reference, the relative phase, absolute gains, response range, readout and temporal pairing. Include every pair. A constant unmodelled relative rotation changes which modes are tested and can reduce power, but still leaves fixed canonical modes. For a varying relative error the corrected point is no longer a projection on one fixed radial orbit. The bound would require new control.

A single fixed setting can be fooled even classically on the lower side. Project a field to $1.5\sqrt L$ to get −.56949. With setting leakage this works at every menu position. On the upper side a squeezed vacuum at B with width divided by 20 on the chosen axis has mean $[1+sB/400]^{-1/2}$, about .99922. It passes a naive test of excessive concentration even though the scale is B. The source cannot be allowed to rotate the squeezing in response to the choice. One setting or a leaked angle defeats the claim. These failures have been kept in [the simulation log](grid-sample.csv).

## Independent checks

Run grid.py then grid_plot.py under [the pinned setup](README.md#replay). [Direct smearing](grid-smear.csv) compares the two identities with adaptive integration and Hermite orders 768 and 1024. Largest error $4.6\times10^{-13}$, refinement $2.3\times10^{-13}$. [Stress tests](grid-stress.csv) compare finite angular sums with analytic point averages, including radii up to a million, squeezed widths spanning four orders, held-out 127 directions, offset grids and bounded common perturbation. Point masses are used to challenge the bound on the integrand, not as physical quantum states. [Simulations](grid-sample.csv) independently sample the two readings via the 30W density and a squeezed control. Seed 3002401, 131,072 trials per menu. All 16 primary sample means are within simultaneous 99% bounds. A radial forecast is insensitive to discretization. The uniform error proof, not that radial simulation, handles the unknown state.
