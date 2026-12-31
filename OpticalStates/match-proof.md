# 36F · Sharp constants for a binary test of spectral phase

[Read first](match.md) · [Sources and fixed comparison](match-protocol.md) · [Measurement](match-check.md)

## One-sided design criterion

Use the [36E harmonic model](phase-proof.md). The known reference operation is identity after undoing ideal phases. Choose one fixed joint state, possibly mixed and entangled with a spectator, and one fixed binary measurement. It must pass the unchanged state with probability one. Let $f$ be its failure probability after an unknown device. It can be estimated by repeating the same experiment. Assume ideal responses in the theorem. The sent signal has mean energy at most $B>0$ in fundamental units. A budget for the rest of the apparatus would define a different problem.

Find the smallest common $C$ such that
$$
 D_E\le C\sqrt E\, f^{\theta/2}
$$
for **all** $E>0$ and phase lists. $D_E$ is the largest probability change over arbitrary joint signal tests at sent mean energy at most $E$. Put $s=1/\theta>2$, $t_j=|1-u_j|^2/4$ and $a=(2/C)^{2/\theta}$. This $a$ is a dimensionless design parameter local to this proof, unrelated to the action calibration.

A reversal of harmonic $j$ alone gives $D_E\ge2\sqrt{(E/j)(1-E/j)}$ for $0<E<j$. Sending $E$ down to zero proves the necessary condition
$$
 f_j\ge a j^{-s}\quad\text{on each single reversal}. \tag{1}
$$
In particular $a\le1$. Conversely the sufficient condition
$$
 f\ge a j^{-s} t_j\quad\text{for all }j\text{ and every phase list} \tag{2}
$$
gives the proposed bound. Indeed $|1-u_j|/j=2\sqrt{t_j}/j\le2(f/a)^\theta$ since $t_j\le1$ and $\theta<1/2$. Apply [36E, Eq. 3](phase-proof.md#sharp-bound-for-the-geometric-distance). Condition (1) alone need not imply (2) for correlated inputs.

## Two exact solutions

For each resource class use the indicated cost function
$$
 h_{\rm wave}(x)=-\tfrac14\log(1-x),\qquad
 h_{\rm any}(x)=\tfrac12(1-\sqrt{1-x}).
$$
Let $a_*$ be the largest $a\in[0,1]$ satisfying
$$
 \sum_{j\ge1} j h(a j^{-s})\le B . \tag{3}
$$
Then the exact optimum is $C_*=2a_*^{-\theta/2}$. The sums converge for $a<1$ because both functions are $x/4+O(x^2)$ at zero. They are strictly increasing and continuous there by domination on compact subintervals. At one take their monotone limits. The unrestricted solution can saturate there and the coherent solution cannot. For $\theta\ge1/2$ any positive floor in (1) requires infinite mean, as in 36E. With zero budget every phase is invisible.

**Lower bound for all inputs.** Purify the preparation. The ideal pass operator on the enlarged space is a positive contraction accepting the purifying column with probability one. It acts as the identity on that column, so the failure chance on any changed column is at most one minus squared overlap. On a reversal this is $4p_j(1-p_j)$ where $p_j$ is the chance of odd occupation in the sent harmonic. From (1) we need $p_j\ge h_{\rm any}(a j^{-s})$. Mean occupation is at least odd probability. Sum the resulting costs over $j$, with no independence premise on competing probes.

**Attainment for all inputs.** Prepare the tensor of columns
$$
 \sqrt{1-q_j}|0\rangle+\sqrt{q_j}|1\rangle,\qquad
 q_j=h_{\rm any}(a_* j^{-s}).
$$
The product exists in bosonic Fock space since $\sum q_j<\infty$, for example by the Cauchy criterion on vacuum-extended finite products. Project onto the original product, giving one binary answer. Independent per-mode comparisons combined by a logical AND give the same probability. Then
$$
 f=1-\prod_j(1-4q_j(1-q_j)t_j)
 =1-\prod_j(1-a_*j^{-s}t_j).
$$
It satisfies (2). Every single-reversal floor is attained. No spectator improves the common constant under this budget. This includes a possible advantage in choice of measurement because the lower bound allowed every one-sided test.

**Coherent wave and classical mixtures.** For a pure coherent wave of harmonic occupations $x_j$, the largest one-sided failure on reversal is $1-e^{-4x_j}$ by the same overlap argument. For a classical mixture of coherent inputs, even with a classical record of the chosen waveform, each component of nonzero weight has to pass unchanged almost surely. The averaged failure is bounded by $1-e^{-4\mathbb E x_j}$ by concavity. This also covers a spectator state conditionally independent of the signal given the classical label. It does not assume a coherent quantum superposition of different preparations is a classical mixture.

It follows that $h_{\rm wave}$ is necessary. Set $x_j=h_{\rm wave}(a_*j^{-s})$ and perform the coherent match. Its failure probability is
$$
 f=1-\prod_j(1-a_*j^{-s})^{t_j}.
$$
For $0\le t\le1$, $1-(1-x)^t\ge tx$ by the tangent inequality to the concave power at 1. Therefore (2) holds. In contrast, an allocation proportional to $j^{-s}$ exactly optimizes the **logarithm** of the pass rate in 36E. The difference is at the bright end. Both prescriptions have the same tail to leading order at a given $a$.

**Why test joint phase lists?** A superposition of $|00\rangle$ and $|11\rangle$ with equal weights responds perfectly to either single reversal. Two simultaneous reversals pass with certainty. So do opposite phases. No vanishing bound in that failure rate is possible on these two modes. This control also illustrates why independent tests on one harmonic at a time cannot certify a whole uncharacterized source. A diagonal mixture gives no warning at all. The optimal product proof relies on its specific structure, with an independently known wave or state in each harmonic.
