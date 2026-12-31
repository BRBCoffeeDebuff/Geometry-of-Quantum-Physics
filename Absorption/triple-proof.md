# 30M · A sharp two-port benchmark from three analyzer axes

[Readable example](triple.md) · [Screen and fixed test](triple-protocol.md) · [Local report premise](lamps-proof.md)

## Model

The two input modes A and B may both be occupied. Additional internal labels may describe frequency, arrival mode or polarization. On each launch choose an axis $u_j$ independently of the incident state with probability $w_j$. Rotate the path degree of freedom and separate the two eigenstates of $u_j\cdot\sigma$ into different ports. Apply the same rotation to every internal label. Use identical, independent loss of probability $1-\eta$ per photon and ideal threshold readout. Every survivor in the gate counts. No extra phase references, dark events, detector memory, shared threshold fluctuations or mode-dependent blind spots enter the ideal prediction.

Let q denote probability of at least one click, D probability of both. Use all launches, including no clicks. These measurements preserve the total number sectors as effects, so coherences between distinct total numbers make no contribution, even though path coherences at fixed number can matter. Let $p_n$ be the incident number weights **in the tested modes**.

## A two-particle geometry

For two detected photons the event of opposite ports in basis u is represented on the two labeled path factors by

$$
C(u)=\tfrac12\big(I-(u\cdot\sigma)\otimes(u\cdot\sigma)\big).
$$

It is one on the antisymmetric path singlet. In the symmetric path triplet with ordered basis $|BB\rangle,(|AB\rangle+|BA\rangle)/\sqrt2,|AA\rangle$, use three orthonormal vectors

$$
t_x=(1,0,-1)/\sqrt2,\qquad
t_y=i(1,0,1)/\sqrt2,\qquad
t_z=(0,1,0).
$$

Writing T for their column matrix, substitution gives $T^\dagger C(u)T=uu^\mathsf{T}$. Equivalently, the symmetric state with one photon in each rotated port is $T u$ up to phase. Therefore the smallest possible average coincidence probability for two detected photons is exactly

$$
m=\lambda_{\min}(M),\qquad M=\sum_j w_j u_j u_j^\mathsf{T}.
$$

The singlet contributes one, larger than m. Tracing unresolved internal labels can leave the path state mixed or partly antisymmetric. The bound holds on both sectors and on any mixture. The minimum is attained by a path triplet with a common internal mode and with coefficients from an eigenvector of M. In particular this is a physical bosonic input.

Any axes in a common plane through the origin admit a real vector perpendicular to them all. Its T image never splits. This includes *any* two axes. For the direct and real balanced analyzers the state is $(|AA\rangle+|BB\rangle)/\sqrt2$ up to phase. A third balanced analyzer with a quarter turn of relative phase splits that state with certainty. The three equal Cartesian settings give $m=1/3$. Since M has trace one, no protocol of this form can improve that worst case, however many settings it uses. For three positive weights equality requires equal probabilities and orthogonal axes, as is also implied by the [two-design theorem of Roy and Scott](triple-protocol.md). A tetrahedron ties the bound. The axes are directions on the two-mode state sphere. They are not three spatial beam directions.

## Every photon number

For a fixed surviving number $r\ge2$, use the first-quantized symmetric representation, retaining any internal factors. For each chosen basis the hypothetical fine measurement of all port labels has commuting outcomes on the r tensor slots. A disagreement of the first two implies both ports are occupied. The coarse event contains that event as an operator inequality. Average over settings and take the two-particle marginal. The probability of both is at least m. The auxiliary labels used for the proof need never be read.

This argument uses the same nesting mechanism as [Ye, Theorem 1](triple-protocol.md), with the setting chosen once for the entire pulse. It also proves monotonicity of the minimum within the present active threshold model. For each setting assign each particle a one-body measurement with three results A, B, lost. Apply the product of that measurement to labeled slots before merging identical port reports. Adding a last slot cannot erase a double report on the earlier slots. The reduced n-particle state of a physical $(n+1)$-particle state is supported on the symmetric sector of path **and** internal coordinates. Averaging with the same setting weights and minimizing thus cannot lower the minimum. The nesting step allows different fixed one-body transmission probabilities. The following binomial thinning calculation requires a common efficiency.

For equal independent loss all rotations commute with loss. If n photons entered, the survivor count R is binomial with parameters n and $\eta$. Hence

$$
D\ge m\Pr(R\ge2),\qquad
D\ge m\eta^2\Pr(n\ge2).
$$

The second inequality follows by considering survival of any two. Both are tight on the minimizing pair. No numerical photon cutoff enters this proof.

## Combining misses and doubles

For $n\ge2$, conditional on a nonempty record, the fraction with at least two survivors is at least $\eta/(2-\eta)$. Indeed for $0<\eta<1$ put $b=\eta/(1-\eta)$. The reciprocal of the conditional probability of one survivor is

$$
\frac{(1+b)^n-1}{nb}
=1+\sum_{k=2}^n\frac{\binom{n-1}{k-1}}{k}b^{k-1},
$$

nondecreasing in n. Evaluate at two, then extend to unit efficiency. With $m>0$ and $\eta>0$,

$$
p_1\ge \max\left(0,\frac{q-\frac{2-\eta}{m\eta}D}{\eta}\right).
$$

