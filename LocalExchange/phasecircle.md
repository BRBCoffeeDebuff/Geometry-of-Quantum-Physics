# 82N · Three coherent phases and a whole circle

[Index](README.md) · [Prior work and test design](phasecircle-protocol.md) · [Program](phasecircle.py) · [Data](phasecircle-data.csv) · [Grid](phasecircle-grid.csv) · [Random](phasecircle-random.csv) · [Trials](phasecircle-trials.csv) · [Replay](README.md#replay)

Three phases around a circle need not cause the same problem as [three phases in a pair of modes](trinecost.md). A full coherent oscillator has more ways to distinguish pulses.

Give it one of three equally spaced phases and keep the same mean excitation number $\mu$. Ask whether **one fixed meter** can distinguish every pair as well as a separately chosen optimal meter for that pair. For a nonzero signal the answer changes at
$$
 \mu_*=\frac{2\log 2}{3}=0.462098\ldots .
$$
At and above this brightness, yes. Below it, no. And **one meter cannot preserve all pair overlaps around a continuous phase circle at any positive brightness**.

The number 0.462 is specific to this three-way choice and this measure of discrimination. It is a mean in the conventional coherent-state model. It sets no unit of action.

![Threshold at a wave overlap of one half. A positive lower bound and numerical upper estimates leave room below the threshold.](phasecircle.png)

## A geometric reason

Compare three preparations in a loop. Record the phases of their three complex inner products. The sum of these phases modulo a full turn survives independent choices of phase convention for each input. At a single scalar output reached by all three inputs the corresponding phase differences must add to zero. If the two loops disagree, that output cannot align with all three ideal comparisons.

A meter can escape the conflict if **every output rules out at least one input**. At any given port only one pair then needs to align. For equally spaced phases of sufficiently bright coherent states this is exactly what the three-port construction below does. [The phase-alignment condition and the state-exclusion threshold have established precedents](phasecircle-protocol.md). We give the quantitative loss argument and the construction explicitly.

## A bound for any three pure inputs

Write $G_{ij}=\langle\psi_i,\psi_j\rangle$ for unit vectors. Assume the three off-diagonal overlaps are nonzero. Put
$$
 r=\frac{|G_{01}|+|G_{12}|+|G_{20}|}{3},\qquad
 \Phi=\operatorname{Arg}(G_{01}G_{12}G_{20}),\qquad
 h=\frac32(1-\cos(\Phi/3)).
$$
The principal argument gives $0\le h\le3/4$. If $F$ is the mean of the three classical root fidelities after one positive quadratic measurement with all outcomes included, then
$$
 \boxed{ F-r\ \ge\ \max\left(0,\frac{h(r-1/2)}{1-h}\right). }
$$
This is a lower bound, with no claim of sharpness in the positive region.

**Proof.** Refine to rank-one outputs on the span as in [82M](trinecost.md). Refinement decreases or preserves the three classical overlaps. Write $z_i$ for one output amplitude on input $i$, $a_i=|z_i|$, $S=\sum a_i^2$, $U=\sum_{i<j}a_i a_j$, and $m=\min_{i<j}a_i a_j$. The contribution of this row to the sum of the three excess overlaps is
$$
 \sum_{ij=01,12,20} a_i a_j(1-\cos\delta_{ij}),
 \qquad \delta_{ij}=\arg(\bar z_i z_j)-\arg G_{ij}.
$$
Indeed the real projections of the complex products on their target directions sum over rows to $|G_{ij}|$ each. If any $a_i$ vanishes, the row bound by zero suffices. Otherwise the three deviations sum to $-\Phi$ modulo $2\pi$. Thus the displayed contribution is at least $3m(1-\cos(\Phi/3))$.

To verify the cosine step, form a three-cycle unitary shift with edge multipliers $e^{i\delta_{ij}}$. Its cube is $e^{-i\Phi}I$. The largest real part of an eigenvalue is $\cos(\Phi/3)$. The real part of its expectation on the constant unit vector is the average of the three cosines.

Order the lengths as $a\ge b\ge c$. Then $m=bc$ and
$$
 U-S/2=2bc-(a-b-c)^2/2\le 2m .
$$
Summing over rows uses $\sum S=3$ and $\sum U=3F$ for the refined measurement, giving $F-r\ge h(F-1/2)$. Rearrange and use the individual pair bounds. The resulting lower bound on $F$ transfers to the original measurement. Continuous outputs use integrals.

The phase premise matters. For example, three unit vectors with equal positive real mutual overlap $r$ can be represented by one shared amplitude $\sqrt r$ and a private orthogonal component of size $\sqrt{1-r}$ for each input. Reading those four coordinates attains every pair bound even for $r>1/2$. This example has $\Phi=0$.

## Apply it to pulses

For a phase reference and coherent states $|\sqrt\mu e^{i\theta_j}\rangle$, summing the number expansion gives
$$
 G_{ij}=\exp\{\mu(e^{i(\theta_j-\theta_i)}-1)\}.
$$
For the three equally spaced phases the cyclic entries are all $g=\exp(-3\mu/2+i\sqrt3\mu/2)$. Hence $r=e^{-3\mu/2}$ and $\Phi$ is $3\sqrt3\mu/2$ reduced to the principal interval. For $0<\mu<\mu_*$, $r>1/2$ and the loop phase is nonzero. The bound is strict. For $\mu=0$ the three inputs coincide and every meter preserves overlap one.

For $r\le1/2$ set
$$
 a=\sqrt{\frac{1+\sqrt{1-4r^2}}2},\qquad b=g/a,\qquad
 Y=\begin{pmatrix}a&b&0\\0&a&b\\b&0&a\end{pmatrix}.
$$
The columns have the desired Gram matrix $Y^\dagger Y=G$. Therefore an isometry on the input span sends the three states to those columns. Measure the row index. Only one row contributes to each pair, giving overlap $|ab|=r$. This ideal projective measurement on the span can be completed on its orthogonal complement. The argument gives an allowed quantum measurement, with no claim that passive mixing of three optical beams realizes it.

For **every** $\mu>0$ take nearby phases $0,t,2t$. Their mean overlap tends to one as $t\downarrow0$. Their loop phase before reduction is $\mu(2\sin t-\sin2t)$, strictly positive and smaller than $\pi$ for sufficiently small $t>0$. Thus the bound is strict somewhere on every such circle. At $\mu=2$ even though the equally spaced triple allows equality, the triple $0,0.35,0.70$ radians has forced excess at least 0.000172. The problem concerns finite overlaps. No local Fisher-information equality is assumed.

## Checks and an achievable comparison

Run `python3 LocalExchange/phasecircle.py` with the [recorded environment](README.md#replay). Independently form truncated number coefficients and matrix exponentials of the displacement generator with 60 levels. For tested $\mu$ through 4, the omitted Poisson mass is below $4\times10^{-48}$. The two Gram matrices match the full formula within $10^{-10}$. The constructed meter in an orthonormal basis of the sampled span has orthogonality and overlap errors below $10^{-8}$. The [random check](phasecircle-random.csv) uses 5,000 random four-output isometries at each of seven strengths and two phase arrangements.

For an independent search, normalize a row $z$ and take all three rotations of its entries. Their Gram matrix has unit diagonal and cyclic entry $\sum_i\bar z_i z_{i+1}$. Mix such orbits to match the target complex entry, minimizing the corresponding linear average of $\sum_i|z_i z_{i+1}|$. The grid includes the Fourier basis to ensure feasibility. At $\mu=0.25$ the lower excess bound is 0.006797 and the 52,003-orbit feasible solution gives about 0.024780. At the threshold the search still misses equality by about $8.5\times10^{-6}$. The construction establishes equality exactly. These finite programs give numerical upper estimates, with feasibility residuals in the [grid table](phasecircle-grid.csv). They supply no proof of optimality. All random checks use seed 82014.

For a small implementation test choose $\mu=2\log(2.5)/3$, giving $r=0.4$. The three probabilities are cyclic arrangements of $0.8,0.2,0$. Assign each output to the label that has zero probability there. With independent uniformly randomized inputs the ideal meter never excludes the true label. A phase-blind number meter with any fixed mapping of counts to an excluded label does so one third of the time. Include every lost or invalid report as an error. Reject the phase-blind model for a failure fraction below $1/6$. Allowing 0.01 absolute error in either calibrated prediction, 94 independent trials give 1% size and at least 99% power by one-sided Hoeffding. The [trials](phasecircle-trials.csv) simulate 30,000 repetitions with adverse errors. Independently check the phase reference, label secrecy, loss and response matrix. A three-mode classical wave processor fed the three columns of $Y$ gives the same normalized intensities. Sampling according to those powers reproduces the trial table for that engineered encoding. This does not prepare a coherent oscillator state or distinguish theories.

**Decision.** Retire the assumption that one meter can preserve the full phase geometry. The positive result for a selected triple requires a meter tailored to that set and intensity. The next mathematical question is the actual minimum distortion below threshold, where the quantitative bound and feasible values still differ.
