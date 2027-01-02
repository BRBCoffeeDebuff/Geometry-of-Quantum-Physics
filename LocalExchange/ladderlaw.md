# 83K · How many probes certify a count law?

[Index](README.md) · [Prior work and test design](ladderlaw-protocol.md) · [Program](ladderlaw.py) · [Data](ladderlaw-data.csv) · [Numerics](ladderlaw-check.csv) · [Linear programs](ladderlaw-lp.csv) · [Laws](ladderlaw-laws.csv) · [Trials](ladderlaw-trials.csv) · [Replay](README.md#replay)

**Even perfect measurements on a few input levels leave room for different count laws.** Suppose a device reverses the angle of the mean signal. Give it vacuum, then one photon, and confirm the smallest possible average responses, one and two photons. If two photons in give at most six out on average, the probability of one photon out on an empty launch can still be as high as $5/7$. The familiar thermal law gives $1/4$.

There is a more surprising case. Suppose the average on two photons is also as small as allowed, namely three. A calculation that only matches the measured moments gives a maximum single-photon probability of $1/2$. **No device obeying the same mean-field rule on every input can attain it.** It can get arbitrarily close using very rare large bursts. A model that stops at the largest count seen in an experiment can miss this.

![The bound on the whole count distribution improves slowly with the number of exact probes. Artificially capping allowed counts suppresses the largest single-photon probability.](ladderlaw.png)

We can still bound every possible counting question at once. The price in ideal calibration is high. The bound below drops under one percentage point with 63 exact levels and an upper bound on the next. This is a sufficient condition, without an optimality claim. It motivates looking for a single experiment involving many levels at once.

## The link between a probe and a moment

Use [83J](secondprobe.md). Write $V|n\rangle=\psi_n$ for the output including hidden systems on an input of exactly $n$ photons, $b$ for the selected output mode's annihilator, $H_n=\|b\psi_n\|^2$ and $p_k$ for the probability of $k$ photons in this mode on vacuum input. A full mean conjugator has $\langle\psi_{n+1},b\psi_n\rangle=\sqrt{n+1}$, implying $H_n\ge n+1$. Equality makes the two vectors parallel. If the first $m$ means are minimal beginning at $n=0$, then
$$
 \psi_j=b^j\psi_0/\sqrt{j!},\quad
 M_j=\sum_{k\ge j}\binom{k}{j}p_k=1 \quad(0\le j\le m),\qquad
 M_{m+1}=H_m/(m+1).
 \tag{1}
$$
The first identity ends at $j=m$. The norm of $b\psi_m$ gives the last formula. Thus a measured cap at the next level directly bounds a moment of the blocked-input distribution. Equation (1) uses only the stated transitions and means. The all-input requirement matters for the converse.

### When does a moment example describe a device?

Here is a useful sufficient condition. Let a candidate law have $M_1=\cdots=M_m=1$, $M_{m+1}>1$ and finite $M_{m+2}$. Choose $\psi_0=\sum_k\sqrt{p_k}|k,e_k\rangle$ with orthogonal environment flags. Use (1) for the next $m$ columns. Set
$$
 \psi_{m+1}=\frac{\sqrt{m+1}}{H_m}b\psi_m+\sqrt{q}\,|L,f\rangle,\qquad
 q=1-\frac{m+1}{H_m}>0 .
$$
Choose a new flag $f$ and an integer $L\ge 2(m+2)/q$. In the next column put amplitude $\sqrt{(m+2)/(qL)}$ on $|L-1,f\rangle$ and the remaining norm at $4(m+3)$ on a new flag. The next transition is exactly $\sqrt{m+2}$, with at least half the weight fresh. Continue by [83J's two-term recursion](secondprobe.md). Every flag has a fixed sum of output count and column index. This gives orthogonal columns, a diagonal compressed number and no unwanted transitions. The first columns have finite means by assumption. All later ones have at most linear growth. This realizes the full conjugate mean also on superpositions of finite mean number. There need not be a uniform growth bound across this family of devices.

## A sharp result with two minimal responses

Take $m=2$ with $H_2\le h$, $h\ge3$. Let
$$
 r_j=\binom{j+2}{2}p_{j+2}.
$$
This is the distribution of the number left after selecting a photon pair, with bright launches weighted by their number of pairs. It has mean $H_2$. Using $M_1=M_2=1$ yields
$$
 1-p_1=2\sum_{j\ge0}\frac{r_j}{j+1},\qquad
 p_0=2\sum_{j\ge0}\frac{r_j}{j+2}.
$$
Put $l=\lfloor h\rfloor$, $a=h-l$. By convexity of the decreasing piecewise linear interpolant through the integer values,
$$
 \sup p_1=1-2\left(\frac{1-a}{l+1}+\frac{a}{l+2}\right).
 \tag{2}
$$
For $h>3$ take $r_l=1-a$, $r_{l+1}=a$ and reconstruct $p$. These probabilities are nonnegative, and the construction above applies. At the held-out $h=7.3$ this gives $91/120=0.758333\ldots$ compared to $0.759036\ldots$ from [83J](secondprobe.md) without $H_1=2$.

For $h=3$, equality in the convex bound requires $r_3=1$. Then the second input gives three photons with certainty and the next column is forced by equality to give two. That contradicts $H_3\ge4$. But for any integer $F\ge8$ put
$$
 r_0=3/F,\qquad r_F=9/[F(F-3)],\qquad r_3=1-3/(F-3).
$$
This law has mean 3 and variance 9. It gives $H_3=\mathbb E_r[j(j-1)]/3=5$ and admits the extension with $m=3$. It approaches the claimed supremum. At $F=10{,}000$ an output of 10,002 on vacuum has probability about $1.8\times10^{-15}$. The value reported as the lowered third mean in the [laws](ladderlaw-laws.csv) is $\|b^4\psi_0\|^2/\|b^3\psi_0\|^2$. It is the required $H_3$ only when the third column is forced by $H_2=3$.

The independent [linear programs](ladderlaw-lp.csv) use a finite support restriction solely as a control. A cutoff of 5 gives 0.5 even when $h=12$. Raising it to 16 gives the correct $11/13$ there and all the tested moment optima within $10^{-8}$. This agreement alone could not have revealed nonattainment at $h=3$.

## A certificate for the whole histogram

Let $m=2d-1$, with $d\ge1$, and bound $H_m\le 2d C$, $C\ge1$. Let $w_k=2^{-k-1}$ be the thermal prediction. The total variation $\sum_k(p_k-w_k)_+$ bounds the absolute error of **any** event, including a randomized threshold after known losses. The following is one computable bound, generally conservative.

Use the [Meixner polynomials and Christoffel inequality](ladderlaw-protocol.md)
$$
 L_j(x)=\sum_{i=0}^j(-1)^i\binom ji\binom xi,\quad
 A_d=1+(C-1)\frac{\binom{2d}{d}}{2^d},\quad
 D_k=\sum_{j=0}^{d-1}2^{-j}L_j(k)^2+\frac{2^{-d}L_d(k)^2}{A_d}.
$$
Then, setting $U_k=\min(1/D_k,1/\binom{k}{\lfloor k/2\rfloor})$ for $0\le k<2d$,
$$
 d_{\rm TV}(p,w)\le
 \min\left(1,\sum_{k<2d}(U_k-w_k)+\frac1{\binom{2d}{d}}\right).
 \tag{3}
$$

**Proof.** The generating function of $L_j(x)$ in $j$ is $(1-2t)^x/(1-t)^{x+1}$ by binomial expansion. Average the product of two such generating functions under $w$ near zero and get $1/(1-2ts)$. Thus the $2^{-j/2}L_j$ are orthonormal. All their pairwise products through level $d$ have the same expectation under $p$ except possibly the last square, by (1) and the identical binomial moments of $w$. Its leading coefficient in the binomial basis is $2^{-d}\binom{2d}d$ at degree $2d$. Its expectation under $p$ is therefore at most $A_d$. For a polynomial in that normalized basis, its mean square is bounded by the weighted sum of squared coefficients with last weight $A_d$ and the others one. Minimize this latter bound subject to value 1 at $k$. By weighted Cauchy–Schwarz the minimum is $1/D_k$, and any such square majorizes the indicator of $k$. The single binomial moment bounds used in $U_k$ and in the tail follow by positivity and monotonicity of $\binom Nj$ in $N$. Summing the positive excess proves (3).

For fixed $k$ the denominator tends to $1/w_k$ by symmetry $L_j(k)=L_k(j)$ and orthogonality under $w$. The reciprocal central binomial bound is summable in $k$, so the certificate converges even without using the last square. At $C=2$ the [exact rational calculation](ladderlaw-data.csv) gives 0.26211 for 19 exact levels, 0.01062 for 61 and 0.00925 for 63. This last case means testing $H_0$ through $H_{62}$ exactly and knowing $H_{63}\le128$. The last square has little effect there. This is a poor way to certify a physical device. It also is not a lower bound on how many inputs a better method would require.

**Why not invert the moments directly?** For the thermal law a naive vacuum estimate from the first binomial moments alternates between 1 and 0 forever. The actual probability is $1/2$. The [check](ladderlaw-check.csv) retains this failure and a separate finite Gram-matrix evaluation of the upper bounds with errors below $10^{-8}$ through $d=10$. The proof and main table use exact sums. No sampling seeds enter these calculations.

## A narrower laboratory comparison

For independent launches after calibration, block the input and number-resolve the output of the selected oscillator. Count *reports of exactly one*. With fixed efficiency 0.90, independent Poisson background .001 per window and resolved overflow, the thermal device gives probability .249584 and the attaining law at $h=6$ gives .642536. For $k$ photons sum the probabilities of one transmitted and no background or none transmitted and one background. The thermal computation truncates above 119 with omitted mass $2^{-120}$.

For one comparison on 256 resets use at least 112 reports to reject the thermal model, fewer to reject this particular $h=6$ law. With absolute probability bias bounded independently by .003 the respective [binomial risks](ladderlaw-trials.csv) are below $10^{-10}$ and $1.7\times10^{-11}$. The assumed bias must include residual illumination, calibration, recovery, overflow mistaken for one, out-of-band and missing events. This comparison is between two supplied distributions. It cannot certify exact equality of any unbounded mean. A tiny gain or mean error need not give a tiny high factorial moment error.

**Assessment.** The ordinary explanation uses a number ladder and a classical count distribution. Size bias gives the short sharp result. The polynomial argument bounds the full law but is less economical. The model already assumes integer quanta. Investigate an interferometer where darkness would test the whole ladder without ever estimating a high factorial moment.
