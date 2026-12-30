# 44L · How to check the information bound

[Reader version](bias.md) · [Proof](bias-proof.md) · [Sources](bias-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/bias.py
python3 -B OpticalStates/bias_plot.py
~~~

[Versions](README.md#replay) · [Code](bias.py) · [Plot](bias_plot.py). Seed 4412 for sampling only. The proposition is proved by inequalities, independently of every numerical limit here.

## Ways of trying to break the calculation

* [Convolution](bias-direct.csv) directly integrates over the original hemisphere for both geometries, including negative alignments. Compare the independently derived incomplete beta potential $V_N(z)=\operatorname{sgn}(z)\sum_{j<N}I_{z^2}(1/2,j+1)/(2j+1)$, with $I$ the regularized incomplete beta function. The low-order errors through 16 terms are below $10^{-8}$.
* [Order](bias-data.csv) and [quadrature](bias-grid.csv) vary separately. For the ideal probabilities the score also equals $\tfrac12 E[K_N(U)U]$ with $U=X\cdot Y$ for independent uniform directions. This gives the independent cross-check against averaging the potential under the cosine posterior. At 1,024 terms the unrestricted lower bound on the sphere is 1.276484 bits, and the separately matched one is 1.278495. The exact 1.278652 limit uses the proof. Numerical convergence does not certify a limiting minimum.
* [All answer patterns on small circles](bias-finite.csv) uses $2m$ equally spaced preparations and $m$ binary axes, $2\le m\le8$. For any weights $v_j$ on relative lags and sign pattern $b$ with $b_{i+m}=-b_i$, the log normalization in the finite relative entropy inequality is at most $\max_b\ln[(2m)^{-1}\sum_i \exp(\sum_j v_j b_{i+j})]$. The target linear term is $\sum_j v_j\cos(\pi j/m)$. Optimize their difference by constrained SLSQP, enumerating every pattern, without assuming a half-circle. The raw numerical gaps to the [published planar expression](bias-protocol.md) reach $8\times10^{-8}$. The zero-lag correlation is one, so increasing its multiplier can only improve the bound. Adding 12 after optimization reduces the gaps below $5\times10^{-12}$. This is a numerical comparison, independent of any claim of optimizer convergence or exactness of that finite expression.
* [Disconnected yes regions](bias-shapes.csv) have smaller log normalizers in the tested cases. [Posterior sampling](bias-sampling.csv) varies 2,000 through 200,000 draws separately. At $x\cdot y=.4$ the sphere cosine model gives .701605 with standard error .001023 in the largest batch. Uniform hemisphere and 2% sign-flip controls change the law. The latter fails at a matched direction. The unrestricted inequality remains valid. Several angles reuse the same simulated records.

## A finite test of the one-bit hypothesis

Take one fresh pure qubit with uniform direction $X$ on the sphere and an independent uniform projective analyzer $Y$ chosen after preparation. Record the binary answer $B$ on every attempt. Use a fixed no answer for missed or ambiguous trials. Score $W=K_8(X\cdot Y)(B-.5)$. No hidden record is observed. Orthogonal test apparatus and source direction encoders require independent calibration against references. Bound phase, angle, bias, contamination, lost responses and discretization of the uniform distribution together by .01 **in expected score** per model. For example a .002 uniform error in the conditional probability costs at most .00809 in expected score for ideal direction sampling. Exclude information leaking around the tested channel. Independently verify randomization and time separation beyond recovery.

For any record satisfying the assumptions with at most one bit of mutual information, the ideal expected score is at most $\ln(2 Z_8)<1.458$ by (1). The ideal target exceeds 1.551. The [exact rational check](bias.py) upper bounds $Z_8$ by integrating the polynomial for $\cosh V_8$ through degree 16 in $V_8$ plus $2(2.1)^{18}/18!$ for the remaining terms, since $|V_8|\le V_8(1)<2.1$. The tail ratio is less than half. Compare twice this bound with a lower Taylor sum for $\exp(1.458)$. The check also sums the rational target moments. The score range is less than 21.

In [1,200,000 independent trials](bias-test.csv) reject the one-bit model above a sample average of 1.5045. Hoeffding gives size and miss probability below .00071 with the stated bias. This is a sufficient design, with only this score for rejection. It rules out a restricted classical information budget if the assumptions hold. The cosine model with more information and the ordinary quantum prediction both pass. There is no claim of a new physical effect.
