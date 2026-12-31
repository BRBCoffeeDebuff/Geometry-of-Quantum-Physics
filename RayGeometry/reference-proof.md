# 34N · A reference cost for a one-sided coherent comparison

[Physical example](reference.md) · [Prior work](reference-protocol.md) · [Calculations](reference.py)

## 1. Formulation and sector optimum

Use normalized coherent vectors of labels $x,y$ with $\|x\|^2=\|y\|^2=1$. Let $c=\langle x,y\rangle$, $k=e^{c-1}$ and $F=|k|^2=e^{-D}$ for $D=\|x-y\|^2=2(1-\operatorname{Re}c)$. For [34J's pulse](budget-proof.md) at shift one, $c=.48-.64i$, $D=1.04$, $|1-c|^2=.68$. The number of excitations of either signal is $J\sim\mathrm{Pois}(1)$, with masses $\pi_j=e^{-1}/j!$. In a fixed $j$ sector the normalized input vectors have overlap $c^j$.

Use a separate pure reference with number distribution $r_l$ of a nonnegative integer $L$ of mean at most $R$. Inputs have a controlled relative phase and are products before averaging the common absolute phase. Restrict the acceptance effect $0\le M\le I$ to commute with total number. Within each sector all effects are allowed, including coherent processing between temporal modes. Such effects see the same statistics after averaging over the common phase. For mixed references one can purify with a zero-charge memory, enlarging the available measurements without increasing the budget. Thus pure-reference lower bounds also apply to mixed references.

Both joint states have the same weights $p_n$ at total $n$ and unnormalized sector overlaps $a_n$, given by
$$
p_n=\sum_{j=0}^n\pi_j r_{n-j},\qquad
a_n=\sum_{j=0}^n\pi_j c^j r_{n-j}.
$$
Within every populated sector the original normalized vector $u_n$ must be accepted with probability one, since the average is one. Positivity of $I-M$ forces $M u_n=u_n$. The minimal acceptance effect is then the projector onto $u_n$ in each populated sector. This standard decomposition gives the exact false acceptance
$$
P(r)=\sum_{n:p_n>0}\frac{|a_n|^2}{p_n}
=\mathbb E\left|\mathbb E[c^J\mid J+L]\right|^2 .
\tag{1}
$$
Consequently $P(r)-F=\sum_{p_n>0}|a_n-kp_n|^2/p_n$. This test is one-sided. A symmetric decision with nonzero error on both inputs is a different optimization. A reference dephased separately across its own number sectors conveys no phase information. One can then resolve $L$ as well, giving $\sum_j\pi_j|c|^{2j}=e^{|c|^2-1}$, equal to using no reference.

## 2. Coherent auxiliary and two mode networks

For $L\sim\mathrm{Pois}(R)$, conditional on $n$, $J$ is binomial with success probability $1/(1+R)$. Thus $a_n/p_n=((R+c)/(1+R))^n$ and
$$
P_{\rm coh}(R)=e^{-D+|1-c|^2/(1+R)}. \tag{2}
$$
It decreases with $R$, so all available mean number may be used. Convex mixtures of coherent references cannot improve this. Giving the receiver the mixture label only helps. Perfect original acceptance must hold for almost every component, and the right side of (2) is convex in $R$. Apply Jensen.

A passive mode unitary attains (2) with a known reference waveform. The joint coherent labels under the two hypotheses are $X=(x,\sqrt R)$ and $Y=(y,\sqrt R)$, where the final coordinate is a separate calibrated reference mode. Rotate the mode basis to put $X$ along its first coordinate and demand vacuum in all other modes. The residual squared length is
$$
\|Y\|^2-\frac{|\langle X,Y\rangle|^2}{\|X\|^2}
=D-\frac{|1-c|^2}{1+R}.
$$
This rotation includes a mode sorter for the known $x$. By contrast, superpose the whole incident signal with a copy $\sqrt R x$ in a second port on a splitter that nulls one output for identical shapes. The dark port contains $\sqrt{R/(1+R)}(y-x)$. Checking just this port gives $e^{-DR/(1+R)}$, the [known balanced test](reference-protocol.md) at $R=1$. The extra cost in the exponent compared with the mode sorter is $(1-|c|^2)/(1+R)$. It vanishes when the waveforms are collinear. Classically these same expressions before exponentiation are integrated dark powers. Vacuum statistics are an additional assumption.

To come within $\epsilon$ of $F$, solve
$$
R\ \ge\ \frac{b}{\log(1+\epsilon/F)}-1 ,
$$
using $b=|1-c|^2$ or $D$ respectively, and clip at zero. For $\epsilon=.005$ the values are 47.40904 and 73.03736. If the budget also covers an unknown reference-mode alignment, the formula is only an optimistic lower cost.

## 3. Arbitrary finite mean, including heavy tails

Let $G(q)=\mathbb E q^L$ for $0<q<1$. By Cauchy–Schwarz with weights $p_n$,
$$
\begin{aligned}
P(r)-F
&\ge \frac{\left|\sum_n q^n(a_n-kp_n)\right|^2}{\sum_n q^{2n}p_n}\\
&= F e^{-(1-q)^2}
\left|e^{(1-q)(1-c)}-1\right|^2\frac{G(q)^2}{G(q^2)}\\
&\ge F e^{-(1-q)^2}
\left|e^{(1-q)(1-c)}-1\right|^2 q^R . \tag{3}
\end{aligned}
$$
Indeed $G(q^2)\le G(q)$ and Jensen gives $G(q)\ge q^{\mathbb E L}\ge q^R$. No reference variance assumption occurs. Set $q=(R+1)/(R+2)$. Then $q^R\ge e^{-1}$, $e^{-(1-q)^2}\ge e^{-1/4}$ and the absolute value is at least $(1-\operatorname{Re}c)/(R+2)$ by the reverse triangle inequality. This is a strictly positive constant times $(R+2)^{-2}$ for every fixed distinct pair. A rare very large pulse cannot remove it.

## 4. Matching the order with a finite superposition

Set $f_l=\sqrt{r_l}$ with zero extension to all integers. Write $e_j=\sqrt{\pi_j}$ and let $v_n$ have coordinates $e_j f_{n-j}$. Then $\|v_n\|^2=p_n$. With $C$ diagonal of entries $c^j$, $a_n=\langle v_n,Cv_n\rangle$ and $k=\langle e,Ce\rangle$. Since $\|C\|\le1$, the difference of its expectations between normalized $v_n$ and $e$ is bounded by the trace norm of the difference of their projectors, twice the sine of their angle. Thus
$$
\begin{aligned}
P(r)-F
&\le4\sum_n\|(I-|e\rangle\langle e|)v_n\|^2\\
&=2\sum_{i,j}\pi_i\pi_j\|S^i f-S^j f\|^2
\le4\operatorname{Var}(J)\|Sf-f\|^2 .
\end{aligned}
$$
Here $S$ is the bilateral unit shift. The equality is the elementary pairwise variance identity for $f_{n-J}$. The last step telescopes shifts and uses the triangle inequality. Here $\operatorname{Var}(J)=1$.

Take $M=\lfloor2R\rfloor$ and use the [standard sine profile](reference-protocol.md) now on reference numbers $0,\ldots,M$,
$$
f_l=\sqrt{\frac2{M+2}}\sin\frac{(l+1)\pi}{M+2}.
$$
The mean is $M/2$ by symmetry. The sine addition formula with the two zero exterior values gives $\langle f,Sf\rangle=\cos(\pi/(M+2))$. Therefore
$$
P(r)-F\le8[1-\cos(\pi/(M+2))]\le\frac{4\pi^2}{(M+2)^2}. \tag{4}
$$
Equations (3–4) fix the **order** of the optimal excess under the stated mean constraint. They do not identify its best constant or the exact minimizing state. The state of the number register is a coherent superposition of the given amplitudes, not a classical mixture with these same probabilities.

## 5. Calibration, numerical tails and limits

Allow rejection probability $\delta$ on the original. For the normalized shifted vector $v$ in a given sector,
$$
|\langle u,v\rangle|\le
\sqrt{\langle v,Mv\rangle}+\sqrt{\langle u,(I-M)u\rangle}.
$$
Split the inner product using $M+(I-M)$ and apply Cauchy–Schwarz. Minkowski in sector weights implies $P_{\rm actual}\ge(\sqrt{P(r)}-\sqrt\delta)_+^2$. The [slack table](reference-slack.csv) uses the necessary $\delta\ge(\sqrt{P_{\rm coh}}-\sqrt F)^2$ to mimic the ideal match. This is not a construction at that allowance. A direct efficiency control with overall dark probability $d$ and efficiency $\eta$ accepts with probability $(1-d)e^{-\eta I}$ at dark intensity $I$. The [unitary mode check](reference-network.csv) constructs the full output vector before using this formula.

[Data](reference-data.csv) compare coherent, sine, uniform and widely separated reference numbers at the same mean. The sine cap column is for the sine profile at integer $R$. [Cutoff controls](reference-cutoff.csv) explicitly expand the two temporal modes and a reference, grouping vectors at fixed total and projecting. This is separate from the convolution evaluation. For signal and reference tails of combined probability $\epsilon$, a sector loses mass $d_n$ and overlap of modulus at most $d_n$. The function $|a|^2/p$ on $|a|\le p$ changes by at most $2|\Delta a|+|\Delta p|$ by integration along a segment, with continuous extension at zero. Thus the discarded terms change the sum by at most $3\epsilon$. Signal and reference supports are refined separately. Final tests pass $10^{-8}$. Orthogonal and reversed pulses and the identical control check the complex conventions. No sample of experimental trials is implied.

For the [one preselected contrast](reference-test.csv) use Hoeffding with margin half the simple-versus-optimized probability separation minus .005. The [instrument description](reference.md) separates this decision from tests on true matches. If using both for one joint claim, split the error allocation and recompute the budgets. Number-conserving mode rotations may require an external clock or pumps at unequal frequencies. The result is a reference bound for a common phase, without a restriction on such timing resources.
