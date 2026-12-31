# 27O · Fixed calibration test before synthetic sampling

[Search and targets](paired-protocol.md) · [Deterministic calculation](paired_design.py) · [Design values](paired-design.csv)

Use the 27N function $h$, a fair sign $\sigma$ for pulse $\sigma a$, and the sign-corrected reading $Y=\sigma X$. Nominal $a=0.28$, true magnitude in $[0.2798,0.2802]$ with fixed phase and amplitude in a single known mode. The quantity $t^2=a^2/\sinh(a^2)$ is the one-level weight of the normalized difference and $c=\exp(-2a^2)$ the input overlap. The script uses only the nominal Gaussian calibration prediction to optimize a lower bound over $0.1\le\lambda\le50$ and rounds to hundredths. Freeze **$\lambda=5.10$** and

$$
Z=\left(1-e^{-0.56\,\mathrm{clip}(Y,-3.25,3.25)}\right)\frac{h(Y)}{h(Y)+\lambda}.
$$

Blanks and flagged saturation give zero. Keep separate counts. The candidate lower bound on the input-one mean is

$$
\lambda\left[\frac{t_{\min}^2}{1-\max(0,m)/(1-c_{\min})}-1\right]
$$

where $m$ lower bounds the undivided mean $E Z$ and both minima are at $a=0.2802$. Verify analytically before use. A contradiction with feasibility triggers a model audit. No extrapolation above one. Fix the comparison value $H=0.71861615$ from 27N. Certify a mean above it only when $m>(1-c_{\min})(1-t_{\min}^2\lambda/(\lambda+H))$.

Use 2,000,000 independent synthetic calibration attempts. Let $l,u$ be the conservative range endpoints in the design table, $R=u-l$, $B=\max(l^2,u^2)$ and $x=\log200$. Upper bound the second moment by $\overline{Z^2}+B\sqrt{x/(2n)}$ via Hoeffding. Use this in the one-sided Bernstein mean allowance $\sqrt{2Vx/n}+2Rx/(3n)$ and subtract the additional 0.00001 mean bias. Total error probability 0.01. For a sufficient launch count assume actual second moment at most 0.006 and actual mean at least nominal minus the same bias. Use one further pair of tail bounds with $x=\log40$ on the opposite tails. Show also the result of a range-only bound. Simulate ideal and nonideal calibrations and a source-label leak. The fixed comparison concerns a quantum prediction extrapolated from calibration. It does not test the positive-arrow model without separate target data. This calibration uses no vacuum responses, so 95% attenuation at the meter is a separate robustness test from 95% survival before the input reference plane.
