# 35F · Recoverable interference, distinguishability and exact messages

[Read the two instruments first](slice.md) · [Sources and protocol](slice-protocol.md)

## Partition of the light

Write $p=A/L\in(0,1)$, with $L$ the incident photon number. In order of accessible reference, accessible tap and unavailable beam, the single-particle columns on the zero and outer settings are

$$
 v_0=(\sqrt f,0,\sqrt{1-f}),\qquad
 v_j=(\sqrt{f(1-p)},\sqrt p\, e^{i\delta_j},\sqrt{(1-f)(1-p)}).
$$

Use symmetric $L$-fold products as in [35E](weak-proof.md). The three amplitudes have squared norm one and every photon has the same frequency. Let $q_0=f$ and $q=f+(1-f)p$. The number $m$ accessible has the binomial law $P_j(m)$ with $L$ trials and probability $q_j$, where $q_j=q$ for outer labels. Given $m$, the accessible wave is the normalized $m$-fold product of the first two coefficients. Different $m$ are paired with orthogonal states $|L-m\rangle$ outside. At endpoints with a zero conditional probability omit that term.

## Recombine the zero path and one outer path

Let the outer phase be zero by a fixed change of coordinates. The maximum visibility following a reader measurement and phase feedback is

$$
 V=\sum_m \sqrt{P_0(m)P_1(m)}
   =\left[\sqrt{fq}+(1-f)\sqrt{1-p}\right]^L .
$$

Indeed for each rank-one reader row and sector the modulus of the coherence contribution is the product of the two moduli of its amplitudes, with weights $\sqrt{P_0P_1}$. Summing and applying Cauchy–Schwarz over rows gives the upper bound, also a special case of [the known trace-norm result](slice-protocol.md). The two vectors $(\sqrt f,\sqrt{1-f})$ and $(\sqrt q,\sqrt{1-q})$ are unit vectors. Their dot product raised to the incident number is this same bound.

Mix the two accessible modes by the rows $(1,i)/\sqrt2,(1,-i)/\sqrt2$. Both input directions are real and normalized within the accessible space. Therefore both give the same 50/50 count law conditional on $m$. Each count outcome identifies its own $m$, so the only remaining difference is the relative phase. For counts $k_+,k_-$ correct by $-(k_+-k_-)\arg(\sqrt{f(1-p)}+i\sqrt p)$. This attains the bound including $f=0$, where only the zero-count branch contributes coherence. The unconditional plus fraction is $(1+V)/2$. Ignoring the records gives instead $[1+(1-p)^{L/2}]/2$ at every $f$. No later change is visible without sending the correction.

## Guess either of two outer phases

Choose phases differing by a third turn with equal priors. The accessible number laws coincide, so measuring $m$ first costs nothing. In each sector the squared overlap of the two normalized states is $[1-3r(1-r)]^m$ where $r=p/q$. This is the squared modulus of $1-r+r e^{2\pi i/3}$ raised to $m$. The Helstrom binary rule then gives

$$
 P_{\rm guess}=\frac12+\frac12\sum_m P_1(m)
 \sqrt{1-[1-3r(1-r)]^m}.
$$

It may need a general measurement within each sector. A third, independent phase reference supplies no information lost to tracing the third beam.

Put $R=fL$, the expected accessible number on the zero setting. For fixed $R$ let $L$ grow. In the visibility formula expand the bracket to first order in $1/L$ to obtain

$$
 V\longrightarrow e^{-(\sqrt{R+A}-\sqrt R)^2/2}.
$$

The guess formula tends to the same sum with Poisson mean $R+A$ and $r=A/(R+A)$ by the binomial limit and tightness. For $A>0$ finite $R$ gives a strictly smaller score than the full limit. For example, concavity of $\sqrt{1-x}$ bounds the limiting average radical by $\sqrt{1-\exp[-3AR/(R+A)]}$, strictly below $\sqrt{1-e^{-3A}}$.

If $R\to\infty$ with $L$, the coefficient inside the visibility power differs from one by half the squared distance between the two unit vectors. The difference of first components is bounded by $p/(2\sqrt f)$ and that of second components by $p$. Multiplying the squared distance by $L$ gives $O(A^2/R+A^2/L)$. Hence $V\to1$. In the guess formula $m/(Lq)\to1$ in probability by the binomial variance. Since $r\to0$ and $Lqr=A$, the overlap power tends to $e^{-3A}$ and bounded convergence gives the full limit. No finite fraction need be fixed, but an unbounded expected number of reference photons is needed for both optimal limits at fixed nonzero $A$.

## A rare sector forbids the perfect four-label service

For $f<1$ the component with $m=0$ has accessible vacuum and unavailable number $L$ on **every** path. Its vector of path amplitudes, before multiplying by the input path amplitudes, is

$$
 (1-f)^{L/2}(1,a,a,a),\qquad a=(1-p)^{L/2}\in(0,1).
$$

Refine any instrument into Kraus rows and resolve the inaccessible number as an *analysis* of the channel only. Every row touching accessible vacuum contributes the displayed vector times the same scalar at this unavailable number. Conclusive messages cannot have this component since it is nonzero on every path and probabilities of orthogonal components add. For every silent message that restores every input, all rows after the stated correction must be scalar on paths by [35A](silence-proof.md). The component has unequal moduli. Completeness prevents all rows from vanishing on vacuum. This proves impossibility even if the reader measures superpositions of different available numbers. Allowing filtering on the path and discarding failures would change the service.

On a balanced zero/outer superposition the same sector forces at least $(1-f)^L(1-a)^2/4$ probability of **silent and minus** over all attempts for a reader giving only error-free answers or phase instructions. This uses the reverse triangle inequality and the sum of squared reader overlaps with vacuum equal to one. Other sectors cannot subtract this probability. It is not the full visibility shortfall. At $f=1$ this obstruction disappears. The exact full Gram in [35E](weak-proof.md) has spoke $a$ and ring entry $(1-p+p e^{2\pi i/3})^L$. For the tested points the hypotheses of [35A](silence-proof.md) are checked directly. At $L=64,A=1$ it admits a common report rate .0837184 with exact restoration on all silent messages. At $A=.25$ even full access fails under classical feedback.

## Computation

[Code](slice.py) · [Formula grid](slice-data.csv) · [Direct three-mode propagation](slice-direct.csv) · [Full access](slice-full.csv) · [Limits](slice-asymptotic.csv) · [Curve](slice-curve.csv) · [Plot](slice_plot.py) · [Trial design](slice-test.csv)

The independent solver raises the three-mode creation operator repeatedly, recording the first two occupation numbers. It interferes the two accessible modes, applies each count-dependent phase and sums the probabilities. It separately diagonalizes the difference of the two outer density matrices in each number block. At $L=2,4,16,64$ the largest discrepancies must be below $10^{-9}$, including reversed phase by conjugation, both endpoints and .999 access. Larger grids truncate at binomial tail quantiles $10^{-14}$ and check normalization to $10^{-10}$. The exact-sector obstruction is tabulated logarithmically for tiny values. The ordinary column is blank for positive values below $10^{-300}$ to avoid confusing underflow with an exact zero. The limit sum truncates the Poisson upper tail at $10^{-14}$. No seed is used. For the trial design the one-sided Hoeffding error is at most $\exp[-n(\Delta/2-.01)^2]$ for $n$ binary scores per arm and the preregistered difference $\Delta$.
