# 82X · The best weights count the mistakes

[Index](README.md) · [Prior work and test design](weightspectrum-protocol.md) · [Program](weightspectrum.py) · [Data](weightspectrum-data.csv) · [Weights](weightspectrum-weights.csv) · [Meters](weightspectrum-meters.csv) · [Convexity](weightspectrum-convex.csv) · [Precision](weightspectrum-precision.csv) · [Curve](weightspectrum-curve.csv) · [Probabilities](weightspectrum-probabilities.csv) · [Trials](weightspectrum-trials.csv) · [Replay](README.md#replay)

A detector must name one possible preparation it believes can be ruled out. It makes a mistake if it names the one actually used. The harder cases in our [two-level receiver](twokept.md) were asymmetric. Guessing the best measurement from symmetry alone was losing information.

There is a short general answer for **any finite set of pure inputs**. Attach one adjustable weight to each input. Stretch each input column by the square root of its weight, then measure the principal axis lengths of the resulting matrix. If the longest can be made no longer than the others combined, the detector can avoid mistakes altogether. Otherwise minimize that excess length and square it. The result is the smallest possible error probability.

The weights have a meaning of their own. In the positive-error case they tell us **how the mistakes divide among the preparations**. In our worked example, the first candidate arrives 37.59% of the time but accounts for only 23.48% of the mistakes at the optimum.

![The spectral objective and the actual error of a trial meter meet at the best weight. The best weights equal the shares of error, which differ from the probabilities of the inputs.](weightspectrum.png)

## A worked optical example

Use [82W](twokept.md) with half a mean signal photon, reference mean 64, and deliberately prepare 25 photons in each portion across the two rails. Within each portion keep the binomial amplitudes of a pulse with signal power fraction $1/129$. Use the smaller-root early operation and cyclically relabel according to its flag, keeping every launch. The effective priors on this branch, the best weights and the conditional error probabilities are

| Label | Effective prior | Best weight | Error given label |
|---|---:|---:|---:|
| 0 | 0.375947 | 0.234794 | 0.001583 |
| 1 | 0.312026 | 0.382603 | 0.003107 |
| 2 | 0.312026 | 0.382603 | 0.003107 |

Multiplying the first and third numerical columns and summing gives **0.00253394**. The joint three-level optimum for that count is 0.00251073. The old weighted meter costs 0.00337279 and removing its weighting costs 0.04654379. The new result agrees with the earlier independent rotation search and proves optimality for the last apparatus given that initial operation. It does not optimize the first operation.

## Statement

Take pure unit vectors $\psi_i$ with priors $\pi_i$. Let $x_i=\sqrt{\pi_i}\psi_i$ and $A_i=x_ix_i^\dagger$. The more general convention of arbitrary columns gives an unnormalized cost. Work on their finite span. Given a positive operator valued measure $P_i$ summing to identity, label $i$ means **exclude** $i$. No inconclusive report is permitted. An unused label may have zero effect.

For a positive semidefinite matrix $M$, write $\lambda_1\ge\lambda_2\ge\ldots$ for its eigenvalues and define
$$
 f(M)=\left(\sqrt{\lambda_1}-\sum_{j>1}\sqrt{\lambda_j}\right)_+^2,
 \qquad a_+=\max(a,0).
$$
Then
$$
 \boxed{\displaystyle
 E=\min_{\{P_i\}}\sum_i \mathrm{tr}(A_iP_i)
   =\min_{\substack{p_i\ge0\\\sum_i p_i=1}}
       f\left(\sum_i p_i A_i\right).}
$$
The second optimization is convex. The variables $p_i$ are additional weights. Priors are already in $x_i$. Eigenvalue square roots are exactly the singular values of the matrix with columns $\sqrt{p_i}x_i$. Zero columns are allowed and make $E=0$ by always excluding an absent label. Set $f(0)=0$.

For equally likely pure group orbits the minimizer can be taken uniform by averaging over the group. This recovers the [known result of Diebra et al., Eq. (5)](weightspectrum-protocol.md). For general lists it gives a necessary and sufficient **scaled** version of the [Johnston, Russo and Sikora spectral criterion](weightspectrum-protocol.md). Their unscaled test is already sufficient and is exact for circulant Grams. The result here uses the standard exclusion dual and the purity assumption. The [search record](weightspectrum-protocol.md) does not establish priority.

## Proof

### A useful matrix inequality

For any invertible Hermitian $H$ with exactly one positive eigenvalue and $T=\mathrm{tr}H>0$,
$$
 T\,\mathrm{tr}(H^{-1}M)\ \le\ f(M).
 \tag{1}
$$
In the eigenbasis of $H$ let the diagonal of $M$ be $a_j$. Write the eigenvalues of $H$ as $T+\sum_{j>1}b_j$ and $-b_j$, $b_j>0$. Put $u=\mathrm{tr}(H^{-1}M)$. If $u\le0$ the claim follows at once. Otherwise
$$
 \sqrt{a_1}
 =\sqrt{\left(T+\sum b_j\right)\left(u+\sum a_j/b_j\right)}
 \ \ge\ \sqrt{Tu}+\sum_{j>1}\sqrt{a_j}.
$$
Here and below the sums involving $b_j$ start at 2. The inequality is Cauchy–Schwarz. The gap $2\sqrt{a_1}-\sum_j\sqrt{a_j}$ cannot exceed the corresponding gap for the ordered eigenvalues of $M$. Indeed $a_1\le\lambda_1$, and $\sum\sqrt{a_j}\ge\sum\sqrt{\lambda_j}$ by concavity, since each diagonal is an average of eigenvalues with doubly stochastic squared overlaps.

When $M$ is positive definite and $f(M)>0$, put $S$ equal to its Hermitian square root taking the positive root on the largest eigenvalue and the **negative** roots elsewhere. Taking $H=S$ gives equality in (1). If $f(M)=0$, the constant zero is exact instead. For singular $M$ with positive cost, take the same signed roots on its support and small negative values tending to zero on its kernel. Thus $f$ is the supremum of the zero function and the linear functions on the left of (1). This proves convexity and also gives a geometric description of its supporting planes.

### Why every weight gives an upper bound on the minimum error

Use the [standard exclusion dual, Eq. (4)](https://arxiv.org/pdf/1306.4683#page=3),
$$
 E=\max_{H=H^\dagger}\{\mathrm{tr}H:H\preceq A_i\ \text{for every }i\}.
$$
Strict feasibility on both sides gives equality and attainment. If $E=0$ the upper bound is trivial. Otherwise an optimal $H$ has exactly one positive eigenvalue since every $A_i$ has rank one. It is invertible on the span. Indeed, a kernel vector with nonzero overlap with $x_i$ could be added to a positive eigenvector to cancel its overlap with $x_i$, giving a positive expectation of $H$ on a vector orthogonal to $x_i$. Hence every kernel vector would be orthogonal to the span.

For invertible $H$ with one positive eigenvalue,
$$
 H\preceq xx^\dagger\quad\Longleftrightarrow\quad x^\dagger H^{-1}x\ge1 .
 \tag{2}
$$
In the positive and negative split write $H=\mathrm{diag}(h,-B)$, $B>0$, $x=(v,y)$. The Schur complement of $B+yy^\dagger$ in $xx^\dagger-H$ is $|v|^2/(1+y^\dagger B^{-1}y)-h$. Its nonnegativity gives exactly (2), also immediate in dimension one.

Consequently $\mathrm{tr}(H^{-1}M)\ge1$ for every allowed mixture $M$. Equation (1) gives $E\le f(M)$. In particular a zero spectral value already proves perfect exclusion.

### Why the best weight attains equality

By compactness there is a minimizing $M$. Suppose $f(M)=d^2>0$, writing $d$ for the positive root gap. This $M$ must be positive definite **on the input span**. Otherwise take a positive definite mixture $M_0$ there. In $(1-t)M+tM_0$ each formerly zero eigenvalue grows at least as $t\lambda_{\min}(M_0)$. The square roots of the initially positive eigenvalues change by at most $O(t)$, whereas a new root subtracts order $\sqrt t$ from the positive gap. This contradicts minimality.

The largest eigenvalue is simple. With $S$ as above, $\mathrm{tr}S=d$ and the directional derivative of $f$ in direction $L$ is $d\,\mathrm{tr}(S^{-1}L)$. This follows by differentiating $2\sqrt{\lambda_1}-\mathrm{tr}\sqrt M$ and squaring the gap. Degeneracies among the lower eigenvalues do not affect the trace derivative. Moving toward any vertex $A_i$ must have nonnegative derivative, so
$$
 x_i^\dagger S^{-1}x_i\ge d,
 \qquad\text{with equality whenever }p_i>0.
$$
The equality follows because the weighted mean is $d$. Now $H=dS$ is feasible by (2) and has trace $d^2$. This proves the opposite inequality. An actual optimal measurement on the span is
$$
 P_i=p_i S^{-1} A_i S^{-1}.
$$
Its sum is identity since $S^2=M$. Each error contribution is $\mathrm{tr}(A_iP_i)=p_i d^2$. That proves the interpretation of the weights.

The interpretation works in reverse as well. If $E>0$ and $P_i$ is any optimum, complementary slackness gives $H P_i=A_iP_i$ for each $i$. Thus the optimal dual is fixed by $H=\sum A_i P_i$, and
$$
 H^2=\sum_i A_iP_iA_i=\sum_i\mathrm{tr}(A_iP_i) A_i .
$$
So $M=H^2/E$ is the same for all minimizing weight lists, and the error shares of every optimal detector give such a list. The weights may be nonunique with redundant inputs. The inverse formula is only needed at positive cost. At zero cost one can solve the ordinary zero-error feasibility problem on the original span.

## When the simple picture can mislead

* For uniform priors on the real qubit vectors $(1,0)$ and $(\sqrt{0.1},\pm\sqrt{0.9})$, uniform weights give a positive spectral value 0.006735. But weights $(4/9,5/18,5/18)$ make $M=I/6$. Perfect exclusion follows, even though no pair is orthogonal. This is a failure of necessity for the uniform test.
* Maximizing the gap by putting all weight on one column gives a spurious positive value even for orthogonal inputs. For three identical vectors the correct minimum simply picks the least likely label.
* Purity matters. Two identical maximally mixed qubit inputs with priors one half give $A_1=A_2=I/4$. The spectral prescription would predict zero while any measurement has error one half. The one-positive-eigenvalue argument fails.
* This spectrum concerns mathematical coordinates of a weighted preparation matrix. It describes neither physical dimensions of a light pulse nor an additional path in spacetime.

## From the proof back to the apparatus

Take $V$ to be the columns on one branch including the priors and $G=V^\dagger V$. In 82W, $G=C(g,W)/3$. Conjugation followed by exchanging the last two labels leaves this Gram fixed. Because $f$ is spectral and convex, averaging a minimizing weight with the exchanged one gives another minimizer. Thus only $p=(u,(1-u)/2,(1-u)/2)$ need be searched. The new weights and the early flag weights $W$ are different quantities.

For $D=\mathrm{diag}\sqrt{p_i}$, $DGD$ and $M=VD^2V^\dagger$ have the same nonzero eigenvalues. When $E>0$, on full column rank the optimal reading has amplitude matrix $X$ equal to the signed root of $DGD$ times $D^{-1}$ on the right. This follows from $X=DV^\dagger S^{-1}V$ and the singular value decomposition of $VD$. Its diagonal entries are $d\sqrt{p_i}$. A guessed set of weights can give a spectral upper bound close to the optimum while the meter obtained by substituting those weights is poor. Read both curves on the left plot. Only at optimal weights is equality guaranteed.

## Independent checks and an instrument diagnostic

Run `python3 LocalExchange/weightspectrum.py` in the [recorded environment](README.md#replay) with seed 82024. One program minimizes $f$ on the probability simplex and refines the stationarity equations on the active entries. The independent solver works on a Hermitian matrix directly. It follows a log-determinant barrier for the original dual inequalities. The feasible dual trace gives a lower bound. Normalizing the inverse slack matrices by congruence with the inverse square root of their sum gives a complete positive meter and an upper bound. Neither the weights nor the spectrum formula drive this solver.

Across [52 cases](weightspectrum-data.csv) the numerical brackets have widths below $9\times10^{-9}$, with the spectral values within that distance of the endpoints. These are floating-point checks, without interval certification. They include unequal and repeated columns, rank deficiency, random complex lists up to six labels, nearly parallel inputs, and both roots on ten asymmetric receiver branches. The [39 positive-cost meter reconstructions](weightspectrum-meters.csv) check completeness, error shares and dual feasibility. The optical branch generator searches the early positive boundary by eigenvalue bisection and forms actual product columns. The binary cases use the conventional two-state formula as a further check. [80,000 convexity trials](weightspectrum-convex.csv) found no violation above $10^{-9}$.

One boundary failure was severe. For a zero prior, numerical minimization stopped at a spectral value $6.87\times10^{-8}$. Applying the positive-cost inverse formula there would give a meter with error 0.232. [Both calculations](weightspectrum-precision.csv) are retained. The absent preparation is excluded directly. This is why a near-zero search objective does not on its own validate the instrument.

For the worked example prepare the two fixed-count blocks in advance. Keep every flag and undo its label rotation in the report. Do not extract these cases from a random laser run. A final measurement using uniform search weights predicts 0.046544 error. Reject the optimized implementation if the observed rate is at least 0.024539 in 4,764 independent trials, counting absent results as errors. The midpoint before rounding is in the [trial table](weightspectrum-trials.csv). The one-sided Hoeffding size and miss bounds are below 1% with absolute rate uncertainty 0.000020, and the table includes binomial risks and 30,000 simulated runs per case. Independently verify number preparation, the input and flag distribution, memory and label routing. This tests the specific final apparatus, without certifying its optimality against all alternatives.

**Assessment.** The familiar semidefinite optimization is more general. For pure inputs the new reduction needs only $n-1$ real weights for $n$ labels and a spectral calculation at each step. The asymmetric optical branches need one weight. This is an explanatory simplification within quantum mechanics. The next calculation is the complete pulse average with both bounds checked at each relevant ending.
