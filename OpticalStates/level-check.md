# 38N · Checks on the storage bound

[Reader](level.md) · [Proof](level-proof.md) · [Instrument](level-test.md) · [Search and protocol](level-protocol.md)

## Replay

Use the [pinned environment](README.md#replay). From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/level.py
python3 -B OpticalStates/level_plot.py
~~~

The [solver](level.py) and [figure script](level_plot.py) are deterministic. No random seed or experimental data enter. The directory verifier rebuilds in a disposable copy. The figure uses the first nine rows of the [rank table](level-data.csv) and the curves $B_2=B^2+(1-B)^2$ and $B_2=B/\sqrt{2-B^2}$, the latter by varying translation strength $g$ in $b(x)=e^{-g^2 x^2/2}$.

## Independent calculations

1. Integrate the Gram kernel with probabilists' Gauss–Hermite weights normalized to unit mass, placing a square root of the weight on each side. With the ready projection removed this is the spectrum of the signal mixture. With the projection retained in the state space it checks the full geometric spectrum with ratio $(\sqrt{1+2g^2}-1)/(\sqrt{1+2g^2}+1)$.
2. Independently expand the coherent state at $gx/\sqrt2$ in the ordinary oscillator levels $1,\ldots,N$. Gaussian moments give zero for odd $i+j$. With $k=(i+j)/2$ integral the matrix is
$$
M_{ij}=\frac{(2k)!}{\sqrt{1+g^2}\,k!\sqrt{i!j!}}
\left(\frac{g^2}{4(1+g^2)}\right)^k .
$$
Diagonalize this matrix directly. The [grid](level-grid.csv) changes both cutoffs from 8 to 144 and compares each independently with the $N=144$ number calculation. At unit gain the first eight eigenvalues have maximum errors about $0.00105$ and $0.000154$ at 8. At 32 these fall to $2.62\times10^{-12}$ or less. At 64 they agree within $10^{-14}$. Gains $0,0.5,1.5$ are additional checks. The reported rank results use $N=128$.

There is also an analytic truncation control. Set $t=g^2/(1+g^2)$. The diagonal entries are bounded by $t^i/\sqrt{1+g^2}$ since $\binom{2i}{i}\le4^i$. Thus the omitted trace is at most
$$
H_N=\frac{t^{N+1}}{(1-t)\sqrt{1+g^2}}.
$$
Every ordered compressed eigenvalue underestimates its infinite counterpart by min-max, so the sum of all errors, padding with zeros, is bounded by $H_N$. For the ladder minimum the finite answer is a lower bound. A candidate upper bound uses the sorted finite eigenbasis followed by unchanged high number states. Its extra mean is at most $H_N(N+1+t/(1-t))$ steps. These are bounds on truncation alone. Floating-point arithmetic dominates the smallest tails. Negative apparent trace deficits at the scale of $10^{-16}$ are rounding. Treat comparisons as absolute to $10^{-9}$ on resolved probabilities.

The [optimizer components](level-vector.csv) agree with the squeezed odd recurrence within $10^{-12}$. The top two weights differ by about 0.11962, so near alignment matters. In their plane, rotating by angle $\theta$ from the optimizer loses $(\mu_1-\mu_2)\sin^2\theta$ per launch. Even $0.01$ rad costs about $1.2\times10^{-5}$. The [ladder](level-ladder.csv) includes the unoptimized reference. Grouping the first $d$ ordinary states into one level is a different observable from an ordinary ladder.

## Attempts to disprove the inference

The [width check](level-scores.csv) integrates a single broadened ensemble by adaptive quadrature and the independent-pair purity with a 96-by-96 Hermite sum. Agreement is within $10^{-10}$ for the five specified functions. The zero and spin controls give zero score up to numerical noise. A broader response gives a **negative** score despite infinite support. Thus the return test is sufficient for some exclusions and fails as a general count of states. The [sample calculation](level-test.csv) concerns real independent releases only.

The model needs one field coordinate, a calibrated generator scale, a pure reference and a test of that reference. Its geometric and conventional solutions share one oscillator's worth of active directions. Optimizing a designated level adds an arbitrary choice of subspace, while a direct oscillator measurement has a fixed basis. No comparison favors a new law of physics. The next issue is whether time-dependent **linear** couplings to a two-state receiver can imitate the nonlinear escape without assuming a prescribed response curve.
