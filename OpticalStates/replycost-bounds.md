# 39S · Two ways to rule out a cheaper receiver

[Reader](replycost.md) · [Decision and notation](replycost-proof.md) · [Search for the general bound](replycost-protocol.md) · [Quantization screen](replycost-grid.md) · [Results](replycost-bounds.csv)

## 1. All 32-message decisions from the normal reading

Take $S=10.62$. A lower bound for this reading also holds for any weaker Gaussian reading. Use a prior on $t_i=i/10$ for $-10\le i\le10$. From the negative end to zero the weights are proportional to
$$
513,0,21,1003,0,417,1065,128,805,898,301
$$
and reflect about zero. We need no assumption about the actual distribution of inputs. The worst risk is at least this average. By projection each fixed reply gives one scalar $c$ whose squared error times $K$ is a lower bound on its excess. Let each observation choose the best of 32 scalars freely.

**From continuous observations to a finite lower bound.** Drop the nonnegative tails outside $[-2,2]$. For the density $\rho_i$ at each possible input, $|\rho_i''|\le4S\sqrt{2S/\pi}<132$ for $S\le11$. Here $|(z^2-1)e^{-z^2/2}|\le1$. At the endpoints $j/k$ of each cell subtract $132/(8k^2)$ from the density. The linear interpolant of these lowered values is below the true curve. Round down in units of $10^{-18}$ and remove two extra units. The [code](replycost_dp.py) uses 50-digit Decimal arithmetic with correctly rounded exponential and square root, the [enclosed constant](afford-proof.md) for $\pi$, and $|j/k-t_i|\le3$. The exponent magnitude is at most 198, so even $10^{-42}$ absolute arithmetic error is covered by this allowance.

If either original rounded endpoint is nonpositive, set both endpoints to zero for this input on that cell. The code also lowers shared endpoints on neighboring cells by deleting the last positive value as distance increases. This follows from the checked monotone sequence of endpoint heights in absolute distance. All previously positive pairs can only decrease. Independently clipping a negative endpoint while keeping the other positive could invalidate the interpolant.

For fixed scalars the minimum weighted squared error at an observation is a concave, coordinatewise nondecreasing function of its vector of likelihoods. It is the minimum of linear functions with nonnegative coefficients. Thus we may use the chord of the two endpoint minima on every cell. Integrating the chords gives the trapezoidal weights. This allows decisions to change anywhere inside the cells.

**All possible scalars.** At each retained node collect the unnormalized mass $a$, first moment $b$ and second moment $c$ of the integer input $i$. For scalar report $r/10$ the unscaled cost is $c-2br+ar^2$. Order nodes by $b/a$. Each takes a nearest report to its mean, so an optimal partition into contiguous blocks exists. For block totals $A,B,C$ the best cost is $C-B^2/A$. Dynamic programming tries all possible last splits. The common denominator for the accumulated cost is $2k\cdot100\cdot10^{18}$ times the sum of prior weights. Truncation down after minimizing a row entry preserves a lower bound.

The fast version uses monotone optimal split positions. Merging adjacent blocks of masses $a_1,a_2$ costs $a_1a_2(\mu_1-\mu_2)^2/(a_1+a_2)$ above the separate costs. Extending the left block to the left can only raise this penalty. This proves the quadrangle inequality for interval cost by comparing the addition of the same right block. Adding a previous-row cost to each candidate split preserves it, even after previous rounding. Taking the smallest minimizing split gives monotonicity by comparing two crossed candidates. Candidate costs are compared by integer cross multiplication. [Small-grid exhaustive checks and refinement](replycost-dp.csv) accompany the calculation.

At $k=1000$ the mean squared error exceeds 0.02144825. Multiplication by $K>0.0046638$ gives excess above **0.0001000303**. Dropping the 32-word restriction gives only 0.02113581 as a lower estimate here. At $S=10.43$ even the unlimited version excludes success. The [39R residual method](effort-bounds.md) bounds $S_m(E)$ from above by less than 10.62 on every row marked normal. Thus those budgets fail for all Gaussian position decisions in the stated class.

## 2. Every measurement on the probes

Now allow any final measurement on the entire bank and its auxiliaries, even with unlimited reports. Keep the fixed interaction and no access to the outgoing field as in [39R §1](effort-proof.md). The cosine prior and Fisher information alone give $K/(4S_m(E)+\pi^2)$, too small at the energies of interest. Use finite separations instead.

