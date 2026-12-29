# 34K · Stability of the idle vacuum under exchange

[Physical test](probe.md) · [Precedents](probe-protocol.md) · [Solver](probe.py)

## 1. Exact equivalence

Use $H\ge0$, its vacuum $\Omega$ and the form-domain map $W$ into $K\otimes\mathcal H$ from [34J](budget-proof.md), initially assuming only $\|Wv\|\le C\|(1+H)^{1/2}v\|$ and $W\Omega=0$. Take an orthogonal projection $P$ of finite rank on $K$, write $V=(P\otimes I)W$ and $H_P=I_{PK}\otimes H$. Equip the probe with one idle level and a copy of $PK$ at energy $s>0$. For dimensionless coupling $0<\gamma\le1$ the joint form at $(v,w)$ is
$$
Q=\|\sqrt H v\|^2+\|(s+H_P)^{1/2}w\|^2
 -2\gamma\sqrt s\,\operatorname{Re}\langle w,Vv\rangle .
$$
The cross term is infinitesimally form bounded for fixed $s$ by Young's inequality. The idle vacuum is a zero eigenstate. The term $H_P$ charges the energy still in the source. Dropping it would make the proof artificially simple.

**Claim.** The budget $\|Wv\|^2\le\|\sqrt H v\|^2$ holds for all form-domain vectors if and only if $Q\ge0$ for all finite $P$, arbitrarily large probe energies and couplings approaching one. More precisely it suffices to have, for each $P$, a sequence $s\to\infty$, $\gamma\to1$ giving positivity. The budget guarantees positivity for every $s>0$ and $\gamma\le1$.

Complete the square in $w$. The minimizer for fixed $v$ is $w=\gamma\sqrt s(s+H_P)^{-1}Vv$, and the remaining form is
$$
\|\sqrt H v\|^2-\gamma^2\langle Vv,s(s+H_P)^{-1}Vv\rangle . \tag{1}
$$
The contraction in the second term tends strongly to the identity. First pass to that limit at each fixed $P$, then increase the projections to cover the range in $K$. The converse follows from contraction at every $s$. Equivalently, any strict overrun can be exposed by a finite number of simultaneous probe channels and some finite parameters. This is ordinary [Schur elimination](probe-protocol.md). The covariance of $W$ is not needed for this equivalence. It remains necessary for the earlier time-dependent overlap argument.

For a known restricted range with $Vv$ supported at remaining energies at most $R$, one test gives $\|Vv\|^2\le(1+R/s)\|\sqrt H v\|^2/\gamma^2$. Without a bound on remaining energies, choose just one live lowering link from $n$ to $n-1$, squared strength $2n$. The budget fails by a factor two. At $\gamma=1$ a negative energy occurs only for $s>n-1$. See the [high-level control](probe-high.csv). For a single fixed $\gamma<1$, even all energies only certify a factor $1/\gamma^2$ generally. A rescaled ordinary link at that factor passes.

## 2. Why separate tests miss the answer

In a product input $(\alpha v,\beta\otimes v)$ with $\|v\|=1$ and $|\alpha|^2+\|\beta\|^2=1$, the source term is just $\langle H\rangle_v$. The cross term depends only on $m_v=(I\otimes\langle v|)Vv$. If $\|m_v\|^2\le\langle H\rangle_v$, completing the scalar square gives $Q\ge\langle H\rangle_v-\gamma^2|\alpha|^2\|m_v\|^2\ge0$. This scalar bound holds in the repeated ladder by minimizing the classical force inequality of [34F](ladder-proof.md) over the complex force. A negative test thus involves a correlated joint state beyond convex mixtures of product inputs.

Even arbitrary single **directions** with full quantum state preparation can miss an overrun. Take states $0,a,b,c$ of energies $0,1,1,2$. Define
$$
W_1=|0\rangle\langle a|+\sqrt2|a\rangle\langle c|,\quad
W_2=|0\rangle\langle b|+\sqrt2|b\rangle\langle c|.
$$
Both lower by one. Every unit complex combination $u_1W_1+u_2W_2$ has squared norm on $v$ at most $|v_a|^2+|v_b|^2+2|v_c|^2$ by orthogonality of the output energies and Cauchy–Schwarz. Thus every rank-one projection passes every exchange test. But $\|W_1 c\|^2+\|W_2 c\|^2=4>2$. The joint test detects it. The [table](probe-data.csv) includes one component, a complex superposition and both components.