Equality holds for every mixture of vacuum, one photon and the minimizing pair. In particular the penalty on D cannot be reduced with this normalization of q. This is sharp as a linear witness, without a claim of optimality from arbitrary additional information. At $\eta=0$ there is no information. At $m=0$ even a two-photon state can give a single report every time with ideal counters. The trusted single occupied input of a [conventional splitter benchmark](triple-protocol.md) excludes that state.

## Unknown equal efficiency

Let $w=q-D/m$. The survival argument gives $w\le\Pr(R=1)$. Write $s=p_1$. The [one-plus-two mixture in Sekatski et al., Appendix C, Eq. (62)](https://arxiv.org/pdf/2112.11370#page=13) already gives the curve

$$
g(s)=
\begin{cases}
(2-s)^2/[8(1-s)]&0\le s\le2/3,\\
s&2/3\le s\le1.
\end{cases}
$$

Here is a short check that it is the upper envelope of this score even allowing all higher input numbers in the two paths. For $\eta\le1/2$, the single-photon contribution is bounded by one half per such launch. For any $n\ge2$, the one-survivor probability $n\eta(1-\eta)^{n-1}$ peaks at $1/n$ in efficiency, with maximum $(1-1/n)^{n-1}\le1/2$ by the binomial expansion of its reciprocal. For $\eta\ge1/2$ the probabilities decrease with n from two onward since the consecutive ratio is $(1+1/n)(1-\eta)$. Consequently

$$
w\le \max_{\eta\in[1/2,1]}
\{s\eta+(1-s)2\eta(1-\eta)\}=g(s).
$$

Vacuum cannot improve the bound. The same one-plus-two mixture with the pair chosen along the weakest axis attains it. The optimizing efficiency is $(2-s)/(4(1-s))$ up to $s=2/3$ and one thereafter. Thus the sharp lower inference from w alone is zero up to $1/2$, then $2-4w+\sqrt{16w^2-8w}$ through $2/3$, and w above that. Pure two-photon input with 50% efficiency shows why equating survivor and input fractions fails. Common efficiency must be independent of the source number. If different modes have very different loss, one photon can vanish with certainty while its companion always appears.

## Comparison without assuming an optical number measurement

A positive mixture of coherent fields with the same trusted optics and independent Poisson photoelectron counters also gives a bound. Conditional on the complex field, its total intensity in photoelectron units before loss is $\mu$. A Poisson number of independent path samples with the corresponding normalized one-body polarization matrix and the same loss yields the independent Poisson port counts by thinning. The two-sample bound above therefore applies directly, and $p_1$ in this simulation is at most $\max_{\mu\ge0}\mu e^{-\mu}=1/e$ after averaging arbitrary intensities. At known efficiency the mean $q-(2-\eta)D/(m\eta)$ is at most $\eta/e$. With unknown common efficiency the weaker score $w$ is at most $1/e$ by considering the Poisson distribution after loss. This uses a specific response law. [30L](lamps.md) gives reasons to test it independently.

## Numerical audit and prospective test

[Code](triple.py) constructs each symmetric n-photon analyzer by successively transforming creation operators with the square-root occupancy factors. It applies two threshold effects in the output number basis. A separate tensor calculation keeps two distinct internal tags. The eigenvalues of this pair operator agree with those of M plus one, including the tilted and tetrahedral holdouts. [Sector data](triple-data.csv) compare 324 settings and include higher-number cases through ten. The tagged pair column is a separate two-particle control at the same efficiency for every row. No truncation assumption is made by the theorem.

[Extremal checks](triple-infer.csv) optimize over minimum and maximum eigenstates at every n through ten, reproducing the lower bound in 80 cases at calibrated efficiency with known saturating mixtures. [Loss checks](triple-loss.csv) use numbers 2 through 49 and 10,001 efficiencies against the continuous maximum. Probability errors stay within $10^{-9}$ and optimization discrepancies within $10^{-6}$. [Broken controls](triple-break.csv) include a photon in a blind spectral mode and a source given the axis in advance that always sends two photons in an eigenmode. Both give a single report every time in the idealized example despite zero one-photon weight. The common-mode and hidden-setting assumptions are essential.

At $m=1/3,\eta=.8$ use a per-launch score of zero on neither, one on either single, and $1-3(2-.8)/.8=-3.5$ on both. Under $p_1\le.8$ the mean is at most .64. The mixture of .05 vacuum, .92 one photon and .03 two photons all in A gives .736. With .005 adverse mean bias let $p=.645,q_*=.731$. For $N=65536$ independent launches, reject at a sum of at least $K=45000$. Hoeffding gives size at most $\exp(-2(K-Np)^2/(4.5^2N))$ and miss probability at most $\exp(-2(Nq_*-K)^2/(4.5^2N))$. See [trial table](triple-cost.csv), with artificial two-endpoint sensitivity checks, seed 3001301. The inequalities supply the guarantees. Only this test is confirmatory.

The bias must be a bound on expected **score**, hence a failure probability b with arbitrary replacement can cost $4.5b$. An efficiency uncertainty that can differ across hidden modes or preparations cannot simply be subtracted once from the measured single fraction. Characterize the common transmission range over the complete admitted bandwidth. Check rotation axes with independent complex amplitudes, measure gated recovery and dark probabilities, log timing and misses, and retain anomalies. If using the [30L timing example](lamps-proof.md#source-defects-timing-and-recovery), include gate acceptance in the .8 or recompute the comparison. A classical pulsed calibration alone cannot certify the entire threshold law.
