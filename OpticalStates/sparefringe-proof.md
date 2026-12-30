# An exact compatibility test for three complex interference measurements

[Reader](sparefringe.md) · [Checks](sparefringe-check.md) · [Literature and protocol](sparefringe-protocol.md)

## Controls and observations

Take the [random assignment in 55F](litshare-proof.md) for one fixed ordered triple of distinct scalar inputs $x_1,x_2,x_3$. At site $l$ use a local isometry $U_l(x)$ followed by one fixed yes or no measurement. Include all blanks and environment outputs in the coherent implementation. The sites may have arbitrary shared state. The input choice is independent of that state. Define $p$ as the probability of zero or multiple active flags and $a_i$ as the unconditional probability of a unique report in slot $i$, so $\sum_i a_i=1-p$.

For the uniformly sampled spare, let $\rho_l$ be its original marginal and define the three complex numbers

$$
C_{jk}=E_l\,\operatorname{tr}\rho_l U_l(x_j)^\dagger U_l(x_k),\qquad
(j,k)=(2,3),(3,1),(1,2).
$$

A coherent control of the **actual** two responses and a phase $\theta$ in the second arm gives bright probability $(1+\operatorname{Re}(e^{i\theta}C_{jk}))/2$. This is the ordinary interference law. Average complex numbers before taking magnitudes. Calibrating a different implementation with the same classical transition probabilities need not give this fringe.

For perfect counts, the following conditions characterize existence for these averaged data alone with unrestricted local controls and shared memory,

$$
a_i\ge0,\qquad \sum_i a_i=1,\qquad |C_{jk}|\le a_i\quad(\{i,j,k\}=\{1,2,3\}).
$$

At positive error the necessary bounds include

$$
\sum_{\rm cyclic}(|C_{jk}|-a_i-p)_+
\ \le\ H\ \le\sqrt{18p(1-p)},\quad
\sum_{\rm cyclic}|C_{jk}|\le1+2p+\sqrt{18p(1-p)}.
$$

Here $H$ is the sum of the absolute **subnormalized** cross fringes between the unique reporting input and each dark input, resolved by original triple result and averaged over assignment. Finer conditioning may increase the measured sum, up to the same upper bound. These positive-error bounds need not be optimal.

## Proof

Measure the original three flags and consider the conditional state of one spare. Average eventually over all original outcomes and assignments. As in [the replacement proof](litshare-proof.md), substituting the spare in any one slot gives another uniform test. Let $e_j$ denote the conditional failure probability for substitution in slot $j$. It has expectation $p$. Conditional on a unique original flag in slot $r$, the spare must say yes for $r$ and no for each $k\ne r$ to avoid errors.

Purify the spare's conditional state, retaining the purifying system. The conditional complex overlap $c_{rk}$ of the two output vectors has magnitude bounded by

$$
|c_{rk}|\le \sqrt{(1-e_r)e_k}+\sqrt{e_r(1-e_k)}
\le\sqrt{e_r}+\sqrt{e_k}.
$$

Insert the yes and no projections and apply Cauchy–Schwarz twice. This is the usual relation of interference to distinguishability on this subensemble. Summing both cross magnitudes costs at most $2\sqrt{e_r}+\sum_{k\ne r}\sqrt{e_k}\le\sqrt{6\sum_j e_j}$. Integrating on the unique events and using Cauchy–Schwarz gives $\sqrt{6(1-p)3p}$. Combining some of these events before taking magnitudes only reduces this bound by the triangle inequality.

Without selection the conditional states recover the spare marginal by locality. For a given pair $(j,k)$ the events where the other input $i$ reports, or there is an error, contribute at most $a_i+p$ in magnitude. The remaining terms are cross fringes. Triangle inequalities give the claims, including the separate zero-error limits.

Conversely draw a shared classical label $i$ with probability $a_i$. Each site recognizes input $x_i$ and rotates a blank qubit to yes. The other two inputs both give no, with relative phase of mean phasor $C_{jk}/a_i$ in this sector. Any point in the unit disk is a mixture of two unit phasors. A sector with zero weight can be omitted. All these maps extend to controlled unitaries. Exactly one lamp lights. Only sector $i$ contributes to $C_{jk}$. This proves sufficiency with arbitrary complex phases, and supplies an explicit realization for each admissible point. For example one can choose all three magnitudes equal to $1/3$ with a uniform label. This is a claim about average records, without constraints tying the three controls to a common generator.

## Scope of the comparison

Repeated identical inputs must induce identical controls. Two identical ones have fringe one, so at zero error only the other input can report. Three identical inputs are impossible. If distinct settings are freely programmable, arbitrary relabeling of those three values preserves the entire test. In particular $C_{jk}=0$ for every pair is compatible with every probability vector $a$. A single measurement of fringes alone cannot infer a deposit. An unrecorded program tag during operation, lost during calibration, breaks the premise. A model of actual undivided optical input would have to justify the three prescribed local messages.
