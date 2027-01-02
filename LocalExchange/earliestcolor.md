# 91H · How far the phase arrows have walked

[Index](README.md) · [Prior work and test design](earliestcolor-protocol.md) · [Program](earliestcolor.py) · [Data](earliestcolor-data.csv) · [Mean wait](earliestcolor-time.csv) · [Perturbations](earliestcolor-control.csv) · [Power](earliestcolor-power.csv) · [Loss](earliestcolor-loss.csv) · [Replay](README.md#replay)

**Half the pulse has arrived. Is half the answer available?** Take a train of 16 identical time bins. Put one photon in the whole train. In one preparation every bin has the same phase. In the other the phase advances by a sixteenth of a turn per bin. The two complete signals can be distinguished perfectly. Halfway through, an instrument that never names the wrong one can already have answered on at most **17.96%** of all launches.

The drawing on the right is the entire calculation. Draw a small arrow for each arrived bin, in the direction of the phase difference. Give each arrow length equal to the bin's common probability. The length of the walk so far minus the straight distance from its start gives the earliest possible success fraction. A single receiver can meet that limit at every bin boundary. It keeps one optical mode for the next step.

![Earliest reliable decisions and the polygon of phase differences for a train with one full phase turn](earliestcolor.png)

This is a limit on **information about the prepared signal**. Two nonoverlapping energy receipts would supply that information. The converse does not follow. Neither a port name nor a modulator's work proves a particular heat deposit. The two preparations below are phase patterns on the same bins. They do not have the separated within-bin carrier labels allowed in [91G](sparecolor.md).

## From a walk to a causal bound

Two equally likely pure one-photon inputs have complex amplitudes $a_j,b_j$ on orthogonal arriving modes, with $|a_j|^2=|b_j|^2=p_j$ and $\sum p_j=1$. There is no preparation label elsewhere. At the end of bin $k$ set
$$
 P_k=\sum_{j\le k}p_j,\qquad z_k=\sum_{j\le k}\bar a_j b_j,\qquad
 F_k=P_k-|z_k|.
$$
A final record by then can depend only on arrived modes and an independently prepared apparatus. Tracing out the rest leaves a common vacuum contribution $1-P_k$ and the outer product of each unnormalized prefix vector. The vacuum cannot give an error-free answer. For the arrived vectors, the two correct records have disjoint support. All their inner product $z_k$ must remain in unresolved outputs. The mean squared norm left there is at least $|z_k|$ by Cauchy–Schwarz and the arithmetic–geometric mean inequality. Thus the cumulative success probability is at most $F_k$.

This is the [standard two-state discrimination bound](fractionalspread.md) applied to the accessible part. Equivalently $2F_k$ is the minimum squared Euclidean distance between the two truncated histories after choosing one overall phase. The same phase need not minimize the distance at later times. Nothing here asks a photon to select a shortest route through space.

### One optical circuit that meets every bound

The new term has length $p_k$, so the triangle inequality makes $\Delta F_k=F_k-F_{k-1}$ nonnegative. Retain a single mode whose two possible amplitudes have squared modulus $|z_{k-1}|$ and mutual product $z_{k-1}$. At the next step combine this mode with the arriving one. The two possible inputs have equal squared norm $Q=|z_{k-1}|+p_k$ and inner product $z_k$.

Choose a unitary with an extra empty port that sends their amplitudes to
$$
 (\sqrt{|z_k|},\sqrt{\Delta F_k},0),\qquad
 (e^{i\arg z_k}\sqrt{|z_k|},0,\sqrt{\Delta F_k}).
$$
The first coordinate is the new memory. Either phase is allowed at zero overlap. The two Gram matrices agree since $Q-|z_k|=\Delta F_k$. The linear isometry on their span extends to a unitary. Each of the other ports gives a definitive answer and is never recombined. The vacuum passes unchanged. This proves the induction, even for repeated phases or a zero bin. The controls use the two possible templates and the bin number, never the hidden choice. It is a lossless mode transformation in an ideal discrete model. Delays, drive work and switch speed are not included.

The [earlier online construction](../LoopPhase/when-proof.md) involved fresh copies of information whose overlaps multiplied. Here the new amplitudes occupy orthogonal temporal slots and the overlaps **add**. One retained complex amplitude suffices because the remaining two-vector Gram matrix has rank one when nonzero. Simply counting every bin and retaining only classical arrival times gives identical records for both inputs.

## One full turn

For $n\ge2$ equal bins with relative phases $2\pi j/n$ for $j=0,\ldots,n-1$, geometric summation gives
$$
 F_k=\frac{k}{n}-\frac{\sin(\pi k/n)}{n\sin(\pi/n)}.
$$
At the end $z_n=0$ and the label is certain. At $n=2$ none can be labeled until the second bin. For a random first answer bin $K$, minimizing the waiting time by attaining all the cumulative bounds gives
$$
 \mathbb E(K/n)=\frac1n\sum_{k=0}^{n-1}(1-F_k)
 =\frac{n+1}{2n}+\frac{\cot(\pi/(2n))}{n^2\sin(\pi/n)}
 \longrightarrow \frac12+\frac{2}{\pi^2}\simeq .702642 .
$$
The first term is the mean fraction for a simple arrival count. The excess is the area under the distance from the start of the phase walk. At 16 bins it is .203295 of a train. These are clock times only for equal bin durations with no processing overhead.

## An error-tolerant check

Let $C,W$ be unconditional fractions of correct and wrong final labels by the deadline. Include both possible inputs with equal priors. Even allowing vacuum responses,
$$
 (\sqrt C-\sqrt W)^2\le F_k .
$$
To see this, take the three outcomes A, B and undecided. The sum of square roots of paired probabilities on the two inputs is at least $1-P_k+|z_k|$. Split off the vacuum by Cauchy–Schwarz and apply the outcome inequality to the pure prefixes. The two named outcomes together contribute at most $2\sqrt{CW}$ by Cauchy–Schwarz, and the undecided term is at most $1-C-W$. Combining proves the bound. An increase of correct decisions alone has no such force.

Use a fresh fair preparation on each of 20000 trials. At bin 8 of 16 let $m=.005+\sqrt{\log(400)/(2\cdot20000)}=.017239$ approximately. Include unresolved electronics as wrong, genuine silence as undecided. Reject the stated causal input and measurement assumptions only if
$$
 [\sqrt{(\widehat C-m)_+}-\sqrt{\widehat W+m}]_+^2>.17963557+.005 .
$$
This spends one-sided risk .005 over two frequency bounds and assumes an independent .005 adverse allowance on each frequency and on the geometric threshold. Verify pulse overlap including hidden degrees of freedom, timing, detector recovery, side channels and multiphoton tails. A planned silence is not a missing log. Record simultaneous hits separately and score ambiguous gates adversely. A corrupted preparation giving a separate label on each bin permits .5 correct by halfway with zero wrong. A noiseless observer handed the classical complex field can compare two successive phases. Both change access to the information.

The [forecast](earliestcolor-power.csv) shows why timing and errors must be measured together. Immediate bin counts with a random guess give .25 correct and .25 wrong. Delaying the entire sort gives neither by halfway. An extra label giving .4 correct and .01 wrong was detected in all 20000 simulated experiments. A [stress test](earliestcolor-loss.csv) with .98 one-photon probability, .95 efficiency and .0001 independent dark probability per port-bin credits only clean singles and scores every other gate wrong. In that pessimistic model even an extra label was missed in every one of 10000 repeats. This limits experimental sensitivity. A phase error of .5 radian on alternating bins changes the half-train overlap and lets wrong signals reach the ports [in simulation](earliestcolor-control.csv).

## Independent checks and decision

Run **python3 -B LocalExchange/earliestcolor.py**, seed 91008 in the [pinned environment](README.md#replay). The circuit propagates both inputs through explicit three-mode unitaries. It separates their sum and difference after phase alignment, balances the two amplitudes with an empty port, then interferes them. The program checks unitarity and total excitation at every step. A separate optimizer uses effects orthogonal to the wrong prefix in the two-dimensional span. It varies their relative weights and fixes the overall scale by the largest eigenvalue. Agreement with the formula was within $10^{-8}$ at 150 boundaries including odd lengths, double turns, identical and irregular inputs. [Refinement](earliestcolor-time.csv) through 512 bins gives .703620 for the mean, separately from the statistical simulations.

**Decision.** The history distance gives a simple exact time distribution for this ideal receiver. Ordinary quantum theory yields it by the same argument. The result establishes neither an absolute energy nor a new dynamical principle. The next question is whether a constraint on how fast the relative phase turns can select a preferred history.
