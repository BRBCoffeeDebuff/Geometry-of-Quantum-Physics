# 29L · Completion, reversal and two phase probes

[Picture](overlap.md) · [Prior results](overlap-protocol.md) · [Solver](overlap.py)

One measurement asks how dark a port stays for a wave spanning two times. Another asks whether an unknown forward process can be used once to simulate a successful reverse operation. A third asks whether two incoming states encode the same phase sign. A positive matrix connects all three questions. The measured probabilities are different.

## 1. How much can a distant fringe change?

Take an n-state quantum channel preserving every named basis state exactly. Its isometry sends $|i\rangle$ to $|i\rangle|v_i\rangle$ with unit vectors $v_i$ because the first marginal is pure. Tracing the auxiliary system gives a channel $\rho\mapsto G\circ\rho$, entrywise multiplication with $G_{ij}=\langle v_j|v_i\rangle$. Conversely any positive semidefinite G with unit diagonal is such a Gram matrix. A balanced wave on i,j projected onto its orthogonal companion has error

$$
e_{ij}=\frac{1-\operatorname{Re}G_{ij}}{2}
=\frac{\|v_i-v_j\|^2}{4}.
$$

This assumes the correct matched phase and no loss. Averaging independent trials with unrecorded random phase diagonals gives a subset of these channels. It suffices to attain the examples below.

Let $E_a=n^{-1}\sum_i e_{i,i+a}$ with indices modulo n. Expand the vector sequence in orthonormal discrete Fourier modes. Set $p_m$ equal to the squared norm of mode m divided by n. Parseval gives $\sum_m p_m=1$ and

$$
E_a=\sum_{m=0}^{n-1}p_m\sin^2(\pi ma/n).
$$

For even n, $E_{n/2}$ is the total weight on odd frequencies. Each costs at least $\sin^2(\pi/n)$ in $E_1$. Thus if $E_1\le e$, then $E_{n/2}\le f=\min(1,e/\sin^2(\pi/n))$. This is the squared-chord form of a cycle spectral-gap argument [related to the even-cycle embedding bound](overlap-protocol.md). For equality use

$$
v_j=(\sqrt{1-f},\sqrt f\cos(2\pi j/n),\sqrt f\sin(2\pi j/n)).
$$

Equivalently do nothing with probability $1-f$ and use either sign of a one-turn phase ramp with probability $f/2$ each. All the neighboring errors and all the antipodal errors are individually equal within their classes. Thus the bound also describes the largest attainable **common** antipodal error under uniform neighboring limits. One isolated bad pair could be worse than a bound on its class average. The derivation uses a cyclic order, including the closing comparison. An open train has a different spectrum.

## 2. Overlapping input promises

