# 61Y · Light can return while the meter pays two amounts

[Index](README.md) · [Prior work and test design](unread-protocol.md) · [Program](unread.py) · [Data](unread-data.csv) · [Controls](unread-tests.csv) · [Trials](unread-probes.csv) · [Replay](README.md#replay)

Run the receiver forward, record a mark, then run the dynamics backward. In one group record only whether the launch was accepted. In the other also resolve the energy on success and keep that result out of the reverse operation. **A change in the return can expose multiple payments. An unchanged optical return can miss them entirely.**

In one example the original light comes back with certainty even after an energy reading. The meter still pays either one or three units, equally often. If we can check a reference carrying a purification of the starting apparatus, the joint return after the energy reading drops to one half.

![The same two payments give a range of light returns but the same purified echo. Rare marks suppress both joint echoes.](unread.png)

## What an ideal return measures

Write $P_j$ for the orthogonal joint projectors onto acceptance and each distinct meter energy. Put $P=\sum_j P_j$. The initial state of all systems can be purified as $|\psi\rangle$, with any spectator left untouched by $U$. The good components at the turn are $z_j=P_jU|\psi\rangle$, of squared lengths $p_j$. The total acceptance probability is $p=\sum p_j$. Use **Lüders projections** in both experiments. Degenerate states at the same energy stay coherent. Keep the record outside the inverse. Erasing that record coherently changes the experiment.

If we apply $U^\dagger$ after the turn and project onto the entire initial pure state, including the spectator, the joint return probabilities are
$$
C=p^2,\qquad R=\sum_j p_j^2 .
$$
Indeed $\langle\psi|U^\dagger z_j\rangle=p_j$. The first experiment adds amplitudes before squaring. The resolved one adds probabilities. This is the [known entanglement fidelity formula](unread-protocol.md). For $p>0$, $R/C$ is the probability that two independent successful receipts agree. It equals one precisely for a single occupied payment. Equality for a particular incident wave says nothing about payments on another input. The values of the energies never enter the formulas.

At $p=1/8$ with two equally probable payments, $C=1/64$, $R=1/128$. Counting returns divided only by the number of accepted launches would give other rates. Here we use all launches, and report $p$ separately.

## If the inverse or final measurement is limited

Let $D$ be **any common effect** back at the turn, including an imperfect reverse and a test confined to light. Set $v_j=\sqrt D z_j$ and let $m$ count the distinct energies with nonzero $p_j$. Now
$$
C=\left\|\sum_j v_j\right\|^2,\qquad R=\sum_j\|v_j\|^2,\qquad C\le mR .
$$
The last step is Cauchy–Schwarz. Thus $C>m_0R$ excludes $m\le m_0$ under these premises, with no need to know the hardware dimension, crossing cost or actual inverse. Even $R>C$ excludes one payment, though the ratio no longer gives a useful count. With a full echo, $C\ge R$ always. With a partial return, destructive interference can change the sign. If $R=0$ the common model requires $C=0$.

### What the light can miss

Take two equiprobable orthogonal ready labels, indexed by $i=0,1$. There is one incident wave. For each label rotate its input state toward
$$
|v_i\rangle=\sqrt{a_i}\,|i;1,3\rangle+\sqrt{1-a_i}\,|i;3,1\rangle,\qquad
a_0=(1+z)/2,\quad a_1=(1-z)/2 ,
$$
with $0\le z\le1$, through angle $\arcsin\sqrt p$. The two numbers after the label are meter and residual energies in units of $\Delta$. Both sum to the same input energy 4. The input and accepted spaces are orthogonal. The rotation leaves the orthogonal complement still. All recorded gains are measured before reversal.

Across the mixture the two payments each occur with probability $p/2$ for every $z$. Testing the original optical input regardless of the ready label gives
$$
C_{\rm light}=p^2,\qquad
R_{\rm light}=\tfrac12p^2\sum_{i=0}^1[a_i^2+(1-a_i)^2]=p^2(1+z^2)/2 .
$$
At $z=1$ the label itself decides the amount. Resolving it changes nothing in the physical mixed state. Even a perfect inverse followed by perfect light inspection will miss this variation. With an accessible spectator initially entangled with the ready labels the full projection checks their relative coherence too, giving $R=p^2/2$ for every $z$. Such access is an additional preparation and measurement capability. An arbitrary pre-existing thermal mixture does not provide it.

For a fixed energy of 2 with the same success rate all four joint rates equal $p^2$. At $z=1$ the optical rates coincide exactly with that fixed case. Changing only the reverse operation in one arm, for example omitting it, can give rates 1 and 0 even with one energy and perfect transfer. A change in loss, phase disturbance inside a degenerate energy space or feedforward from the energy record would be another explanation. The test needs the calibrated change in projection and the **same** downstream response.

## Proposed comparison and checks

Use $p=1$ with 5,000 independent launches in each group, randomizing the group before the energy resolution choice. Keep every missing or failed return in the accounting. Bound total bias at 0.02 per rate, including the effect of loss imbalance, dark responses, preparations and readout changes. With another 0.04 sampling allowance, reject a single occupied payment if the return intervals are disjoint. Conditional on calibration, the probability of any sampling miss is at most $4\exp(-16)<4.6\times10^{-7}$. At $z=0$ the rates are 1 and 0.5. At $z=1$ the light-only comparison should not reject. This is one decision per specified readout. A common loss factor scales the contrast. It cannot manufacture a contrast when both arms coincide.

[Program](unread.py) with seed 618233 computes direct rotations and the two projection tests and compares them with random-sign dephasing averaged exactly in the physical density matrix. [Grid](unread-data.csv) uses 81 label strengths per rate. [Controls](unread-tests.csv) include $p=0.35,0.8$, false changes in the inverse and a fixed receipt. There are also 180 random effect checks at each of 2, 3, 5 and 13 distinct energies, tolerance $10^{-9}$. [Simulated comparisons](unread-probes.csv) use 20,000 repetitions per case, including adverse bias. The deliberately broken inverse falsely rejected every time. These are calculations under conventional quantum rules. An engineered classical wave array with phase randomization can reproduce the contrasts in average intensities. Neither result by itself describes how an individual mark forms.

**Decision.** A full purified return replaces some hardware assumptions with access to an entire preparation. A simpler partial return supplies only a one-sided witness. A useful next step is to vary a known phase generated by the meter itself and see whether it can reveal the scale of a hidden difference.
