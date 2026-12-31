# 29F · A passive combiner with unknown coefficients

[Finding](null.md) · [Protocol and precedents](null-protocol.md) · [Earlier projection lemma](reach-proof.md)

The instrument need only give one example of a good cancellation. The best cancellation cannot be worse than that example. Blocking the other arms measures the size of the wave we were trying to cancel.

## 1. Exact ratio and conservative error

A normalized field $\psi$ produces $v_j=X^j\psi$ in arm j, $0\le j\le n$. For a common input column s of the splitter, output row b of the recombiner and complex scalar path transmission $t_j$, put $u_j=b_jt_js_j$. Passive paths and Cauchy–Schwarz give $\sum |u_j|\le\|b\|_2\|s\|_2\le1$. Suppose the selected port resolves **total** power in the field space and is normalized per launch. The all-open and last-only ideal probabilities are

$$
q=\|\sum u_jv_j\|^2,\qquad m=|u_n|^2=\rho^2.
$$

Suppose $\rho>0$. Use the coefficients $c_j=-u_j/u_n$ for $j<n$. Then the squared error in predicting $v_n$ is $q/m$. Neither its minimizing property nor knowledge of the phases is needed. Let $d=\max_{1\le j\le n}\sqrt{p_j}$ where $p_j$ is the phase-corrected order discrepancy of 29E. With $p_0=0$, its finite inequality immediately yields

$$
\sqrt{p_{n+1}}\le
\frac{\sqrt q}{\rho}+d+\frac{2d}{\rho}\sum_{j<n}|u_j|
\le \frac{\sqrt q+2d}{\rho}-d .
$$

Clamp the resulting probability at one. The first inequality suffices for the perfect case, even if the absolute throughput is unknown but stable between readings. For nonzero d the second requires an absolute lower bound on $\rho$. Substituting an upper limit on q, a lower limit on m and an upper limit on d is conservative. At $d=0$ the ratio bounds $r_n^2$ from above, and $r_n^2$ bounds $p_{n+1}$ from above. The second inequality can be loose, especially when a single coefficient carries most power. It still holds if the apparatus arms have uniform scalar losses. If all power in the last branch vanishes, there is no inference.

**Implementing the planned weights.** Put $a=(-c,1)$ with c the three 29E projection coefficients and $L=\sum |a_j|=5.650035$. Split into amplitudes $\sqrt{|a_j|/L}$, insert the signs as path phases, and undo the splitter. The direct field is $\sum a_jv_j/L$. Thus $q=.00143855$ and $m=1/L^2=.03132548$ in the example. The denominator is the throughput cost of normalizing the last coefficient to one. No passive parallel-path combination proportional to exactly these coefficients can increase the common multiplier above $1/L$ by the same Cauchy–Schwarz argument. This is the familiar linear combination construction in the [prior work](null-protocol.md).

**Why all modes matter.** In five dimensions take X to cycle the basis, input $e_0$ and $Y e_j=e^{ij\theta} e_j$ except for an additional minus on $e_4$. Then $p_1=p_2=p_3=0$ and $p_4=1$. A lossless pair of paths gives $(e_3-e_0)/2$, so $q=1/2$ and $m=1/4$. A camera projecting only on $(e_3+e_0)/\sqrt2$ reports $q=0,m=1/8$. Alternatively, insert a mode swap $e_3\leftrightarrow e_0$ into just the last path. The full bucket now gives $q=0,m=1/4$. Either incorrect use predicts zero at four. This violates respectively collection completeness and scalar path transmission. If the uncollected all-open power is independently bounded by l, add l to the upper bound on q. Incomplete collection in the last-only reading can only weaken its lower bound provided the common normalization is retained.

## 2. A comparable two-arm design

With real planning weights a define $A=\sum a_j^2$, $w_k=2\sum_{j=0}^{n-k}a_j a_{j+k}$ for positive k and $B=\sum_{k=1}^n|w_k|$. From the Toeplitz overlap matrix

$$
Q=\|\sum a_j v_j\|^2=A+\sum_{k=1}^n w_k\,\mathrm{Re}\langle\psi,X^k\psi\rangle .
$$

