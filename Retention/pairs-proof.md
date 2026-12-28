# 31S · Causality with two measured moments and a passive loss channel

[Read the example first](pairs.md) · [Prior work and frozen tests](pairs-protocol.md) · [Reproduction index](README.md)

## Question and answer

An initially empty linear, time-translation invariant device with one normalized input gives an analytic transfer column $f(z)=\sum_{j\ge0}f_j z^j$ to the accepted modes. Each factor of $z$ means a delay by one slot. Use energy-normalized modes, put $z=e^{i\theta}$ and denote uniform circle averages by brackets. Write

$$
p=\|f\|^2,\quad 0\le p\le1,\quad
m=\langle p\rangle,\quad u=|\langle zp\rangle|,\quad q=\|f_0\|^2.
$$

Passivity means contraction for arbitrary pulse trains. For physical attainability we also require a causal complementary column $\ell$ carrying $1-p$ and allow unmeasured ports. Parseval gives $m$ for a flash and $m+\mathrm{Re}(e^{i\phi}\langle zp\rangle)$ for the pair $(1+e^{i\phi}z)/\sqrt2$. Two opposite phase settings measure a projection, two quadrature settings recover the other one. Rotate origin in frequency to put the measured harmonic on the positive real axis. With only a fixed projection, its absolute value gives a conservative replacement for $u$ by the supporting inequality below. Random uncontrolled phase can wash out the constraint.

For $0<m<1$, feasibility requires $0\le u<\sin(\pi m)/\pi$. Throughout this range the sharp **supremum** of $q$ is

$$
Q(m,u)=\exp\langle\log p_*\rangle,\qquad
p_*=\frac{1}{\max(1,a-b\cos\theta)},\qquad
\langle p_*\rangle=m,\quad \langle p_*\cos\theta\rangle=u,\quad b\ge0 .
$$

With a complementary causal output the supremum is attained exactly when $u/m\le(1-m)/(1+m)$. Endpoints $m=0,1$ force $u=0$ and permit $q=m$. A common extra delay leaves all the total readings unchanged and permits $q=0$. No minimum-time selection principle was used.

## Proof

1. **Feasible moments.** Let $x=\cos\theta$ and $E=\{|\theta|\le\pi m\}$ on the principal period. The integrand $(1_E-p)(x-\cos(\pi m))$ is nonnegative. Integrating it gives the bound on $u$. Equality forces $p=1_E$ almost everywhere. Every nonzero component of a bounded analytic transfer has integrable log modulus on the circle. This follows by removing any zero at the origin and applying Jensen's inequality on increasing circles to the remaining bounded function, followed by Fatou's lemma for a constant minus its log modulus. Thus the proposed dark interval is impossible. For example, $(.50,.33)$ is outside the range even for arbitrary spectra.
2. **Projection.** For $q>0$ project $f$ onto the unit vector parallel to $f_0$. The scalar Jensen inequality gives $\log q\le\langle\log p\rangle$ since projection only decreases power. For a given positive bounded spectrum with integrable logarithm, the scalar outer factor realizes equality in the accepted port. See [31R](colors-proof.md). For $q=0$ the bound is automatic.
3. **Logarithmic maximum with a cap.** For every real $h$ and $0<t\le1$,
   $$
   \log t\le ht+g(h),\qquad
   g(h)=\begin{cases}-h&h\le1,\\-1-\log h&h>1.\end{cases}
   $$
   Indeed, maximize $\log t-ht$. Equality requires $t=1/\max(1,h)$. Use $h=a-bx$. After integration the bound is $am-bu+\langle g(h)\rangle$, attained by $p_*$ if the moments match. This also proves uniqueness of the optimizing power up to null sets and monotonicity of the bound with respect to an observed positive projection.