## 3. Analytic blocks and switch work

For free integer steps and links lowering by one, the **number** $n$ in the source plus the probe occupation is conserved. The uncoupled **energy** is not conserved separately for $s\ne1$. In sector $n\ge1$ the diagonal entries are $n$ and $s+n-1$ on the two summands. Each singular value $\sqrt q$ of $V$ from source level $n$ to the lower sector yields a block
$$
\begin{pmatrix} n&-\gamma\sqrt{sq}\\-\gamma\sqrt{sq}&n-1+s\end{pmatrix},
\qquad E_\pm=n+\tfrac12(s-1)\pm\tfrac12\sqrt{(s-1)^2+4\gamma^2sq}.
$$
Null directions retain their diagonal energies. The ordinary link gives $q=n$, hence positivity at all strengths here. The [repeated link](ladder-proof.md) at $n=2$ acts on $(c,b_2)$ into $(a,b_1)$ by the matrix with rows $(\sqrt2,0)$ and $(1,\sqrt2)$. Its squared singular values are 4 and 1. Elsewhere maximal squared strengths are at most $n$. Therefore the first instability is exactly $2(s+1)<4\gamma^2s$. At $\gamma=.95$ the threshold is $s>1/.805$. At $s=1$ both sources pass. Settings 2, 8 and 16 expose the difference.

For a normalized coupled-sector eigenvector, switching off suddenly changes the mean energy by the negative expectation of the interaction. The [direct calculation](probe-data.csv) takes the diagonal mean minus the eigenvalue. For the lower block this equals $2\gamma^2sq/\sqrt{(s-1)^2+4\gamma^2sq}$. At $s=8,\gamma=.95$ the repeated source has energy $-.913267$, work $+4.503165$ and mean final energy $3.589897$. The exchange leaves the idle vacuum invariant at **all** times, including during a change of coupling. Reaching the lower block and resetting the apparatus involve separate resources. A negative eigenvalue relative to a fixed reference does not imply a Hamiltonian unbounded below or a violation of [complete passivity](probe-protocol.md).

The classical ordinary comparison with two complex amplitudes and cost $|a|^2+s|b|^2-2\gamma\sqrt s\operatorname{Re}(\bar a b)$ is positive by completing a square. The usual quantum exchange derivation is equally short in each block. No quantum departure is at issue.

## 4. Experimental and numerical limits

The [full matrices](probe.py) are constructed before sector restriction. [Cutoff checks](probe-cutoff.csv) show the two-excitation calculation is closed once retained. Direct block values and full minima agree with analytic expressions to $10^{-10}$ on the parameter table. [Energy scans](probe-scan.csv) plot the analytic threshold beside matrix samples. A [broken exchange](probe-broken.csv) adds ten percent of the opposite link to the ordinary probe. The joint excitation number ceases to commute. Restricting to two excitations still gives $+.333763$, while the full minimum tends numerically to $-.040983$. The bare vacuum itself ceases to be an eigenstate. Never apply the sign test under this control.

The [decision table](probe-test.csv) takes a centered sub-Gaussian error scale 0.5 per independent signed energy estimate, plus absolute systematic bias at most .02. For each simple hypothesis the risk of crossing zero is bounded by $\exp[-n(|E_-|-.02)^2/(2\cdot .5^2)]$. Use the larger required number 24 for the one comparison, with no optional stopping. Independent estimates may require multiple phase measurements each. The uncertainty assumptions must include reference drift, identifying the lowest branch, interrogation time and deviations from ideal exchange. A device in which additional quadratic terms or simultaneous excitation are appreciable needs its own calculation. One cannot assume a rotating-wave approximation at these strengths. Stability for every engineered probe has not been derived from the properties of actual light and matter.
