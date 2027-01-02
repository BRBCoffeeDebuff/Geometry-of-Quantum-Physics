# 89H · A whole-step scan can conceal fractional changes

[Index](README.md) · [Prior work and test design](delaywork-protocol.md) · [Program](delaywork.py) · [Data](delaywork-data.csv) · [Histograms](delaywork-histogram.csv) · [Scan](delaywork-scan.csv) · [Controls](delaywork-controls.csv) · [Precision](delaywork-precision.csv) · [Budget](delaywork-trials.csv) · [Replay](README.md#replay)

**A perfect staircase in the phase scan can coexist with half steps in two energy measurements.** Prepare a coherent wave in three equally weighted input levels. Scan the delay as finely and as long as desired, and read both components of the interference. The answer is exactly the one expected for equally likely increases of zero, one and two units. Yet if an instrument measures energy first and again at the exit, **two thirds of the changes are halfway between steps**.

The first energy measurement removes the phase relations that made the wave avoid certain outputs. These are different experiments on the same preparation. No hidden trajectory has been assigned two incompatible answers. Ordinary quantum mechanics predicts both sets of results.

![An exact match to the integer phase scan and the sequential histogram on the same input preparation](delaywork.png)

A useful control costs only a change in timing. On each launch, before the experiment begins, randomly wait zero, one third or two thirds of a cycle. At a full-cycle comparison the warning probability changes from zero to two thirds in the example. Randomizing the start erases exactly the interference between different input energies. In contrast, changing only the delay being scanned never exposes the discrepancy.

## Apparatus and the assumed scale

Take the input and output frequency generators A and B in units of an independently calibrated angular frequency $\Omega$. For an energy interpretation assume the corresponding physical energies are $J_*\Omega A$ and $J_*\Omega B$ with the same energy zero and a positive action scale $J_*$. This is a physical hypothesis to calibrate. For ordinary quantum evolution $J_*=\hbar$. The frequency observations below would be unchanged if the energy scale were changed while the generators stayed fixed. An external drive supplies work. No claim of an isolated energy-conserving implementation is used.

Let S be a fixed isometry for the whole input space and let $P_i,Q_j$ project on the different frequencies $a_i,b_j$. Include any other output labels and keep all trials. First compare two paths with dimensionless delay $t=\Omega T$,
$$
 e^{-itB}S\psi,\qquad S e^{-itA}\psi .
$$
The complex overlap, linear in the second entry, is
$$
 G_\psi(t)=\langle S\psi,e^{itB}Se^{-itA}\psi\rangle
  =\sum_{ij} e^{it(b_j-a_i)}\langle Q_jS\psi,Q_jSP_i\psi\rangle .
$$
The minus probability is $(1-\operatorname{Re}G)/2$. A quarter-turn of the reference supplies the other component. This is the known [Kirkwood–Dirac characteristic function](delaywork-protocol.md). Its coefficients can be complex. In our counterexample **all of them are nonnegative** at the tested starts.

On a separate ensemble measure the initial energy, operate S, then measure the final energy. In units of $J_*\Omega$ the sequential change $b_j-a_i$ now has joint weights $\|Q_jSP_i\psi\|^2$. This is the usual two-projective-measurement prescription. It describes the change of system energy in the specified driven operation, with the first measurement performed. Calling it the supply's measured loss would require a separate balance check.

The [earlier order comparison](delaylift.md) uses a true scalar phase difference per sector. Nothing there implies that an arbitrary coherent converter behaves as a classical random translation. In particular the [three-zero probe](threedark.md) assumes a shift which persists during the entire control. A matching one-reference scan alone cannot justify using that model.

## How much of the sequential histogram can be missed?

Take $a_k=d-1-k$, $k=0,\ldots,d-1$, one populated vector per level, $\psi=\sum_k\sqrt{p_k}|k\rangle$, with all $p_k>0$. Any fixed phases can be included in the basis vectors. The start at phase s gives $\psi_s=e^{-isA}\psi$ and the dephased input is $D=\operatorname{diag}(p_k)$. Given any menu of starts, let $\Pi$ be the projector onto their span. Require, for every tested s, the full complex scan
$$
 G_{\psi_s}(t)=\sum_k p_k e^{itk}\qquad\text{for every real }t.
$$
Allow arbitrary output spectra and degeneracies. Then the **largest possible sequential probability of a noninteger change** is exactly
$$
 1-\operatorname{Tr}(D\Pi).
$$
For a single start this is $1-\sum p_k^2$. For equal populations and r distinct phases modulo one turn it is $1-\min(r,d)/d$. Each additional independent start removes one dimension. Distinct starts are independent through d by the Vandermonde determinant. The formula for a general D uses the actual span, so counting settings alone is insufficient in that case.

**Necessity.** Already at $t=2\pi$ the measured minus probability is
$$
 \|\,\sin(\pi B)S\psi_s\,\|^2
$$
since $e^{-2\pi iA}=I$. A zero implies that the output lies in the integer spectral space. Write R for the pullback under S of the projector onto noninteger output frequencies. Thus $0\le R\le I-\Pi$. The sequential fractional probability is $\operatorname{Tr}(DR)$ because input levels are integers. This proves the bound.

**Attainment, even with the complete scans.** Route the span into an output band at $b=d-1$ and its orthogonal complement into a band at $b+\eta$, where $0<\eta<1$. Keep the dimensions, so the routing can be unitary. At each tested start $S\psi_s$ lies entirely in the first band. Thus the overlap is $e^{itb}\langle\psi_s,e^{-itA}\psi_s\rangle$, exactly the required function. Its joint coefficients for the first band are $p_k$ and those for the second vanish. The sequential meter instead sees $R=I-\Pi$. The individual changes are k or $k+\eta$, all nonnegative. The model permits changes beyond $d-1$ by $\eta$. A prior independent hard ceiling there would exclude part of this example.

For $d=3$ and one equally weighted start, send the uniform input vector to a level at 2 and its two orthogonal directions to a doubly degenerate level at 2.5. Each first energy reading prepares a basis state. It reaches level 2 with probability $1/3$ and level 2.5 with probability $2/3$. Consequently each whole-step bin has weight $1/9$ and each half-step bin has weight $2/9$. Degeneracy is convenient here. Distinct output levels with the same fractional part also work for the complementary directions.

A more general single-scan bound does not require consecutive input frequencies. Group $v_w=\sum_{b_j-a_i=w}Q_jSP_i\psi$. Each different term for one gap has a different output frequency, hence $\|v_w\|^2$ is its sequential probability. The Fourier weight in G is $\langle S\psi,v_w\rangle$. Its squared modulus bounds the sequential probability from below by Cauchy–Schwarz, as in [76L](repeatrange.md). The construction above attains that lower bound simultaneously for all the integer weights on a single start.

## A robust check

A start chosen uniformly among $2\pi l/d$ for $l=0,\ldots,d-1$ gives exactly D on average, by the finite geometric sum. This statement holds for arbitrary populations. Thus **the entire averaged scan equals the characteristic function of the sequential histogram**. This is finite dephasing, related to [established charge counting](delaywork-protocol.md). At a full turn the averaged warning probability w obeys
$$
 \Pr_{\rm seq}\{\operatorname{dist}(\Delta,\mathbb Z)\ge\delta\}
 \ \le\ \min(1,w/\sin^2(\pi\delta)),\qquad 0<\delta\le1/2 .
$$
Here $\Delta$ is the dimensionless sequential change. For alternatives confined to half steps and whole steps w is exactly the fraction on half steps. Misses at arbitrarily tiny displacements cannot be bounded from finite precision alone.

**Sharp result for imperfect starts.** Suppose only full-turn warning upper bounds $e_s$ are given. For an arbitrary menu the sharp upper limit for the fraction at distance at least $\delta$ is the maximum of $\operatorname{Tr}(DR)$ over
$$
 0\le R\le I,\qquad
 \langle\psi_s,R\psi_s\rangle\le e_s/\sin^2(\pi\delta).
$$
The preceding argument gives necessity. For sufficiency use the isometry $v\mapsto(\sqrt{I-R}\,v,\sqrt R\,v)$ with the two outputs at b and $b+\delta$. For equal inputs and r orthogonal tested starts the optimum is
$$
 1-\frac1d\sum_{s\ {\rm tested}}
 \left[1-\min(1,e_s/\sin^2(\pi\delta))\right].
$$
Indeed optimize the diagonal in that basis and take R diagonal to attain it. For a nonorthogonal menu, one can bound the objective by $\sum_s \mu_s e_s/\sin^2(\pi\delta)+\operatorname{Tr}(D-\sum_s\mu_s|\psi_s\rangle\langle\psi_s|)_+$ for any nonnegative multipliers, where the last trace sums positive eigenvalues.

**Calibration failure.** Three starts at zero, .001 and .002 radians are exactly independent. Yet in the three-level example their largest warning probability is less than .00000267, while the fractional sequential rate is still $2/3$. Exact rank is a poor guide to laboratory precision. The equally spaced starts are well conditioned.

## One test and reproduction

Select a blinded converter implementing either the three-level construction or a device mapping every input basis vector into the level at 2 with its own orthogonal label. Keep the same input and output spaces by allowing unused dimensions. Both have the same initial coherent scan. With random starts from the three equally spaced settings, test the control minus output at one full turn. The two predictions are $2/3$ and zero. Above $1/3$ classify as the half-step converter. With independent trials and total probability bias at most .02, 16 launches suffice by Hoeffding for each error below .05. These are two simple models. A positive rate alone identifies neither its cause nor a new action scale.

For an upper limit, zero warnings in 598 ideal randomized trials give a one-sided 95% upper limit below .005 on w, hence below .01 on the fraction displaced by a quarter unit or more. Add worst-case error to the warning limit before dividing. Check the clock, input spacings, phase stability, endpoint energies, branch loss, trigger accounting and output support separately. Independently compare the sequential histogram on fresh preparations. A trigger with an unknown result must enter the uncertainty budget. A change in S with the start phase or a drifting source breaks the comparison. All other cases are numerical diagnostics.

Run **python3 -B LocalExchange/delaywork.py** in the [replay environment](README.md#replay). The script uses the two path vectors directly, propagates individual energy eigenstates in a separate calculation and compares their resulting characteristic functions. It tests two, three and seven equal inputs, a four-level nonuniform example, a .21 offset, conditioning and finite leakage. Seed 8908 gives 30 further random unitaries. Rounding gaps to nine decimals before computing the Fourier sum failed the registered tolerance, with errors up to $4.34\times10^{-9}$. Retaining the original differences reduced them below $5\times10^{-15}$. Both versions are in the [precision log](delaywork-precision.csv).

**Decision.** A phase-shift histogram can be perfectly positive yet fail to predict sequential energy changes. An independent randomized start repairs that inference in this model. The number of independent measured records and the demand for energy calibration have increased. A time geometry alone has not fixed the action scale. The next question is whether an isolated supply can perform the counterexample without carrying a coherent time reference.