4. **Existence.** For fixed $b$, the mean of $p_*$ falls continuously from 1 to 0 as $a$ increases, strictly after the initial plateau. Choose the unique $a(b)$ giving $m$. With $w=1_{\{h>1\}}p_*^2$, differentiating at fixed mean gives $a'=\langle wx\rangle/\langle w\rangle$ and
   $$
   \frac{d}{db}\langle xp_*\rangle=\langle w(x-a')^2\rangle>0 .
   $$
   The kink has measure zero, including at first contact, and $w$ has positive support. At $b=0$, $a=1/m$ and $u=0$. As $b\to\infty$, $a/b$ is bounded since $1-b<a\le 1/m+b$. Along any convergent subsequence with limit $c$, the spectrum converges almost everywhere to $1_{\{x>c\}}$. Its fixed mass forces $c=\cos(\pi m)$. Dominated convergence gives the upper endpoint of $u$. This proves the stated parametrization and continuity at interior data.
5. **When the usual answer works.** Ignoring the cap gives the Burg spectrum $p_B=m(1-r^2)/|1-rz|^2$, $r=u/m$. Its moments follow by a geometric series, its inverse is affine in $x$ and its geometric mean is $m(1-r^2)$. Its maximum $m(1+r)/(1-r)$ yields the stated criterion. When feasible use $f=\sqrt{m(1-r^2)}/(1-rz)$ and factor the nonnegative degree-one polynomial $|1-rz|^2-m(1-r^2)$ as the squared modulus of the complementary numerator. This works at isolated contact too. The column can be completed to a unitary on the circle by reversing and conjugating both numerators with a relative minus sign for the second column and using the same denominator.
6. **Active cap.** Now $p_*=1$ on an open arc and $p_*<1$ on another. If the optimum is reached, strict pointwise equality forces this spectrum, so every component of $\ell$ vanishes on the first arc. The log argument in step 1 forces all of $\ell$ to vanish identically. This contradicts $m<1$. Dropping the complementary output requirement allows the scalar outer maximizer.
7. **Tightness with a physical complement.** For sufficiently large integer $n$, first solve the same problem at $u_n=u(1+1/n)$, still strictly feasible. Convolve the resulting spectrum with the unit-mass Fejér kernel of degree $n$. The multiplier on lag one is $n/(n+1)$, restoring **exactly** the original moments. Both $p_n$ and $1-p_n$ are strictly positive because the kernel is positive almost everywhere. The adjusted spectra converge uniformly to $p_*$ by continuity of the parameters. Convolution is a contraction and the Fejér means of a continuous function converge uniformly. Hence $\log p_n\to\log p_*$ uniformly as well. Factor both polynomials by Fejér–Riesz, choosing the outer accepted factor. The [finite unitary construction](early-proof.md) now gives ordinary passive devices with $q_n\to Q$. This also proves sufficiency of the feasibility conditions. Order eight in our example fails the adjusted-moment construction since $.3375>1/\pi$. This failure alone does not exclude other filters of that order.

## Finite measurements

Use the **fixed** phase axis of the test. Let $T_+,T_-$ be the two full pair transmissions. Then $m=(T_++T_-)/2$ and $\mathrm{Re}\langle zp\rangle=(T_+-T_-)/2$. Take $a=4.795,b=21.459$ for a supporting inequality, rounded at the designated $.50,.30$ example before sampling. Step 3 bounds log prompt with coefficients $-8.332$ on $T_+$ and $13.127$ on $T_-$. A gated accepted reading $S\le T_+$ and a gated **separate** rejected reading $D\le 1-T_-$ therefore suffice. Other exits, missed events or late energy remain in the denominator. In particular

$$
q\le H(S,D)=\min\{1,\ .231\exp[8.332(.8-S)+13.127(.8-D)]\}.
$$

For the constant, $g(a-b\cos\theta)$ decreases on $[0,\pi]$. An upper left sum with 8,192 intervals gives $\exp[.5a-.3b+\langle g\rangle]\le .230195$. [Code](pairs.py) encloses the cosines by half-angle bisection on an integer lattice of spacing $10^{-18}$, reflecting the second quadrant, with endpoints restricted to $[-1,1]$. An initial implementation allowed a rounded cosine above one, making a later square root invalid. The corrected interval bound uses the exact range. Decimal logs at 45 significant digits have rounding error below $10^{-40}$ per term here. Even 8,192 additions with partial sums below $3\times10^5$ and a final comparison fit inside the $10^{-20}$ safety margin. The [right and left sums](pairs-constant.csv) also give a check independent of the fitted optimizer.

**Experimental proposal.** Use single photons in a fixed input polarization, a calibrated adjacent time-bin superposition, empty device, passive stationary scattering and a common clock. In separate randomized trials monitor prompt acceptance after a flash, acceptance through a fixed deadline after the plus pair, and the isolated rejected port through the same deadline after the minus pair. Standard single-photon mechanics gives the squared norms above. Classical waves predict identical fractional energies. A binary counting test requires the single-photon assumptions. Use independent bypass and dark runs to bound false positives, gate leakage, source impurity, recovery, unequal amplitudes, phase changes and pulse mismatch in the predicted probabilities. Use sufficiently separated trials or a verified reset. Count from a launch trigger, never from later detections. Unregistered outcomes reduce the favorable rates. No inference about a detected photon follows from an absent click.

For one designated comparison take 8 million independent launches per setting, absolute systematic allowance .0002 per probability, and statistical allowance .0008. Require independent validation of those bounds. With hats denoting observed fractions, reject only if

$$
\hat q-.001> H(\max(0,\hat S-.001),\max(0,\hat D-.001)).
$$

By Hoeffding and a union bound, the probability of any statistical overrun is at most $6e^{-2(8\,000\,000)(.0008)^2}<.000215$. For an inconsistent alternative $(S,D,q)=(.799,.799,.31)$ with the claimed observation efficiency, even the unfavorable simultaneous deviations leave $.308>.246361$ ([design](pairs-design.csv)). This gives the same upper bound on the miss probability there. No such sensitivity is asserted with arbitrary unmeasured loss. A violation challenges the common passive causal model or calibration. Switching the apparatus between settings can produce it. It would not by itself refute quantum theory.

## Checks and limits

* [Analytic and fitted comparison](pairs-data.csv) gives $a=4.79478555,b=21.45928303,Q=.22990047371$ for the primary case. The unphysical Burg solution reaches power 2. Clipping it without restoring the moments gives $(.405640,.207769)$. Held-out limits are .12616936 and .64173565.
* Adaptive integration splits at the corner. A 65,536-cell midpoint check agrees within $10^{-6}$. [Independent grid optimization](pairs-grid.csv) directly varies all 24 to 192 cell powers under two equality constraints and box limits. Its 192-cell discrepancy at the primary point is $1.36\times10^{-5}$. This coarser approximation does not reach the finer integration tolerance. The distinction is discretization versus constraint error, which is below $10^{-9}$.
* [Finite filters](pairs-filters.csv) reconstruct coefficients from log spectra, then convolve actual input pulses and check both exits. [Integration refinement](pairs-refine.csv) preserves the failed $1.54\times10^{-9}$ moment error at order 64. At 524,288 nodes all initial moment errors are below $8.2\times10^{-11}$ before fixing the first two coefficients. Sampled power and pair identities agree to $2\times10^{-15}$. With a 16-slot gate the order-32 example gives $(.79967,.79932)$, while the order-1,024 example gives $(.79882,.79329)$. Longer filters can worsen the late tail.
* [Sampling](pairs-test.csv) is a separate binomial sensitivity calculation with seeds 3119001–2 and Bonferroni ranges for twelve generated counts. The limiting triple uses $Q$ and illustrative .799 favorable readings. It is not a claim that a finite device attains that triple. At 8 million trials the limiting example passes and the switched control fails. The smaller run is exploratory. No experimental data or fitted quantum parameters enter.

Reproduce with Python 3.12 from the repository root using the [index](README.md). Run `python3 -B Retention/pairs.py` and `python3 -B Retention/pairs_plot.py` with one BLAS thread. The next question is whether just the rejected light already measured by a fixed deadline yields a sharp limit with an attainable causal completion.
