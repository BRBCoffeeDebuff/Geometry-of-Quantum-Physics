# 28D · What the time of a transfer can hide

[Plan](../RESEARCH_PLAN.md) · [Prior results and frozen test](when-protocol.md) · [Record model](urn.md) · [Solver](when.py) · [Cases](when-data.csv) · [Scan](when-scan.csv)

Send two fresh sources through the same apparatus, one after the other. Each source can leave one excitation behind. Suppose we find just one new excitation at the end. Did it come from the early source or the late one?

We can read the sources to find out. Alternatively, keep them intact and combine the two possible histories so that their amplitudes add or cancel. The two experiments can have **exactly the same transfer counts** and very different interference. The common random direction that predicted the recorded labels in [28C](urn.md) still helps. The allocation of transfers to times now needs its own quantum state.

![A second pulse can transfer better when the receivers are empty. In those intervals the two launch registers are entangled. Reading the transfer time removes the difference between the two interference outputs.](when.png)

## A rule for two coherent pulses

Measure the second pulse on separate calibration shots. Compare its transfer probability with the receivers in their original number sector and with one more excitation stored. An occupied oscillator couples more strongly, yet the stronger drive can carry the system **past** complete transfer and back again.

For identical ports, a fixed initial total, perfectly coherent pulses and a first pulse with some chance of either result, the two launch registers are entangled **exactly when the second pulse transfers better with the original total**. This phrase refers to registers kept after the interaction. The two launches interact through the same receivers. It is an ordinary memory effect in time and offers no mechanism for spacelike signalling.

At the marked point, let each receiver begin empty. A resonant first pulse transfers half the time. The second pulse transfers with probability .835359 from vacuum and zero from the one-excitation sector. Here is what a joint instrument would see per pair in the ideal calculation.

| Result | Coherent | Time recorded, record ignored |
|---|---:|---:|
| Neither source transfers | .082321 | .082321 |
| Both transfer | 0 | 0 |
| One transfer, difference output | .915829 | .458840 |
| One transfer, sum output | .001850 | .458840 |

An independent-output mixture can put at most half the total probability in the difference output. The narrow claim is about such mixtures even allowing a shared random variable. A common ray plus a **joint** state of the times reproduces the observations exactly. A classical mechanism allowed to communicate or simulate the joint instrument is outside this separability comparison.

## Proof including arbitrary stored directions

Keep the [same oscillator assumptions](bright.md). No individual measurements between pulses. The sources and columns no longer interact after their own passage. One register per passage includes a state $|0\rangle$ for full source and central column, or $|i\rangle$ for empty source and active column i. Losing access to either source can reveal the time to the environment. The total number in source and receivers is conserved. Controls and readout are supplied.

Let the first pulse have survival and addition amplitudes $(f,g)$ at total K. The second has $(h,j)$ at K and $(u,v)$ at $K+1$. These are complex two-level amplitudes from [28B](bright.md), each pair of unit squared norm. The four ordered temporal amplitudes in the order neither, late only, early only, both are

$$
(fh,\ fj,\ gu,\ gv).
$$

Write their squared moduli as $P_0,P_L,P_E,P_2$. Different total additions leave orthogonal receiver sectors. In the one-addition sector let $Z=\gamma(gu)(fj)^*$, allowing uniform relative dephasing or phase error with $|\gamma|\le1$. Define a two-qubit matrix $\tau$ with these four diagonal entries and only the off-diagonals $\tau_{10,01}=Z$ and its conjugate.

For a direction z, define a local isometry $V_z$ sending $|0\rangle$ to the full-source state and $|1\rangle$ to $\sum_i\bar z_i |i\rangle$. The actual two-register state is

$$
R=\int Q_K(z)\,(V_z\otimes V_z)\tau(V_z\otimes V_z)^\dagger\,d\mu(z).
$$

To see this, follow each temporal branch before tracing receivers. In either one-addition history the final receiver map for label i is exactly $a_i^\dagger/\sqrt{K+m}$ independent of time, after removing the temporal amplitude. In the two-addition history multiply two such maps in order with the second denominator $\sqrt{K+m+1}$. Contraction with the symmetric coherent states as in [28C](urn.md) yields the same direction on each occupied register. In particular it preserves the early-late cross term. This step uses degeneracy, common links and phases with no extra time tag in the receivers. The integral is an exact finite identity. Neither asymptotic cloning nor a hidden photon path is needed.

### An exact separability test for this family

All four weights are accessible by counting, and $Z=\sum_i\langle i0|R|0i\rangle$ by two phase quadratures of matched interference. Then

$$
\boxed{\quad R\ \text{is separable across the two launches}\quad\Longleftrightarrow\quad |Z|^2\le P_0P_2.\quad}
$$

