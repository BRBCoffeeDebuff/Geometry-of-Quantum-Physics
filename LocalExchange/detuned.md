# 62B · How often must the parts change their total energy?

[Index](README.md) · [Prior work and test design](detuned-protocol.md) · [Program](detuned.py) · [Data](detuned-data.csv) · [Controls](detuned-tests.csv) · [Integration](detuned-steps.csv) · [Sizes](detuned-sizes.csv) · [Replay](README.md#replay)

The split register in [62A](shells.md) could never see some waves under exact bare-energy conservation. There is a price for seeing them all. Suppose it succeeds exactly once in eight on every wave. Launch the four input basis modes equally often. Compare the energies of the parts before and after, including the residual.

**Half the successful trials must change the sum of the parts' bare energies.** One quarter gain the splitting, one quarter lose it and half have no change. The two changes cancel in the mean. The same conclusion holds for unequal initial probabilities whenever the stipulated efficiency is possible.

![A tuned contact with fixed success, equal positive and negative changes and a second moment growing quadratically with the splitting](detuned.png)

The observable here is a change of **bare** energy. A constant Hamiltonian including the interaction conserves its own energy. Turning the contact on and off, measuring during the interaction or omitting part of a reservoir changes the accounting. No violation of energy conservation is inferred.

## Measurement and lower bound

Use a finite closed isometry with $N$ incident modes of one energy. Choose them uniformly in an orthonormal basis so the incident density is $I/N$. Independently prepare one of $r$ ready eigenstates with probabilities $q_i>0$, summing to one. Denote the initial total bare energies by $x_i$ including the incident energy. Let acceptance commute with final bare energy. Count all $k$ accepted configurations in a joint eigenbasis with energies $y_a$. Evolution can mix energies arbitrarily. Use the same unitary on every launch.

Let $C_i$ be the accepted $k$ by $N$ amplitude block from ready state $i$. Stack $\sqrt{q_i}C_i$ vertically as $Z$, indexing rows by $(a,i)$. The effect $G=Z^\dagger Z$ must satisfy $G\succeq pI$, $p>0$, on **all** superpositions. The probability per launch of pair $(a,i)$ is
$$
J_{ai}=\frac{q_i}{N}\sum_n |(C_i)_{an}|^2
      =\frac1N(ZZ^\dagger)_{ai,ai}.
$$
One may sum labels with equal energies. Reading the initial bare energy leaves the diagonal preparation unchanged. The assumption of a worst-case floor needs separate calibration. Rates on the basis alone do not imply it.

Assign any nonnegative cost $c_{ai}$ to each pair and sort these $kr$ numbers in ascending order as $c_{(j)}$. For example take $c_{ai}=(y_a-x_i)^2$ or the indicator of a change greater than a resolution $\eta$. Each failed launch contributes zero to this **joint statistic**. Then
$$
\boxed{\sum_{ai}c_{ai}J_{ai}\ge\frac pN\sum_{j=1}^N c_{(j)}.}
$$
If $kr<N$, the positive floor is impossible. Otherwise write $Z=V\sqrt G$ with $V$ an isometry. Thus $ZZ^\dagger\succeq p VV^\dagger$. The diagonal of $VV^\dagger$ lies in $[0,1]$ and sums to $N$. Its cheapest allocation fills the first $N$ slots, the diagonal case of [Fan's trace principle](detuned-protocol.md). If $D_\eta$ pairs have $|y_a-x_i|\le\eta$, the joint rate of larger changes is at least $p\max(0,1-D_\eta/N)$. At zero tolerance and no mismatches this recovers the count of 62A.

For a programmable unitary the bound is sharp whenever one can choose $N$ cheapest pairs with $p\sum_{i:(a,i)\ {\rm chosen}}1/q_i\le1$ for every $a$. Put a different input coordinate with amplitude $\sqrt{p/q_i}$ on each chosen pair and zero elsewhere. The physical accepted rows are orthogonal contractions, hence extend to a unitary with enough failure space. The resulting effect is $pI$. This suffices at small $p$. No general claim of sharpness is made for larger $p$ with surplus pairs.

### When every pair is needed

If $kr=N$, every $J_{ai}\ge p/N$. For exactly flat $G=pI$ equality holds for every pair because $Z/\sqrt p$ is then unitary. The successful labels are uniformly distributed and independent **in the specified uniform test ensemble**. This is compatible with the initial nonuniform $q_i$, since the probability of being accepted can depend on $i$. The data do not imply independence on one fixed input.

Also $C_i C_i^\dagger\succeq(p/q_i)I_k$ by taking a principal block of $ZZ^\dagger$. Since $\sum_i C_i C_i^\dagger\preceq I$, necessarily $p\le1/\sum_i q_i^{-1}$. The construction attains it. In particular at $q=(2/3,1/3)$ the ceiling is $2/9$, above $1/8$. With $x=y=(0,\delta)$ after subtracting a common energy, the tuned four-mode example gives joint mismatch $1/16$ for $\delta>0$, signed moment zero and second moment $\delta^2/16$ per launch. As $\delta$ decreases the probability stays fixed and the squared signal vanishes. A resolution threshold can miss the entire effect.

## Can a static detuned interaction do this?

Yes for strictly interior designs with unrestricted strength and a chosen short duration. In each finish's disjoint subspace connect that finish only to its assigned incident coordinates. Use a real vector $g$ of integrated couplings and duration $t$ in units $\hbar=1$. The exponent is $-i$ times a matrix with diagonal $t(x_{i_1},\ldots,x_{i_m},y_a)$ and last column and row given off diagonal by $g$. At $t=0$ in these scaled coordinates the transition probabilities are
$$
F_i(g,0)=g_i^2\frac{\sin^2\|g\|}{\|g\|^2}.
$$
On the positive orthant $0<\|g\|<\pi/2$ this map has a smooth inverse. For positive target vector $b$ with $s=\sum b_i<1$ take $g_i=\sqrt{b_i/s}\arcsin\sqrt s$. The implicit function theorem therefore gives exact solutions of $F_i(g,t)=b_i$ for all sufficiently small positive $t$. Use $b_i=p/q_i$ on each assigned pair. Finitely many stars allow a common duration. The physical strength $g/t$ can be large. This proves existence, not optimality in coupling strength. It gives no autonomous choice of when to read or disconnect.

## Numerical and experimental checks

The [program](detuned.py) solves each static star by diagonalization, then independently exponentiates the full Hamiltonian and computes the accepted effect from physical blocks. At unit duration and unit split the couplings are approximately $(0.49202,0.73017)$ and $(0.51282,0.69384)$ in units $\Delta/\hbar$. [Scan](detuned-data.csv) holds the ready probabilities fixed as the split changes, retuning the interaction at each point. This requires varying the preparation and is not warming one fixed apparatus. At zero split these unequal weights are a prepared mixture. [Independent integration](detuned-steps.csv) reaches errors below $7\times10^{-13}$. [Other sizes](detuned-sizes.csv) include 600 random unitary comparisons, 600 minimum-cost constructions and six additional static tests, seed 620205 and tolerance $10^{-9}$.

[Controls](detuned-tests.csv) show why the qualifications matter. Removing detuned links or all links makes the floor zero. Keeping the contact and changing the weights to equal gives a floor of 0.09375 despite average success 0.140625. Four accepted directions allow the same flat 0.125 with no mismatches. In the tuned two-output example the second moment **including failures** is about $0.07580\Delta^2$, larger than the accepted contribution $0.0625\Delta^2$. A separate optimization is needed to interpret the difference.

For a test at known splitting above the energy threshold, certify $p\ge0.10$ on separate input probes. Then the joint mismatch rate is at least 0.05 for the two-output model. In 10,000 independent uniform launches, count all failures and missing readings in the denominator. Require total absolute rate bias including unresolved changes, losses and input imbalance at most 0.005. Reject the combined assumptions if the observed joint rate plus 0.025 is below 0.05. The one-sided sampling risk is at most $e^{-8}<0.00034$ given calibration. Add the failure probability of the floor and resolution certificates. If the threshold can exceed the split the bound becomes zero. An analog wave array realizes the same intensity algebra. Inferring individual counts still requires a measurement rule.

**Decision.** The geometric count gives a continuous bound on a measured energy moment without assuming exact bare-energy conservation. The price includes knowledge of the incident space, output multiplicities, energy calibration and a worst-case efficiency floor. Nothing here fixes the amount delivered to the meter rather than the residual.
