# 28E · Three launches can hide what every pair misses

[Plan](../RESEARCH_PLAN.md) · [Prior work and protocol](train-protocol.md) · [Calculation](train.py) · [Verified signs](train-bounds.csv) · [Complete examples](train-data.csv)

Keep the three sources after they pass one by one through the same pair of empty oscillators. Keep each source together with the column that tells which port it could have fed. Wait until all three passages are over to decide what to measure.

**Any two registers, considered on their own, admit a mixture of independent preparations. All three together need an entangled state.** Indeed, in one ideal example they need genuine three-party entanglement. Even randomly deciding which register to leave independent of the other two cannot reproduce this state.

![The three measured pairs have positive separability margins. A single calibrated three-register test detects the selected example and misses another entangled example.](train.png)

An ordinary memory would also correlate records. This example goes further because alternatives such as “first and third” and “second and third” can interfere. The way they interfere must agree with the alternatives in which the third source stayed full. Keeping these alternatives coherent exposes a constraint that disappears when a register is discarded.

The general phenomenon is known. [Miklin, Moroder and Gühne](train-protocol.md) even gave an example whose pair data collectively certify genuine entanglement. Here we check a specific driven system and give a joint readout. The registers interact through shared receivers in the past. The calculation invokes no remote influence, faster light path or extra time dimension.

## Two reproducible examples

Use the [resonant coupling](urn.md), two modes, initial vacuum, one excitation in each fresh source. An area A is an integrated coupling angle, with link area $A/\sqrt 2$. Use the following triples.

| Areas in units of π | 1 and 2 margin | 1 and 3 | 2 and 3 | Finding for the three registers |
|---|---:|---:|---:|---|
| $3/4,\ 15/8,\ 5/8$ | .124314 | .003943 | .010998 | Genuinely tripartite entangled in the specified ideal state |
| $29/16,\ 29/16,\ 29/16$ | .020739 | .077789 | .077096 | Entangled across the first versus the other two |

A pair margin is $P_0P_2-|Z|^2$ after ignoring the remaining register, using [the definitions and explicit product mixture of 28D](when.md). Every positive margin in this table certifies separability of the corresponding pair for this family. These pairs can remain correlated. No claim about their joint compatibility as a fully separable triple follows.

## A small calculation instead of a 27-dimensional density matrix

First allow m ports and an arbitrary receiver state $\rho$ with known total K. Keep equal links and degenerate branch frequencies, coherent controls fixed before launch, orthogonal source levels and a fresh source-column register each time. For a binary string x of length L, write $A_x$ for the product of the centers' survival amplitudes at zeros and addition amplitudes at ones. At step t the occupation number n is K plus the number of previous ones. In the resonant case these factors are respectively

$$
\cos(B_t\sqrt{(n+m)/m}),\qquad -i\sin(B_t\sqrt{(n+m)/m}),
$$

where $B_t$ is that pulse's area. For a chirp use the two-state amplitudes of [28B](bright.md). The scalar matrix and the actual state are

$$
\tau_{xy}=A_x\overline{A_y}\,{\bf1}_{|x|=|y|},\qquad
R=\int Q_K(z)V_z^{\otimes L}\tau(V_z^{\otimes L})^\dagger d\mu(z).
$$

Here $|x|$ counts ones. The local map $V_z$ leaves the full-source state unchanged and replaces a transfer by a label in direction $\bar z$. For the same total s the receiver operators are the same normalized string of s creation operators, regardless of the occupied times. Contract their products against symmetric coherent states as in [28C](urn.md). Different s have orthogonal receiver totals. This proves the formula entry by entry, with one shared normalized weight $Q_K$. In contrast, making the time record removes every off-diagonal of $\tau$, giving an explicit fully separable mixture. Recording a transfer is a physical operation in this comparison.

A partial trace over any launch commutes with the local isometry integral because $V_z^\dagger V_z=I$. Thus every two-site marginal has the form of 28D with a possibly reduced coherence. The table follows by adding the squared amplitudes and cross products with the same ignored bit. The [program](train.py) constructs the separable pair mixtures and checks against partial traces of the full evolution.

### A certificate for the complete state

For $L=3$, transpose register 1. In the resulting matrix take the compression on the orthonormal basis

$$
|000\rangle,\qquad m^{-1/2}\sum_i|ii0\rangle,\qquad
m^{-1/2}\sum_i|i0i\rangle ,
$$

where i ranges over active labels. This gives the principal submatrix of $\tau^{\Gamma_1}$ on binary strings 000, 110, 101 multiplied on both sides by $\operatorname{diag}(1,m^{-1/2},m^{-1/2})$. Indeed the transposed occupied label in the first factor is conjugated, so each matched sum contracts to $\sum_i|z_i|^2/\sqrt m=1/\sqrt m$. Internal direction and seed coherence disappear from this test.

The bottom two-by-two block has rank at most one. Expanding the determinant gives

$$
-\frac{|A_{100}|^2}{m^2}
\left|A_{010} A_{101}-A_{001} A_{110}\right|^2 .
$$

Any strictly negative value excludes separability across this cut. The determinant is below −.00346 for the first example and below −.000418 for the second. The obstruction is a change of an amplitude ratio when another transfer occurs. No inference from the sign of a small floating point eigenvalue is needed.

### Why the first case is stronger

