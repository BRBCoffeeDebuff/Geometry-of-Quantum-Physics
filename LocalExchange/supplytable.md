# 65S · What an energy table and one interference reading can reveal

[Index](README.md) · [Prior work and test design](supplytable-protocol.md) · [Program](supplytable.py) · [Data](supplytable-data.csv) · [Search](supplytable-grid.csv) · [Mixtures](supplytable-check.csv) · [Trials](supplytable-trials.csv) · [Replay](README.md#replay)

Prepare the supply that will pay for two memory bits and a second little clock alongside it. How could we tell if the two were entangled? A wide supply can fool [a test designed for two levels](paidcopies.md). We can measure the distribution of their energies on some of the launches, then try to undo part of the writing on the others.

The table and **one interference reading** can suffice. A stronger surprise occurs with four supply levels. A familiar test called partial transposition looks for a negative eigenvalue. The state below passes it, yet the table forces every separable preparation to give contrast at most **.420101**. The proposed state gives **.432288**.

![A bound from the supply histogram, a sharper separable bound from the joint table, and the fixed interference signal each predicts.](supplytable.png)

A separable preparation may use shared randomness, including a common clock setting. The gap rules out even mixtures of that sort within the model. [Quesada and Sanpera](supplytable-protocol.md) already proved that this family of energy-conserving states can hide entanglement from partial transposition. The question here is how much we can certify when the apparatus can read only one sum of coherences. The sum and table do not establish positivity of the partial transpose of an unknown source. We check that property separately for the example.

## An instrument with two settings

Use the two-path writer in [65R](paidcopies.md), with writing phase zero. The supply level is $2+j$ for $j\ge0$ and the reference level is $r=0,1$, both in multiples of the assumed gap $\epsilon$. The first two levels below the input support are available to pay the bits. The incident path and this pair are independently prepared. No upper cutoff is assumed.

1. On randomly chosen launches read both initial energies. Estimate the joint table $P_{jr}$ including an overflow bin.
2. On separate launches let the writer act. Lose the spent supply and the second bit. In the subspace where the first bit and reference share one excitation, ordered $01,10$, right multiply the minus-path amplitudes by
$$
 V=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
   Leave the other sectors alone. Give the paths one of four equally spaced initial relative phases uniformly at random and score agreement with the prepared superposition after recovery as $+1$, disagreement as $-1$.

In the conventions of 65R the expected score is
$$
 C=.30+\sqrt{.28}\operatorname{Re}g,\qquad
 g=\sum_{j\ge0}g_j,\qquad g_j=\langle j+1,0|\rho|j,1\rangle .
$$
Here $\rho$ is indexed from the first occupied supply level. The outside sectors give .30 together. In the central sector the trace against $V$ subtracts the two off-diagonals, giving $2\sqrt{.175}(\sqrt{.625}-\sqrt{.025})\operatorname{Re}g$. This operation is fixed even on the controls. An optimized recovery has a different response.

## How much can the energy readings exclude?

For separable preparations and $p_j=\sum_r P_{jr}$,
$$
 2|g|\le \sum_{j\ge0}\sqrt{p_jp_{j+1}} .
$$
For a product, positivity bounds the adjacent supply elements by these square roots and the reference coherence by $1/2$. Apply the triangle inequality and Cauchy–Schwarz to the mixture at each edge. This is sharp given just $p$. Use supply amplitudes $\sqrt{p_j}$ and a balanced reference, then average over a common time origin. All the adjacent terms survive that average. The sums converge by Cauchy–Schwarz.

For the **joint** table, positivity and positivity after partial transposition of the reference respectively give
$$
 |g_j|\le\sqrt{P_{j1}P_{j+1,0}},\qquad
 |g_j|\le\sqrt{P_{j0}P_{j+1,1}} .
$$
These are two by two principal minors. The second bound holds for every separable state because transposing a local factor leaves it positive. With $A=P_{00}$, $B=P_{11}$ and $T=\Pr(j\ge2)$ this gives the useful test
$$
 |g|\le\sqrt{AB}+\sqrt{BT}+T/2. \tag{1}
$$
Use the second minor at $j=0$, the first at $j=1$ and the arithmetic mean bound at each remaining edge. The tail edges use disjoint cells. Thus undisclosed levels are charged to the test even when neither meter resolves them individually.

For the coherent pair $(|0,1\rangle+|1,0\rangle)/\sqrt2$ the right side is zero while $g=1/2$. Erasing its relative phase by averaging leaves the table fixed and makes $g=0$. Reading energies alone fails.

## A table for which the two minors are insufficient

Consider four occupied rows with skew $0\le\xi<1$,
$$
 P=\frac18\begin{pmatrix}
 1-\xi&1+\xi\\1-\xi&1+\xi\\1+\xi&1-\xi\\1+\xi&1-\xi
 \end{pmatrix}.
$$
Both local histograms are independent of $\xi$. Choose the smaller of the two caps at each edge as a real positive $g_j$, fill the diagonal with $P$ and set all other independent coherences to zero. Both matrices before and after partial transposition are direct sums of positive two by two blocks and end scalars. This constructs a legitimate state with
$$
 2g_{\rm PPT}=\frac{2\sqrt{1-\xi^2}+1-\xi}{4}.
$$
At $\xi=.60$ it gives $2g=.50$. The supply alone permits .75.

### Proof of the sharp separable ceiling

Let $u\in(0,1]$ solve $\xi=(1-u^2)/\sqrt{1+2u}$. The right side decreases continuously from 1 to 0. Define
$$
 r=\tfrac12\sqrt{\frac{u(2+u)}{1+2u}},\qquad
 b,c=\frac{r(1+u)}u\ \pm\ \tfrac12\sqrt{1+2/u},\qquad
 d=(r,b,c,r).
$$
Here $r$ is a weight. Write $D$ for the table with columns $d$ and its reverse. For **any** separable preparation on these four levels,
$$
 2|g|\le\sum_{jk}D_{jk}P_{jk}. \tag{2}
$$
For the displayed skew table the right side equals $r(1+u/2)$ and can be attained.

To prove (2), take a pure product. Write $a$ for the nonnegative moduli of the four supply amplitudes and $1-t,t$ for the reference probabilities. Put $h=\sqrt{t(1-t)}$. Twice the coherence magnitude is at most $2h\sum a_j a_{j+1}$. Subtract this from the weighted diagonal. The result is the quadratic form on $a$ with diagonal $(1-t)d+t\,\mathrm{reverse}(d)$ and adjacent entries $-h$. Eliminate the two outer entries $r>0$ by completing squares. The remaining matrix is
$$
 \begin{pmatrix}
 b(1-t)+ct-h^2/r&-h\\
 -h&c(1-t)+bt-h^2/r
 \end{pmatrix}.
$$
Its trace is at least $b+c-1/(2r)>0$. Its determinant is
$$
 bc+\big((b-c)^2-(b+c)/r-1\big)h^2+h^4/r^2
 =(r-h^2/r)^2
$$
since $bc=r^2$ and the coefficient in parentheses is $-2$. Thus the form is positive semidefinite for every product. Convexity extends the bound to arbitrary separable mixtures.

For equality put
$$
 w=\frac{1-\sqrt{1-u^2}}{2},\qquad
 t=\frac{1-\sqrt{(1-u^2)/(1+2u)}}{2}.
$$
Take positive amplitudes with supply probabilities $(w,w,1-w,1-w)/2$ and reference probabilities $(1-t,t)$. Mix equally with the preparation reversing both level orders, then average over a common time origin. This is separable. It has the desired table since $(1-2w)(1-2t)=\xi$. Also $h=r$, so
$$
 2g=r\big(1+\sqrt{w(1-w)}\big)=r(1+u/2)=\sum D_{jk}P_{jk}.
$$
The two constructions coincide in value at zero skew. At $\xi=.60$, $u$ lies between .42754124 and .42754125 and the separable limit is .4539388291. The contrast difference is .01218664. The sharp calculation uses the whole table even though the recovery reads no separate edge.

### A certificate with small fractions and an overflow allowance

Fix $(r,b,c)=(3/8,5/2,1/16)$ in (2). The same trace is positive. The determinant polynomial in $h^2$ has a global minimum of $510231/16777216>0$. The cost at skew .60 is $37/80=.4625$, still below .50. This simpler certificate survives finite precision without relying on a numerical minimum.

For arbitrary occupied levels apply (2) to the local projection onto the first four rows **without renormalizing**. For $T_4=\Pr(j\ge4)$ add
$$
 2\sqrt{P_{31}T_4}+T_4
$$
to the right side, using positivity for the boundary edge and the same tail argument as in (1). There is no selection of successful launches.

## Numerical and prospective checks

Run **python3 -B supplytable.py**, seed 65019. The program propagates a purification through the charged writer, checks every energy change and applies the fixed correction before evaluating the interference. It compares the circuit to the sum to $10^{-10}$ and the smallest partial-transpose eigenvalue to $-10^{-12}$. It tests 100 skews, 300 random separable mixtures and a three-row common-phase mixture attaining both edge caps. Separately, [a search over diagonal weights](supplytable-grid.csv) adds constraints from adverse product vectors on increasingly fine angle grids. The error goes from $-1.41\times10^{-4}$ at 41 points to $-1.80\times10^{-8}$ at 2,001. These slightly too optimistic limits show why a finite grid cannot certify positivity. The determinant and explicit mixture do that work.

**Registered two-level test.** Use 200,000 independent launches per setting. Add .013 to each frequency $A,B,T$ and subtract .013 from the score. Reject separability if $(\widehat C-.013-.30)/\sqrt{.28}$ exceeds (1) with the enlarged frequencies. Allow .003 adverse bias per quantity and .010 sampling error. The one-sided false rejection bound is $e^{-10}+3e^{-40}$ plus calibration risk by Hoeffding and a union bound. Even with doubled margins the ideal pair has inferred coherence at least .4508 against .065. The same risk bounds a miss under these assumptions. [Simulated data](supplytable-trials.csv) reject for the coherent pair, with lower estimate .47472 against .0325. The dephased pair, a common-origin product mixture and the four-level preparation all pass this coarse test.

**Prospective four-level design.** Use the rational weights above. On separate groups of eight million launches each estimate
$$
 Y=2(C-.30)/\sqrt{.28}-\sum D_{jk}P_{jk}.
$$
Give overflow weight zero in this sum. Require a further independent check with zero overflow in 20 million launches. Under perfect overflow classification the chance of passing that guard with $T_4>10^{-6}$ is below $e^{-20}$. Otherwise the tail allowance is at most .002001. Given total bias at most .003 in $Y$, reject separability only if the guard passes and $\widehat Y>.018$. The two sample ranges have lengths $4/\sqrt{.28}$ and $2.5$. The remaining sampling risk is at most
$$
 \exp\left[-\frac{2(8\,000\,000)(.018-.003-.002001)^2}{16/.28+6.25}\right]<e^{-42}.
$$
At the target $Y=.0375$ the probability of missing the score threshold is below $e^{-68}$ with the same bias allowance. The guard can separately defeat the experiment. These are design numbers derived after the search. No such experiment was run.

Keep every trigger. Score invalid interference trials zero, count ambiguous energies against each applicable upper bound in (1), and treat unresolved energies as overflow for the guard. For the signed statistic use zero diagonal weight for invalid readings and include classification errors in the bias budget. Independently check the lower supply edge, writer, loss, reset, timing, reference phase, energy resolution, stationarity between settings and leakage of either missing system. Incorrectly classifying a high excitation as a low one invalidates the guard unless bounded independently. Excess bias makes the comparison inconclusive.

Ordinary quantum mechanics predicts the entire response. Classical amplitudes on the same joint modes give the same normalized intensities. Interpreting a violation as entanglement uses the specified tensor factors and trusted measurement dynamics. The assumed spacing and the rule producing one outcome are still inputs. Can we check the inferred relation without relying on the two-bit writer?