**Compare with a pure family.** Let $T$ send each probe coordinate to its coupled field label. Let $v$ be the full-strength signal label and $P$ the vector of conserved momenta, with covariance $\Sigma$. Take a trial slope $g$ as in [the decision proof](replycost-proof.md) and its primitive $h$ vanishing at both endpoints. On the normalized sum of the lines put $w=\sqrt{m/A_0}\,D_-h$. Its squared action norm is $W=mV/A_0$. For each $t$ the probe output is simulated exactly by a coherent input of label $tw$ together with an initial translation of the probes generated by
$$
Z=2(P-\mathbb E P)^T T^*(v-w).
$$
Indeed displacing the field produces the corresponding translation through the interaction, and the remaining displacement disappears when the outgoing field is traced out. Centering changes only an overall phase. Purify the initial probes for this comparison. The same parameter-independent operations and final measurement on this larger family can reproduce any original decision.

For a real unit vector $u$ the combination $T\Sigma^{1/2}u$ is a field label whose weight has squared slope at most $E$ by [39R §2](effort-proof.md). Its projection onto the sum line has slope $a$ with zero integral. Hence
$$
|(T\Sigma^{1/2}u,v-w)|=\sqrt{m/A_0}\,|\langle a,p-Hg-c\rangle|
\le\sqrt{mE/A_0}\,\|p-Hg-c\|
$$
for any constant $c$. Taking the supremum gives
$$
\operatorname{Var} Z\le\frac m{A_0}\left(2M-2V-\lambda D+
\frac{\|p-Hg-c-\lambda g\|^2}{\lambda}\right)=R_0.
$$
This follows by expanding the last square with $\lambda=1/(4E)$. The [enclosures](effort_cert.py) include the residual between all knots. Upper bound $R_0$ by $R$ and round $W$ upward to $U$ by adding a separate, unused coherent mode of squared norm $U-W$. This enlargement can only aid the hypothetical receiver.

**Use the same witness for every momentum law.** For $i=0,\ldots,10$ take $t_i=(i-5)/5$ and prior probabilities proportional to the squares of
$$
v_i=(48,63,80,91,98,100,98,91,80,63,48)_i .
$$
Here $v_i$ are numerical weights. Let $G$ be the Gram matrix of comparison states weighted by $v_i/\sqrt{\sum v_j^2}$ and $L=\operatorname{diag}(t_i)$. The real part of the overlap at separation $\Delta$ is
$$
e^{-U\Delta^2/2}\,\mathbb E[\cos(\Delta Z)] .
$$
For a fixed real skew matrix $B$, the [39P §3 argument](pilot-proof.md) bounds the prior squared error below by
$$
\operatorname{Re}\operatorname{tr}(2B^T G L-B^T G B).
$$
It also works for complex $G$ since a Hermitian first moment is orthogonal to a skew matrix in the real inner product. The [witness](replycost-skew.csv) is stored in units $10^{-5}$. It was designed by a Sylvester solve for a different pure coherent experiment of strength 10.32. Only skew symmetry and the following inequalities matter.

At generator value $z$ put $x=\sin^2(z/10)$. Then $\cos(kz/5)=T_k(1-2x)$ for the Chebyshev polynomial of degree $k$. Replace each $e^{-Uk^2/50}$ by its degree-119 Taylor polynomial in the exponent, forming the degree-ten polynomial $P_*(x)$ in the trace expression. Bound the total error $\eta$ by summing the absolute trace weights times the next Taylor bound $(Uk^2/50)^{120}/120!$, since $|T_k|\le1$. This gives $\eta<10^{-20}$ in each case.

Let $d=-P_*'(0)/100$. The [rational checker](replycost_cert.py) verifies $d>0$ and nonnegative degree-ten Bernstein coefficients of
$$
P_*(x)-P_*(0)+100d(x+x^2/3+8x^3/45+4x^4/35).
$$
For power coefficients $a_k$, coefficient $j$ is $\sum_{k\le j}a_k\binom jk/\binom{10}k$. Positivity of the Bernstein basis proves the inequality on $[0,1]$. The parenthesis is at most $\arcsin^2\sqrt x$ by squaring the positive Taylor series, and $100\arcsin^2\sqrt x\le z^2$. Therefore the mean squared error is at least
$$
P_*(0)-dR-\eta .
$$
This step needs only a second moment, even for unbounded momentum. Each row marked quantum in the [certificate](replycost-bounds.csv) exceeds $10^{-4}$ after multiplying by the lower bound on $K$. The bound applies to all smaller budgets since it covers the entire class with mean added energy at most $E$. It does not establish that Gaussian pointers are best for this decision.