Use [29K's one-call problem](reverse-proof.md) with unit weights. The reverse input may be any state supported on either endpoint of any allowed edge, including all their coherent combinations. Basis states are always allowed. The edge is unmarked. A circuit must give the required scaled transposed operation on every permitted state for every forward device. Include replacement channels which ignore their input and provide any density matrix $\sigma$ once. Their ideal success probability for input $\rho$ at scale c is

$$
s\operatorname{Tr}(\rho\sigma^T),\qquad s=n/c .
$$

In these cases every circuit reduces to a binary effect $0\le F\le I$ on the two independent supplied systems. Exact basis probabilities for $\rho=|i\rangle\langle i|$ and $\sigma=|j\rangle\langle j|$ require $\langle ij|F|ij\rangle=s\delta_{ij}$. Positivity kills every row and column with zero diagonal by the two-by-two minor inequality. Consequently F is supported on the matching vectors $|ii\rangle$, with matrix B satisfying $0\le B\le I$ and $B_{ii}=s$. Assume $s>0$. Let $G=\bar B/s$. The success expression becomes $s\operatorname{Tr}[(G\circ\rho)\sigma^T]$. Exact agreement for arbitrary states on each edge implies $G_{ij}=1$ there. The corresponding unit vectors coincide. They therefore coincide throughout every connected component. A component of size k forces B to have norm at least sk by compression. This proves

$$
c\ \ge\ n\max_{\rm components}k.
$$

Equality is attained by [29K's block construction](reverse-proof.md) with one block per component. This proves a cost statement. It does not require an arbitrary optimal circuit to act correctly across all missing edges for every possible device. A tag identifying the actual pair lets us use just one two-bin block and singleton blocks elsewhere for each call. This has scale $2n$ and is optimal by restriction to that edge. The argument uses exact saturation of positive minors, the same idea underlying [Tiranov et al.](overlap-protocol.md).

## 3. Sharp error curve on a ring

Keep basis matching exact. Require every replacement-channel success probability on an allowed two-bin input to differ from the target by at most $s\epsilon$. Maximization over $\sigma$ gives the operator norm of $(G\circ\rho)-\rho$. Its only nonzero entries are a conjugate pair of modulus $|1-G_{ij}||\rho_{ij}|$, so the maximum for this edge is $|1-G_{ij}|/2$. In particular $\operatorname{Re}B_{ij}\ge s(1-2\epsilon)$ for every edge. The bright/dark comparison alone measures the real part. The optimum below is real and meets the stronger requirement.

Let $A=(S+S^\dagger)/2$ for the one-bin cyclic shift S. Its eigenvalues in decreasing order are the sorted cosines $\lambda_j=\cos(2\pi m/n)$. Put $t=ns=\operatorname{Tr}B$ and define $L(t)$ by adding the first $\lfloor t\rfloor$ eigenvalues plus the fractional part of t times the next one, omitting that last term at $t=n$. Then

$$
t(1-2\epsilon)\le\operatorname{Tr}(AB)\le L(t).
$$

Indeed in the eigenbasis of A the diagonal entries of B lie between zero and one and sum to t. Allocating this total to the largest eigenvalues first maximizes the trace. Conversely choose B diagonal in Fourier modes, using precisely this allocation with ties shared equally. The opposite frequencies get equal shares. This B is real circulant with diagonal $t/n$ and adjacent value $L(t)/n$, so every link simultaneously attains the average. Therefore

$$
t_*=\max\{t\in[1,n]: L(t)\ge(1-2\epsilon)t\},
\qquad c_{\min}=n^2/t_*.
$$

At $\epsilon=0$ the scale is $n^2$. At $\epsilon=1/2$ it is n. For fixed $0<\epsilon<1/2$ and increasing n, $t_*/n$ tends to the unique $u\in(0,1)$ satisfying $\sin(\pi u)/(\pi u)=1-2\epsilon$. The decreasing cosine quantile is $\cos(\pi x)$, so the normalized partial sums converge by Riemann integration to $\sin(\pi u)/\pi$. Its ratio to u decreases strictly. For small positive tolerance after taking this limit, $u\sim\sqrt{12\epsilon}/\pi$. Exact agreement and agreement at fixed accuracy have different size dependence.

**Actual output.** Use F with matrix B on $|ii\rangle$ in the entangled-pair construction of 29K. Contraction gives the transposed operation applied to $G\circ\rho$, divided by c. This simulation is exact on basis states. On an edge the initial trace distance introduced before transposition is at most $\epsilon$. For an arbitrary forward channel the unscaled transposed output need not preserve trace or contract that distance. There is no uniform claim about the state after conditioning on an arbitrarily rare success. The lower bound for the approximate task uses success probabilities on replacements. The construction also realizes a specific controlled input error on all devices.

## 4. A sign test with no exact basis assumption

For a random oriented edge $i,j=i+1$ and $z\in\{1,i,-1,-i\}$ uniform, independently synthesize

$$
(|i\rangle+z|j\rangle)/\sqrt2,\qquad (|i\rangle\pm\bar z|j\rangle)/\sqrt2.
$$

Here i in the list of phases denotes the imaginary unit. The two inputs are a product conditional on the preparation. Average the two sign ensembles separately, obtaining $\rho_+,\rho_-$. For a single edge, their difference is $(|ii\rangle\langle jj|+|jj\rangle\langle ii|)/2$ since the first and second moments of z vanish. On averaging edges the difference is A divided by n on the matching subspace and zero elsewhere.

For **any** binary analyzer with positive-guess effect F, the success rate for the fair bit is $1/2+\operatorname{Tr}[F(\rho_+-\rho_-)]/2$. No basis promise or calibrated s is used. The optimum is the [Holevo–Helstrom value](overlap-protocol.md)

$$
P_*=\frac12+\frac1{2n}\sum_m \max\{\cos(2\pi m/n),0\}.
$$

Select all positive Fourier modes of the matching subspace. For n = 8, $P_* = 1/2+(1+\sqrt2)/16$. With a known edge the single-edge difference has eigenvalues $\pm1/2$, giving $3/4$. An incoherent basis analyzer sees identical diagonals. If only phases $\pm1$ are used, the second moment survives, contributing a different two-dimensional block on $|ij\rangle,|ji\rangle$ for each edge. Each adds a positive eigenvalue $1/(2n)$, hence an extra .25 overall. This explains the failed control without assuming side information.

**Implementation failure preserved.** Initially filling half the modes by count gave .625 at three bins against the exact $2/3$. For odd n a fractional cutoff can include negative modes or omit positive ones. The [table](overlap-sign.csv) keeps that rule in column “half”. The corrected implementation selects by sign. The [design](overlap-cost.csv) uses 377 launches at upper null .65288835 and lower alternative .748. The binomial result is independent of numerical simulation. In 20,000 [synthetic batches](overlap-trials.csv) rejection frequencies were .805% and 96.35%, with Monte Carlo standard errors .063 and .133 percentage points.

## 5. Reproduction and limits

[Code](overlap.py) checks fractional mode filling against a linear program using the eigenvalues of the real cycle matrix. It builds full two-input density matrices and compares their trace norm with the proposed projection. [Random instruments](overlap-gates.csv) check the full retained matrix by tensor contraction. A separate [linear program](overlap-distant.csv) optimizes the antipodal error and compares it with real Gram vectors. [Cut tests](overlap-links.csv) use graph connectivity and the candidate matrix norm. Seeds 2912121 and 2912122, deterministic tolerance $10^{-9}$, no time-step error. Additional sizes and controls are diagnostics. [Replay](README.md) uses a disposable directory.

The holographic question here concerns a boundary storing temporal coherence. The argument uses a supplied mode space, coherence rule, linear probability law and preparation phase reference. No gravitational holographic duality, spacetime metric or law of individual action transfer follows.
