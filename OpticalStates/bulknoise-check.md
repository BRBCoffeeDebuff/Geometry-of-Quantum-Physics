# 42N · Checking the slope noise

[Reader's explanation](bulknoise.md) · [Mathematical test](bulknoise-proof.md) · [Screen and protocol](bulknoise-protocol.md) · [Calculation](bulknoise.py) · [Plot](bulknoise_plot.py)

## Reflection

Use the [two by two matrices](bulknoise-data.csv) for one fixed parameter $v=.5$ and variable $u$. Columns aa, ab and bb are $M(v,v),M(v,u),M(u,u)$. The first row for each model repeats the same test twice and has zero determinant. At intensity one and $u=8$ the entries are .231332, .345941 and .466884. Their determinant is about $-.01167$. At intensity ten, the first negative entry on this grid occurs at $u=24$. That means a probe radius below $4\times10^{-11}$, a serious physical limitation. For one percent of variance supplied by rate-one arrows and the rest independent Gaussian noise, $B=.00005$ and none of the unequal-width pairs fails on the grid. The asymptotic proof covers this case. A coarse test can miss the violation. The Gaussian control has no negative determinant.

[Refinement](bulknoise-refinement.csv) uses radial and angular panels with nodes concentrated at the branch points. Integrate to log radii 20 beyond the two transition points. Compare the negative integrated gradient dot product against 32-point Gauss–Jacobi integration on the boundary. Largest final absolute difference below $4\times10^{-15}$. The fourth-moment integral uses the same bulk nodes with a different integrand. Its change from 60 to 80 nodes per panel is below $10^{-10}$ in all cases, well inside the target. [Slope differences](bulknoise-limit.csv) at the two held-out scales agree with $1/\pi^3$ to better than one part in a million. These are convergence checks, without a certified rounding bound. They have no sampling uncertainty.

## Single-amplitude comparator

Use the same calibrated one-direction receiver as [42M](reflection-check.md), replacing the tent with $h_1$ in [42N §2](bulknoise-proof.md#2-the-reflected-squares). Take one independently generated blank per trigger, measure the integrated amplitude in units of its independently known standard deviation and retain every reading. Compare its cosine at frequency two with the fixed Gaussian and the rate .2 Poisson model. This compares two classical simulations or engineered sources. A conventional free current with this field normalization predicts the Gaussian result. The reconstruction test on centered squares is separate and much harder to measure.

The standardization follows from $A(h_1)=8/(3\pi)$ by integrating $h_1$ against its negative normal derivative at $y=0$ in the increasing $y$ direction, $4(1-2t^2)/\pi$ on its support. For a separate deterministic computation set $w=z-\sqrt{z^2-1}=r e^{-i\theta}$ in the lower half disk. The unit probe's gradient length $s$ and energy measure become
$$
 s=|T_{h_1}|=\frac2\pi r(1-r^2)\sin\theta,\qquad
 dE=s^2 d\mu=\frac4{\pi^2}|1-w^2|^2 r\,dr\,d\theta .
$$
Use $z=(w+1/w)/2$. For $Z=Y(h_1)/\sqrt{A(h_1)}$,
$$
 \log\mathbb E e^{2iZ}=
 \int\lambda\left[J_0\!\left(\sqrt{8/(\lambda A(h_1))}\ s\right)-1\right]\,dE/s^2 .
$$
This is the Poisson characteristic function averaged over the arrow direction. Compare Bessel evaluation with direct directional averaging using a squared sine to avoid subtractive cancellation. The [probe table](bulknoise-probe.csv) reports variance, fourth cumulant after standardization and both evaluations as the order increases from 8 to 96. At 96 the two methods agree within $10^{-10}$.

For the sole primary rate .2, the mean cosine is .151660 versus .135335. The inferred standardized excess kurtosis is .17905. Reject the Gaussian in favor of the fixed alternative above a mean cosine of .14349774. **920,930 independent readings** suffice for .01 one-sided error in either direction conditional on mean bias at most .005, using Hoeffding for a variable in $[-1,1]$. The [42M calibration budget](reflection-check.md) applies, with the transfer check repeated for the new shape. Use an independent reference, calibrate filter and scale before the runs, check clipping and missed events, and include uncertainty in baseline subtraction. The ideal decision does not include calibration failures. No counts were simulated as trials. These probabilities and sufficient counts come from deterministic integration. At rates 1, 10 and 100 the same bias allowance already permits identical cosine means. These diagnostic settings support no such rejection.

## Replay

In a disposable copy with the [study environment](README.md#replay), from the root run

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/bulknoise.py
python3 -B OpticalStates/bulknoise_plot.py
~~~

Four tables and one figure reproduced byte for byte.
