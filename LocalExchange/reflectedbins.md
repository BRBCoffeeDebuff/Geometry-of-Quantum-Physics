# 76K · One interference reading predicts a sequence

[Index](README.md) · [Prior work and test design](reflectedbins-protocol.md) · [Program](reflectedbins.py) · [Data](reflectedbins-data.csv) · [Transitions](reflectedbins-joint.csv) · [Perturbations](reflectedbins-scan.csv) · [Broken controls](reflectedbins-controls.csv) · [Trials](reflectedbins-trials.csv) · [Replay](README.md#replay)

Place two labelling devices on different paths and bring the paths back together. The more differently the devices change the wave, the more light reaches the exit that would be dark for identical operations. Now use the devices **one after the other** on fresh preparations and read both labels. Can the first experiment predict the second?

**Yes, under an important restriction on the devices.** With three labels the greatest possible fraction at the minus exit is $2/3$ for the operations defined below. If we reach that value, all three first readings are equally likely. Whatever the first reading, the next one matches it with probability $1/9$. The other answers each have probability $4/9$.

![Each row of the predicted transition matrix has entries 1/9 and 4/9. A hidden phase can give perfect repetition instead.](reflectedbins.png)

Imagine three mutually perpendicular directions and their average. Keep the average direction fixed and reverse every direction perpendicular to it. This reflection maps one labelling basis to the other. Their overlaps are $-1/3$ on the diagonal and $2/3$ everywhere else. Squaring gives the table. Ordinary quantum mechanics starts with the two bases and predicts these probabilities. Here a single extremal intensity **forces** the bases on the part of the system reached by the preparation.

There is a cost. We must know how the devices change the wave, including phase. Two identical sharp instruments in different paths with one extra phase of $\arccos(-1/3)$ give the same $2/3$ but always agree in sequence. That is why the second experiment is valuable.

## What is assumed

For $d\ge2$ fixed labels use a finite-dimensional system and two sets of positive operators $A_i,B_i$ with $\sum A_i^2=\sum B_i^2=I$. The measurement effects are $A_i^2,B_i^2$. Include every outcome. For a normalized vector $\psi$ the coherent markings attach a common register and output $\sum_i |i\rangle A_i\psi$ or $\sum_i |i\rangle B_i\psi$. This is the positive square-root or Lüders implementation. The same operators act in the sequential experiment, with no extra evolution, branch-dependent phases, erasures or feedback. Purify a mixed state $\rho$ and let the operators ignore the purifying system. All probabilities are dimensionless.

Define
$$
 h=\tfrac14\sum_i\|(A_i-B_i)\psi\|^2,\quad
 T_{ij}=\|B_j A_i\psi\|^2,\quad
 r=\sum_i T_{ii}.
$$
These are the minus probability in a balanced interferometer, the joint sequential table, and its probability of repetition. Positive amplitudes allow unsharp instruments. This is a stronger restriction on the implementation than specifying its outcome probabilities.

## Why the maximum fixes the geometry

Let $U_A=\sum_i\langle A_i-A_i^2\rangle$, and likewise for $B$. Each is nonnegative because every positive amplitude is a contraction. With $R_i=(A_i+B_i-2I/d)\psi$ the parallelogram identity gives

$$
 \boxed{\delta=1-1/d-h=\tfrac14\sum_i\|R_i\|^2+(U_A+U_B)/d.}
$$

This proves the ceiling without knowing the histograms. At equality every term vanishes. On $S=\operatorname{supp}\rho$ each $A_i$ and $B_i$ acts only through its zero and one eigenspaces. More precisely, $(A_i-A_i^2)x=0$ for every $x\in S$ by positivity and the trace condition. Therefore $A_i x$ is a one-eigenvector when nonzero, and every other $A_j$ kills it by completeness. The same holds for $B$. Also $B_i x=2x/d-A_i x$ on $S$.

For unit $x\in S$ put $p_i=\|A_i x\|^2$ and $q_i=\|B_i x\|^2$. They equal the expectations of $A_i,B_i$ on $x$. Taking an inner product and a squared length in the last relation gives
$$
 p_i+q_i=2/d,\qquad q_i=4/d^2+(1-4/d)p_i.
$$
If $d>2$, these force $p_i=q_i=1/d$. If $d=2$, the second apparatus exchanges the labels on the occupied branches. It can do so with any first probabilities, including a deterministic first answer. The binary control excludes a claim of universal uniformity.

**All occupied directions.** For $d>2$ the maps $V_i x=\sqrt d\,A_i x$ from $S$ are isometries with mutually orthogonal ranges. This follows from the norm identity on every vector and polarization. The maps $W_i x=\sqrt d\,B_i x$ satisfy
$$
 W_i=\sum_j (2/d-\delta_{ij}) V_j .
$$
Here $\delta_{ij}$ is the Kronecker symbol. The coefficient matrix is the orthogonal reflection about the uniform vector. The ranges of both families span the same space $M$, of dimension $d\dim S$. On $M$ the amplitudes are the respective orthogonal projectors onto these ranges. Indeed each fixes its own range and annihilates the rest. On the orthogonal complement there is no such conclusion. Thus an arbitrary mixed state can leave a common internal factor untouched. A full-rank input on the entire finite apparatus cannot reach the maximum for $d>2$.

Now $B_j A_i x=(2/d-\delta_{ij})B_j x$. Taking lengths gives

$$
 \Pr(j\mid i)=(2/d-\delta_{ij})^2,\qquad r=(1-2/d)^2
$$

for $d>2$. The repetition formula also holds at $d=2$. For four bins each row is uniform. For seven bins repetition rises to $25/49$. This is a prediction for a fresh sequence in a different apparatus arrangement.

## Imperfect interference

Let $q_j=\|B_j\psi\|^2$ and $G_{ij}=(2/d-\delta_{ij})^2q_j$. Without uniformity or sharpness,

$$
 \|\sqrt T-\sqrt G\|_2\le\sqrt{(4+2d)\delta},\qquad
 \left|\sqrt r-|1-2/d|\right|\le\sqrt{(4+2d)\delta}.
$$

The square roots here are entry by entry. To see this, subtract $(2/d-\delta_{ij})B_j\psi$ from $B_j A_i\psi$. The difference is
$$
 B_jR_i-(B_j B_i-\delta_{ij}B_j)\psi .
$$
Summing squared lengths of the first array gives $4(\delta-U/d)$ with $U=U_A+U_B$. For the second it gives $2-2\sum_i\langle B_i^3\rangle\le2U_B$, since $B_i^2-B_i^3\le B_i-B_i^2$. The triangle and Cauchy–Schwarz inequalities give $2\sqrt{\delta-U/d}+\sqrt{2U}\le\sqrt{(4+2d)\delta}$. Taking a length cannot increase a difference. Restrict to diagonal entries for the second conclusion. This bound is sufficient. Optimality is open.

## Checks and a disproof design

Run **python3 reflectedbins.py** here with seed 76011. The program applies a balanced coupler to a purification and separately propagates density matrices through the two measurements. [Exact models and random positive effects](reflectedbins-data.csv) check the identity and bound to $10^{-9}$, including mixed preparations, unused space and biased binary labels. [Joint entries](reflectedbins-joint.csv) give the full table. In the [scan](reflectedbins-scan.csv) an initial check treated a gap below $10^{-11}$ as exact. It failed. A rotation of $10^{-6}$ radians at three bins gives a gap of about $3.33\,10^{-13}$ but a square-root table distance of $1.15\,10^{-6}$. Only the constructed exact cases now use the equality check. Perturbations use the inequality.

Use controlled finite modes, a phase-stabilized balanced path and a shared register. Independently check amplitude phases against a bypass, the output map on calibrated superpositions, and that the two uses implement the same transformations. Include dead time, missed attempts, misclassification and relative phase in the allowed absolute bias of .002 per probability. Keep all attempts and randomize the arrangement independently of preparation. Take 200,000 interferometer attempts and 5,000 held-out sequential attempts with three labels. For a proportion from $n$ independent attempts put $b_n=.002+\sqrt{\log(1000)/(2n)}$. Let $h_-=\hat h-b_{200000}$ and $r_-=\hat r-b_{5000}$. Reject the joint model if $h_->2/3$ or if

$$
 r_->\min\{1,(1/3+\sqrt{10(2/3-h_-)})^2\}
$$

when the root exists. Two one-sided sampling risks .001 each and joint apparatus risk .001 give total at most .003. This is one primary design. A null restricts departures only at this sensitivity.

In [20,000 simulated campaigns](reflectedbins-trials.csv) there were zero rejections of the ideal model and one with adverse allowed biases. All 20,000 [phase imitations](reflectedbins-controls.csv) failed even with adverse biases favoring the imitation. Under the adverse imitation probabilities $.66466\ldots$ and $.998$, observing at least .65 and .95 respectively already suffices for rejection. Hoeffding bounds on falling below either threshold give power above 99% under the stated sampling assumptions. Phase reversal can even put the entire signal at the minus exit. An extra operation dependent on the recorded label can change the transitions.

**End-to-end assessment.** This is an inverse geometric result within quantum measurement theory. It uses one extremum to predict a different experiment while allowing initially unsharp devices. It presupposes amplitudes, coherent control, the squared-length probability rule and a specific update. Commuting clock and energy projectors have $h\le1/2$ and cannot give the three-bin maximum. The result therefore bears on incompatible measurements and coherent analogues. It gives no universal action or extra time coordinate. Next, seek a sharper relation away from the maximum and check whether the update assumption can be weakened.