**Necessity.** Transpose the second register in its fixed basis. Every separable state remains positive because transposition preserves positivity of each local factor. Restrict its quadratic form to $|00\rangle$ and the unnormalized vector $|I\rangle=\sum_i|ii\rangle$. The cross entry has modulus $|Z|$. The diagonal entries are $P_0$ and the expectation of swapping the two internal labels on the double sector. The latter is at most $P_2$ and equals it here by symmetry. Positivity of this two-by-two form proves the inequality. This direction works even outside the model.

**Sufficiency.** Positivity of $\tau$ gives $|Z|^2\le P_LP_E$. When Z vanishes, $\tau$ is already a mixture of basis products. Otherwise phase-average the unnormalized product

$$
\left(\sqrt{P_0}|0\rangle+\frac{Z}{\sqrt{P_L}}|1\rangle\right)
\otimes\left(|0\rangle+\sqrt{P_L/P_0}|1\rangle\right).
$$

Multiply both occupied levels by the same phase and average the projectors over the three cube roots of unity. This keeps exactly the required coherence. Its diagonal is $(P_0,P_L,|Z|^2/P_L,|Z|^2/P_0)$. Add the remaining nonnegative basis weights. This constructs $\tau$ as a separable state, so the shared mixture of local isometries also gives a separable R. No low-dimensional sufficiency criterion has been assumed for the larger registers.

Set $a=|g|^2$, $b=|j|^2$, $c=|v|^2$. The signed gap is

$$
|Z|^2-P_0P_2=a(1-a)\big[|\gamma|^2b(1-c)-(1-b)c\big].
$$

At perfect coherence this reduces to $a(1-a)(b-c)$. A first pulse with certain outcome, an exact time record, or $b=c$ removes the strict inequality. The result generalizes the familiar [single-mode check](when-protocol.md) under these specified hypotheses. The coherence criterion alone is only a witness for a general measured state.

## How to try to break it

Use a local energy-matched circuit with one source level spacing $\hbar\omega$ and one column per passage. Repeat on fresh pairs. Pulse areas are integrated angular coupling times time. Use the [resonant convention](urn.md), two receivers, $A_1=\pi/4$, $A_2=2\pi\sqrt{2/3}$. The relevant amplitudes are $\cos(A\sqrt{(n+2)/2})$ and $-i\sin(A\sqrt{(n+2)/2})$. They give negative real Z. Rotate each matched pair $|i0\rangle,|0i\rangle$ into its difference and sum, leaving zero and double states alone. Such a rotation conserves total source excitation. It mixes **both source and column** degrees of freedom. Recombining the columns alone fails because the two source states are orthogonal.

Let the registered score be +1 for difference, −1 for every other result. Its ideal expectation is $-2\operatorname{Re}Z-P_0-P_2$. The separability bound is zero by the arithmetic-geometric mean inequality. This linear test is sufficient for rejection only. With a quarter-turn phase slip the simulated score drops from .831659 to −.082321 with exactly the same entanglement. A second quadrature and a separate count basis would estimate the full criterion. These are diagnostics, outside the one planned rejection test.

Calibrate vacuum purity, equal links, carrier phase, source retention, mode overlap and sign readout independently, including the four temporal basis states and known coherent inputs. Test storage drift and cross-coupling during the analyzer. Losing events preferentially in the sum output can fake a signal. With .92 independent registration, .02 symmetric sign flips, zero score for missing pairs and at most .010 further mean error, the nominal mean is .734521. For one fixed test use **59 independent pairs** plus calibration. Reject a separable input to the calibrated analyzer above $.010+\sqrt{2\log(100)/59}=.405104$ rounded. The one-sided bounded-score inequality gives size at most .01 and power at least .95 since $59\ge 2(\sqrt{\log100}+\sqrt{\log20})^2/(.734521-.020)^2$. These guarantees require the stated calibration bounds. An observed excess would reject separability under those conditions. The test uses a trusted joint instrument.

## Numerical audit and limits

[Full propagation](when.py) concatenates all occupation amplitudes before tracing anything. The check independently lifts two scalar rotations by exact Haar moments and constructs separable states on the indicated side. [86 cases](when-data.csv) plus [301 scan points](when-scan.csv) include fixed and mixed inputs, the chirp, zero coupling, a four-mode holdout and dephasing just above and below its critical value. The 385 in-family settings include 168 positive gaps above $10^{-9}$. Full-state and constructive errors were below $1.1\times10^{-12}$. Every positive gap above that decision tolerance gave a negative partial transpose. At the nontrivial equality point the smallest eigenvalue was about $-1.1\times10^{-16}$. Replacing creation by equal steps or scaling the last link to .7 breaks the predicted state by .209 and .231 respectively in maximum entry. [Figure generator](when_plot.py).

**Accounting.** The full output lives in dimension $(m+1)^2$. Four weights summing to one and one complex coherence suffice for this decision. At perfect coherence three transfer probabilities suffice. The standard cavity dynamics already explains them. This shortcut does not derive the initial quantum state, excitation unit, probability rule, irreversibility or a physical minimization over times. It identifies precisely where the previous description by measured histories loses information.
