# 89K · Split a sum twice

[Index](README.md) · [Prior work and test design](resplit-protocol.md) · [Program](resplit.py) · [Data](resplit-data.csv) · [Spectra](resplit-spectrum.csv) · [Integration](resplit-integrals.csv) · [Trials](resplit-trials.csv) · [Controls](resplit-controls.csv) · [Budget](resplit-budget.csv) · [Replay](README.md#replay)

Take two devices, each with a row of evenly spaced tones. Set one to tone 2 and the other to tone 6. Compare the total measured energy with tones 3 and 5. Both pairs add to 8. Does the energy also stay the same?

That one comparison tests only one pair of changes. Now pick the first two tones independently at random. Keep their sum and draw **a fresh split** at random from every allowed way to make that sum. Do this many times. If the energies always balance, both devices must have a straight energy scale with the same slope. There is no need to assume that higher tones cost more. The test even tells us how far from straight the scales could be if the energy balance is imperfect.

![Changing the split reveals common curvature and unequal slopes. A complete 17-tone calculation leaves three directions invisible.](resplit.png)

**A catch worth trying.** Merely exchange the two settings. Any two devices with the same response, even a wild zigzag, now pass perfectly. Keeping the total fixed is only half of the experimental design. Access to genuinely different redistributions matters.

## A quantitative answer

Use equal angular-frequency widths $L>0$ and write the normalized settings as $x,y\in[0,1]$. Offsets of the bands can differ. Use either uniform length measure, or uniform counting probability on $d\ge3$ equally spaced settings including the endpoints. Responses $e,f$ are real square integrable energies in the same units, measured independently of how frequency was assigned.

Draw independent uniform $X,Y$. Given $S=X+Y$, draw an independent copy $(X',Y')$ conditional on $S$. Equivalently $X'$ is uniform between $\max(0,S-1)$ and $\min(1,S)$ with the same grid restriction if applicable, and $Y'=S-X'$. Totals occur with the triangular law induced by the first draw. Define

$$
M=\mathbb E\big(e(X)+f(Y)-e(X')-f(Y')\big)^2,
$$

$$
R=\min_{a,b,c}\left(\|e-a-cx\|_2^2+\|f-b-cx\|_2^2\right).
$$

Here $R$ denotes the sum of two residual mean squares, unrelated to the earlier hidden minimum. Both $M$ and $R$ have dimensions of energy squared. The fitted slope per angular frequency is $c/L$, in units of action.

**Sharp bound on both grids and bands**

$$
\boxed{\quad \tfrac43 R\ \le\ M\ \le\ 2R \quad}
$$

Equivalently the root mean square error **per device**, averaging both, is between $\sqrt{M}/2$ and $\sqrt{3/8}\sqrt{M}$. A common quadratic bend is hardest to detect. Equal and opposite slope errors are easiest. Perfect agreement forces a common affine law at every grid point or almost everywhere on the continuous bands. On a continuous band, changing a function at a single frequency is invisible to this test. No pointwise guarantee follows without more information.

For example, give each response a deviation of root mean square 0.01 in a fixed energy unit. The same pure quadratic bend on each device gives root mean square imbalance 0.01633. Opposite pure slope errors give 0.02000. A common slope change of any size gives zero. The zero of each device is also invisible. The test cannot determine the value or even the sign of the slope.

## Proof

Remove each response's mean and continue to call the centered functions $e,f$. Write $Cu(s)=\mathbb E[u(X)\mid S=s]$ and $K=C^*C$. Exchange symmetry gives the same conditional mean operator for either setting. The difference of two conditionally independent copies has twice the conditional variance. Independence of the initial choices then gives

$$
M=2\left(\|e\|^2+\|f\|^2-\langle e+f,K(e+f)\rangle\right).
$$

In the orthogonal coordinates $g=(e+f)/\sqrt2$ and $h=(e-f)/\sqrt2$, this becomes

$$
M=2\|h\|^2+2\langle g,(I-2K)g\rangle .
$$

The common affine fit removes only the component of $g$ along $x-1/2$ after centering. All of $h$ contributes to $R$. It remains to identify the next mode of $K$.

### Continuous band

For centered $u$, let $F(x)=\int_0^x u(t)\,dt$. Given $X=x$, the sum is uniform on $[x,x+1]$, so

$$
(Ku)(x)=\int_x^1 \frac{F(s)}s\,ds-\int_0^x\frac{F(t)}{1-t}\,dt,\qquad
x(1-x)(Ku)'(x)=-F(x).
$$

Thus on centered polynomials $K$ inverts $Av=-(x(1-x)v')'$ with vanishing endpoint flux. The constant is fixed by the zero mean. $A$ is symmetric by integration by parts, preserves degrees and multiplies the leading term of degree $n$ by $n(n+1)$. Orthogonalizing the monomials therefore gives eigenfunctions, the shifted Legendre polynomials. Equivalently $KAv=v$ for centered polynomials by the displayed derivative. Polynomial density and boundedness of conditional expectation give the full decomposition on $L^2$.

There is a familiar statistical interpretation. $\|Cu\|^2=\int_0^1 F^2/[x(1-x)]\,dx$ for centered $u$. The map from $u$ to $F/\sqrt{x(1-x)}$ has the same squared norm. Composing this last map with its adjoint in the opposite order gives the normalized Brownian bridge covariance with numerator $\min(x,y)-xy$. This recovers the [known Anderson–Darling spectrum](resplit-protocol.md) by a second route.

### Discrete grid

Index the sites by $0,\ldots,d-1$. Use $F_i=\sum_{j=0}^{i-1}u_j$ with $F_0=F_d=0$. Increasing the first index from $i-1$ to $i$ removes the conditional average at total $i-1$ and adds that at $i+d-1$. Their difference divided by $d$ gives

$$
(Ku)_i-(Ku)_{i-1}=-\frac{F_i}{i(d-i)},\qquad 1\le i<d.
$$

With $w_i=i(d-i)$, the inverse on centered arrays is
$(Av)_i=w_i(v_i-v_{i-1})-w_{i+1}(v_{i+1}-v_i)$, omitting zero boundary terms. This is symmetric by summation by parts. On $i^n$, the leading degree $n+1$ terms cancel and the coefficient at $i^n$ is $2n+n(n-1)=n(n+1)$. Polynomials through degree $d-1$ span all arrays. The resulting orthogonal modes are the uniform Hahn polynomials.

### Combining the modes

In either case $K1=1$, and the nonconstant eigenvalues are $1/[n(n+1)]$ starting at $n=1$, ending at $d-1$ for the grid. The linear mode cancels. Every other common component contributes $2-4/[n(n+1)]$ times its squared norm, between $4/3$ and $2$. All difference components have coefficient $2$. This proves both sharp constants and the equality examples.

For a single repeated family $e=f$, let $r$ be its own squared error from a line. The result becomes $8r/3\le M\le4r$. On a finite grid the sharp upper coefficient improves to $4-8/[d(d-1)]$. With only two sites, a single family has no curvature to test. Two families can still disagree in slope.

## What the instrument would actually measure

One implementation programs both input settings, then both output settings, using independent preparations and measuring energy by calorimetry or work relative to a reproducible reference. Record the four readings and their signed difference $D$ in joules. This tests a relation between calibrated responses. It does **not** prove that a device can convert between those pairs autonomously. For that stronger reading, require actual equal-total transitions with the indicated conditional probabilities, verified independently by frequency records. Count misses and failed requests. Include supply and reset work, recoil, sidebands and losses. The effect of a frequency mismatch cannot be bounded from its small numerical size alone for arbitrary responses. Use resolved reproducible modes or supply a separate bound on the energy error. Follow [the two-measurement controls](delaywork.md) if the incoming state has coherence between labels.

The short conventional calculation is $D=\hbar L(X+Y-X'-Y')=0$ for one excitation in each family, with offsets canceled. Two classical harmonic preparations of common action give the same cancellation. A pair of linear responses with different physical slopes $A,B$ gives $D=L(A-B)(X-X')$. On the continuous band $\mathbb E(X-X')^2=1/12$, by conditioning on the sum. This test is sensitive to their difference. Quantum mechanics by itself does not guarantee access to every split.

* **Noise.** Squaring one noisy imbalance overstates the effect. Repeat the same settings with two independent unbiased meters or preparations, conditional on the four labels. The product $D_1D_2$ has conditional mean equal to the squared true response difference. Shared noise adds its conditional covariance. For stochastic emitted energies this procedure tests mean responses. It cannot exclude shot-to-shot variation. A single-shot energy balance requires a joint record and an independently calibrated noise model.
* **One prospective test.** Choose one energy unit in advance. Require independent groups of readings, $|D_j|\le0.10$ in that unit without clipping, and a calibrated bound 0.00002 on absolute systematic error in the **mean product**. Check using independently prepared equal settings, known nonzero offsets and meter reversals, including common noise and setting errors. For sampling precision $t=0.0001$, the two-sided 95% Hoeffding requirement is $\lceil 2(0.10)^4\log(40)/t^2\rceil=73,778$ groups. Reject the common affine mean response if the mean product exceeds 0.00012. The quadratic example gives 0.000267 before bias, above threshold even after subtracting the stated bias and sampling allowances. For a mean product near zero, an upper limit 0.00012 bounds root mean square error per device by 0.00671. This is a single preselected contrast. Other settings in the tables are numerical checks. Recalculate for multiple tests or larger ranges. If the meter budget fails, this decision rule does not apply.
* **Missing access.** With swap-only output $D$ is the difference between $e-f$ at two settings. Every common response is invisible. Even perfect full redistribution on a grid misses $0.05\sin(2\pi(d-1)x)$ between its points. Accurate data on one total or a selected subset cannot be silently extended to the whole band.

## Reproduction and verdict

Run **python3 -B LocalExchange/resplit.py** in the [pinned environment](README.md#replay), NumPy seed 89011.

* The code enumerates each ordered input and output pair with its sampling weight. The squared difference matrix on $2d$ free energies has exactly three zero directions at $d=3,5,17,65$ and the held-out $38$. Maximum error over its full spectrum was below $1.9\times10^{-14}$ against $10^{-10}$ allowed. The swap-only null space grows to $d+1$.
* Separate integration over the total and both split positions uses orders 12, 24, 48 and 96 with a direct least-squares fit. Order 12 understates the oscillating case by about 6.6%. Orders 48 and 96 agree within $10^{-9}$. Independent continuous draws at 4,096, 65,536 and 524,288 settings pass five sampling standard errors with a $10^{-15}$ absolute allowance for a numerical zero. The final bend estimates are 0.000342 with one squared noisy reading, 0.000267 with independent repeats and 0.000304 with shared noise. The grid eigenvalues, quadrature and sampling errors are distinct checks.

**Conditional proof and simulated checks.** The exact linearity principle and the polynomial spectra are established mathematics. The useful step is their connection to a pair of measurable balances with sharp error constants unchanged by grid size. Compared with [89J](twoshifts.md), ordering and two fixed prices disappear. We pay with broad access to exchanges and obtain a mean-square guarantee. A shared coefficient of frequency is still compatible with a continuous classical action of arbitrary size. [71O](twoledgers.md) explains why a hidden shared scale or selective transfer also matters. The physical question is now whether ordinary dynamics can achieve enough mixing without a controller choosing the second pair.