If $B>0$, choose k independently on each launch with probability $|w_k|/B$. Use a balanced two-arm comparison at that separation. Monitor its plus port when $w_k>0$ and minus port otherwise. The unconditional success probability is $z=1/2+(Q-A)/(2B)$. This uses a single count and a fixed randomization distribution. With training limit d, the more precise 29E inequality requires only

$$
\sqrt Q\le \sqrt{.128047}-d\,(2\|a\|_1-1-|a_0|).
$$

Use this to set a limit on z if the right side is positive. Choose coefficients in advance from $(G_{0:3,0:3}+\lambda I)c=G_{0:3,3}$ with the first three indices written as a half-open slice. The design values are $G_{ij}=\exp[-(i-j)^2/8]$. The validity of the resulting upper bound does not assume those actual overlaps. Of the [eight frozen choices](null-cost.csv), $\lambda=.01$ was cheapest at nominal bias, with $z=.280733$ and required upper limit .281625. Four choices fail to separate even at nominal values. Negative thresholds in the table denote impossible gates. This is a finite design comparison. A different allocation or simultaneous use of the unused output modes might improve it.

## 3. Confidence accounting

Each test is one independent fixed batch. Any click at the selected port in the declared gate scores one per herald regardless of other outcomes. Assume independent identically distributed trials including any randomized setting. For upper limits on power p, the maximum allowed count is set from the smallest unsafe observed rate $.90p_{\rm limit}-b$. Its lower binomial tail bounds false certification. Evaluate acceptance at the largest planned rate $.90p_{\rm design}+b$. For a lower limit reverse the tails and signs. Here b is an absolute net calibration allowance. If the two planning intervals touch there is no such assurance. [Code](null_cost.py) searches for sufficient integers using binomial quantiles and verifies the actual tails. It makes no monotonicity or minimality claim.

For the direct method choose $\rho\ge.17,d\le.01$ and require $q\le[.17(\sqrt{.128047}+.01)-.02]^2=.0018089893$ (use the exact expression). The direct primary thresholds and launches are in [the guide](null.md). The two-arm alternative requires at most 2,879,058 hits in 11,377,824 randomized trials instead of both direct batches. Each method uses the same separate training and held-out batches. With probability of false certification at most .003 for the three training limits and .002 for the optical check, plus .005 final size, the joint false-rejection probability is at most .01 by a union bound. Under the proposed alternative with the planning calibration rates and final true rate .30, all five preliminary gates and the last rejection together have probability at least $1-5(.005)-.02=.955$. A nonzero training rate close to its gate is outside that power promise. The choice between setups is made before data. Running both and choosing the better reading would require a new error allocation.

For the combined measurement, the design gap in hit probability is $.90(.0018089893-.0014385486)$ before bias. Half of this is about .0001667, the largest symmetric systematic allowance permitting separation. Attenuation, saturation, drift and missed modes are especially important here. One example of a demanding requirement is the absolute gain precision at z around .28. If gain error alone consumed the .00005 budget its magnitude could be at most .00018 in efficiency. Measuring that gain with heralds also costs trials. The rates in the table suppose independent instrument characterization, not a free inference of systematics from the same counts.

## 4. Checks

The [solver](null.py) propagates Gaussian waves of amplitude proportional to $\exp(-u^2)$ by Fourier translation in half steps, then acts with a linear phase plate. It propagates every splitter output, including the unmonitored ones, and repeats the exercise at 16 through 128 samples per unit. Check total power against the input after blocking and attenuation, each combined output against a separate Gram calculation and the lag design against balanced splitters. The [table](null-data.csv) retains each variant. A common .80 amplitude transmission preserves the ratio but fails the absolute m gate. A phase change .05 rad on tap two produces $q=.001786$ near the limit and .12 rad gives .003435 outside it.

[Random checks](null-random.csv) cover 360 small unitary pairs and scalar combiners. Exactly 180 bounds were below one. The [two broken controls](null-fail.csv) fail as predicted. The code checks the primary binomial tails by a separate probability-mass recurrence after rounding in the recorded CSV, with tolerance $10^{-9}$. This checks the numerical calculations under the specified model. The collection and gain assumptions need physical data.