A state is biseparable if it is a mixture of pure states product across possibly different cuts. A negative partial transpose across each cut individually does not generally exclude such a mixture. Here a local symmetry removes that ambiguity.

For the first two times, the ratio $A_{100}/A_{010}$ equals $A_{101}/A_{011}$. Both early histories have one addition by the time pulse 3 begins, so their common final multiplier cancels. The four entries are nonzero. Multiply every active level on register 1 by $A_{010}/A_{100}$, leaving the full-source state alone. This invertible local filter makes the first two registers symmetric in every total sector. The one-addition terms agree and any two active labels carry the same direction. The filtered density matrix is therefore **supported** on the symmetric subspace of registers 1,2. Mere invariance of a density matrix under interchange would be weaker.

Every vector in a positive pure-state decomposition must lie in that support. A pure product across $1|23$ in the support has pure marginal 1, hence identical pure marginal 2, and therefore factors completely. The same argument holds for $2|13$. Thus any biseparable decomposition has to be separable across $3|12$. This is the [symmetric support argument of Augusiak et al.](train-protocol.md). Inverting the local filter preserves each separability class. No filter need actually be implemented.

Transpose register 3 of the original state. Compress on $|000\rangle$ and the **unnormalized** $\sum_i |i0i\rangle$. The determinant is

$$
|A_{000}A_{101}|^2-|A_{001}A_{100}|^2 .
$$

It lies between −.030568682645 and −.030568682644. The state cannot be biseparable. The same minor is positive for the equal pulses. The stronger proof does not settle that example. A perturbation outside the exact symmetric support also needs a separate robustness analysis.

[Integer arithmetic](train_bounds.py) independently encloses all signs in [this table](train-bounds.csv). It uses Machin's formula for π with alternating arctangent bounds, integer square roots and Taylor polynomials through degree 94 or 95 with remainder at most $10^{d+1}/(d+1)!$ on $|x|\le10$. It suppresses the common $(-i)^s$ in each sector. Interval operations round outwards on a grid of spacing $10^{-190}$. A first grid of $10^{-48}$ was too coarse for the smallest polynomial coefficients and the nonzero check failed. That run was inconclusive. The refined proof uses all coefficients and rounds reported endpoints outward again.

## One prospective measurement and its limits

Use a trusted local quantum circuit. Calibrate pulse areas, resonance, equal coupling, initial vacuum, three single-excitation sources and independent retrieval of the three full registers. Keep all events. First and second pulses can exchange one excitation with storage. After all three pulses, perform the following joint measurement on the registers only.

Let v be the normalized vector with [these coefficients](train-analyzer.csv) in the three-vector compression basis. They are approximately $(-.626274,.321890,.710048)$. Measure

$$
W=-\left(|v\rangle\langle v|\right)^{\Gamma_1}/r,\qquad
r=\max(|v_0|^2,(|v_1|^2+|v_2|^2)/m).
$$

Here $r=.3922185$ is the largest squared Schmidt coefficient, so the spectrum of W is in $[-1,1]$. One can program a basis rotation and record its eigenvalue, including zero for unused states. The partial transpose converts the projector into a Hermitian **observable**. No physical transposition is proposed. Its terms preserve total number. A positive mean excludes separability across $1|23$ under a trusted measurement, including every fully separable input.

The [scan](train-scan.csv) screened 128 equal and 4,096 variable triples. Of these, 49 and 856 respectively met the pair and witness thresholds. The chosen variable triple maximized the normalized score in its eligible grid. This is design work using the stipulated Hamiltonian. Freeze this one analyzer before independent data. The [fixed settings](train-fixed.csv) predict +.284337 in the selected state, −.151296 after recording times and −.079081 on equal pulses. Even an entangled example can give a negative result when the analyzer is fixed. The Note 12 chirp also fails to trigger this particular witness in the held-out binary case. Reoptimizing each row of [the numerical checks](train-data.csv) is a different test.

With independent .92 registration, symmetric sign confusion .02 and missing runs scored zero, the predicted mean is .251127. Verify response, including coherent crosstalk, phase drift and any population outside the intended sectors using separate calibration data. Bound additional absolute mean bias by .010. For one prospective fixed test reject the separable-cut null above $.010+\sqrt{2\log(100)/n}$. With **563 independent three-launch runs** the cutoff is .137904, size at most .01 and nominal worst-case power at least .95 by the bounded-score inequality. Calibration effort is additional. A positive score alone cannot certify genuine tripartite entanglement without support information. The interval proof concerns the exact prepared model. Imperfect preparation or a timing record can invalidate that premise.

**Numerical checks.** Independent occupation evolution, coherent-direction integration and matrix compression agree to within $2.3\times10^{-12}$ on the nine selected checks. All claimed separable pair reconstructions agree within $1.9\times10^{-13}$. The held-out three-mode seed no longer has all three separable marginals. [Full scalar state](train-state.csv) · [Figure code](train_plot.py).

**Simplicity.** Eight ordered temporal amplitudes predict this test instead of reconstructing the 728 real parameters of a general three-qutrit density matrix. The determinant tests need fewer entries still. This is a shortcut within standard quantum mechanics, based on the supplied source spectrum, pulse dynamics, matched links and quantum probabilities. It does not explain those premises. A difference between readings collected in time and a coherent final reading should not be interpreted as a minimum travel time for light.
