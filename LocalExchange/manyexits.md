# 73L · How separate counts constrain local recovery

[Index](README.md) · [Prior work and test design](manyexits-protocol.md) · [Program](manyexits.py) · [Data](manyexits-data.csv) · [Isometries](manyexits-checks.csv) · [Leakage](manyexits-edge.csv) · [Controls](manyexits-controls.csv) · [Power](manyexits-power.csv) · [Trials](manyexits-trials.csv) · [Replay](README.md#replay)

**Three sites light up on 25%, 15% and 10% of launches.** The input on these calibration launches is equally likely to be either of two orthogonal signals. What can one site recover when we send in half an entangled pair instead?

If the write preserves the input as a quantum state across exactly those three two-state sites, the first site has a best possible pair return of **72.86%**. We need no details of the write interaction to predict that number. A model that makes an extra copy of the output string can reproduce every count, including the full joint pattern, while the best return drops to **37.5%**. Testing phase is essential.

![The allowed return widens away from the minimum total occupation. At right the count and correlation intervals overlap for a coherent wave and separate for a copied route.](manyexits.png)

The geometry is simple. One direction is available for the configuration in which all sites look empty. A second orthogonal signal has to use other configurations. To keep the mean number of occupied sites as small as possible, it can use only configurations with one occupied site. A superposition of those alternatives is a shared wave. Which direction lights up on an individual launch still uses the quantum measurement rule.

## Exact allowed interval from separate counts

Assume a qubit isometry V into exactly n qubits. All other systems factor out in a fixed state. Site i has a fixed two-outcome orthonormal basis with probability $x_i$ of the second label on uniform input. Write $y_i=\min(x_i,1-x_i)$. Calling the less likely label occupied allows arbitrary original label conventions. These are fixed-basis probabilities, **not** eigenvalues of reduced states.

Define $F_i$ as the best probability of returning the original maximally entangled pair by a deterministic quantum decoder on site i alone. It receives no reports or other sites. Set
$$
 h(r)=\frac{(1+\sqrt r)^2}{4},\qquad
 L_i=\max\left(0,1-2\sum_{j\ne i}y_j\right),\qquad U_i=2y_i .
$$
Then the counts are possible exactly when $\sum_j y_j\ge1/2$. For any one chosen site i, the **entire possible interval** is
$$
 \boxed{h(L_i)\le F_i\le h(U_i).}
$$
Every intermediate value is achieved with exactly the same fixed-basis counts. This describes one site's range at a time. The sites cannot in general choose their scores independently. The guarantee concerns optimal recovery. Actual phase alignment still needs calibration.

### Why there is a minimum

Let $\Pi=VV^\dagger$ be the rank-two code projector and $|v\rangle$ the product of all more probable labels. In state $\Pi/2$ the probability of v is at most $1/2$. Thus the mean count is at least $1/2$. More precisely, if K counts departures from v,
$$
 \sum_i y_i-\tfrac12 =
 \tfrac12(1-\langle v|\Pi|v\rangle)
 +\sum_{k\ge2}(k-1)\Pr(K=k).
$$
Both terms are nonnegative. This gives separate stability estimates for missing the vacuum direction and for multiple departures. The identity is a simple instance of the [minimum principle and the known qubit selection rule](manyexits-protocol.md).

At equality, the image contains v and its orthogonal partner is a superposition of strings differing at exactly one site. Up to choosing the signal basis and relabeling outputs the isometry takes the form
$$
 |0\rangle\mapsto |0\ldots0\rangle,\qquad
 |1\rangle\mapsto\sum_j \sqrt{r_j}\,e^{i\theta_j}|1_j\rangle,\qquad
 r_j=2y_j,\quad\sum_j r_j=1 .
$$
Here $|1_j\rangle$ has a single 1. The input basis singled out by v need not equal the original pair of calibration labels. These phases are not fixed by the counts. With two sites this is the [usual asymmetric phase-covariant cloning map](manyexits-protocol.md). The score here is a Bell return rather than equatorial state fidelity.

### Lower and upper bounds away from equality

For the lower bound the complement of i is in its frequent product state with probability at least $1-\sum_{j\ne i}y_j$ by a union bound. Apply [73K](oneexit.md) to that one direction, using monotonicity and the trivial $1/4$ guarantee. This gives $h(L_i)$.

For the upper bound the channel from the input to i is a qubit channel. By the [unitary recovery theorem](oneexit-protocol.md) it suffices to maximize the overlap of its joint state with the reference over all maximally entangled vectors. For clarity, one can average any qubit decoder with its simultaneous input and output spin flip. This replaces each Kraus matrix D by its partner $Y D^* Y$ in the second half of the mixture, where Y is Pauli Y. The two Bloch linear parts agree and translations have opposite signs. Translations do not contribute to Bell overlap for a maximally mixed reference. The resulting unital qubit decoder is a mixture of unitaries, so some unitary does at least as well.

Write a candidate entangled vector in the fixed site basis as $(|u,0\rangle+|w,1\rangle)/\sqrt2$ with orthogonal reference unit vectors u,w. The two corresponding diagonal entries of the actual joint state are at most $1/2$ and $y_i$, by the reference and site marginals respectively. Positivity bounds the magnitude of the off-diagonal entry by their geometric mean. Thus the overlap is at most $(\sqrt{1/2}+\sqrt{y_i})^2/2=h(U_i)$.

### Why nothing is missing from the interval

For any $r_i\in[L_i,U_i]$, distribute $1-r_i$ over the other sites with $0\le r_j\le2y_j$. The total capacity suffices by definition. Use the shared wave above with these weights. Its local channels are amplitude damping up to phases, with optimal scores $h(r_j)$ by [73K](oneexit.md). Each reduced state has two populations $r_j/2$ and $1-r_j/2$. The desired $x_j$ lies between them. A local rotation with squared sine $(x_j-r_j/2)/(1-r_j)$ realizes that reading if $r_j<1$. For $r_j=1$ the reading is already $1/2$. These rotations leave the best scores invariant. This also proves sufficiency of the count condition.

The interval for r has width at most $2(\sum y_i-1/2)$. Near the endpoint $r=0$ its conversion to a return interval has square-root sensitivity. A small absolute uncertainty in the counts is especially important there.

## Deliberately broken controls

1. Copy the physical output string to an inaccessible register. Every computational-basis probability is unchanged. The local phase terms with the reference vanish. With $r_1=.50$ the best remaining return is $(1+r_1)/4=.375$. This violates the count prediction for three complete sites. A hidden register carrying the entire input can even leave **all** listed sites empty.
2. Give the first site four physical states and count only whether it is in state zero. The two-state upper bound fails. For signal $|\psi\rangle$, write
$$
 \sqrt{1-x}|0\rangle|\psi\rangle+
 \sqrt{x/3}\sum_{j=1}^3|j\rangle\sigma_j|\psi\rangle
$$
with the three Pauli matrices. Decode the first register into two qubits by sending label j to $(\sigma_j\otimes I)|\Omega\rangle$, including $\sigma_0=I$, then discard the second decoded qubit. Contracting with the Bell pair gives return $(\sqrt{1-x}+\sqrt{3x})^2/4$. At $x=.25$ it reaches .75, above the binary .72855. This is an achievable score. No assertion of optimality in the larger class is needed.
3. A coherent phase change leaves the counts and the **best** possible return unchanged. It changes the response of a particular analyzer. The [controls](manyexits-controls.csv) and the sign error in [73K](oneexit-switch.csv) distinguish the two.

## A test without guessing a decoder

Choose site one in advance. Measure three individual occupations on fresh uniform inputs and nine reference–site correlation settings on independent entangled inputs. The settings are pairs of Pauli X,Y,Z. Define $C_{ab}=\langle\sigma_a\otimes\sigma_b\rangle$. Independently calibrate the input pair, axes, detection system, site dimension, and access to all environments. Use a local apparatus. Record missed events under a specified binary assignment and include the induced bias. A large uncharacterized loss invalidates this comparison.

The correlation matrix of a maximally entangled vector ranges over orthogonal matrices of determinant $-1$. The overlap is $(1+\operatorname{Tr}C^T O)/4$. For singular values $s_1\ge s_2\ge s_3$ of C, orthogonal alignment gives
$$
 F_1=\big(1+s_1+s_2-\operatorname{sign}(\det C)s_3\big)/4.
$$
For positive determinant a reflection costs at least $2s_3$, since an orthogonal reflection in three dimensions has trace at most one. Flipping the smallest direction attains that cost. A zero determinant has $s_3=0$. This calculation optimizes the decoder even for the tagged qubit channel.

With N trials per setting set $t=\sqrt{\log(24/.001)/(2N)}$. By Hoeffding and a union bound, radii $.002+t$ for each occupation and $.004+2t$ for each signed correlation give simultaneous coverage at least .999 under the bias assumptions. Increase each estimated $y_j$ by the occupation radius, capped at .5, to widen both bounds conservatively. For C, the overlap error is at most $3\sqrt3(.004+2t)/4$ by Frobenius Cauchy–Schwarz, uniformly over O. Reject if even the maximal count sum falls below .5 or if the two closed score intervals do not meet. These are parts of one simultaneous test. Additional choices of target region, sample size or device need an allocated family error budget.

In the [simulation](manyexits-trials.csv) with 100,000 trials at each of 12 settings, the counts allowed .70624 to .74081. The wave gave .70423 to .75153 from correlations. The tagged device gave .35240 to .39969, rejecting the exhaustive pure write. [Power estimates](manyexits-power.csv) apply the same radii twice to encompass sample displacement and interval construction. For the specified tag, 10,000 per setting, or 120,000 launches, suffice for at least .999 rejection probability. The smaller designs with zero reported guarantee may still reject. The controls share count data and are not multiple independent confirmations.

[Program](manyexits.py), seed 73012. [242 constructions](manyexits-data.csv) sweep the interval. [560 other checks](manyexits-checks.csv) include arbitrary complex isometries and exact single excitations. [160 leakage cases](manyexits-edge.csv) add coherent simultaneous occupation. The correlation and quaternion optimizations agreed within $7\times10^{-16}$. An initial run evaluated a theoretical zero as $2.22\times10^{-16}$ before taking its square root and failed the absolute tolerance. The program normalizes positive lower arguments under $10^{-14}$ to zero at that edge. Nonzero perturbations are tested separately.

**Assessment.** The shared single-excitation description is especially simple at the minimum. The exact interval extends the comparison off that minimum. It assumes a quantum input qubit, rank-one alternatives at each site and a closed isometry. A binary display alone supplies none of these guarantees. An occupied site need not carry a fixed energy or action, and the argument does not select an individual outcome.
