# 82S · When a written record loses phase information

[Index](README.md) · [Prior work and test design](pulsecut-protocol.md) · [Program](pulsecut.py) · [Data](pulsecut-data.csv) · [Checks](pulsecut-checks.csv) · [Rank](pulsecut-rank.csv) · [Records](pulsecut-records.csv) · [Trials](pulsecut-trials.csv) · [Replay](README.md#replay)

Imagine the early and late parts of one laser pulse arriving at two benches. The first bench may use any detector, keep every number and send a perfect account to the second. **When the first part is dim, even that perfect account loses something.** The loss concerns how well one measurement can tell three possible phases apart. A separate measurement designed for just two phases has no such problem.

There is a sharp exception. Give the first bench at least **0.462098 mean photons** in the specified three-phase alphabet (exact threshold below). An ideal measurement there can always rule out one phase. The second bench only needs to compare a pair, and the best joint score is recovered. This statement allows very general quantum detectors.

A single error count gives a second, simpler test. Split mean 0.5 equally and always name a phase to rule out. If the two parts are read separately with classical communication, the receiver must sometimes rule out the phase actually sent, at least 0.224% of the time to three significant figures. A joint ideal detector can avoid that mistake completely. This is a prediction for an engineered apparatus under ordinary quantum mechanics. It would be important to demonstrate the joint detector at the required accuracy.

![For a dim pulse the amplitude overlap follows a curved arc away from the required chord. At mean one, a positive cost of reading early disappears once the first part can exclude a phase.](pulsecut.png)

## The exact boundary

Write $\omega=e^{2\pi i/3}$, $g_t=e^{t(\omega-1)}$, $r_t=|g_t|$ and $t_*=2\log(2)/3$. For label $i=0,1,2$, the input consists of the two coherent states of amplitudes $\sqrt a\,\omega^i$ and $\sqrt b\,\omega^i$ in separate modes, $a+b=\mu$. Equivalently one can split a known pulse shape with vacuum. A coherent phase reference is assumed. The cyclic overlaps are $g_a,g_b$ and multiply to $g_\mu$.

Let $J(t)$ denote the [82O](sharedtriple.md) minimum mean pair affinity for an unrestricted meter, $s_t$ its common output probability. This local symbol $J(t)$ is a score, distinct from the quarter-turn operator in the phase notes. For $t\ge t_*$ one has $J(t)=r_t$, $s_t=0$. For $0<t<t_*$ one has $J(t)=(1+s_t)/2>r_t$. The strict inequality follows from unequal positive Fourier weights $q_1>q_2$ there. The $q_k$ are probabilities of the three number residues modulo three, strictly decreasing here by comparing each term of the Poisson sums. At vacuum $J(0)=s_0=1$.

For **positive** $a,b$, let $L(a,b)$ minimize the average of $\int\sqrt{dP_i\,dP_j}$ over the three pairs, with classical information going only from the first to the second, no entanglement shared in advance and no quantum memory crossing the cut. Include failures. The identical minimum holds for the largest overlap, by a recorded uniform cyclic relabeling. Then
$$
 \boxed{ L(a,b)=J(a+b)\quad\Longleftrightarrow\quad a\ge t_* . }
$$
Either empty part gives equality trivially. More precisely,
$$
 \max\{J(a+b),J(a)r_b\}\le L(a,b)
 \le J(a)r_b+s_a[J(b)-r_b].
$$
So if **either** portion reaches the threshold the exact sequential minimum is $J(a)r_b$. The ordering matters. For two dim portions the displayed bounds need not coincide.

For the lower product bound, condition on the first report. Each later pair affinity is at least $r_b$ by the triangle inequality on amplitude rows. For the upper bound take the optimal 82O meter on the first part. On its common outcome measure the last part by its own optimal three-state meter. On every other outcome at most two inputs survive. Project onto one surviving state and its complement. This gives $r_b$ for that pair. These complete records give the stated cost. Thus for $\mu\ge t_*$ the assertion follows immediately. For example at $(a,b)=(0.1,0.9)$ the sequential value is 0.229364 against 0.223130 jointly. Reversing the order eliminates the excess.

## Why the remaining dim case is strict

For $\mu=0.25$ and equal parts the product lower bound is 0.708989, below the joint minimum 0.711961. The construction gives 0.727585. **Neither number proves a loss.** The missing argument uses the shape of the complex overlaps.

### Which refined outcomes can attain the joint minimum?

Use one scalar amplitude row $z$ across the three possible inputs and $c_k=\sum_j\omega^{-kj} z_j/\sqrt3$. Refinement to scalar rows cannot increase any overlap. Recall the two triangle inequalities in [82O](sharedtriple.md),
$$
 \sum_{i<j}|z_i z_j|
 \ge |c_0^2-c_1c_2|\ge |c_0|^2-|c_1||c_2|.
$$
For $0<\mu<t_*$ both inequalities must be equalities in each row of an optimum. Equality in the final Cauchy–Schwarz sum also requires $\sqrt{q_2}|c_1|=\sqrt{q_1}|c_2|$ row by row.

* With three nonzero entries all products $z_i z_j$ must point the same way. The three amplitudes have a common phase, so $|c_1|=|c_2|$. The unequal weights force both to vanish. The row is constant. A single nonzero entry is impossible for the same reason.
* With two nonzero entries cycle to $(u,v,0)$. A real ratio $u/v$ is excluded as before. Equality requires $c_1c_2/c_0^2=1-3uv/(u+v)^2$ to be positive real. Since $u/v+v/u$ is real and $u/v$ nonreal, $|u|=|v|$. Write $v/u=e^{i\theta}$. Positivity gives $2\cos\theta>1$. On $-\pi/3<\theta<\pi/3$ the ratio $|c_1|/|c_2|=\cos(\theta/2-\pi/3)/\cos(\theta/2+\pi/3)$ increases strictly from zero to infinity. Thus the phase is unique and positive. It equals $\arg(g_\mu-s_\mu)$ by the attaining example in 82O.

Consequently every refined optimal row is proportional to one of four rows. This rigidity uses genuinely unequal, nonzero residual Fourier weights.

### An early result would have to lie on a straight segment

Refine a first outcome to a scalar row with amplitudes $z_i$ and probabilities $p_i=|z_i|^2$. Summing the final row Gram matrices for this outcome alone gives
$$
 H_{ij}=\bar z_i z_j (G_b)_{ij}
$$
by completeness on the late pulse. Here $G_b$ has unit diagonal and cyclic entries $g_b$. By the four possible shapes, for cyclic edges $ij$ one would also have
$$
 H_{ij}=x+y_{ij}e^{i\theta},\qquad
 p_i=x+y_{ij}+y_{ki},\qquad x,y_{ij}\ge0 .
$$
Here $x$ is the common weight and each $y$ is the weight on either end of its edge. Taking squared magnitudes on the two edges touching $i$ and subtracting shows that unequal edge weights require
$$
 (1-r_b^2)p_i=x(1-2\cos\theta).
$$
The left side would be positive and the right side nonpositive. This also handles missing labels. All edge weights equal some $y$, so all $p_i=x+2y$ are equal and positive on a nonzero branch.

Multiply the three cyclic entries. The first row phases cancel, so $[(x+y e^{i\theta})/(x+2y)]^3=g_b^3$. Both candidate arguments lie between 0 and $\pi/3$. Thus
$$
 g_b=\frac{x+y e^{i\theta}}{x+2y}.
$$
This lies on the line through 1 and $g_\mu=s_\mu+(1-s_\mu)e^{i\theta}/2$. But $g_t$ follows a curved arc. Indeed
$$
 1-g_t=(1-\omega)\int_0^t e^{-3u/2} e^{i\sqrt3 u/2}\,du .
$$
For $0<b<\mu<t_*$ the angles in the integral from $b$ to $\mu$ are strictly ahead of those from 0 to $b$ except at the endpoint. Their full spread is below $\pi$. The two integral directions differ, so $1-g_b$ and $1-g_\mu$ cannot be collinear. No nonzero first branch can meet the requirement.

### Why an infinite list of outcomes cannot remove the gap

Both local input spans have dimension at most three. Refine each local positive measurement to unit rank-one directions carrying nonnegative weights. Conditioning on the first direction leaves a linear average of a continuous row cost over the second directions. A normalized mixture describes a trace-one Hermitian moment and one real cost, in dimension at most nine. Carathéodory's theorem gives at most ten directions for the same moment and cost. Restore the total weight, equal to the span dimension. At the first stage use as atoms a unit direction and a complete such second measurement including its weights. This parameter set is compact, allowing zero weights. Apply the same argument again. Equivalently the first mixture lies in the convex hull of a compact set even for a continuous record. Positive matrix densities can be taken relative to the trace measure and split by their square root. Thus after refinement a finite minimum exists. Excluding equality gives a strict gap even in the infimum. Its size in the dim case is still open.

**Optical scope.** A pulse consumed slice by slice by displacement and photon counting, with an arbitrary classical controller, must respect a cut at any fixed consumed signal energy $0<a<\min(\mu,t_*)$. A slice crossing it can be divided proportionally, with the displacement amplitude split in the same square-root ratio. Independent Poisson counts sum to the old count. Ignore the intermediate report for control until that slice ends. Unused energy can be discarded. This embeds the old record in a refinement of a two-part strategy, even if earlier choices determined the sizes. It gives a uniform obstruction for such finite strategies and limits of their scores at fixed $\mu$. Coherent storage, cross-cut optical interference or shared entanglement would change the premise. With just two labels a first projection onto one label on each part attains the product overlap.

## An error count with a numerical floor

For a second diagnostic require exactly one excluded label. Under uniform priors the least probability of excluding the true one on a single part is [Diebra et al., Eq. (5)](pulsecut-protocol.md)
$$
 e(t)=\tfrac13\left[\max(0,\sqrt{q_{\max}}-\textstyle\sum_{k\ne\max}\sqrt{q_k})\right]^2.
$$
In a two-part receiver the error is at least $3e(a)e(b)$. For first outcome likelihoods $p_i$, every second measurement's sum of three weighted error probabilities is at least $\min_i p_i$ times the minimum unweighted sum $3e(b)$. Summing the minima of the first likelihoods gives at least $3e(a)$, since choosing the least likely label is an exclusion strategy. Divide by three.

This product argument even allows finite rounds of classical messages in either direction. At a node use the three **unnormalized** conditional states at each bench, carrying each local path probability in their traces. For each bench let $E$ minimize the sum of error probabilities without the prior factor. After a local instrument, the sum of child values for that bench is at least its current $E$, since the instrument followed by locally optimal exclusions is one allowed measurement. The other bench is unchanged. Products of the two $E$ values therefore sum to at least their parent product. At a leaf the error weight for the named label is the product of its two local traces, each at least the corresponding $E$ by the constant-answer strategy. This proves the same floor, including shared classical randomness by conditioning. The qualitative perfect-exclusion obstruction is [prior work](pulsecut-protocol.md).

At $a=b=0.25$, $e(a)=0.02730884$ and the floor is 0.002237319. The ideal joint [three-output table](pulsecut-records.csv) has a different exact zero in each row. With independent uniform labels, count absent or invalid reports as errors. Reject separate readings at **at most one error among 2,992 launches**. With absolute rate uncertainty 0.000020 on either prediction the binomial size is at most 0.009982 and power for the specified joint detector at least 0.99827. See [exact and simulated risks](pulsecut-trials.csv). This assumes independent identically distributed trials. Check preparation overlap, spectral side channels, reference agreement, drifts and record integrity before using that allowance. For example an average input trace-distance bound and a bound on corrupted labels add directly to the rate allowance. Verify physical isolation of the two parts and the absence of ancillary communication. The assumed precision is a design target. A failed joint implementation leaves the bound intact. Passing this test would show a limitation of that separate-reading model under the calibrations, without certifying affinity optimality or a deviation from quantum mechanics.

## Reproduction and meaning

Run `python3 LocalExchange/pulsecut.py` in the [recorded environment](README.md#replay), seed 82019. Explicit conditional projections reproduce the constructed scores within $10^{-9}$. Independent random bases on each portion and each branch give [192,000 checks](pulsecut-checks.csv). Dividing putative first-outcome Gram matrices entrywise by $G_b$ must yield a positive matrix of rank one for a classical cut. [Constrained searches](pulsecut-rank.csv) with trace three and 18 starts per case found residual 0.02326 at mean 0.25 split equally and essentially zero for either empty portion. These distances are diagnostics, **not** bounds on the affinity gap. Signed Fourier interference independently checks the one-part exclusion error. The trial simulation uses 30,000 repetitions per population.

One curved line explains why a written account fails in this idealized task. Its coordinates are state overlaps. The drawing assigns no position in spacetime. The same curvature follows directly from the conventional coherent state inner product. A classical observer allowed exact access to the incident complex field would violate the preparation and readout assumptions. The next question is how little coherent memory can preserve the joint measurement.
