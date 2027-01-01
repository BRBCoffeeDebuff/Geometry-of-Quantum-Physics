# 82O · The exact overlap of a symmetric triple

[Index](README.md) · [Prior work and test design](sharedtriple-protocol.md) · [Program](sharedtriple.py) · [Data](sharedtriple-data.csv) · [Other triples](sharedtriple-held.csv) · [Grid](sharedtriple-grid.csv) · [Rows](sharedtriple-rows.csv) · [Precision](sharedtriple-precision.csv) · [Trials](sharedtriple-trials.csv) · [Replay](README.md#replay)

The gap in the [three-pulse calculation](phasecircle.md) closes. For three equally spaced phases of a coherent pulse with mean excitation 0.25, a separately tuned meter for each pair can reach overlap **0.687289**. One fixed meter can reach **0.711961** and no lower, whether we score the average or the hardest pair. More overlap means more difficulty telling the settings apart.

The best meter has a simple description. One answer tells us nothing about the phase. Each of the other three rules out one setting. On this dim pulse the uninformative answer occurs about 42.39% of the time. Count it. On the remaining trials the other two possibilities have equal probabilities for equal priors. The overlap is therefore $0.423922+0.576078/2$.

The best probability of an uninformative answer in the problem of **ruling out one state without error** was [already known](sharedtriple-protocol.md). The question here allows every meter, including meters that never rule anything out. The short lower bound below shows why none of them improves the overlap score. It also recovers the [two-mode optimum](trinecost.md) without the earlier triangle construction.

![Best single meter compared to tuning each pair and the exact excess overlap on a dim coherent phase circle](sharedtriple.png)

## Statement

Take three pure unit vectors with Gram matrix $G_{ij}=\langle\psi_i,\psi_j\rangle$ satisfying $G_{01}=G_{12}=G_{20}=g$. Allow all complete positive quadratic measurements, with all failures included. For any pair let $F_{ij}=\int\sqrt{dP_i\,dP_j}$ be the unsquared classical affinity of the two outcome laws.

Write $q_0,q_1,q_2$ for the eigenvalues of $G/3$ with $q_0$ largest. They are nonnegative and sum to one. Set
$$
 r=|g|,\qquad s=\max\{0,q_0-(\sqrt{q_1}+\sqrt{q_2})^2\}.
$$
For the uniformly weighted orbit $s$ is the minimum inconclusive probability for unambiguous state exclusion by [Diebra et al., Eq. (6)](https://arxiv.org/pdf/2503.02568#page=3). The overlap solution is
$$
 \boxed{\displaystyle
 \min\frac{F_{01}+F_{12}+F_{20}}3
 =\min\max_{i<j}F_{ij}
 =\max\{r,\ q_0-\sqrt{q_1q_2}\}
 =\begin{cases}
 r & r\le1/2,\\
 (1+s)/2 & r>1/2 .
 \end{cases}}
$$
Each minimum uses a single meter common to all three inputs. In the first region the expression $(1+s)/2$ alone is wrong. For orthogonal inputs $s=0$ and the optimum is zero.

## Lower bound in one identity

Use $\omega=e^{2\pi i/3}$. By multiplying each input $j$ by a power $\omega^{kj}$, rotate $g$ by a cube root of unity and cycle the Fourier coordinates so that the constant coordinate has largest weight. Write $g=q_0+q_1\omega+q_2\omega^2$ in this convention. This just changes unobservable phases of the kets.

Refine the meter to scalar amplitude rows on the input span. A row is a triple $z=(z_0,z_1,z_2)$ of output amplitudes, one for each input. Summing $\bar z_i z_j$ over rows gives $G_{ij}$. Refinement can only decrease overlaps by Cauchy–Schwarz. For continuous measurements take the matrix density relative to the trace measure and split its positive square root into rows. Replace row sums by integrals.

For one row put $c_k=\sum_j\omega^{-kj} z_j/\sqrt3$. The three Fourier columns have squared norms $3q_k$ by the Gram identity. Expanding the following difference cancels the pure squares.
$$
 c_0^2-c_1 c_2=z_0z_1+z_1z_2+z_2z_0 .
$$
The products here have **no conjugation**. Taking absolute values gives the row bound
$$
 |z_0 z_1|+|z_1 z_2|+|z_2 z_0|
 \ge |c_0^2-c_1c_2|
 \ge |c_0|^2-|c_1||c_2|.
$$
Sum and divide by three. Cauchy–Schwarz gives $F_{\rm avg}\ge q_0-\sqrt{q_1q_2}$. Each pair also has the usual lower bound $r$ by the triangle inequality applied to $G_{ij}$. The largest overlap is at least the average.

## Matching meter

The root-of-unity expression gives
$$
 4r^2-1=3\big[q_0-(\sqrt{q_1}+\sqrt{q_2})^2\big]
                \big[q_0-(\sqrt{q_1}-\sqrt{q_2})^2\big].
$$
The second factor is nonnegative by the ordering. Thus $r>1/2$ precisely when $s>0$ (the possible zero second factor occurs at $q_0=q_1=1/2,q_2=0$ or its exchange). Also
$$
 r^2-(q_0-\sqrt{q_1 q_2})^2
 =(\sqrt{q_1}-\sqrt{q_2})^2
  \big[(\sqrt{q_1}+\sqrt{q_2})^2-q_0\big].
$$

Use the same amplitude $\sqrt{s}$ on all three inputs at one port. The remaining Gram matrix has diagonal $v=1-s$ and cyclic entry $d=g-s$. If $s>0$, the remaining Fourier weights are $q_0-s,q_1,q_2$, so the first identity after rescaling gives $|d|=v/2$ for $v>0$. If $s=0$, $|d|\le v/2$ already. Take $a^2=(v+\sqrt{v^2-4|d|^2})/2$, $a\ge0$, and $b=d/a$ for $a>0$. Use $a=b=0$ if $v=0$. The columns of
$$
 Y=\begin{pmatrix}
 \sqrt s&\sqrt s&\sqrt s\\
 a&b&0\\
 0&a&b\\
 b&0&a
 \end{pmatrix}
$$
have Gram matrix $G$. Matching Gram matrices define an isometry from the input span because every linear combination has the same squared norm before and after. Measuring the output index implements the meter on that span. Each pair has overlap $s+|d|$, exactly the claimed bound. The three weights for the noncommon outputs on the dim side are cyclic permutations of $(v/2,v/2,0)$. For $r\le1/2$ this is the earlier [three-output construction](phasecircle.md), with possibly unequal nonzero weights.

In matrix language this gives the [Balan et al. cost](sharedtriple-protocol.md) $\gamma_+(G)=3+6F_{\rm opt}$, since the squared sum of absolute entries in each row consists of the row norm squared plus twice its three pair products in absolute value. In the [convex roof convention](trinecost.md) the coherence concurrence of $G/3$ is $2F_{\rm opt}$. These are equivalent optimizations.

## Coherent light and a limiting check

For amplitudes $\sqrt\mu\,\omega^j$ the number expansion gives $g=\exp(\mu(\omega-1))$ and
$$
 q_k=e^{-\mu}\sum_{n\equiv k\ \mathrm{mod}\ 3}\frac{\mu^n}{n!}.
$$
Reorder or rotate as needed. Near vacuum $q_0=1-\mu+O(\mu^2)$, $q_1=\mu+O(\mu^2)$ and $q_2=\mu^2/2+O(\mu^3)$. Thus
$$
 F_{\rm opt}-r=\mu/2-\mu^{3/2}/\sqrt2+O(\mu^2).
$$
Vacuum has no loss. The gap also vanishes from $\mu=2\log(2)/3$ onward. The two-mode weights $(1-p,p,0)$ give $1-p$ for $p\le1/2$. A number-only meter has overlap one for every pair of the coherent inputs, even where a tailored meter achieves the separate optima.

## Reproduction and attempts to falsify

Run `python3 LocalExchange/sharedtriple.py` in the [recorded environment](README.md#replay), seed 82015. The code computes the common port weight a second way by intersecting $|g-s|=(1-s)/2$ with the real axis after phase rotation. It checks all columns, the reconstruction of the isometry and held-out permutations including rank loss. At $\mu=0.0001$ a direct quadratic formula initially left a $7.13\times10^{-6}$ isometry residual, above the $10^{-8}$ tolerance. Computing in the residual weight $v$ from the two small Fourier sectors reduces it to $3.04\times10^{-12}$. [Both results are retained](sharedtriple-precision.csv). Tiny displayed zero Poisson tails can be floating-point underflows.

The [row tests](sharedtriple-rows.csv) search 450,000 complex, almost real and sparse triples. The independent linear program rotates trial meter directions in the Fourier basis and enforces completeness without using the proposed outputs. At $\mu=0.25$ this search gave 0.716247. The earlier [52,003-orbit search](phasecircle-grid.csv) gave 0.712069, about 0.000108 above the solution. Finite search costs are upper estimates. The lower bound uses no grid. For 0.25 the exact excess is 0.024672, inside the earlier interval from 0.006797 to 0.024780.

For an engineered four-output check, use independent equally probable phases at mean excitation 0.25. The conclusive fraction is 0.576078. If a controller independently erases 10% of conclusive labels into the common outcome it becomes 0.518470. Count invalid shots as inconclusive. Reject the calibrated unerased prediction below 0.547274. With absolute error at most 0.002 per predicted probability, 3,205 independent shots suffice for one-sided size and miss probability below 1% by Hoeffding. The table simulates 30,000 repetitions per model. Independently check the source power, phase, loss and each claimed zero by preparing its excluded input. This rate test diagnoses the specified erasure. It cannot certify the bound or that a label really rules out an input.

**Assessment.** An ideal positive quadratic meter is a conventional quantum apparatus. A classical isometric encoding gives the same normalized output powers, with a separate sampling rule needed for trials. Geometry pays here by turning a large measurement search into one identity and four outputs. It has not shown that ordinary optical components can implement that isometry on coherent states. The next test concerns those physical restrictions.
