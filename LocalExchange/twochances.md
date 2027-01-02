# 91O · One reader cannot win at both deadlines

[Index](README.md) · [Prior work and test design](twochances-protocol.md) · [Program](twochances.py) · [Data](twochances-data.csv) · [Optimizer](twochances-solver.csv) · [Noise](twochances-noise.csv) · [Power](twochances-power.csv) · [Replay](README.md#replay)

**An early answer has an opportunity cost.** A reader can give every safe answer as soon as possible for [two phase patterns](earliestcolor.md). Add a third pattern and that advice can make the average wait longer. Here is a counterexample with one photon spread equally over four time slots. Each minus sign is a half-turn of phase.

| Signal | Slot 1 | Slot 2 | Slot 3 | Slot 4 |
|---|---:|---:|---:|---:|
| A | + | − | + | + |
| B | + | + | − | + |
| C | + | + | + | − |

Choose each signal with probability $1/3$. A final answer must remain on the record. The reader can store any part of the arrived wave in a lossless memory. The first slot looks the same for all three. By slot two, only A can be identified. At the end, all three signals are mutually orthogonal.

![Competing schedules and the incompatible separate optima](twochances.png)

| Aim with no wrong labels | Correct by slot two | Correct by slot three | Mean final answer slot |
|---|---:|---:|---:|
| Take all early A answers | 16.67% | 16.67% | 3.6667 |
| Best third deadline, earliest compatible second | 8.33% | 25.00% | 3.6667 |
| Minimize the mean wait | 13.21% | 22.98% | **3.6381** |

Trying to combine the first row's early answers with the second row's third-slot performance would give 3.5833. No common reader can do it. If all early A opportunities become permanent marks, nothing remains of those amplitudes to interfere with the next piece of the signal. Holding back some A amplitude lets a later device rule out A while sorting B and C. All three strategies can end in a correct report with certainty.

## A criterion that works for any finite train

Write $G_k$ for the Gram matrix of the signal columns restricted to the first $k$ slots. Let $p_i(k)$ be the probability, **given label $i$**, of reporting it by $k$ with zero errors. Use a common envelope, one excitation, no other label and an independent apparatus. The following conditions are necessary and sufficient.
$$
 p_i(0)=0,\qquad p_i(k)\ge p_i(k-1),\qquad
 G_k-\operatorname{diag}p(k)\succeq0 .
$$
Necessity follows from permanence and the [usual single-deadline Gram condition](twochances-protocol.md). Tracing out the future adds the same vacuum component to all inputs. Vacuum cannot make a safe decision. Orthogonal success outputs remove exactly the diagonal shown, leaving a positive Gram matrix.

For sufficiency retain unresolved modes with Gram matrix $G_{k-1}-\operatorname{diag}p(k-1)$. Add the newly arrived amplitude vector as one more mode. Its outer product adds $G_k-G_{k-1}$. Choose output modes that give the additional successes $p_i(k)-p_i(k-1)$ on separate ports and factor the remaining positive matrix for the next memory. Input and output Gram matrices coincide, so a linear isometry sends one list to the other, including linear dependencies. Pad with vacuum ports to make a unitary. Measured success ports never reenter. This uses at most the number of labels in retained modes. It assumes ideal switches, known templates and no cost for the clock. The same linear circuit routes the corresponding fractions of an ordinary coherent field.

## Solving the competing deadlines

Use units of one quarter in the matrices. At slot two B and C are identical and orthogonal to A. Write $p_A(2)=x/4$, so $0\le x\le2$ and $C_2=x/12$ is the unconditional success. By slot three flip the overall sign of column C to obtain
$$
 4G_3=4I-\mathbf1\mathbf1^\dagger .
$$
For a fixed $x$ maximize the later sum. Average over the symmetry B and C, and write $4p(3)=(u,y,y)$ with $u\ge x$. Positivity on A and the symmetric combination requires $(3-u)(2-y)\ge2$, $u<3$, $0\le y\le2$. The other eigenvalue is $4-y$. Thus
$$
 12 C_3\le \max_{x\le u\le2} \{u+4-4/(3-u)\}.
$$
The maximizing $u$ is $\max(1,x)$. Every $C_3$ between $C_2$ and this upper boundary is feasible by mixing with the wait-until-fourth strategy after the given early extraction. The efficient choices lie on $1\le x=u\le2$. At slot four $G_4=I$, so all remaining answers can be read.

With no answers by slot one, the mean slot is $4-C_2-C_3$. Maximizing the sum gives $x=3-\sqrt2$ and
$$
 C_2+C_3\le L=(10-4\sqrt2)/12.
$$
One deadline alone can be optimized by an ordinary state-discrimination calculation. The extra restriction is that a decision already announced cannot be withdrawn. No change of basis or enlargement of the receiver eliminates it.

## A check that permits errors

Let $C_k,W_k$ be unconditional correct and wrong fractions by $k$, using the same trials. Then
$$
 C_2+C_3\le (\sqrt L+\sqrt{3W_3})^2+2W_3 .
$$
To see this, B and C still give identical statistics at slot two. Early correct B or C contributes at most $W_2\le W_3$. Correct early A contributes at most correct A by slot three. Hence it suffices to bound the slot-three correct probabilities weighted by $(2,1,1)$, plus $W_3$. Vacuum contributes at most another $W_3$ to the weighted correct rate, since for each named result two preparations are wrong.

For the one-excitation part use $v=(\sqrt2,1,-1)$ in the original sign convention. The squared norm of the corresponding sum of prefix columns divided by three is $v^\dagger G_3 v/3=L$. Apply the three label effects by stacking their square roots. This can only decrease the norm. Split the resulting vectors in each named output into the contribution from its correct column and the sum from wrong columns. The correct part has squared norm equal to the desired weighted rate after division by three. The wrong part has squared norm at most $3W_3$ after that division, by Cauchy–Schwarz since the two wrong coefficients have total squared magnitude at most three. The triangle inequality proves the bound.

Use 100000 independent launches in the [registered test](twochances-protocol.md). Score both deadlines on each launch. A confirmed silence is undecided. Treat a corrupt or ambiguous record as wrong, keeping the raw double and missing flags. Lower the observed correct sum by $.002+2\sqrt{\log(400)/(2N)}$. Raise the exact one-sided .9975 binomial upper limit on wrong answers by .00001. Reject only if the lowered sum exceeds the resulting bound plus .002. Combined risk is at most .005 if those adverse allowances have been independently established. Audit template phases, timing, false starts, extra photons, hidden labels, dark counts, recovery and gating. The wrong-rate allowance is especially demanding. With ideal one-photon input and uniform efficiency, single probabilities scale with efficiency, missing detections add silence and no doubles occur.

A deliberately leaked label can produce both separate optima. In [20000 simulated tests per setting](twochances-power.csv) with that control and no wrong answers, power was .6918 at .95 efficiency and zero observed at .90. [A .1-radian shift](twochances-noise.csv) in C's second slot with the circuit unchanged causes about .0003301 wrong answers by slot three. A classical observer supplied the exact complex field can compare the bin values directly. This changes the readout assumption.

## Numerical audit and decision

Run **python3 -B LocalExchange/twochances.py**, seed 91015, in the [pinned environment](README.md#replay). Polar decomposition constructs each unitary. Propagation keeps all unused amplitudes. A [separate optimizer](twochances-solver.csv) imposes the principal minors without imposing equal B and C performance. It checked all 24 row orders and six deadline weightings within $10^{-8}$. At solver tolerance $10^{-13}$ the first zero-weight run stopped with a line-search warning and determinant about $-7.3\cdot10^{-12}$. Setting its internal tolerance to $10^{-10}$ succeeded without changing the acceptance tolerance.

**Decision.** The binary earliest-answer rule fails for three labels even with ideal coherent storage. The correct geometry is a sequence of compatible positive matrices. Neither these probabilities nor their mean waiting time establishes an energy per mark.
