# 38H · An exact arch angle, a numerical bracket and its experimental cost

[Explanation](anchor.md) · [Theorems](anchor-proof.md) · [Frozen test](anchor-protocol.md) · [Replay](README.md#replay)

## An independent exact angle

Take $u=\sqrt{30}\,t(1-t)$ on $(0,1)$ and $L=1$. In [38F](memory-proof.md), the half-derivative load is $h(t)=\sqrt{30t/\pi}(2-8t/3)$. Set $t=(1+\cos\theta)/2$. Including the absolute Jacobian, the angular load is $\sqrt{30/\pi}[\sin(\theta/2)-\sin(5\theta/2)]/6$. Its sine integral against $\sin(n\theta)$ therefore has magnitude $\sqrt{30/\pi}\, n/|(n^2-1/4)(n^2-25/4)|$. The squared form norm of the nth voltage weight is $\pi n/2$. Consequently the squared missing fraction is
$$
e=1-\frac{60}{\pi^2}\sum_{n=1}^\infty
\frac{n}{(n^2-1/4)^2(n^2-25/4)^2}
=1-\frac{3968}{675\pi^2}=.404381545640\ldots
$$
For verification put $A=n^2-1/4$ and $B=n^2-25/4$. Decompose $1/(A^2B^2)$ as $(1/A^2+1/B^2)/36+(1/A-1/B)/108$. For $r=1/2,5/2$ the sum of $n/(n^2-r^2)^2$ telescopes to $\sum_{k=1}^{2r}(k-r)^{-2}/(4r)$. The sum of $n(1/A-1/B)$ is $28/15$ by shifting two terms. The full rational sum is $992/10125$. The [solver](anchor.py) checks this against the positive Green series. This check was added after the original comparison.

## Size of the obstruction

For $\lambda=M=1$, $\alpha=1/\sqrt2$ and exact vacuum calibration the noiseless error is .2351911873. The free-calibration error is .2199615439. At visible square .04 the targets on the two aligned signs are both .3863748947. Equation 2 of [the proof](anchor-proof.md) requires a mean blank probability of at least .6548698933. Thus the quantum worst error is **at least .2684949986** up to rounding. The strict gap does not rely on locating an extremum. For example $e\in(.40438,.40439)$ gives the fixed-probe excess above .268 and the invisible error below .236. To check that this invisible error dominates the free error, use [38G](binary-proof.md) with the stationary point bracketed in $(.455,.457)$ by opposite signs of $w'-c\tanh w$. Substitution gives a free error below .222.

The secondary [scan](anchor-data.csv) identifies a stronger lower witness at $x\simeq.0244942$, giving .271113. At the fixed probe, permitting .002 error on vacuum leaves a lower bound .266526 against the relaxed noiseless error .233191. At unit length the odd template gives no such separation by this test. For the arch the scan also fails to prove a gap at length 1.5 or greater on the displayed grid. A failed lower witness does not imply exact equality.

[Number-basis check](anchor-fock.csv). Generate the two representative kets by occupation recurrence and take their mean density matrix $\rho$. For $t\ge0$, minimizing over effects implies the lower bound $t\gamma+\sum_j\min(0,\lambda_j(\rho-t|\Omega\rangle\langle\Omega|))$. Optimizing this scalar independently recovers the even-component result. Truncation without renormalization costs at most twice the square root of the omitted Poisson tail in probability. At the fixed probe truncating at one photon gives .679381 and misses the response. At eight the tail allowance is below $1.7\times10^{-9}$. The analytic inequality uses no truncation.

The [phase controls](anchor-curve.csv) keep the representative's visible action fixed. A single known sign gives the weaker pure-state lower limit $[\sqrt{\gamma e^{-x}}-\sqrt{(1-\gamma)(1-e^{-x})}]_+^2$. Averaging the full complex phase would give $\gamma e^{-x}$ for the representative, because its density is diagonal in number. Full phase rotation in general changes both the unavailable drive and the target. Using this larger lower bound with the two-sign target would be erroneous.

## Near-optimal processing of the matched quadrature

[Two thresholds](anchor-accept.csv). With exact calibration, $c\simeq1.04302$, $C\simeq2.87466$, $x_1\simeq.05191$ and $x_2\simeq.57859$. Choose $c$ by the exact vacuum equation. These make the weights in [§3](anchor-proof.md) approximately .06744 and .95115 and satisfy the required signs. The dual lower bound on every postprocessing of this meter is .2869299662. Directly integrating its two rejection intervals checks the CDF calculation. A simple central acceptance gives .38344 worst error, and the original Gaussian law on the normalized visible direction gives .29683.

[Refinement](anchor-grid.csv). Set $x=\sin^2\theta$ on $[0,\pi/2]$. The second angular derivative of either target endpoint is bounded in magnitude by $3\alpha$, with continuous first derivative at the cancellation join. Differentiating a normal density of mean $2\sin\theta$ under the integral gives the conservative bound $4\,\mathbb E|Z^2-1|+2\,\mathbb E|Z|\le10$ for the acceptance, with $Z$ standard normal. Linear interpolation of each **signed** error thus needs an allowance $(10+3\alpha)(\Delta\theta)^2/8$. At 65,536 steps the upper estimate is .2869299671. This is numerical agreement with the dual lower bound, including an analytic mesh allowance but no certified floating-point interval arithmetic. The error for general interval effects remains between .27111 and .28694, to the indicated precision. The calculation does not demonstrate that a homodyne receiver is optimal over all effects.

## One predeclared test

[Design table](anchor-test.csv). Independently prepare vacuum and a randomized sign of the formal label $.2\,v+\sqrt{.96}\,n$ in [§2](anchor-proof.md), with the same reference and normalized action at most one. Both signs have the same local statistics as the corresponding signs of $.2\,v$ alone. The full target is computed from the arch and the full label. Do not give any detector the hidden sign or the earlier field. An outside processor claiming the noiseless bound would have to obtain the local mean as a separate resource.

If the vacuum calibration is within .002 of $\alpha$, any fixed quantum measurement gives at least .65290067 signal blank probability up to rounding. A processor meeting even the less demanding **exactly calibrated** noiseless worst error would have to give at most .62156608. This is a conflict between different information premises. It does not describe a physical quantum device with access to exact input means.

* Use 2,398,527 independent vacuum launches. Require the observed blank fraction within .0006 of $\alpha$ and independently bounded adverse bias .0002. A false certification then has risk at most $2\exp[-2n(.0012)^2]\le.002$. This is a conservative sample size with no optimization. Failed calibration is inconclusive.
* Use 12,925 independent signal launches randomized in sign. At most .002 adverse signal bias per model leaves the midpoint .63723337 with one-sided Hoeffding error below .008 for either rejection. Above it rejects the claim of uniform noiseless accuracy. Below it challenges the calibrated quantum comparison together with its state preparation and information assumptions. At equality report no decision. Include every trial, and require that both assignments of missing bits give the same pass and decision. The two risks total at most .01. No diagnostic scan has a discovery role.
* Check that the receiver is fresh, closed before the gate, and free of sign leakage, recovery effects and correlated launches. The exact projection pair may require degrees of freedom outside the laboratory bandwidth. The [density argument](anchor-proof.md) gives finite-energy approximants, without certifying a usable drive. For a common allowed error of .0005 in action norm the trace-distance change is at most .0005 and the target change at most $2\alpha(.0005)$ on the ball. The rest must cover gain, timing, missing tails, vacuum drift and telemetry. If these cannot be independently certified, this remains a mathematical proposal only.

Run [anchor.py](anchor.py) and [anchor_plot.py](anchor_plot.py), or the [common verifier](verify.py). Deterministic checks with no seed. Six CSVs and [one figure](anchor.png). The two-threshold calculation is supplemental. The fixed .04 probe remains primary.
